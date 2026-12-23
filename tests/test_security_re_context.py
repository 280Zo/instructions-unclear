"""Offline packaging checks; these never operate analysis tools or targets."""

import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
IOT = ROOT / "skills/iothackbot/upstream/skills"


def read_jsonc(path):
    text = Path(path).read_text()
    text = re.sub(
        r'"(?:\\.|[^"\\])*"|//[^\n]*',
        lambda match: "" if match[0].startswith("//") else match[0],
        text,
    )
    return json.loads(text)


class SecurityReContextTests(unittest.TestCase):
    def test_backend_install_guides_require_approval_and_evidence(self):
        common = (ROOT / "agents/reverse-engineering/README.md").read_text()
        for heading in [
            "## For agents: installing and verifying backends",
            "### Approval before installation",
            "### Verification without operating a target",
            "### Handoff and rollback",
        ]:
            self.assertIn(heading, common)
        for component in ["rea", "reva", "radare2"]:
            text = (ROOT / f"mcp-servers/{component}/README.md").read_text()
            self.assertIn("## For agents: install, remove and update", text, component)
            self.assertIn(
                "../../agents/reverse-engineering/README.md#for-agents-installing-and-verifying-backends",
                text,
                component,
            )
            self.assertIn("smoke test", text.lower(), component)

    def test_exa_auth_guide_distinguishes_secrets_from_client_configuration(self):
        text = (ROOT / "mcp-servers/exa/README.md").read_text()
        self.assertIn("### Authentication after generation", text)
        self.assertIn('"oauth": false', text)
        reference = "{file:{env:XDG_RUNTIME_DIR}/opencode/exa.key}"
        self.assertIn(reference, text)
        # Only OpenCode understands {file:}.
        config = read_jsonc(ROOT / "mcp-servers/exa/mcp.jsonc")
        self.assertEqual(config["mcpServers"]["exa"]["headers"]["x-api-key"], "${EXA_API_KEY}")
        scoped = config["opencode"]["mcpServers"]["exa"]
        self.assertEqual(scoped["headers"]["x-api-key"], reference)
        self.assertIs(scoped["oauth"], False)
        self.assertEqual(scoped["url"], config["mcpServers"]["exa"]["url"])
        self.assertIn("never print", text.lower())
        self.assertIn("nested", text.lower())

    def test_upstream_ownership_policy_requires_verified_handoff(self):
        guide = (ROOT / "AGENTS.md").read_text()
        self.assertIn("## Upstream installation ownership", guide)
        for required in [
            "Prefer the upstream installer",
            "Remove duplicated extracted-skill maintenance only after",
            "Test subsequent rulesync generation",
            "Show the actual conflict",
        ]:
            self.assertIn(required, guide)
        self.assertNotIn("Never run an upstream's own installer", guide)

    def test_reviewed_mcp_launch_versions(self):
        cases = {
            "pmb": ["--from", "pmb-ai==1.2.3", "pmb-mcp"],
            "docling": [
                "--from",
                "docling-mcp[local]==3.5.1",
                "docling-mcp-server",
                "conversion",
                "generation",
                "--transport",
                "stdio",
            ],
        }
        for name, args in cases.items():
            server = read_jsonc(ROOT / f"mcp-servers/{name}/mcp.jsonc")["mcpServers"][
                name
            ]
            self.assertEqual(server["command"], "uvx")
            self.assertEqual(server["args"], args)
        rea = read_jsonc(ROOT / "mcp-servers/rea/mcp.jsonc")["mcpServers"]["rea"]
        self.assertIn("rea-agents@7.2.0", rea["args"])
        # The copied skill comes from the same release as the server.
        self.assertIn("tag `rea-agents-7.2.0`", (ROOT / "mcp-servers/rea/README.md").read_text())

    def test_freecad_server_and_addon_come_from_one_release(self):
        version = "0.1.34"
        server = read_jsonc(ROOT / "mcp-servers/freecad/mcp.jsonc")["mcpServers"]["freecad"]
        self.assertEqual(server["args"], [f"freecad-mcp@{version}"])
        readme = (ROOT / "mcp-servers/freecad/README.md").read_text()
        self.assertIn(f"tag `v{version}`", readme)
        self.assertNotIn("0.1.27", readme)

    def test_presenton_image_is_pinned_by_tag_and_digest(self):
        tag = "v0.9.12-beta"
        digest = "sha256:dd444e4384df0caeb7cb96a26bfa7543a12d2be19c83d661446b2087d09aed54"
        compose = (ROOT / "mcp-servers/presenton/compose.yaml").read_text()
        self.assertIn(f"image: ghcr.io/presenton/presenton:{tag}@{digest}", compose)
        self.assertIn(f"pins `{tag}` by its digest", (ROOT / "mcp-servers/presenton/README.md").read_text())

    def test_exa_uses_current_upstream_skill_names(self):
        root = ROOT / "mcp-servers/exa/skills"
        self.assertEqual(
            {p.name for p in root.iterdir() if p.is_dir()}, {"search", "exa-agent"}
        )
        self.assertIn("name: search", (root / "search/SKILL.md").read_text())
        self.assertIn("name: exa-agent", (root / "exa-agent/SKILL.md").read_text())
        server = read_jsonc(ROOT / "mcp-servers/exa/mcp.jsonc")["mcpServers"]["exa"]
        self.assertIn("agent_run", server["url"])

    def test_complete_iot_collection_and_shared_assets(self):
        expected = {
            "apktool",
            "bn-headless",
            "chipsec",
            "ffind",
            "iotnet",
            "jadx",
            "jtagprobe",
            "logicmso",
            "netflows",
            "nmap",
            "onvifscan",
            "picocom",
            "telnetshell",
            "wsdiscovery",
        }
        self.assertEqual({p.parent.name for p in IOT.glob("*/SKILL.md")}, expected)
        runtime = IOT.parent
        for directory in ["bin", "tools", "config", "wordlists"]:
            self.assertTrue((runtime / directory).is_dir(), directory)
        for path in [
            "picocom/serial_helper.py",
            "telnetshell/telnet_helper.py",
            "logicmso/analyze_protocol.py",
        ]:
            self.assertTrue((IOT / path).is_file(), path)

    def test_native_plugin_resources_resolve_without_flattening(self):
        tob = ROOT / "skills/trailofbits/upstream"
        for plugin in ["regression-hunt", "patching-bugs", "zeroize-audit"]:
            path = tob / "plugins" / plugin
            self.assertTrue((path / ".claude-plugin/plugin.json").is_file())
        patch = tob / "plugins/patching-bugs/skills/implement-patch"
        for relative in ["../../scripts/records.py", "../../references/records.md"]:
            self.assertTrue((patch / relative).is_file(), relative)
        zeroize = tob / "plugins/zeroize-audit/skills/zeroize-audit"
        self.assertTrue((zeroize / "../../agents/0-preflight.md").is_file())
        self.assertTrue((IOT.parent / ".claude-plugin/plugin.json").is_file())
        self.assertEqual((IOT.parent / ".claude/skills").resolve(), IOT.resolve())
        # A rulesync extraction would reintroduce competing ownership.
        native = {"skills/trailofbits", "skills/iothackbot"}
        for group in (ROOT / "groups").glob("*.jsonc"):
            self.assertFalse(native & set(read_jsonc(group)["inputRoots"]), group)

    def test_new_mcp_templates_are_disabled(self):
        for name in ["zap", "reva", "radare2"]:
            config = ROOT / f"mcp-servers/{name}/mcp.jsonc"
            self.assertTrue(config.is_file(), str(config))
            entry = read_jsonc(config)["mcpServers"][name]
            self.assertIs(entry["disabled"], True)
        r2 = read_jsonc(ROOT / "mcp-servers/radare2/mcp.jsonc")["mcpServers"]["radare2"]
        self.assertIn("-R", r2["args"])

    def test_group_roots_and_features(self):
        expected = {
            "default": {"mcp-servers/zap"},
            "reverse_engineering": {
                "mcp-servers/reva",
                "mcp-servers/radare2",
            },
        }
        for group, roots in expected.items():
            config = read_jsonc(ROOT / f"groups/{group}.jsonc")
            self.assertTrue(roots <= set(config["inputRoots"]))
            self.assertIn("mcp", config["features"])
            self.assertFalse(config["delete"])
            for root in config["inputRoots"]:
                self.assertTrue((ROOT / root).is_dir(), root)

    def test_career_group_is_folder_scoped(self):
        config = read_jsonc(ROOT / "groups/career.jsonc")
        self.assertEqual(
            config["inputRoots"],
            [
                "agents/career",
                "skills/resume-skills",
                "skills/interview-coach",
                "skills/career-workspace",
                "skills/humanizer",
                "skills/distilly",
            ],
        )
        career = (ROOT / "agents/career/subagents/career.md").read_text()
        for skill in ("distilly", "colleague-*"):
            self.assertIn(f'- {{action: "skill", resource: "{skill}", effect: allow}}', career)
        self.assertIn('- {action: "subagent", resource: "evaluator", effect: allow}', career)
        review = (ROOT / "skills/career-workspace/skills/performance-review/SKILL.md").read_text()
        for phrase in ("`evaluator`", "`distilly`", "Clean up"):
            self.assertIn(phrase, review)
        # The user's own guidance is paraphrased, never quoted.
        self.assertNotRegex(review, r"(?m)^\s*> ")
        for phrase in ("novel", "one-liner", "Tell the story", "executive leadership", "story telling"):
            self.assertNotIn(phrase.lower(), review.lower())
        workspace = ROOT / "skills/career-workspace/skills"
        self.assertEqual(
            {p.parent.name for p in workspace.glob("*/SKILL.md")},
            {
                "career-intake",
                "career-master-resume",
                "career-start-application",
                "career-work-history",
                "performance-goal-setting",
                "performance-log",
                "performance-review",
            },
        )
        # The user's OpenCode edit rule *notes/* blocks such folders.
        self.assertFalse([p for p in workspace.iterdir() if p.name.endswith("notes")])
        self.assertTrue((workspace / "performance-log/helper-spec.md").is_file())
        for template in ["performance-entry.md", "performance-goals.md"]:
            self.assertTrue((workspace / "performance-log/templates" / template).is_file())
        for name in ["performance-log", "performance-review", "performance-goal-setting"]:
            text = (workspace / name / "SKILL.md").read_text()
            self.assertRegex(text, rf"(?m)^name: {name}$")
            self.assertRegex(text, r"(?m)^description: [\"']?Use when")
        goal_setting = (workspace / "performance-goal-setting/SKILL.md").read_text()
        for phrase in ["SMART", "`performance-log`", "goal-setting/"]:
            self.assertIn(phrase, goal_setting)
        master = (workspace / "career-master-resume/SKILL.md").read_text()
        self.assertRegex(master, r"(?m)^name: career-master-resume$")
        intake = (workspace / "career-intake/SKILL.md").read_text()
        self.assertIn("## Setup", intake)
        self.assertIn("`inbox/`", intake)
        for template in re.findall(r"`templates/([a-z-]+\.md)`", intake):
            self.assertTrue(
                (workspace / "career-intake/templates" / template).is_file()
            )
        self.assertEqual(set(config["features"]), {"rules", "skills", "subagents"})
        self.assertTrue(
            (ROOT / "skills/career-workspace/rules/career-routing.md").is_file()
        )
        self.assertFalse(config["delete"])
        skills = list((ROOT / "skills/resume-skills/skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 22)
        coach_root = ROOT / "skills/interview-coach/skills"
        coach_skills = list(coach_root.glob("*/SKILL.md"))
        self.assertEqual(len(coach_skills), 1)
        coach = coach_root / "interview-coach"
        self.assertEqual(coach_skills, [coach / "SKILL.md"])
        coach_text = (coach / "SKILL.md").read_text()
        self.assertRegex(coach_text, r"(?m)^name: interview-coach$")
        commands = re.findall(r"^\| `([a-z]+)(?:[^`]*)` \|", coach_text, re.MULTILINE)
        self.assertEqual(len(commands), 25)
        for command in commands:
            self.assertTrue((coach / f"references/commands/{command}.md").is_file())
        for doc in ["groups/README.md", "README.md"]:
            self.assertIn("career", (ROOT / doc).read_text())

    def test_career_workflow_dependencies_are_discoverable(self):
        workspace = ROOT / "skills/career-workspace"
        # Catch missing/misnamed packaged dependencies, not changes to prose.
        required = {
            "career-start-application",
            "career-intake",
            "career-master-resume",
            "career-work-history",
            "resume-version-manager",
            "job-description-analyzer",
            "resume-tailor",
            "resume-quantifier",
            "resume-bullet-writer",
            "resume-section-builder",
            "tech-resume-optimizer",
            "executive-resume-writer",
            "resume-ats-optimizer",
            "resume-formatter",
            "cover-letter-generator",
            "application-form-filler",
            "interview-coach",
        }
        available = {}
        config = read_jsonc(ROOT / "groups/career.jsonc")
        for root in config["inputRoots"]:
            for path in (ROOT / root / "skills").glob("*/SKILL.md"):
                name = re.search(r"^name:\s*(.+)$", path.read_text(), re.MULTILINE)
                self.assertIsNotNone(name, str(path))
                available[name[1].strip().strip("\"'")] = path
        self.assertFalse(required - available.keys(), required - available.keys())
        for name in required:
            self.assertEqual(available[name].parent.name, name)

    def test_career_intake_retains_single_tracker_ownership(self):
        workspace = ROOT / "skills/career-workspace"
        intake = (workspace / "skills/career-intake/SKILL.md").read_text()
        self.assertIn("resume-version-manager", intake)
        self.assertNotIn("resumes/versions.md", intake)
        self.assertNotIn("resumes/archive/", intake)
        template = (
            workspace / "skills/career-intake/templates/application.md"
        ).read_text()
        self.assertNotIn("resumes/archive/", template)
        self.assertNotIn("**Status:**", template)
        self.assertNotIn("## Timeline", template)
        readme = (workspace / "README.md").read_text()
        self.assertNotIn("versions.md", readme)

    def test_publication_docs_match_payload_and_nested_licenses(self):
        diagram = ROOT / "skills/diagram-design/skills/diagram-design"
        count = len(list((diagram / "references").glob("type-*.md")))
        self.assertEqual(count, 54)
        for doc in [ROOT / "README.md", ROOT / "skills/diagram-design/README.md"]:
            self.assertIn(f"{count} types", doc.read_text())
        diagram_readme = (ROOT / "skills/diagram-design/README.md").read_text()
        self.assertIn("Google Fonts", diagram_readme)
        self.assertIn("JavaScript", diagram_readme)
        self.assertIn(
            "https://github.com/oleksiijko/pmb",
            (ROOT / "mcp-servers/pmb/README.md").read_text(),
        )
        licenses = (ROOT / "THIRD_PARTY_LICENSES.md").read_text()
        nested = licenses.split("### Nested ML paper-writing template assets", 1)[
            1
        ].split("## trailofbits/skills", 1)[0]
        templates = ROOT / "skills/ai-research/skills/ml-paper-writing/templates"
        for asset in templates.rglob("*"):
            if asset.is_file():
                self.assertIn(f"`{asset.relative_to(templates)}`", nested)
        self.assertIn("LPPL Version 1.3c 2008-05-04", nested)
        self.assertIn("not established", nested)
        self.assertIn(
            "not a blanket license", (ROOT / "skills/ai-research/README.md").read_text()
        )

    def test_skill_names_are_unique_in_each_group(self):
        for group in ["reverse_engineering", "career"]:
            names = []
            for root in read_jsonc(ROOT / f"groups/{group}.jsonc")["inputRoots"]:
                for skill in (ROOT / root / "skills").glob("*/SKILL.md"):
                    match = re.search(
                        r"^name:\s*(.+)$", skill.read_text(), re.MULTILINE
                    )
                    self.assertIsNotNone(match, str(skill))
                    names.append(match[1].strip().strip("\"'"))
            self.assertEqual(len(names), len(set(names)), group)

    def test_specialist_roots_do_not_change_global_default(self):
        default = read_jsonc(ROOT / "rulesync.jsonc")
        mirror = read_jsonc(ROOT / "groups/default.jsonc")
        self.assertEqual(default["inputRoots"], mirror["inputRoots"])
        # ZAP is in default, switched off, behind agent permissions. REA, ReVa and
        # radare2 install with the reverse_engineering folder group only.
        specialists = {"skills/iothackbot", "mcp-servers/rea", "mcp-servers/reva", "mcp-servers/radare2"}
        self.assertFalse(specialists & set(default["inputRoots"]))
        self.assertIn("mcp-servers/zap", default["inputRoots"])


if __name__ == "__main__":
    unittest.main()
