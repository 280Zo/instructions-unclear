#!/usr/bin/env python3
import hashlib
import importlib.util
import io
import json
import shutil
import urllib.error
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills/obsidian-vault-setup/skills/obsidian-vault-setup"
TEMPLATE = SKILL_DIR / "templates/work-template"
CHECKS = SKILL_DIR / "checks/work-template"
STORE_DIRNAME = ".obsidian"
PLUGIN_CODE = {"main.js", "manifest.json", "styles.css"}


class TemplateTests(unittest.TestCase):
    def test_no_plugin_code(self):
        plugins = TEMPLATE / STORE_DIRNAME / "plugins"
        self.assertTrue(plugins.is_dir())
        found = [p for p in plugins.rglob("*") if p.name in PLUGIN_CODE]
        self.assertEqual(found, [])

    def test_hearth_online_cards(self):
        hearth = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/hearth/data.json").read_text(encoding="utf-8"))
        self.assertIs(hearth["disableExternalCalls"], False)
        board = hearth["dashboards"][0]
        self.assertEqual(board["name"], "Work")
        views = [v for c in board["cards"] for v in c.get("views", [])]
        kinds = {v["kind"] for v in views}
        self.assertEqual(kinds, {"rss", "tension"})
        sources = [s for v in views if v["kind"] == "rss" for s in v["rss"]["sources"]]
        self.assertEqual([s["url"] for s in sources], ["https://news.ycombinator.com/rss"])
        for key in ("rssRead", "authorKey", "authorKeySaved", "galleryUrl"):
            self.assertNotIn(key, hearth)
        self.assertEqual(hearth["backgroundKind"], "default")

    def test_linter_spacing_rules(self):
        rules = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/obsidian-linter/data.json").read_text(encoding="utf-8"))["ruleConfigs"]
        self.assertIs(rules["consecutive-blank-lines"]["enabled"], True)
        for off in ("empty-line-around-code-fences", "space-after-list-markers", "empty-line-around-blockquotes"):
            self.assertIs(rules[off]["enabled"], False, off)

    def test_open_tab_settings(self):
        ots = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/open-tab-settings/data.json").read_text(encoding="utf-8"))
        self.assertIs(ots["openInNewTab"], True)
        self.assertIs(ots["deduplicateTabs"], True)

    def test_indent_with_spaces(self):
        app = json.loads((TEMPLATE / STORE_DIRNAME / "app.json").read_text(encoding="utf-8"))
        self.assertIs(app.get("useTab"), False)

    def test_tasks_suggest_only_on_keywords(self):
        tasks = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/obsidian-tasks-plugin/data.json").read_text(encoding="utf-8"))
        self.assertEqual(tasks["autoSuggestMinMatch"], 1)
        self.assertIs(tasks["autoSuggestInEditor"], True)

    def test_janitor_scans_all_attachments(self):
        jan = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/janitor/data.json").read_text(encoding="utf-8"))
        exts = set(jan["attachmentsExtensions"].split("|"))
        for e in (".webp", ".webm", ".m4a", ".mp3", ".wav", ".ogg", ".mp4", ".mov", ".xlsx", ".docx", ".pptx"):
            self.assertIn(e, exts)
        self.assertIs(jan["processExpired"], True)
        self.assertIs(jan["processBig"], True)

    def test_work_memes_excluded_from_janitor(self):
        jan = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/janitor/data.json").read_text(encoding="utf-8"))
        self.assertIn("^03 Resources/Work Memes/", jan["excludedFilesFilters"])

    def test_omnisearch_replaces_core_search(self):
        core = json.loads((TEMPLATE / STORE_DIRNAME / "core-plugins.json").read_text(encoding="utf-8"))
        self.assertIs(core["global-search"], False)
        keys = json.loads((TEMPLATE / STORE_DIRNAME / "hotkeys.json").read_text(encoding="utf-8"))
        self.assertEqual(keys.get("omnisearch:show-modal"), [{"modifiers": ["Mod", "Shift"], "key": "F"}])
        self.assertEqual(keys.get("hearth:open-home"), [{"modifiers": ["Mod", "Shift"], "key": "H"}])

    def test_dashboard_calendar_is_calendar_hub(self):
        hearth = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/hearth/data.json").read_text(encoding="utf-8"))
        cards = hearth["dashboards"][0]["cards"]
        self.assertNotIn("calendar", [c["kind"] for c in cards])
        leaf = [c for c in cards if c["kind"] == "leaf"]
        self.assertEqual([c["leafView"]["viewType"] for c in leaf], ["calendar-hub"])
        self.assertIs(leaf[0]["leafView"].get("hideHeader"), True)
        self.assertNotIn("hideHeader", leaf[0])
        hub = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/calendar-hub/data.json").read_text(encoding="utf-8"))
        self.assertEqual(hub["dailyNoteFrontmatterDateFields"], "date")
        self.assertEqual(hub["emptyDateClick"], "select")

    def test_plugin_settings_kept(self):
        for pid in ["hearth", "obsidian-linter", "quickadd", "templater-obsidian", "editing-toolbar", "janitor"]:
            self.assertTrue((TEMPLATE / STORE_DIRNAME / "plugins" / pid / "data.json").is_file(), pid)

    def test_seashells_snippet_replaces_theme(self):
        self.assertTrue((TEMPLATE / STORE_DIRNAME / "snippets/SeaShells.css").is_file())
        self.assertFalse((TEMPLATE / STORE_DIRNAME / "themes/Seashell").exists())
        appearance = json.loads((TEMPLATE / STORE_DIRNAME / "appearance.json").read_text(encoding="utf-8"))
        self.assertEqual(appearance.get("cssTheme"), "")
        self.assertIn("SeaShells", appearance.get("enabledCssSnippets", []))

    def test_daily_template_path_has_extension(self):
        # Obsidian's Daily notes setting shows "not found" for a path without .md.
        dn = json.loads((TEMPLATE / STORE_DIRNAME / "daily-notes.json").read_text(encoding="utf-8"))
        self.assertEqual(dn["template"], "99 System/Templates/Daily.md")
        self.assertTrue((TEMPLATE / dn["template"]).is_file())

    def test_no_old_layout_support_in_skills(self):
        skills = ROOT / "skills"
        files = [*(skills / "md-note-organizer").rglob("*.md"), *(skills / "meeting-brief").rglob("*.md")]
        for marker in ("04 Maps", "_system/", "`Inbox/`", "type: map", "`## Briefing`", "## Briefing\n"):
            hits = [str(p) for p in files if marker in p.read_text(encoding="utf-8")]
            self.assertEqual(hits, [], marker)

    def test_no_briefing_in_template(self):
        hits = [p for p in TEMPLATE.rglob("*.md") if "## Briefing" in p.read_text(encoding="utf-8")]
        self.assertEqual(hits, [])

    def test_topic_map_template_and_quickadd(self):
        tmpl = TEMPLATE / "99 System/Templates/Topic Map.md"
        self.assertIn("type: topic-map", tmpl.read_text(encoding="utf-8"))
        self.assertFalse((TEMPLATE / "99 System/Templates/Map of Content.md").exists())
        qa = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/quickadd/data.json").read_text(encoding="utf-8"))
        choice = {c["name"]: c for c in qa["choices"]}["New topic map"]
        self.assertEqual(choice["templatePath"], "99 System/Templates/Topic Map.md")

    def test_glossary_note(self):
        note = TEMPLATE / "03 Resources/References/WTF Is....md"
        self.assertIn("type: reference", note.read_text(encoding="utf-8"))
        marks = json.loads((TEMPLATE / STORE_DIRNAME / "bookmarks.json").read_text(encoding="utf-8"))
        paths = [i.get("path") for i in marks["items"]]
        self.assertIn("03 Resources/References/WTF Is....md", paths)
        self.assertIn("04 Topic Maps/Home.md", paths)

    def test_home_excludes_dashboards(self):
        home = (TEMPLATE / "04 Topic Maps/Home.md").read_text(encoding="utf-8")
        self.assertIn('type == "topic-map"', home)
        self.assertIn('file.basename != "Home"', home)
        self.assertIn('file.basename != "Tasks"', home)

    def test_readable_line_length_off(self):
        app = json.loads((TEMPLATE / STORE_DIRNAME / "app.json").read_text(encoding="utf-8"))
        self.assertIs(app.get("readableLineLength"), False)

    def test_homepage_removed(self):
        community = json.loads((TEMPLATE / STORE_DIRNAME / "community-plugins.json").read_text(encoding="utf-8"))
        self.assertNotIn("homepage", community)
        self.assertFalse((TEMPLATE / STORE_DIRNAME / "plugins/homepage").exists())

    def test_editing_toolbar_ai_popup_answered(self):
        ai = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/editing-toolbar/data.json").read_text(encoding="utf-8"))["ai"]
        self.assertIs(ai["enabled"], False)
        self.assertIs(ai["onboardingShown"], True)
        self.assertIs(ai["showAIContextMenu"], False)

    def test_extra_core_plugins_on(self):
        core = json.loads((TEMPLATE / STORE_DIRNAME / "core-plugins.json").read_text(encoding="utf-8"))
        for p in ["audio-recorder", "footnotes", "workspaces"]:
            self.assertIs(core.get(p), True, p)

    def test_wallpaper_script_offline_and_registered(self):
        script = TEMPLATE / "99 System/Scripts/Wallpaper of the day.md"
        text = script.read_text(encoding="utf-8")
        self.assertNotRegex(text, r"https?://|requestUrl|fetch\(")
        tp = json.loads((TEMPLATE / STORE_DIRNAME / "plugins/templater-obsidian/data.json").read_text(encoding="utf-8"))
        self.assertEqual(tp["startup_templates"], ["99 System/Scripts/Wallpaper of the day.md"])
        self.assertEqual(tp["trigger_on_file_creation_mode"], "none")
        wallpapers = TEMPLATE / "99 System/Wallpapers"
        self.assertEqual(sorted(p.name for p in wallpapers.iterdir()), [".keep"])

    def test_empty_folders_kept(self):
        for rel in ["00 Inbox", "05 Archive", "01 Projects", "99 System/Attachments", "99 System/Wallpapers",
                    "03 Resources/Meetings",
                    "03 Resources/How-tos", "03 Resources/Research", "03 Resources/Decisions", "03 Resources/Sessions",
                    "03 Resources/People", "03 Resources/References", "03 Resources/Work Memes"]:
            self.assertTrue((TEMPLATE / rel / ".keep").is_file(), rel)

    def test_no_old_paths(self):
        hits = [p for base in (TEMPLATE, CHECKS) for p in base.rglob("*")
                if p.is_file() and "~/AI/notes" in p.read_text(encoding="utf-8", errors="ignore")]
        self.assertEqual(hits, [])

    def test_no_machine_state(self):
        self.assertEqual(list((TEMPLATE / STORE_DIRNAME).glob("workspace*.json")), [])

    def test_bullet_list_hotkey(self):
        keys = json.loads((TEMPLATE / STORE_DIRNAME / "hotkeys.json").read_text(encoding="utf-8"))
        self.assertEqual(keys.get("editor:toggle-bullet-list"), [{"modifiers": ["Mod", "Shift"], "key": "8"}])

    def test_top_level_folders_numbered(self):
        top = sorted(p.name for p in TEMPLATE.iterdir() if p.is_dir() and p.name != STORE_DIRNAME)
        self.assertEqual(top, ["00 Inbox", "01 Projects", "02 Areas", "03 Resources", "04 Topic Maps", "05 Archive",
                               "99 System"])


class Link(str):
    """A Dataview link, compared by the note it points to."""


def tokens(text):
    import re
    spec = r'\s*(?:(?P<str>"[^"]*")|(?P<op>!=|=|!|\(|\)|,)|(?P<word>[A-Za-z_][\w.]*))'
    pos, out = 0, []
    text = text.strip()
    while pos < len(text):
        m = re.compile(spec).match(text, pos)
        if not m or m.end() == pos:
            raise ValueError(f"can't read query at {text[pos:]!r}")
        pos = m.end()
        out.append(m.group("str") or m.group("op") or m.group("word"))
    return out


def evaluate(where, row):
    """Evaluate the subset of Dataview's WHERE language the project queries use."""
    toks = tokens(where)
    i = 0

    def peek():
        return toks[i] if i < len(toks) else None

    def take(expected=None):
        nonlocal i
        tok = toks[i]
        if expected and tok != expected:
            raise ValueError(f"expected {expected}, got {tok}")
        i += 1
        return tok

    def primary():
        tok = take()
        if tok == "(":
            value = disjunction()
            take(")")
            return value
        if tok.startswith('"'):
            return tok[1:-1]
        if peek() == "(":
            take("(")
            args = [disjunction()]
            while peek() == ",":
                take(",")
                args.append(disjunction())
            take(")")
            if tok != "contains":
                raise ValueError(f"function {tok} not modeled")
            return args[1] in (args[0] or [])
        return row.get(tok)

    def comparison():
        left = primary()
        if peek() in ("=", "!="):
            op = take()
            right = primary()
            return (left == right) if op == "=" else (left != right)
        return left

    def unary():
        if peek() == "!":
            take("!")
            return not unary()
        return comparison()

    def conjunction():
        value = unary()
        while peek() == "AND":
            take()
            value = unary() and value
        return value

    def disjunction():
        value = conjunction()
        while peek() == "OR":
            take()
            value = conjunction() or value
        return value

    result = disjunction()
    if i != len(toks):
        raise ValueError(f"unread query text: {toks[i:]}")
    return bool(result)


def project_task_queries(path):
    """The dataview body under ### Mine and under ### Waiting on others."""
    text = path.read_text(encoding="utf-8")
    out = {}
    for heading in ("### Mine", "### Waiting on others"):
        part = text.split(heading + "\n", 1)[1]
        out[heading[4:]] = part.split("```dataview\n", 1)[1].split("\n```", 1)[0]
    return out


def run_query(body, tasks, here="01 Projects/Audit log migration.md"):
    lines = body.splitlines()
    assert lines[0] == "TASK", lines
    target = Link("Audit log migration")
    if lines[1] == "FROM [[]]":
        # FROM [[]] keeps every task in any file that links here, anywhere in the file.
        linking = {t["file.path"] for t in tasks if target in t["outlinks"] or t["project"] == target}
        tasks = [t for t in tasks if t["file.path"] in linking and t["file.path"] != here]
        lines = [lines[0], *lines[2:]]
    assert len(lines) == 2 and lines[1].startswith("WHERE "), lines
    this = {"this.file.path": here, "this.file.link": target}
    return [t["text"] for t in tasks if evaluate(lines[1][6:], {**this, **t})]


OLD_PROJECT_QUERY = ('TASK\nFROM [[]]\nWHERE !completed AND !contains(file.path, "99 System") AND '
                     '(file.frontmatter.type != "inbox" OR contains(outlinks, this.file.link))')


def task(text, path, *, kind="meeting", project=None, links=(), tags=(), done=False):
    return {"text": text, "file.path": path, "file.frontmatter.type": kind, "project": project,
            "outlinks": [Link(l) for l in links], "tags": list(tags), "completed": done}


PROJECT_TASKS = [
    task("Draft cutover runbook", "01 Projects/Audit log migration.md", kind="project"),
    task("Log 40 CPE credits", "02 Areas/Goals 2027.md", kind="area"),
    task("Review [[Audit log migration]] budget", "02 Areas/Goals 2027.md", kind="area",
         links=["Audit log migration"]),
    task("Book the cutover window", "03 Resources/Meetings/2026-12-01 Sync.md",
         project=Link("Audit log migration")),
    task("Reply to the vendor", "00 Inbox/2026-12-18.md", kind="inbox", project=Link("Audit log migration")),
    task("Ask about [[Audit log migration]] cutover", "00 Inbox/2026-12-18.md", kind="inbox",
         links=["Audit log migration"]),
    task("Template line [[Audit log migration]]", "99 System/Templates/Meeting.md", links=["Audit log migration"]),
    task("Already done", "03 Resources/Meetings/2026-12-01 Sync.md", project=Link("Audit log migration"),
         done=True),
    task("[[Priya Shah]]: SOC 2 reports #waiting", "02 Areas/Security reviews.md", kind="area",
         links=["Priya Shah", "Audit log migration"], tags=["#waiting"]),
    task("[[Dana Ruiz]]: retention policy #waiting", "03 Resources/Meetings/2026-12-01 Sync.md",
         project=Link("Audit log migration"), links=["Dana Ruiz"], tags=["#waiting"]),
    task("Unrelated [[Other project]] task", "03 Resources/Meetings/Other.md", project=Link("Other project"),
         links=["Other project"]),
]


class ProjectTaskQueryTests(unittest.TestCase):
    def setUp(self):
        self.queries = project_task_queries(TEMPLATE / "99 System/Templates/Project.md")

    def test_mine_lists_only_tasks_tied_to_the_project(self):
        self.assertEqual(run_query(self.queries["Mine"], PROJECT_TASKS), [
            "Review [[Audit log migration]] budget",
            "Book the cutover window",
            "Ask about [[Audit log migration]] cutover",
        ])

    def test_unrelated_task_in_a_linking_note_is_left_out(self):
        # The goals note links the project once, but its other tasks aren't the project's.
        self.assertIn("Log 40 CPE credits", run_query(OLD_PROJECT_QUERY, PROJECT_TASKS))
        self.assertNotIn("Log 40 CPE credits", run_query(self.queries["Mine"], PROJECT_TASKS))

    def test_waiting_lists_only_waiting_lines(self):
        self.assertEqual(run_query(self.queries["Waiting on others"], PROJECT_TASKS), [
            "[[Priya Shah]]: SOC 2 reports #waiting",
            "[[Dana Ruiz]]: retention policy #waiting",
        ])

    def test_no_whole_file_source(self):
        for name, body in self.queries.items():
            self.assertNotIn("FROM", body, name)

    def test_md_note_organizer_copies_the_same_queries(self):
        project = ROOT / "skills/md-note-organizer/skills/md-note-organizer/templates/project.md"
        text = project.read_text(encoding="utf-8")
        for body in self.queries.values():
            self.assertEqual(text.count("```dataview\n" + body + "\n```"), 2, body)
        self.assertNotIn("\nFROM [[]]\n", text)
        reference = (ROOT / "skills/md-note-organizer/skills/md-note-organizer/reference/obsidian.md")
        self.assertNotIn("\nFROM [[]]\n", reference.read_text(encoding="utf-8"))


def run_check(*args):
    return subprocess.run([sys.executable, "-B", str(CHECKS / "check_vault.py"), *map(str, args)],
                          capture_output=True, text=True)


class CheckScriptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ovs-check-"))
        self.addCleanup(shutil.rmtree, self.tmp)

    def make_vault(self, keep_one=False):
        vault = self.tmp / "vault"
        shutil.copytree(TEMPLATE, vault)
        keeps = sorted(vault.rglob(".keep"))
        for k in keeps[1:] if keep_one else keeps:
            k.unlink()
        return vault

    def test_template_mode_passes_on_stored_template(self):
        r = run_check("--template", TEMPLATE)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_vault_mode_requires_plugin_code(self):
        r = run_check(self.make_vault())
        self.assertEqual(r.returncode, 1)
        self.assertIn("main.js missing", r.stdout)

    def test_vault_mode_rejects_keep_files(self):
        r = run_check(self.make_vault(keep_one=True))
        self.assertIn(".keep", r.stdout)

    def test_glossary_term_may_be_bold(self):
        vault = self.tmp / "template"
        shutil.copytree(TEMPLATE, vault)
        note = vault / "03 Resources/References/WTF Is....md"
        note.write_text(note.read_text(encoding="utf-8") + "\n- **SBOM**: software bill of materials ([[Note]])\n",
                        encoding="utf-8")
        r = run_check("--template", vault)
        self.assertNotIn("bold text", r.stdout)
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_bold_outside_glossary_terms_rejected(self):
        vault = self.tmp / "template"
        shutil.copytree(TEMPLATE, vault)
        note = vault / "03 Resources/References/WTF Is....md"
        note.write_text(note.read_text(encoding="utf-8") + "\n- **SBOM**: a **very** long list ([[Note]])\n",
                        encoding="utf-8")
        admin = vault / "02 Areas/Admin.md"
        admin.write_text(admin.read_text(encoding="utf-8") + "\n- **Note**: not a glossary\n", encoding="utf-8")
        r = run_check("--template", vault)
        self.assertIn("WTF Is....md: bold text", r.stdout)
        self.assertIn("Admin.md: bold text", r.stdout)

    def test_tasks_split_into_mine_and_waiting(self):
        vault = self.tmp / "template"
        shutil.copytree(TEMPLATE, vault)
        for rel in ("99 System/Templates/Project.md", "99 System/Templates/Area.md", "02 Areas/Admin.md"):
            text = (TEMPLATE / rel).read_text(encoding="utf-8")
            self.assertIn("## Tasks\n### Mine\n", text, rel)
            self.assertIn("### Waiting on others\n", text, rel)
        project = vault / "99 System/Templates/Project.md"
        project.write_text(project.read_text(encoding="utf-8").replace("### Waiting on others\n", ""),
                           encoding="utf-8")
        r = run_check("--template", vault)
        self.assertEqual(r.returncode, 1)
        self.assertIn("Project: Tasks lacks ### Waiting on others", r.stdout)

    def test_old_project_task_query_rejected(self):
        vault = self.tmp / "template"
        shutil.copytree(TEMPLATE, vault)
        project = vault / "99 System/Templates/Project.md"
        text = project.read_text(encoding="utf-8")
        mine = project_task_queries(TEMPLATE / "99 System/Templates/Project.md")["Mine"]
        project.write_text(text.replace(mine, OLD_PROJECT_QUERY, 1), encoding="utf-8")
        r = run_check("--template", vault)
        self.assertEqual(r.returncode, 1)
        self.assertIn("Project tasks query pulls every task from notes that link here", r.stdout)

    def test_no_handoff_check(self):
        r = run_check("--template", TEMPLATE)
        self.assertNotIn("handoff", r.stdout)

    def test_unguarded_format_rejected(self):
        # Bases evaluates every filter item for every file, so a guard in a separate
        # item doesn't stop .format() from running on a template's text date.
        vault = self.tmp / "template"
        shutil.copytree(TEMPLATE, vault)
        daily = vault / "99 System/Templates/Daily.md"
        text = daily.read_text(encoding="utf-8")
        old = text.replace(
            "    - 'if(formula.day, formula.day.format(\"YYYY-MM-DD\") == this.file.basename, false)'\n",
            "    - 'formula.day'\n    - 'formula.day.format(\"YYYY-MM-DD\") == this.file.basename'\n")
        self.assertNotEqual(old, text)
        daily.write_text(old, encoding="utf-8")
        r = run_check("--template", vault)
        self.assertEqual(r.returncode, 1)
        self.assertIn(".format() outside if(formula.day", r.stdout)


def load_fetch():
    spec = importlib.util.spec_from_file_location("fetch_plugins", SKILL_DIR / "scripts/fetch_plugins.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


MANIFEST_TEXT = """Test template.

Minimum Obsidian version: 1.15.1

## Plugins

| Plugin id | Repository |
|---|---|
| alpha | owner/alpha-repo |
| beta | owner/beta-repo |
"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class FakeResponse(io.BytesIO):
    def __init__(self, data, url):
        super().__init__(data)
        self.url = url

    def geturl(self):
        return self.url

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()


class FakeOpener:
    """Serves a fake GitHub: url -> bytes, or an exception instance to raise."""

    def __init__(self):
        self.routes = {}
        self.calls = []

    def open(self, url, timeout=None):
        self.calls.append(url)
        value = self.routes.get(url)
        if value is None:
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
        if isinstance(value, Exception):
            raise value
        return FakeResponse(value, url)

    def add_plugin(self, pid, repo, tag="1.0.0", min_app="1.0.0", styles=True, files=None, digests=None,
                   api_tag=None, manifest_id=None):
        files = files if files is not None else {
            "main.js": f"// {pid}".encode(),
            "manifest.json": json.dumps({"id": manifest_id or pid, "version": tag,
                                         "minAppVersion": min_app}).encode(),
            **({"styles.css": b".x{}"} if styles else {}),
        }
        digests = digests or {}
        assets = []
        for name, data in files.items():
            url = f"https://github.com/{repo}/releases/download/{tag}/{name}"
            self.routes[url] = data
            assets.append({"name": name, "browser_download_url": url,
                           "digest": digests.get(name, f"sha256:{sha(data)}")})
        release = json.dumps({"tag_name": api_tag or tag, "assets": assets}).encode()
        self.routes[f"https://api.github.com/repos/{repo}/releases/latest"] = release
        self.routes[f"https://api.github.com/repos/{repo}/releases/tags/{tag}"] = release
        return files


class FetchTests(unittest.TestCase):
    def setUp(self):
        self.fp = load_fetch()
        self.tmp = Path(tempfile.mkdtemp(prefix="ovs-fetch-"))
        self.addCleanup(shutil.rmtree, self.tmp)
        mpath = self.tmp / "t.md"
        mpath.write_text(MANIFEST_TEXT, encoding="utf-8")
        self.manifest = self.fp.parse_manifest(mpath)
        self.opener = FakeOpener()
        self.out = self.tmp / "staging"

    def both(self, **beta):
        self.opener.add_plugin("alpha", "owner/alpha-repo")
        return self.opener.add_plugin("beta", "owner/beta-repo", **beta)

    def fetch(self, expect=None, allow=()):
        expect = expect or {"alpha": "1.0.0", "beta": "1.0.0"}
        return self.fp.fetch(self.manifest, expect, self.out, set(allow), self.opener)

    def assertStopsNaming(self, pid, **kw):
        with self.assertRaises(self.fp.SetupError) as cm:
            self.fetch(**kw)
        self.assertIn(pid, str(cm.exception))
        self.assertFalse(self.out.exists())
        self.assertEqual(sorted(p.name for p in self.tmp.iterdir()), ["t.md"])

    def test_parse_manifest(self):
        self.assertEqual(self.manifest.min_obsidian, (1, 15, 1))
        self.assertEqual([(p.id, p.repo) for p in self.manifest.plugins],
                         [("alpha", "owner/alpha-repo"), ("beta", "owner/beta-repo")])

    def test_bad_repo_rejected(self):
        bad = self.tmp / "bad.md"
        bad.write_text(MANIFEST_TEXT.replace("owner/beta-repo", "a/b;rm"), encoding="utf-8")
        with self.assertRaises(self.fp.SetupError):
            self.fp.parse_manifest(bad)

    def test_plan_lists_versions_and_digests(self):
        self.both(digests={"styles.css": None})
        rows = self.fp.plan(self.manifest, self.opener)
        self.assertIn(("beta", "owner/beta-repo", "1.0.0", "styles.css", "no digest"), rows)
        self.assertEqual(len(rows), 6)
        self.assertFalse(any("/download/" in c for c in self.opener.calls))

    def test_digest_match_installs(self):
        files = self.both()
        rows = self.fetch()
        self.assertIn(("beta", "1.0.0", "main.js", sha(files["main.js"])), rows)
        self.assertEqual((self.out / "beta/main.js").read_bytes(), files["main.js"])

    def test_one_changed_byte_stops(self):
        self.opener.add_plugin("alpha", "owner/alpha-repo")
        self.opener.add_plugin("beta", "owner/beta-repo", digests={"main.js": "sha256:" + "0" * 64})
        self.assertStopsNaming("beta")

    def test_missing_digest_stops(self):
        self.both(digests={"main.js": None})
        self.assertStopsNaming("beta")

    def test_allow_no_digest(self):
        self.both(digests={"main.js": None})
        self.fetch(allow=["beta"])
        self.assertTrue((self.out / "beta/main.js").is_file())

    def test_wrong_manifest_id_stops(self):
        self.both(manifest_id="gamma")
        self.assertStopsNaming("beta")

    def test_min_app_version_too_high_stops(self):
        self.both(min_app="1.16.0")
        self.assertStopsNaming("beta")

    def test_unapproved_tag_refused(self):
        self.both(api_tag="1.0.1")
        self.assertStopsNaming("beta")

    def test_expect_must_cover_all_plugins(self):
        self.both()
        with self.assertRaises(self.fp.SetupError):
            self.fetch(expect={"alpha": "1.0.0"})
        self.assertFalse(self.out.exists())

    def test_styles_optional(self):
        self.both(styles=False)
        self.fetch()
        self.assertFalse((self.out / "beta/styles.css").exists())

    def test_missing_main_js_refused(self):
        self.both(files={"manifest.json": json.dumps({"id": "beta", "minAppVersion": "1.0.0"}).encode()})
        self.assertStopsNaming("beta")

    def test_network_error_leaves_nothing(self):
        self.both()
        self.opener.routes["https://github.com/owner/beta-repo/releases/download/1.0.0/main.js"] = \
            urllib.error.URLError("rate limited")
        self.assertStopsNaming("beta")

    def test_oversize_asset_refused(self):
        self.both()
        self.fp.MAX_BYTES = 4
        self.assertStopsNaming("alpha")

    def test_redirect_to_other_host_refused(self):
        self.assertTrue(self.fp.allowed_url("https://release-assets.githubusercontent.com/x"))
        self.assertTrue(self.fp.allowed_url("https://api.github.com/repos/o/r/releases/latest"))
        self.assertFalse(self.fp.allowed_url("https://evil.example/main.js"))
        self.assertFalse(self.fp.allowed_url("http://github.com/o/r"))
        self.assertFalse(self.fp.allowed_url("https://github.com.evil.example/x"))

    def test_out_must_not_exist(self):
        self.both()
        self.out.mkdir()
        with self.assertRaises(self.fp.SetupError):
            self.fetch()

    def with_known(self, rows):
        text = MANIFEST_TEXT + "\n## Known hashes\n\n| Plugin id | Tag | File | SHA-256 |\n|---|---|---|---|\n"
        text += "".join(f"| {p} | {t} | {f} | {h} |\n" for p, t, f, h in rows)
        path = self.tmp / "known.md"
        path.write_text(text, encoding="utf-8")
        self.manifest = self.fp.parse_manifest(path)
        path.unlink()

    def test_parse_known_hashes(self):
        self.with_known([("beta", "1.0.0", "main.js", "a" * 64)])
        self.assertEqual(self.manifest.known, {("beta", "1.0.0", "main.js"): "a" * 64})

    def test_bad_known_hash_rejected(self):
        with self.assertRaises(self.fp.SetupError):
            self.with_known([("beta", "1.0.0", "main.js", "xyz")])

    def test_known_hash_used_when_no_digest(self):
        files = self.both(digests={n: None for n in ("main.js", "manifest.json", "styles.css")})
        self.with_known([("beta", "1.0.0", n, sha(d)) for n, d in files.items()])
        self.fetch()
        self.assertEqual((self.out / "beta/main.js").read_bytes(), files["main.js"])

    def test_known_hash_mismatch_stops(self):
        files = self.both(digests={n: None for n in ("main.js", "manifest.json", "styles.css")})
        self.with_known([("beta", "1.0.0", n, "0" * 64) for n in files])
        self.assertStopsNaming("beta")

    def test_known_hash_for_other_tag_not_used(self):
        files = self.both(digests={n: None for n in ("main.js", "manifest.json", "styles.css")})
        self.with_known([("beta", "0.9.0", n, sha(d)) for n, d in files.items()])
        self.assertStopsNaming("beta")

    def test_known_hash_must_agree_with_digest(self):
        self.both()
        self.with_known([("beta", "1.0.0", "main.js", "0" * 64)])
        self.assertStopsNaming("beta")

    def test_plan_shows_known_hash(self):
        files = self.both(digests={"main.js": None})
        self.with_known([("beta", "1.0.0", "main.js", sha(files["main.js"]))])
        rows = self.fp.plan(self.manifest, self.opener)
        self.assertIn(("beta", "owner/beta-repo", "1.0.0", "main.js", "known hash"), rows)

    def test_incomplete_read_stops(self):
        import http.client
        self.both()
        self.opener.routes["https://github.com/owner/beta-repo/releases/download/1.0.0/main.js"] = \
            http.client.IncompleteRead(b"par")
        self.assertStopsNaming("beta")

    def test_release_data_not_an_object_stops(self):
        self.both()
        self.opener.routes["https://api.github.com/repos/owner/beta-repo/releases/tags/1.0.0"] = b"[1, 2]"
        self.assertStopsNaming("beta")

    def test_release_data_not_utf8_stops(self):
        self.both()
        self.opener.routes["https://api.github.com/repos/owner/beta-repo/releases/tags/1.0.0"] = b"\xff\xfe\xfa"
        self.assertStopsNaming("beta")

    def test_plugin_manifest_not_an_object_stops(self):
        main = b"// beta"
        self.opener.add_plugin("alpha", "owner/alpha-repo")
        self.opener.add_plugin("beta", "owner/beta-repo", files={"main.js": main, "manifest.json": b"[]"})
        self.assertStopsNaming("beta")

    def test_out_parent_missing_stops(self):
        self.both()
        self.out = self.tmp / "missing" / "staging"
        with self.assertRaises(self.fp.SetupError):
            self.fetch()

    def test_duplicate_plugin_id_rejected(self):
        dup = self.tmp / "dup.md"
        dup.write_text(MANIFEST_TEXT + "| alpha | owner/other |\n", encoding="utf-8")
        with self.assertRaises(self.fp.SetupError):
            self.fp.parse_manifest(dup)

    def test_install_moves_files(self):
        files = self.both()
        self.fetch()
        vault = self.tmp / "vault"
        (vault / ".obsidian/plugins/beta").mkdir(parents=True)
        (vault / ".obsidian/plugins/beta/data.json").write_text("{}", encoding="utf-8")
        self.fp.install(self.out, vault)
        self.assertEqual((vault / ".obsidian/plugins/beta/main.js").read_bytes(), files["main.js"])
        self.assertTrue((vault / ".obsidian/plugins/beta/data.json").is_file())

    def test_install_refuses_existing_main_js(self):
        self.both()
        self.fetch()
        vault = self.tmp / "vault"
        (vault / ".obsidian/plugins/alpha").mkdir(parents=True)
        (vault / ".obsidian/plugins/alpha/main.js").write_text("old", encoding="utf-8")
        with self.assertRaises(self.fp.SetupError) as cm:
            self.fp.install(self.out, vault)
        self.assertIn("alpha", str(cm.exception))
        self.assertEqual((vault / ".obsidian/plugins/alpha/main.js").read_text(encoding="utf-8"), "old")


WORK_PLUGINS = {
    "obsidian-tasks-plugin": "obsidian-tasks-group/obsidian-tasks", "dataview": "blacksmithgu/obsidian-dataview",
    "templater-obsidian": "SilentVoid13/Templater", "quickadd": "chhoumann/quickadd", "hearth": "ondreu/Hearth",
    "omnisearch": "scambier/obsidian-omnisearch",
    "editing-toolbar": "PKM-er/obsidian-editing-toolbar", "obsidian-linter": "platers/obsidian-linter",
    "remotely-save": "remotely-save/remotely-save", "janitor": "Canna71/obsidian-janitor",
    "calendar-hub": "hwy1dot0/calendar-hub", "nldates-obsidian": "community-archive/nldates",
    "open-tab-settings": "jesse-r-s-hines/obsidian-open-tab-settings",
}


class ManifestTests(unittest.TestCase):
    def test_every_template_has_manifest(self):
        templates = [d for d in (SKILL_DIR / "templates").iterdir() if d.is_dir() and d.name.endswith("-template")]
        self.assertTrue(templates)
        for d in templates:
            self.assertTrue(d.with_name(d.name + ".md").is_file(), d.name)

    def test_manifest_parses(self):
        m = load_fetch().parse_manifest(SKILL_DIR / "templates/work-template.md")
        self.assertEqual(m.min_obsidian, (1, 15, 1))
        self.assertEqual({p.id: p.repo for p in m.plugins}, WORK_PLUGINS)

    def test_manifest_known_hashes(self):
        m = load_fetch().parse_manifest(SKILL_DIR / "templates/work-template.md")
        self.assertEqual(m.known[("dataview", "0.5.70", "main.js")],
                         "6bb1cf7010afad830e73575fca0e2bfbd3279c562e3d9d24f2d2f45161eb7d00")
        self.assertEqual(m.known[("remotely-save", "0.5.25", "main.js")],
                         "b3afbd27f15188b9784618c958607869baa434dc0abcf072774f99362c11fa04")
        self.assertEqual(len(m.known), 6)

    def test_manifest_plugins_match_vault(self):
        enabled = json.loads((TEMPLATE / ".obsidian/community-plugins.json").read_text(encoding="utf-8"))
        self.assertEqual(set(enabled), set(WORK_PLUGINS))

    def test_manifest_sections(self):
        text = (SKILL_DIR / "templates/work-template.md").read_text(encoding="utf-8")
        for heading in ["## Plugins", "## Check", "## In-app steps", "## Manual checklist"]:
            self.assertIn(heading, text)
        self.assertIn("checks/work-template/check_vault.py", text)
        self.assertIn("checks/work-template/manual-checklist.md", text)


class SkillTextTests(unittest.TestCase):
    def test_copy_works_into_existing_empty_folder(self):
        skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("cp -a templates/<name>-template/. <destination>", skill)
        self.assertNotIn("cp -a templates/<name>-template <destination>", skill)
        self.assertIn("absolute", skill)

    def test_readme_explains_waiting(self):
        readme = (TEMPLATE / "99 System/README.md").read_text(encoding="utf-8")
        self.assertIn("Waiting on others", readme)
        self.assertIn("only tasks you own, in whole or in part", readme)

    def test_docs_mention_known_hashes(self):
        for path in [SKILL_DIR / "SKILL.md", ROOT / "README.md", TEMPLATE / "99 System/README.md"]:
            self.assertIn("known hash", path.read_text(encoding="utf-8"), path)


if __name__ == "__main__":
    unittest.main()
