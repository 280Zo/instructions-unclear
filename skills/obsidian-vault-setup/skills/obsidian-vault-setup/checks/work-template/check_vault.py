#!/usr/bin/env python3
"""Structural checks for a vault built from the work template.

Usage: python3 check_vault.py [--template] <vault folder>

--template checks the stored master, which has no plugin code and keeps
empty folders with .keep files.
"""

import re
import sys
from pathlib import Path
from typing import Callable

FOLDERS = [
    "00 Inbox",
    "01 Projects",
    "02 Areas",
    "03 Resources/Meetings",
    "03 Resources/How-tos",
    "03 Resources/Research",
    "03 Resources/Decisions",
    "03 Resources/Sessions",
    "03 Resources/People",
    "03 Resources/References",
    "03 Resources/Work Memes",
    "05 Archive",
    "04 Topic Maps",
    "99 System/Templates",
    "99 System/Bases",
    "99 System/Attachments",
    "99 System/Wallpapers",
    "99 System/Scripts",
]


def read_frontmatter(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data: dict[str, str] = {}
    key = None
    for line in lines[1:]:
        if line.strip() == "---":
            return data
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            key = m.group(1)
            data[key] = m.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            data[key] = (data[key] + "\n" + line).strip()
    return {}


def body_lines(path: Path) -> list[str]:
    """Lines outside frontmatter and fenced code blocks."""
    lines = path.read_text(encoding="utf-8").splitlines()
    out, i = [], 0
    if lines and lines[0].strip() == "---":
        i = 1
        while i < len(lines) and lines[i].strip() != "---":
            i += 1
        i += 1
    fence = None
    for line in lines[i:]:
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m:
            if fence is None:
                fence = m.group(1)
            elif m.group(1).startswith(fence):
                fence = None
            continue
        if fence is None:
            out.append(line)
    return out


def headings(path: Path) -> list[str]:
    return [l.strip() for l in body_lines(path) if re.match(r"^#{1,6} ", l)]


def check_folders_exist(root: Path) -> list[str]:
    return [f"missing folder {f}" for f in FOLDERS if not (root / f).is_dir()]


PLUGINS = ["obsidian-tasks-plugin", "dataview", "templater-obsidian", "quickadd", "hearth",
           "omnisearch", "editing-toolbar", "obsidian-linter", "remotely-save", "janitor", "calendar-hub",
           "nldates-obsidian", "open-tab-settings"]
OBSIDIAN_VERSION = (1, 15, 1)
# The stored template has no plugin code and keeps empty folders with .keep files.
TEMPLATE_MODE = False


def _version(text: str) -> tuple[int, ...]:
    return tuple(int(p) for p in re.findall(r"\d+", text)[:3])


def check_plugins_installed(root: Path) -> list[str]:
    import json

    problems = []
    if TEMPLATE_MODE:
        return problems
    for pid in PLUGINS:
        d = root / ".obsidian/plugins" / pid
        if not (d / "main.js").is_file():
            problems.append(f"{pid}: main.js missing")
        mf = d / "manifest.json"
        if not mf.is_file():
            problems.append(f"{pid}: manifest.json missing")
            continue
        manifest = json.loads(mf.read_text(encoding="utf-8"))
        if manifest.get("id") != pid:
            problems.append(f"{pid}: manifest id is {manifest.get('id')!r}")
        if _version(manifest.get("minAppVersion", "0")) > OBSIDIAN_VERSION:
            problems.append(f"{pid}: needs Obsidian {manifest.get('minAppVersion')}")
    return problems


def _json(root: Path, rel: str):
    import json

    return json.loads((root / rel).read_text(encoding="utf-8"))


def check_settings_json_valid(root: Path) -> list[str]:
    import json

    problems = []
    obs = root / ".obsidian"
    if not obs.is_dir():
        return [".obsidian missing"]
    for p in obs.rglob("*.json"):
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            problems.append(f"{p.relative_to(root)}: {exc}")
    return problems


DAILY_REGEX = r"^00 Inbox/\d{4}-\d{2}-\d{2}\.md$"
TEMPLATE_CHOICES = {
    "New inbox capture": ("Inbox capture", "00 Inbox"),
    "New meeting": ("Meeting", "00 Inbox"),
    "New project": ("Project", "00 Inbox"),
    "New area": ("Area", "00 Inbox"),
    "New how-to": ("How-to", "00 Inbox"),
    "New research": ("Research", "00 Inbox"),
    "New decision": ("Decision", "00 Inbox"),
    "New session": ("Session", "00 Inbox"),
    "New person": ("Person", "00 Inbox"),
    "New reference": ("Reference", "00 Inbox"),
    "New topic map": ("Topic Map", "00 Inbox"),
}


def check_settings_values(root: Path) -> list[str]:
    problems = []

    def expect(label, actual, wanted):
        if actual != wanted:
            problems.append(f"{label}: {actual!r} != {wanted!r}")

    try:
        app = _json(root, ".obsidian/app.json")
        expect("app.newFileLocation", app.get("newFileLocation"), "folder")
        expect("app.newFileFolderPath", app.get("newFileFolderPath"), "00 Inbox")
        expect("app.attachmentFolderPath", app.get("attachmentFolderPath"), "99 System/Attachments")
        expect("app.alwaysUpdateLinks", app.get("alwaysUpdateLinks"), True)
        expect("app.readableLineLength", app.get("readableLineLength"), False)

        dn = _json(root, ".obsidian/daily-notes.json")
        expect("daily.folder", dn.get("folder"), "00 Inbox")
        expect("daily.format", dn.get("format"), "YYYY-MM-DD")
        expect("daily.template", dn.get("template"), "99 System/Templates/Daily.md")

        core = _json(root, ".obsidian/core-plugins.json")
        for p in ["daily-notes", "bases", "properties", "backlink", "outgoing-link", "bookmarks",
                  "command-palette", "switcher", "page-preview", "file-explorer",
                  "audio-recorder", "footnotes", "workspaces"]:
            if core.get(p) is not True:
                problems.append(f"core plugin {p} not on")
        if core.get("global-search") is not False:
            problems.append("core search should be off (Omnisearch replaces it)")
        if core.get("templates") is not False:
            problems.append("core plugin templates should be off")

        community = _json(root, ".obsidian/community-plugins.json")
        expect("community plugins", sorted(community), sorted(PLUGINS))

        tp = _json(root, ".obsidian/plugins/templater-obsidian/data.json")
        expect("templater.templates_folder", tp.get("templates_folder"), "99 System/Templates")
        expect("templater.mode", tp.get("trigger_on_file_creation_mode"), "none")
        expect("templater.file_templates", tp.get("file_templates"), [])
        expect("templater.folder_templates", tp.get("folder_templates"), [])

        qa = _json(root, ".obsidian/plugins/quickadd/data.json")
        choices = {c["name"]: c for c in qa.get("choices", [])}
        cap = choices.get("Capture to today")
        if not cap:
            problems.append("QuickAdd 'Capture to today' missing")
        else:
            expect("capture.type", cap.get("type"), "Capture")
            expect("capture.captureTo", cap.get("captureTo"), "00 Inbox/{{DATE:YYYY-MM-DD}}.md")
            expect("capture.create", cap.get("createFileIfItDoesntExist"),
                   {"enabled": True, "createWithTemplate": True, "template": "99 System/Templates/Daily.md"})
            ia = cap.get("insertAfter", {})
            expect("capture.insertAfter.enabled", ia.get("enabled"), True)
            expect("capture.insertAfter.after", ia.get("after"), "## Items")
            expect("capture.insertAfter.insertAtEnd", ia.get("insertAtEnd"), True)
            expect("capture.format", cap.get("format"), {"enabled": True, "format": "- {{VALUE}}\n"})
        for name, (tmpl, folder) in TEMPLATE_CHOICES.items():
            c = choices.get(name)
            if not c:
                problems.append(f"QuickAdd choice {name!r} missing")
                continue
            expect(f"{name}.templatePath", c.get("templatePath"), f"99 System/Templates/{tmpl}.md")
            expect(f"{name}.folders", c.get("folder", {}).get("folders"), [folder])
            expect(f"{name}.folder.enabled", c.get("folder", {}).get("enabled"), True)
            expect(f"{name}.command", c.get("command"), True)

        hk = _json(root, ".obsidian/hotkeys.json")
        if cap:
            expect("hotkey capture", hk.get(f"quickadd:choice:{cap['id']}"),
                   [{"modifiers": ["Alt"], "key": "C"}])
        expect("hotkey daily", hk.get("daily-notes"), [{"modifiers": ["Alt"], "key": "D"}])
        expect("hotkey search", hk.get("omnisearch:show-modal"), [{"modifiers": ["Mod", "Shift"], "key": "F"}])
        expect("hotkey home", hk.get("hearth:open-home"), [{"modifiers": ["Mod", "Shift"], "key": "H"}])

        bm = _json(root, ".obsidian/bookmarks.json")
        paths = [i.get("path") for i in bm.get("items", [])]
        for wanted in ("04 Topic Maps/Home.md", GLOSSARY):
            if wanted not in paths:
                problems.append(f"{wanted} not bookmarked")
    except FileNotFoundError as exc:
        problems.append(f"missing {exc.filename}")
    return problems


def check_daily_without_templater(root: Path) -> list[str]:
    """The daily note must fill in without Templater's per-device trigger: plain {{date}} placeholders only,
    which both the core Daily notes plugin (Alt+D) and QuickAdd (Alt+C) understand."""
    text = (root / "99 System/Templates/Daily.md").read_text(encoding="utf-8")
    problems = []
    if "<%" in text:
        problems.append("Daily template contains Templater code")
    fm = read_frontmatter(root / "99 System/Templates/Daily.md")
    for key in ("title", "date"):
        if fm.get(key) != '"{{date:YYYY-MM-DD}}"':
            problems.append(f"Daily {key} is {fm.get(key)!r}, expected \"{{{{date:YYYY-MM-DD}}}}\"")
    return problems


def check_no_machine_state(root: Path) -> list[str]:
    return [f"machine state: {p.name}" for p in (root / ".obsidian").glob("workspace*.json")]


def check_no_keep_files(root: Path) -> list[str]:
    if TEMPLATE_MODE:
        return []
    return [f"template placeholder left in the vault: {p.relative_to(root)}" for p in root.rglob(".keep")]


TYPES = {"inbox", "meeting", "project", "area", "how-to", "research", "decision", "session",
         "person", "reference", "topic-map"}
GLOSSARY = "03 Resources/References/WTF Is....md"

EXPECTED_SECTIONS = {
    "Daily": ("inbox", ["Items", "Tasks for this day", "Notes dated today"]),
    "Inbox capture": ("inbox", ["Items"]),
    "Meeting": ("meeting", ["Agenda", "Decisions", "Action items", "Open questions", "Details"]),
    "Project": ("project", ["Summary", "Problem or opportunity", "Value", "Done when", "Scope", "Stakeholders",
                            "Status", "Blockers", "Risks and open questions", "Decisions", "Log",
                            "Deliverables", "Tasks", "Related notes"]),
    "Area": ("area", ["Purpose", "Standards to keep", "Decisions", "Log", "Tasks", "Active projects",
                      "Recent notes"]),
    "How-to": ("how-to", ["Goal", "Before you start", "Steps", "Check it worked", "Undo", "Troubleshooting",
                          "Why it's done this way"]),
    "Research": ("research", ["Answer", "Needs", "Options compared", "Open questions", "Revisit when", "Sources",
                              "Why this won"]),
    "Decision": ("decision", ["Decision", "Context and problem", "Decision drivers", "Options considered",
                              "Consequences", "Confirmation"]),
    "Session": ("session", ["Outcome", "Decisions", "Where things are", "Open items", "Approach", "Reopen",
                            "Why it went this way"]),
    "Person": ("person", ["Context", "Next one-on-one", "Meetings together", "Open tasks"]),
    "Reference": ("reference", ["Summary in my own words", "Key points", "Quotes", "How I'll use it"]),
    "Topic Map": ("topic-map", ["Overview", "Key notes", "Open questions", "All notes on this topic"]),
}


def style_problems(path: Path, root: Path) -> list[str]:
    rel = path.relative_to(root)
    problems = []
    text = path.read_text(encoding="utf-8")
    plain = text
    if rel.as_posix() == GLOSSARY:
        # The glossary's one allowed bold: the term at the start of each line.
        plain = re.sub(r"^- \*\*[^*\n]+\*\*:", "- term:", text, flags=re.M)
    if "**" in plain:
        problems.append(f"{rel}: bold text")
    if "\u2014" in text:
        problems.append(f"{rel}: em dash")
    for h in headings(path):
        if re.match(r"^#{1} ", h) or re.match(r"^#{4,} ", h):
            problems.append(f"{rel}: heading level not ## or ###: {h}")
    return problems


def check_templates_valid(root: Path) -> list[str]:
    problems = []
    tdir = root / "99 System/Templates"
    for name, (typ, sections) in EXPECTED_SECTIONS.items():
        path = tdir / f"{name}.md"
        if not path.is_file():
            problems.append(f"missing template {name}.md")
            continue
        fm = read_frontmatter(path)
        if fm.get("type") != typ:
            problems.append(f"{name}: type {fm.get('type')!r} != {typ!r}")
        for key in ("title", "date", "tags"):
            if key not in fm:
                problems.append(f"{name}: frontmatter lacks {key}")
        for key in ("created", "source"):
            if key in fm:
                problems.append(f"{name}: frontmatter has {key}")
        got = [h[3:] for h in headings(path) if h.startswith("## ")]
        if got != sections:
            problems.append(f"{name}: sections {got} != {sections}")
        problems += style_problems(path, root)
    extra = {p.stem for p in tdir.glob("*.md")} - set(EXPECTED_SECTIONS)
    problems += [f"unexpected template {e}.md" for e in sorted(extra)]
    return problems


def fenced_blocks(path: Path) -> list[tuple[str, str, str]]:
    """(section heading, language, body) for every fenced block, in order."""
    blocks, section, lang, buf, fence = [], "", None, [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*(`{3,}|~{3,})(\S*)", line)
        if fence is None and m:
            fence, lang, buf = m.group(1), m.group(2), []
            continue
        if fence is not None and line.strip().startswith(fence) and line.strip().strip(fence[0]) == "":
            blocks.append((section, lang, "\n".join(buf)))
            fence = None
            continue
        if fence is not None:
            buf.append(line)
        elif line.startswith("## "):
            section = line[3:].strip()
    return blocks


DAY_FORMULA = 'if(date, if(date.isType("date"), date))'

QUERY_SECTIONS = {
    "Daily": [("Tasks for this day", "tasks"), ("Notes dated today", "base")],
    "Project": [("Tasks", "dataview"), ("Related notes", "base")],
    "Area": [("Active projects", "base"), ("Recent notes", "base")],
    "Person": [("Meetings together", "base"), ("Open tasks", "dataview")],
    "Topic Map": [("All notes on this topic", "base")],
}

BASE_FILES = ["Inbox", "Projects", "Meetings", "People", "Timeline"]


def all_query_sources(root: Path) -> list[tuple[str, str, str]]:
    """(label, language, body) for every base file and fenced block in the vault's notes and templates."""
    out = []
    for p in sorted(root.rglob("*.base")):
        out.append((str(p.relative_to(root)), "base", p.read_text(encoding="utf-8")))
    for p in sorted(root.rglob("*.md")):
        if ".obsidian" in p.parts or "Design" in p.parts or "Handoff" in p.parts or p.name == "README.md":
            continue
        for section, lang, body in fenced_blocks(p):
            out.append((f"{p.relative_to(root)}#{section}", lang, body))
    return out


def check_bases_present(root: Path) -> list[str]:
    problems = []
    for name in BASE_FILES:
        p = root / "99 System/Bases" / f"{name}.base"
        if not p.is_file():
            problems.append(f"missing {name}.base")
        elif "views:" not in p.read_text(encoding="utf-8"):
            problems.append(f"{name}.base has no views")
    return problems


def check_queries_present(root: Path) -> list[str]:
    problems = []
    for name, wanted in QUERY_SECTIONS.items():
        path = root / "99 System/Templates" / f"{name}.md"
        blocks = {(s, l) for s, l, _ in fenced_blocks(path)}
        for section, lang in wanted:
            if (section, lang) not in blocks:
                problems.append(f"{name}: no {lang} block under {section}")
    return problems


def check_date_fallback(root: Path) -> list[str]:
    problems = []
    for label, lang, body in all_query_sources(root):
        if lang == "base" and ("this.date" in body or "formula.day" in body) and DAY_FORMULA not in body:
            problems.append(f"{label}: date view without {DAY_FORMULA}")
    return problems


def check_daily_excludes_self(root: Path) -> list[str]:
    for section, lang, body in fenced_blocks(root / "99 System/Templates/Daily.md"):
        if section == "Notes dated today" and lang == "base":
            return [] if "file.path != this.file.path" in body else ["Daily base lists itself"]
    return ["Daily has no Notes dated today base"]


def check_tasks_exclude_system(root: Path) -> list[str]:
    problems = []
    for label, lang, body in all_query_sources(root):
        if lang == "tasks" and "path does not include 99 System" not in body:
            problems.append(f"{label}: tasks query doesn't exclude 99 System")
        if lang == "dataview" and '"99 System"' not in body:
            problems.append(f"{label}: dataview query doesn't exclude 99 System")
    return problems


DATE_PROPS = ["date", "updated", "target", "verified", "checked", "published"]


def check_property_types(root: Path) -> list[str]:
    try:
        types = _json(root, ".obsidian/types.json").get("types", {})
    except FileNotFoundError:
        return ["missing .obsidian/types.json"]
    return [f"{p} is not a date property" for p in DATE_PROPS if types.get(p) != "date"]


def check_yaml_valid(root: Path) -> list[str]:
    try:
        import yaml
    except ImportError:
        print("SKIP yaml_valid: PyYAML not installed")
        return []
    problems = []
    for label, lang, body in all_query_sources(root):
        if lang == "base":
            try:
                data = yaml.safe_load(body)
                if not isinstance(data, dict) or "views" not in data:
                    problems.append(f"{label}: base has no views")
            except yaml.YAMLError as exc:
                problems.append(f"{label}: {exc.__class__.__name__}")
    for p in sorted(root.rglob("*.md")):
        if ".obsidian" in p.parts:
            continue
        text = p.read_text(encoding="utf-8")
        if text.startswith("---\n"):
            fm = text.split("\n---", 1)[0][4:]
            try:
                yaml.safe_load(fm)
            except yaml.YAMLError as exc:
                problems.append(f"{p.relative_to(root)} frontmatter: {exc.__class__.__name__}")
    return problems


HUBS = {
    "04 Topic Maps/Home.md": "topic-map",
    "04 Topic Maps/Tasks.md": "topic-map",
    "02 Areas/Admin.md": "area",
    GLOSSARY: "reference",
}
TASKS_HUB_SECTIONS = ["Overdue", "Due today", "Due this week", "Waiting", "No due date", "Done in the last 7 days"]


def check_hubs_present(root: Path) -> list[str]:
    problems = []
    for rel, typ in HUBS.items():
        p = root / rel
        if not p.is_file():
            problems.append(f"missing {rel}")
            continue
        fm = read_frontmatter(p)
        if fm.get("type") != typ:
            problems.append(f"{rel}: type {fm.get('type')!r} != {typ!r}")
        for key in ("title", "date", "tags"):
            if key not in fm:
                problems.append(f"{rel}: frontmatter lacks {key}")
        if "<%" in p.read_text(encoding="utf-8"):
            problems.append(f"{rel}: unrendered Templater code")
        problems += style_problems(p, root)
    tasks = root / "04 Topic Maps/Tasks.md"
    if tasks.is_file():
        got = [h[3:] for h in headings(tasks) if h.startswith("## ")]
        if got != TASKS_HUB_SECTIONS:
            problems.append(f"Tasks sections {got} != {TASKS_HUB_SECTIONS}")
        blocks = {s for s, l, _ in fenced_blocks(tasks) if l == "tasks"}
        problems += [f"Tasks: no tasks query under {s}" for s in TASKS_HUB_SECTIONS if s not in blocks]
    home = root / "04 Topic Maps/Home.md"
    if home.is_file():
        blocks = fenced_blocks(home)
        maps = [b for s, l, b in blocks if l == "base" and 'type == "topic-map"' in b]
        if not maps or not all('file.basename != "Home"' in b and 'file.basename != "Tasks"' in b for b in maps):
            problems.append("Home's topic-map list must leave out Home and Tasks")
        attention = [(l, b) for s, l, b in blocks if s == "Needs attention"]
        if not any(l == "tasks" and "due before today" in b for l, b in attention):
            problems.append("Home Needs attention lacks overdue tasks")
        if not any(l == "tasks" and "#waiting" in b for l, b in attention):
            problems.append("Home Needs attention lacks waiting tasks")
        if not any(l == "dataview" and 'type = "project"' in b and '"active"' in b for l, b in attention):
            problems.append("Home Needs attention lacks active projects with no open task")
        if not any(l == "base" and 'file.inFolder("01 Projects")' in b and '"done"' in b for l, b in attention):
            problems.append("Home Needs attention lacks finished projects not yet archived")
        if not any(l == "base" and 'file.inFolder("00 Inbox")' in b and '"30d"' in b for l, b in attention):
            problems.append("Home Needs attention lacks inbox notes older than 30 days")
        if "Someday" in home.read_text(encoding="utf-8"):
            problems.append("Home still links Someday")
    admin = root / "02 Areas/Admin.md"
    if admin.is_file():
        got = [h[3:] for h in headings(admin) if h.startswith("## ")]
        if got != EXPECTED_SECTIONS["Area"][1]:
            problems.append(f"Admin sections {got} don't match the Area template")
    return problems


def check_readme_present(root: Path) -> list[str]:
    p = root / "99 System/README.md"
    if not p.is_file():
        return ["missing 99 System/README.md"]
    text = p.read_text(encoding="utf-8")
    problems = style_problems(p, root)
    for f in FOLDERS:
        if f.split("/")[-1] not in text:
            problems.append(f"README doesn't mention folder {f}")
    for t in EXPECTED_SECTIONS:
        if t not in text:
            problems.append(f"README doesn't mention template {t}")
    if "switch on Trigger Templater" in text:
        problems.append("README still tells the user to switch on Templater's new-file trigger")
    for gone in ["weekly", "Weekly", "Someday", "Reviews/"]:
        if gone in text:
            problems.append(f"README still mentions {gone!r}")
    for term in ["Alt+C", "Alt+D", "Trigger Templater on new file creation", "Restricted mode",
                 "check_vault.py", "Admin", "Needs attention",
                 "Tasks for this day", "File recovery", "Set up Hearth (first-run wizard)", "Disable external calls", "Hearth",
                 "Omnisearch", "Editing Toolbar", "Linter", "Remotely Save", "Janitor", "Ctrl+Shift+8",
                 "obsidian-vault-setup", "templates/work-template", "checks/work-template",
                 "Topic Map", "WTF Is...", "Slipped:", "brief me"]:
        if term not in text:
            problems.append(f"README doesn't mention {term}")
    return problems


def check_review_fixes(root: Path) -> list[str]:
    """Regressions from the final review."""
    problems = []
    t = root / "99 System/Templates"
    daily = {s: b for s, l, b in fenced_blocks(t / "Daily.md") if l == "base"}.get("Notes dated today", "")
    if "this.file.basename" not in daily or "this.file.name" in daily:
        problems.append("Daily must compare the date with this.file.basename (file.name includes .md)")
    for label, lang, body in all_query_sources(root):
        if lang != "base":
            continue
        for line in body.splitlines():
            if ".format(" in line and "if(formula.day, formula.day.format(" not in line:
                problems.append(f"{label}: .format() outside if(formula.day, ...): {line.strip()}")
    for name in EXPECTED_SECTIONS:
        line = next((l for l in (t / f"{name}.md").read_text(encoding="utf-8").splitlines() if l.startswith("title:")), "")
        if not line.startswith('title: "'):
            problems.append(f"{name}: title not quoted")
    try:
        if _json(root, ".obsidian/types.json")["types"].get("title") != "text":
            problems.append("title not typed as text")
    except FileNotFoundError:
        problems.append("missing types.json")
    project_queries = [b for s, l, b in fenced_blocks(t / "Project.md") if l == "dataview" and s == "Tasks"]
    if len(project_queries) != 2:
        problems.append(f"Project Tasks has {len(project_queries)} dataview queries, not one each for Mine and Waiting")
    for body in project_queries:
        if "FROM [[]]" in body or "contains(outlinks, this.file.link)" not in body:
            # A FROM [[]] source keeps every task from any note that links the project once.
            problems.append("Project tasks query pulls every task from notes that link here")
        if 'file.frontmatter.type != "inbox"' not in body:
            problems.append("Project tasks include unrelated tasks from inbox notes")
        if "file.path != this.file.path" not in body:
            problems.append("Project tasks query repeats the project's own tasks")
    if project_queries and not ('!contains(tags, "#waiting")' in project_queries[0]
                                and 'contains(tags, "#waiting")' in project_queries[-1]
                                and '!contains(tags, "#waiting")' not in project_queries[-1]):
        problems.append("Project tasks: Mine must leave out #waiting lines and Waiting must list only them")
    tp = _json(root, ".obsidian/plugins/templater-obsidian/data.json")
    if tp.get("only_trigger_for_matching_files") is not True:
        problems.append("Templater runs on every new file, including imports")
    if _json(root, ".obsidian/daily-notes.json").get("template") != "99 System/Templates/Daily.md":
        # Obsidian stores the path with .md; without it the setting shows "not found".
        problems.append("daily-notes plugin must fill new daily notes from 99 System/Templates/Daily.md")
    return problems


CHECKS: list[tuple[str, Callable[[Path], list[str]]]] = [
    ("review_fixes", check_review_fixes),
    ("readme_present", check_readme_present),
    ("hubs_present", check_hubs_present),
    ("yaml_valid", check_yaml_valid),
    ("templates_valid", check_templates_valid),
    ("bases_present", check_bases_present),
    ("queries_present", check_queries_present),
    ("date_fallback", check_date_fallback),
    ("daily_excludes_self", check_daily_excludes_self),
    ("tasks_exclude_system", check_tasks_exclude_system),
    ("property_types", check_property_types),
    ("folders_exist", check_folders_exist),
    ("plugins_installed", check_plugins_installed),
    ("settings_json_valid", check_settings_json_valid),
    ("settings_values", check_settings_values),
    ("daily_without_templater", check_daily_without_templater),
    ("no_machine_state", check_no_machine_state),
    ("no_keep_files", check_no_keep_files),
]


def check_vault_is_clean(root: Path) -> list[str]:
    """Session files (design, plan, checks) live outside the vault."""
    names = {"check_vault.py", "manual-checklist.md", "plugin-versions.md",
             "template-sources.md"}
    found = [p for p in root.rglob("*") if p.name in names or p.name.endswith(("-design.md", "-plan.md"))]
    found += [root / d for d in ("99 System/Design", "99 System/Handoff", "99 System/Checks") if (root / d).exists()]
    return [f"session file inside the vault: {p.relative_to(root)}" for p in found]


CHECKS.insert(0, ("vault_is_clean", check_vault_is_clean))


def check_theme(root: Path) -> list[str]:
    """The look is the SeaShells CSS snippet on Obsidian's default theme."""
    problems = []
    snippet = root / ".obsidian/snippets/SeaShells.css"
    if not snippet.is_file():
        return ["SeaShells snippet missing"]
    if re.search(r"@import|url\(\s*['\"]?(https?:)?//", snippet.read_text(encoding="utf-8")):
        problems.append("SeaShells.css loads something from the network")
    themes = root / ".obsidian/themes"
    if themes.exists() and any(themes.iterdir()):
        problems.append("a community theme is still stored in .obsidian/themes")
    appearance = _json(root, ".obsidian/appearance.json")
    if appearance.get("cssTheme", "") != "":
        problems.append(f"theme {appearance.get('cssTheme')!r} selected instead of Default")
    if "SeaShells" not in appearance.get("enabledCssSnippets", []):
        problems.append("SeaShells snippet not enabled")
    if appearance.get("theme") != "obsidian":
        problems.append("base color scheme isn't Dark")
    readme = (root / "99 System/README.md").read_text(encoding="utf-8")
    if "SeaShells" not in readme:
        problems.append("README doesn't mention the SeaShells snippet")
    return problems


CHECKS.append(("theme", check_theme))


def check_no_weekly(root: Path) -> list[str]:
    """No time-based review: no review template, Reviews folder, Someday list or weekly QuickAdd command."""
    problems = []
    for rel in ["Reviews", "99 System/Templates/Weekly review.md", "04 Topic Maps/Someday.md"]:
        if (root / rel).exists():
            problems.append(f"{rel} should be gone")
    names = [c.get("name") for c in _json(root, ".obsidian/plugins/quickadd/data.json").get("choices", [])]
    problems += [f"QuickAdd still has {n!r}" for n in names if "weekly" in (n or "").lower()]
    for p in root.rglob("*.md"):
        if ".obsidian" in p.parts or p.name == "README.md":
            continue
        text = p.read_text(encoding="utf-8")
        if "Someday" in text or "eekly review" in text:
            problems.append(f"{p.relative_to(root)} still mentions Someday or the weekly review")
    return problems


def check_daily_tasks_for_day(root: Path) -> list[str]:
    blocks = [b for s, l, b in fenced_blocks(root / "99 System/Templates/Daily.md")
              if s == "Tasks for this day" and l == "tasks"]
    if not blocks:
        return ["Daily has no 'Tasks for this day' tasks query"]
    b = blocks[0]
    wanted = ["done on {{query.file.filenameWithoutExtension}}", "due on {{query.file.filenameWithoutExtension}}",
              "path includes {{query.file.path}}", "group by status.name"]
    return [f"Daily tasks query lacks {w!r}" for w in wanted if w not in b]


TASK_SUBSECTIONS = ["Mine", "Waiting on others"]


def check_tasks_split(root: Path) -> list[str]:
    """Project and area Tasks keep the user's own tasks apart from the #waiting lines others owe them."""
    problems = []
    for label, rel in [("Project", "99 System/Templates/Project.md"), ("Area", "99 System/Templates/Area.md"),
                       ("Admin", "02 Areas/Admin.md")]:
        path = root / rel
        if not path.is_file():
            continue
        hs = headings(path)
        if "## Tasks" not in hs:
            continue
        rest = hs[hs.index("## Tasks") + 1:]
        sub = [h[4:] for h in rest[:next((i for i, h in enumerate(rest) if h.startswith("## ")), len(rest))]
               if h.startswith("### ")]
        problems += [f"{label}: Tasks lacks ### {s}" for s in TASK_SUBSECTIONS if s not in sub]
        if sub != TASK_SUBSECTIONS and all(s in sub for s in TASK_SUBSECTIONS):
            problems.append(f"{label}: Tasks subsections {sub} != {TASK_SUBSECTIONS}")
    return problems


def check_new_plugin_settings(root: Path) -> list[str]:
    problems = []
    community = _json(root, ".obsidian/community-plugins.json")
    problems += [f"{p} not enabled" for p in PLUGINS if p not in community]
    try:
        hearth = _json(root, ".obsidian/plugins/hearth/data.json")
        # The Today card's RSS and World Tension views need the network, so external calls are on.
        if hearth.get("disableExternalCalls") is not False:
            problems.append("Hearth external calls are off (the RSS and World Tension views need them)")
        if hearth.get("showTitle") is not False:
            problems.append("Hearth shows a title")
        for key in ("cardOpacity", "backgroundOpacity"):
            if hearth.get(key) != 0.8:
                problems.append(f"Hearth {key} {hearth.get(key)!r} != 0.8")
        if hearth.get("setupStatus") != "done" or not hearth.get("dashboards"):
            problems.append("Hearth has no preset dashboard (its wizard would replace the settings)")
        if hearth.get("openOnStartup") is not True or hearth.get("replaceNewTabs") is not True:
            problems.append("Hearth doesn't open at startup and in new tabs")
    except FileNotFoundError:
        problems.append("Hearth settings missing (its first-run wizard would replace the preset)")
    if (root / ".obsidian/plugins/homepage").exists():
        problems.append("Homepage plugin folder still present (Hearth replaces it)")
    try:
        jan = _json(root, ".obsidian/plugins/janitor/data.json")
        for key, wanted in [("runAtStartup", True), ("promptUser", True), ("emptyIgnoresFrontmatter", True),
                            ("processOrphans", True), ("defaultOperation", "trash")]:
            if jan.get(key) != wanted:
                problems.append(f"Janitor {key} {jan.get(key)!r} != {wanted!r}")
        for folder in ("Templates", "Bases", "Wallpapers", "Scripts"):
            if f"^99 System/{folder}/" not in jan.get("excludedFilesFilters", []):
                problems.append(f"Janitor doesn't exclude 99 System/{folder}")
        if "^03 Resources/Work Memes/" not in jan.get("excludedFilesFilters", []):
            problems.append("Janitor doesn't exclude 03 Resources/Work Memes")
        if any("Attachments" in f for f in jan.get("excludedFilesFilters", [])):
            problems.append("Janitor excludes 99 System/Attachments")
    except FileNotFoundError:
        problems.append("Janitor settings missing")
    try:
        lint = _json(root, ".obsidian/plugins/obsidian-linter/data.json")
        rules = lint.get("ruleConfigs", {})
        on = {k for k, v in rules.items() if v.get("enabled")}
        for r in ["remove-multiple-blank-lines-on-paste", "remove-leading-or-trailing-whitespace-on-paste",
                  "heading-blank-lines", "trailing-spaces", "convert-bullet-list-markers", "emphasis-style",
                  "remove-empty-list-markers", "align-table-columns", "remove-link-spacing",
                  "remove-hyphens-on-paste", "consecutive-blank-lines"]:
            if r not in on:
                problems.append(f"Linter rule {r} not enabled")
        for r in ["empty-line-around-tables", "empty-line-around-code-fences", "space-after-list-markers",
                  "empty-line-around-blockquotes"]:
            if r in on:
                problems.append(f"Linter rule {r} should be off")
        if rules.get("emphasis-style", {}).get("style") != "consistent":
            problems.append("Linter emphasis style isn't consistent")
        if lint.get("suppressMessageWhenNoChange") is not True:
            problems.append("Linter reports files that needed no change")
        problems += [f"Linter YAML rule {k} enabled" for k in on if k.startswith("yaml") or "yaml" in k]
        if lint.get("lintOnSave") is not True:
            problems.append("Linter lint on save off")
        if "99 System" not in lint.get("foldersToIgnore", []):
            problems.append("Linter doesn't ignore 99 System")
    except FileNotFoundError:
        problems.append("Linter settings missing")
    return problems


WALLPAPER_SCRIPT = "99 System/Scripts/Wallpaper of the day.md"


def check_quiet_ai_and_wallpaper(root: Path) -> list[str]:
    """No AI popup from Editing Toolbar, and the daily wallpaper script is wired up."""
    problems = []
    try:
        ai = _json(root, ".obsidian/plugins/editing-toolbar/data.json").get("ai", {})
        if ai.get("enabled") is not False or ai.get("onboardingShown") is not True:
            problems.append("Editing Toolbar would offer its AI editor at startup")
        if ai.get("showAIContextMenu") is not False:
            problems.append("Editing Toolbar AI menu not hidden")
    except FileNotFoundError:
        problems.append("Editing Toolbar settings missing (its AI popup would show)")
    tp = _json(root, ".obsidian/plugins/templater-obsidian/data.json")
    if tp.get("startup_templates") != [WALLPAPER_SCRIPT]:
        problems.append(f"Templater startup templates {tp.get('startup_templates')!r} != [{WALLPAPER_SCRIPT!r}]")
    script = root / WALLPAPER_SCRIPT
    if not script.is_file():
        problems.append(f"missing {WALLPAPER_SCRIPT}")
    else:
        text = script.read_text(encoding="utf-8")
        for term in ['"99 System/Wallpapers"', 'getPlugin("hearth")', "saveSettings", '"video"']:
            if term not in text:
                problems.append(f"wallpaper script lacks {term}")
        if re.search(r"https?://|requestUrl|fetch\(", text):
            problems.append("wallpaper script reaches the network")
    readme = (root / "99 System/README.md").read_text(encoding="utf-8")
    for term in ["Enable startup templates", "99 System/Wallpapers", "Audio recorder", "AI editor"]:
        if term not in readme:
            problems.append(f"README doesn't mention {term}")
    return problems


CHECKS += [("no_weekly", check_no_weekly), ("daily_tasks_for_day", check_daily_tasks_for_day),
           ("tasks_split", check_tasks_split),
           ("new_plugin_settings", check_new_plugin_settings), ("quiet_ai_and_wallpaper", check_quiet_ai_and_wallpaper)]


def main() -> int:
    global TEMPLATE_MODE
    args = sys.argv[1:]
    TEMPLATE_MODE = "--template" in args
    args = [a for a in args if a != "--template"]
    if len(args) != 1 or not Path(args[0]).is_dir():
        print("usage: python3 check_vault.py [--template] <vault folder>")
        return 2
    root = Path(args[0]).resolve()
    failed = False
    for name, fn in CHECKS:
        try:
            problems = fn(root)
        except Exception as exc:  # a crashing check is a failing check
            problems = [f"check crashed: {exc!r}"]
        if problems:
            failed = True
            for p in problems:
                print(f"FAIL {name}: {p}")
        else:
            print(f"PASS {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
