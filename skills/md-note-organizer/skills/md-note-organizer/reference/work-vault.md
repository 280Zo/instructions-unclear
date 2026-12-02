# The work vault

Conventions for a vault built from the user's work template. Use this file only when the vault in vault mode has all of these: `Inbox/`, `Resources/`, `Areas/Admin.md`, `Maps/Someday.md` and `_system/Templates/`. Another vault doesn't get these folders or destinations: see "Other vaults" at the end.

The vault's own `_system/README.md` and `_system/Templates/` describe the same system. When they disagree with this file, follow the vault and tell the user about the difference in one line.

## How the vault works

- Everything unprocessed lives in `Inbox/`: daily notes (`Inbox/YYYY-MM-DD.md`), capture notes, and every note this skill exports.
- Once a week the user asks for a review. You triage everything in `Inbox/`, the user approves, and you file notes to their folders and delete emptied daily notes. The user never moves files by hand.
- Every note has `date`. A daily note lists every note whose `date` (or `created`, for old exports) is that day.
- Notes the user wrote from the vault's templates have no `source`. That isn't an error, and you don't add one.
- Templater's new-file trigger is off. Never tell the user to switch it on, and never write a note that needs it: write real values, not `<% %>` or `{{date}}` placeholders.

## Where new notes go

Every note you create goes in `Inbox/`, with the title as the file name (`Inbox/Audit log migration.md`). A daily note is `Inbox/YYYY-MM-DD.md`. A weekly review note goes straight to `Reviews/GGGG-[W]WW.md`. A note promoted from an item during a weekly review is already processed, so the same batch files it straight to its folder by the filing rule.

Before proposing a new file, check the path is free. If a note with that name exists, ask the user what to do.

## Filing rule

After the user confirms a batch, each processed note moves from `Inbox/` to its folder:

| type | destination |
|---|---|
| meeting | `Resources/Meetings/` |
| how-to | `Resources/How-tos/` |
| research | `Resources/Research/` |
| decision | `Resources/Decisions/` |
| session | `Resources/Sessions/` |
| person | `Resources/People/` |
| reference | `Resources/References/` |
| project | `Projects/`, or `Archive/` when `status` is `done` or `cancelled` |
| area | `Areas/`, or `Archive/` when `status` is `retired` |
| map | `Maps/` |
| review | `Reviews/` |
| inbox (daily or capture) | deleted once every item in `## Items` is processed |
| journal, or no or unknown type | not filed; ask the user |

A move keeps the file name. If the destination already has a file with that name, ask instead of overwriting.

Only two kinds of file are ever deleted: an inbox note in `Inbox/` whose items have all been processed, and an empty file in `Inbox/` named like a date (`2026-11-27.md`). The empty file appears when someone clicks a link to a day whose daily note was already deleted. A whole typed note merged into another note is deleted after the merge, and the proposal says so. Nothing else is deleted.

## Where processed items go

- promote: a new note of the named type. Outside a weekly review it's created in `Inbox/`. Inside one it's filed straight to its folder.
- merge: added to the named note through update mode.
- do: a task line that names a project goes to that project's `## Tasks`. A task that names only a person goes to the project or area that person's work is about, so ask when the material doesn't say. A task with neither goes to the `## Tasks` section of the Area note it belongs to, or `Areas/Admin.md` when no area fits. Never put a task in a person note. Keep the task line exactly as written, with its `📅`.
- delete: the line is removed.
- keep: the item moves to the end of `## Items` in `Maps/Someday.md` as one line ending "(added [[YYYY-MM-DD]])", with the day of the move. A kept item never stays in a daily note.
- ask: the item stays where it is, so its note stays in `Inbox/`.

A filed task adds only its task line to the destination note; it doesn't set `updated` or add a Log line.

A completed task line (`- [x]`) in a daily note gets the action done in the triage, and is copied, exactly as written, into `## Wins and lessons` of the current weekly review note before the daily note is deleted. Outside a weekly review, propose creating this week's review note for it, or ask.

## Weekly review

Triggered by "run my weekly review" or "do my weekly review". Work through these steps, reading only. The review takes two yeses: one for the triage, one for the exact changes.

1. Work out today's ISO week (`GGGG-[W]WW`, such as `2026-W49`). Look for `Reviews/2026-W49.md`. If it exists, the batch edits it. If not, the batch creates it from `templates/review.md`.
2. Read every file in `Inbox/`, including empty ones and notes of every type. Triage them as "Reviewing the inbox" in `SKILL.md` describes, with the destinations above.
3. Read the task lines in every note outside `_system/` and list:
   - open tasks whose `📅` date is before today (overdue)
   - open tasks tagged `#waiting`
   - projects with `status: active` that have no open task line
   - projects in `Projects/` whose `status` is `done` or `cancelled`, and areas in `Areas/` whose `status` is `retired`, each with a move to `Archive/`
4. Read the items in `Maps/Someday.md` and suggest, for each, promote (with a type) or delete, or leave it. Mark these as suggestions; the user decides.
5. Send the triage, in this order, and wait:
   1. The triage list: one line per note and per item, with its action and destination.
   2. The Get current lists from step 3.
   3. The Someday suggestions from step 4.
   4. One to three candidates for Next week's focus, each marked "(suggested)", taken from overdue tasks, tasks due next week and active projects. The user picks in their reply.
   5. The question for each item marked ask, one line each.
   6. "Does this triage look right?" and nothing else.

   A yes that also picks the focus or answers an ask question is still a yes to the triage. A reply that changes an action or destination isn't: revise the triage and send it again.
6. After a yes to the triage, send the exact changes, grouped as: new notes (full text), edits (path and the changed lines, including the review note's Get clear, Wins and lessons and Next week's focus), moves (`from` → `to`), deletes (path and why). End with "Make these changes?" and nothing else.
7. Wait. Carry out only what the user's yes to step 6 covers, in this order: new notes and edits, then moves, then deletes. A daily note is deleted only after its completed tasks are in the review note. If any step fails, stop and say which, without carrying on.

The user may answer with changes ("keep the dashboard idea, otherwise yes"). That's not a yes to the shown batch: revise it and propose again.

## Property types

The vault's `.obsidian/types.json` fixes each property's type, and a value of another type breaks its views:

- dates (`YYYY-MM-DD`): `date`, `updated`, `target`, `verified`, `checked`, `published`
- lists: `attendees`, `stakeholders`, `related`, `deciders`, `consulted`, `informed`, `author`, `environment`, plus `aliases` and `tags`
- text: everything else, including `title`, `time`, `kind`, `week`, `status`, `summary`, `project`, `area`, `owner`, `pick` and `url`

A list property is a list even with one value. A text property that holds a link holds one quoted link.

## Other vaults

In a vault without this layout, none of the folders, filing rule or destinations above apply. Ask once where new notes should go unless the user's instructions say. An inbox review there may still move and delete notes, through the same confirmed batches, but ask the user for each destination folder instead of assuming one. An emptied inbox note is proposed for deletion, or gets `status: processed` if the user wants to keep it. Weekly review mode needs this layout. In another vault, say so and offer an inbox review instead.
