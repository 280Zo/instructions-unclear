"""Checks for repo-owned routing, preference and precedence rules."""

import unittest

from test_security_re_context import ROOT, read_jsonc

HOME_GROUPS = ["default", "work"]
OLD_ROUTING_RULES = [
    "skills/diagram-design/rules/diagram-design.md",
    "skills/frontend-slides/rules/frontend-slides.md",
    "skills/visual-explainer/rules/visual-explainer.md",
    "skills/anthropic-design/rules/theme-factory.md",
    "skills/humanizer/rules/humanizer.md",
]


def rule_text(name):
    return (ROOT / f"rules/{name}/rules/{name}.md").read_text()


class RuleTests(unittest.TestCase):
    def test_one_routing_rule_owns_every_job(self):
        text = rule_text("routing")
        for skill in [
            "frontend-slides",
            "documents",
            "diagram-design",
            "visual-explainer",
            "archify",
            "archify-pr",
            "theme-factory",
            "humanizer",
            "security-threat-model",
            "security-audit",
            "security-best-practices",
        ]:
            self.assertIn(skill, text)
        for path in OLD_ROUTING_RULES:
            self.assertFalse((ROOT / path).exists(), path)

    def test_visual_overlap_asks_the_user(self):
        # archify, diagram-design and visual-explainer can all draw a
        # diagram; the rule makes the agent ask instead of picking silently.
        text = rule_text("routing")
        lines = text.splitlines()
        diagram = next(l for l in lines if l.startswith("* **Diagram"))
        for name in ["`archify`", "`diagram-design`", "`visual-explainer`", "ask", "named"]:
            self.assertIn(name, diagram)
        # archify also makes one-page explainers, and visual-explainer also
        # reviews diffs, so those jobs ask too.
        page = next(l for l in lines if l.startswith("* **Page"))
        for name in ["`visual-explainer`", "`archify`", "ask"]:
            self.assertIn(name, page)
        pr = next(l for l in lines if l.startswith("* **Pull request"))
        for name in ["`archify-pr`", "`visual-explainer`", "ask"]:
            self.assertIn(name, pr)

    def test_folder_only_routing_lives_with_its_collection(self):
        # Routing for folder-only collections installs with
        # its folder group, and jobs another rule already assigns are not
        # repeated in the every-request routing rule.
        text = rule_text("routing")
        for name in ["career-start-application", "color-palette", "Docling", "Exa"]:
            self.assertNotIn(name, text)
        rule = (ROOT / "skills/career-workspace/rules/career-routing.md").read_text()
        self.assertIn("root: true", rule)
        self.assertIn("interview-coach", rule)
        self.assertIn("`performance-log`", rule)
        self.assertIn("`performance-review`", rule)
        self.assertIn("`performance-goal-setting`", rule)
        # The log and the review offer goal setting when a cycle has no goals.
        for name in ["performance-log", "performance-review"]:
            text = (
                ROOT / "skills/career-workspace/skills" / name / "SKILL.md"
            ).read_text()
            self.assertIn("`performance-goal-setting`", text)
        # Explicit resume wins stay with intake even though work notes go to the log.
        self.assertIn("for my resume", rule)
        log_skill = (
            ROOT / "skills/career-workspace/skills/performance-log/SKILL.md"
        ).read_text()
        self.assertIn("for my resume", log_skill.split("---", 2)[1])
        self.assertIn("rules", read_jsonc(ROOT / "groups/career.jsonc")["features"])
        # The design folder has no overlapping skills, so it needs no
        # routing rule.
        self.assertFalse((ROOT / "skills/designskills/rules").exists())
        design = ROOT / "skills/designskills/skills"
        for name in ["ui-design", "landing-page-design", "hero-section", "dashboard-design",
                     "card-design", "mobile-ui-design", "layout-composition",
                     "presentation-design", "infographic"]:
            self.assertFalse((design / name).exists(), name)
        self.assertEqual(len(list(design.glob("*/SKILL.md"))), 19)
        self.assertTrue((design / "typography/SKILL.md").is_file())
        docling = (ROOT / "mcp-servers/docling/rules/docling.md").read_text()
        self.assertIn("Docling", docling)

    def test_preferences_rule_sets_editor_and_shell(self):
        text = rule_text("preferences").lower()
        for word in [
            "nano",
            "vim",
            "fish",
            "pnpm",
            "uv",
            "zellij",
            "firefox",
            "yyyy-mm-dd",
            "us english",
        ]:
            self.assertIn(word, text)

    def test_owned_rules_override_skill_steps(self):
        package = (
            ROOT / "skills/package-management/rules/package-management.md"
        ).read_text()
        self.assertIn("don't override this", package)
        scope = rule_text("scope-secrets-approvals")
        for action in ["commit", "push", "deploy", "scan"]:
            self.assertIn(action, scope)
        self.assertIn("is not approval", scope)

    def test_subset_groups_are_gone(self):
        # writing_reporting, infosec and design held nothing default doesn't already install.
        needles = ["writing_reporting", "`infosec`", "groups/infosec", "infosec group", "#infosec",
                   "groups/design.jsonc", "`design` group", "`design` folder group", "#design)", "design group"]
        for name in ["writing_reporting", "infosec", "design"]:
            self.assertFalse((ROOT / f"groups/{name}.jsonc").exists(), name)
        for path in [*ROOT.glob("*.md"), *ROOT.glob("*/*.md"), *ROOT.glob("*/*/README.md"), *ROOT.glob("tests/*.py")]:
            if path.name != "test_rules.py":
                text = path.read_text()
                for needle in needles:
                    self.assertNotIn(needle, text, (path, needle))

    def test_home_groups_load_new_rules_inside_the_preamble_pair(self):
        for group in HOME_GROUPS:
            roots = read_jsonc(ROOT / f"groups/{group}.jsonc")["inputRoots"]
            for rule in ["rules/routing", "rules/preferences"]:
                self.assertIn(rule, roots, group)
            self.assertEqual(roots[0], "rules/shell-preamble", group)
            self.assertEqual(roots[-1], "rules/shell-preamble-reminder", group)


    def test_permission_tuning_installs_only_with_the_ai_research_folder_group(self):
        folder = "skills/permission-tuning"
        group = read_jsonc(ROOT / "groups/ai_research.jsonc")
        self.assertIn("rules", group["features"])
        self.assertIn(folder, group["inputRoots"])
        for name in HOME_GROUPS:
            self.assertNotIn(folder, read_jsonc(ROOT / f"groups/{name}.jsonc")["inputRoots"], name)
        self.assertNotIn(folder, read_jsonc(ROOT / "rulesync.jsonc")["inputRoots"])

        rule = (ROOT / folder / "rules/shell-habits.md").read_text()
        self.assertIn("root: true", rule)
        self.assertIn('targets: ["*"]', rule)
        for text in ["VAR=value", "git add --", "`permission-tuning` skill", '"Always"']:
            self.assertIn(text, rule)
        # The habits live here only, not in the global engineering rule.
        self.assertNotIn("VAR=value", rule_text("engineering"))

        skill = (ROOT / folder / "skills/permission-tuning/SKILL.md").read_text()
        head = skill.split("---")[1]
        self.assertEqual([l.split(":")[0] for l in head.strip().splitlines()], ["name", "description"])
        self.assertIn("name: permission-tuning", head)
        for path in (ROOT / folder).rglob("*"):
            if path.is_file():
                self.assertNotIn("/home/", path.read_text(), path)

    def test_replies_use_full_paths(self):
        text = rule_text("communication")
        for word in ["never relative", "`~/...`", "`$HOME/...`"]:
            self.assertIn(word, text)

    def test_agreed_decisions_are_tracked_in_a_commitments_file(self):
        text = rule_text("engineering")
        for word in [
            "## Decisions and commitments",
            "`docs/superpowers/commitments.md`",
            "`git check-ignore`",
            "`D<n> YYYY-MM-DD <status>: <what was agreed>`",
            "Never drop, reword or replace a decision without asking.",
        ]:
            self.assertIn(word, text)
        self.assertIn("open commitments", rule_text("communication"))
        pmb = (ROOT / "mcp-servers/pmb/rules/pmb-memory.md").read_text()
        self.assertIn("the file is the record", pmb)


if __name__ == "__main__":
    unittest.main()
