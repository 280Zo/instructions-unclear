#!/usr/bin/env python3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills/md-note-organizer/skills/md-note-organizer"


def read(rel):
    return (SKILL_DIR / rel).read_text(encoding="utf-8")


class ImportTests(unittest.TestCase):
    def test_looks_for_a_note_to_merge_into_before_creating(self):
        skill = read("SKILL.md")
        self.assertIn("look for an existing note the material belongs in", skill)
        self.assertIn("propose merging into it through Update mode", skill)
        self.assertIn("checked for an existing note to merge into", skill)

    def test_proposes_the_other_notes_the_material_calls_for(self):
        skill = read("SKILL.md")
        self.assertIn("look for the other notes the material calls for", skill)
        self.assertIn("has no person note", skill)
        self.assertIn("every other note the material calls for was proposed", skill)

    def test_asks_for_evidence_of_what_the_user_did(self):
        skill = read("SKILL.md")
        self.assertIn("ask for a link to the chat, email, ticket or document that shows it", skill)
        self.assertIn("also goes with the triage list in Process mode", skill)
        self.assertIn("the user was asked for a link to its evidence", skill)

    def test_closes_open_tasks_only_with_a_yes_for_each(self):
        skill = read("SKILL.md")
        self.assertIn("open task in the vault that the material shows is finished", skill)
        self.assertIn("Only a yes to that task's question puts its check-off in the proposal", skill)
        self.assertIn("completion form the vault uses", skill)
        self.assertIn("no task was checked off without the user's yes to its own question", skill)
        project = read("templates/project.md")
        self.assertIn("checks off a finished task only after the user's yes to that task", project)


class BrainstormTests(unittest.TestCase):
    def test_offers_to_brainstorm_empty_core_sections(self):
        skill = read("SKILL.md")
        self.assertIn("## Brainstorming empty sections", skill)
        self.assertIn("2 to 4 candidates", skill)
        self.assertIn("drawn only from the note and related notes", skill)
        self.assertIn("pick, edit or reject", skill)
        self.assertIn("A plain \"none\" is written as the user said it", skill)
        self.assertIn("never from general knowledge", skill)
        self.assertIn("each empty core section got a brainstorm offer", skill)
        for rel in ("templates/project.md", "templates/area.md"):
            self.assertIn("Brainstorming empty sections", read(rel), rel)


class RelatedProjectTests(unittest.TestCase):
    def test_checks_related_projects_core_sections(self):
        skill = read("SKILL.md")
        self.assertIn("names or links a project that has its own note", skill)
        self.assertIn("Problem or opportunity, Value, Done when and Scope", skill)
        self.assertIn("each line citing the note the material became", skill)
        self.assertIn("keeps its existing wording unless the user approves a change", skill)
        self.assertIn("move the line rather than copy it", skill)
        self.assertIn("a related project's core sections were checked against the material", skill)
        project = read("templates/project.md")
        self.assertIn("including a project the material only names or links", project)


class TopicMapTests(unittest.TestCase):
    def test_proposed_notes_dont_count_toward_a_topic_map(self):
        self.assertIn("not other notes proposed in the same batch", read("SKILL.md"))


class ProcessModeTests(unittest.TestCase):
    def setUp(self):
        self.skill = read("SKILL.md")

    def test_reads_the_commitments_file_first(self):
        self.assertIn("docs/superpowers/commitments.md", self.skill)
        self.assertIn("Use its decisions on where things go", self.skill)

    def test_searches_every_note_type_before_no_home(self):
        self.assertIn("search existing notes of every type, topic maps included, by name and `aliases`", self.skill)
        self.assertIn("A topic map has no Tasks section", self.skill)

    def test_lists_only_attachments_the_note_embeds(self):
        self.assertIn("List only the attachments the note being processed embeds or links", self.skill)

    def test_names_the_proposed_project_rule(self):
        self.assertIn("name that rule in the triage line", self.skill)

    def test_final_check_covers_process_mode(self):
        self.assertIn("In Process mode, the commitments file was read when it exists", self.skill)


class OwnershipTests(unittest.TestCase):
    def test_task_lines_only_for_the_users_own_work(self):
        skill = read("SKILL.md")
        self.assertIn("A task line is only for work the user owns, in whole or in part", skill)
        self.assertIn("`### Waiting on others`", skill)
        self.assertIn("#waiting", skill)
        self.assertIn("no task line belongs to someone else's work", skill)

    def test_meeting_action_items_are_the_users_own(self):
        meeting = read("templates/meeting.md")
        self.assertIn("only tasks the user owns, in whole or in part", meeting)
        action_items = meeting.rsplit("## Action items\n", 1)[1].split("\n## ", 1)[0]
        self.assertNotIn("[[Alex]]", action_items)
        self.assertNotIn("[[Quinn]]", action_items)

    def test_projects_and_areas_split_tasks(self):
        for rel in ("templates/project.md", "templates/area.md"):
            text = read(rel)
            self.assertIn("### Mine", text, rel)
            self.assertIn("### Waiting on others", text, rel)
            self.assertIn("#waiting", text, rel)

    def test_old_task_lists_get_the_subsections(self):
        skill = read("SKILL.md")
        self.assertIn("has no `### Mine` and `### Waiting on others` yet", skill)
        self.assertIn("its existing task lines go under `### Mine`", skill)
        self.assertIn("replace an older task query", skill)

    def test_filing_goes_to_mine_or_waiting(self):
        vault = read("reference/work-vault.md")
        self.assertIn("`### Mine`", vault)
        self.assertIn("`### Waiting on others`", vault)


if __name__ == "__main__":
    unittest.main()
