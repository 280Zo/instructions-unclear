# The work vault

Conventions for a vault built from the user's work template. Use this file only when the vault in vault mode has all of these: `00 Inbox/`, `03 Resources/`, `02 Areas/Admin.md`, `04 Topic Maps/Home.md` and `99 System/Templates/`. Another vault doesn't get these folders or destinations: see "Other vaults" at the end.

The vault's own `99 System/README.md` and `99 System/Templates/` describe the same system. When they disagree with this file, follow the vault and tell the user about the difference in one line.

## How the vault works

- Everything unprocessed lives in `00 Inbox/`: daily notes (`00 Inbox/YYYY-MM-DD.md`), capture notes, and notes the user made by hand or exported. Notes this skill creates are filed as they're written, so they never pass through it.
- Whenever the user asks, you process the whole inbox or the notes they name. You triage them, the user approves, and you file notes to their folders, move tasks to where they belong and delete emptied daily notes. The user never moves files by hand. Nothing runs on a schedule.
- The Home note (`04 Topic Maps/Home.md`) always shows overdue tasks, tasks waiting on someone (open `#waiting` lines), active projects with no open task, finished projects not yet archived and inbox notes older than 30 days. Listing these isn't this skill's job.
- Every note has `date`. A daily note lists every note whose `date` is that day.
- `01 Projects/` holds only work the user leads or co-leads. Team work the user only takes part in gets a topic map in `04 Topic Maps/`, or only links, never a project note.
- The glossary is `03 Resources/References/WTF Is....md` (`type: reference`). It has no reference-template sections, only one line per term (`- **Term**: definition ([[source]])`), and it's never filed or merged.
- Attachments (images, PDFs, recordings, other files) live in `99 System/Attachments/`.
- Notes the user wrote from the vault's templates have no `source`. That isn't an error, and you don't add one.
- Templater's new-file trigger is off. Never tell the user to switch it on, and never write a note that needs it: write real values, not `<% %>` or `{{date}}` placeholders. The one exception is a query block copied from a template: the daily note's Tasks query holds Tasks-plugin placeholders such as `{{query.file.filenameWithoutExtension}}`, which stay exactly as written because the Tasks plugin fills them when the note is shown.

## Where new notes go

This covers only notes you write from material. A note the user typed by hand stays in `00 Inbox/` until they ask you to process it. Every note you create goes straight to its folder by the filing rule below, with the title as the file name (`03 Resources/Meetings/2026-12-10 Audit log sync.md`, `01 Projects/Audit log migration.md`). The proposal that creates it also holds the updates for the notes it touches, as "Paste mode and vault mode" in `SKILL.md` describes, so the vault is current as soon as you say yes. Two kinds of new note still go in `00 Inbox/`: a daily note (`00 Inbox/YYYY-MM-DD.md`) and a capture note (`type: inbox`), because they hold items still to sort. A journal entry, or a note whose type is unclear, has no folder in the filing rule, so ask where it goes.

Before proposing a new file, check the path is free. If a note with that name exists, ask the user what to do.

## Filing rule

A new note is written to its folder. After the user confirms a Process batch, each processed note moves to its folder:

| type | destination |
|---|---|
| meeting | `03 Resources/Meetings/` |
| how-to | `03 Resources/How-tos/` |
| research | `03 Resources/Research/` |
| decision | `03 Resources/Decisions/` |
| session | `03 Resources/Sessions/` |
| person | `03 Resources/People/` |
| reference | `03 Resources/References/` |
| project | `01 Projects/`, or `05 Archive/` when `status` is `done` or `cancelled` |
| area | `02 Areas/`, or `05 Archive/` when `status` is `retired` |
| topic-map | `04 Topic Maps/` |
| inbox (daily or capture) | deleted once every item in `## Items` is processed |
| journal, or no or unknown type | not filed; ask the user |

The rule applies to every processed note, whether the user named it or it was found in `00 Inbox/`. A named project already in `01 Projects/` whose `status` is `done` or `cancelled`, or a named area in `02 Areas/` whose `status` is `retired`, moves to `05 Archive/`. Home lists finished projects not yet archived, so the user names them; don't scan for them yourself. A note already in its destination folder doesn't move.

A move keeps the file name. If the destination already has a file with that name, ask instead of overwriting.

Only two kinds of file are ever deleted: an inbox note in `00 Inbox/` whose items have all been processed, and an empty file in `00 Inbox/` named like a date (`2026-11-27.md`). The empty file appears when someone clicks a link to a day whose daily note was already deleted. A whole typed note merged into another note is deleted after the merge, and the proposal says so. Nothing else is deleted.

## Where processed items go

- promote: a new note of the named type, filed by the same batch straight to its folder by the filing rule. An idea worth keeping that isn't ready to act on becomes a project with `status: proposed`, filed to `01 Projects/`.
- merge: added to the named note through update mode.
- do and done: an item that isn't a task line yet becomes one, with `📅` only when a due date is stated. Every task line, open (`- [ ]`) or done (`- [x]` with its `✅` date), moves exactly as written, with its `📅` and `✅` dates, to the `## Tasks` section of the project it belongs to, otherwise the area it belongs to, otherwise `02 Areas/Admin.md`: under `### Mine` when it's the user's, under `### Waiting on others` when it's a `#waiting` line. An item that is someone else's work the user needs becomes a waiting line there instead (`- [ ] [[Person]]: what #waiting`), as "Whose task it is" in `SKILL.md` describes. A task that names only a person goes to the project or area that person's work is about, so ask when the material doesn't say. Never put a task in a person note. A done task isn't copied anywhere else: its `✅` date is the record.
- delete: the line is removed.
- ask: the item stays where it is, so its note stays in `00 Inbox/`.
- category change: the note moves to its new type's folder by the filing rule, in the same confirmed batch (a topic map that becomes a project goes from `04 Topic Maps/` to `01 Projects/`).

A filed task goes after the other task lines in its part (`### Mine` or `### Waiting on others`), above the query block if that part has one. It adds only its task line to the destination note; it doesn't set `updated` or add a Log line.

## Carrying out a batch

After the user's yes to the triage, send the exact changes, grouped as: new notes (full text), edits (path and the changed lines), moves (`from` → `to`), deletes (path and why). End with "Make these changes?" and nothing else.

Carry out only what the user's yes to that proposal covers, in the order step 6 of "Processing notes" in `SKILL.md` gives.

The user may answer with changes ("make the dashboard idea a task instead, otherwise yes"). That's not a yes to the shown batch: revise it and propose again.

## Property types

The vault's `.obsidian/types.json` fixes each property's type, and a value of another type breaks its views:

- dates (`YYYY-MM-DD`): `date`, `updated`, `target`, `verified`, `checked`, `published`
- lists: `attendees`, `stakeholders`, `related`, `deciders`, `consulted`, `informed`, `author`, `environment`, plus `aliases` and `tags`
- text: everything else, including `title`, `time`, `kind`, `week`, `status`, `summary`, `project`, `area`, `owner`, `pick` and `url`

A list property is a list even with one value. A text property that holds a link holds one quoted link.

## Other vaults

In a vault without this layout, none of the folders, filing rule or destinations above apply. Ask once where new notes should go unless the user's instructions say. Processing there may still move and delete notes, through the same confirmed batches, but ask the user for each destination folder instead of assuming one. An emptied inbox note is proposed for deletion, or gets `status: processed` if the user wants to keep it.
