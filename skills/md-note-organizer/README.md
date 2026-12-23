# md-note-organizer

A skill that turns raw material into Obsidian notes in one house style: brain dumps, rough notes, transcripts, AI chat sessions, research findings, project updates, journal thoughts, images and files.

It has a template for each kind of note:

| Template | For |
|---|---|
| Meeting | Decisions, action items, open questions and the details worth keeping |
| How-to | Steps you'll follow again, with what you need first, how to check it worked and how to undo it |
| Research | Options compared against your needs, the pick, and when to revisit it |
| Decision | One choice on its own, in the MADR layout: context, drivers, options, consequences |
| Inbox | A day's capture (a daily note) or a brain dump, to sort later |
| Session recap | An AI chat session: what was decided, where things are, and how to reopen it |
| Project | A one-page brief (problem, value, scope, done when), then status, blockers, tasks and a dated log |
| Area | An ongoing responsibility: its purpose, standards to keep, projects and tasks |
| Person | Someone you work with, with a running agenda for the next one-on-one |
| Reference | An article, book, doc, talk or video, summarized in your own words |
| Map | An overview linking the notes on one topic |
| Journal | A first-person story of a memory, written after a short interview |

Every note gets frontmatter with shared properties (`type`, `title`, `date`, `tags`, plus `project`, `related` and `source` when known), so Dataview and Bases queries work across note types. `date` is the day the note is about, such as the meeting day, or the day it was written. Body dates are `[[YYYY-MM-DD]]` links, task lines use the Tasks plugin's `📅` dates, and the reasoning behind a choice sits at the bottom in a collapsed callout. Notes are written in your own first person, meeting titles start with the date (`2026-05-12 Reading pilot scope`), and before writing a new note it asks whether there are files, and whether to embed or link each one. A topic that three or more notes name, linked or in plain text, gets a proposed topic map. Glossary terms are bold. Before writing a new note, it looks for an existing one to merge into, and it proposes the other notes the material calls for, such as a person note for someone new. When the material says you did something, it asks for a link to the evidence, and it checks off an open task only after you say yes to that task. Task lines are only for work you own; what someone else owes you goes under Waiting on others with `#waiting`, which Home lists. When a project's Problem, Value, Done when or Out of scope is still empty, it offers candidates taken from your own notes, each naming its source. The skill never invents owners, dates or details, keeps `Unknown speaker N` and `[unclear: ...]` markers as written, writes secrets as pointers to your password manager instead of their values, and runs [`humanizer`](../humanizer/) over the prose.

## Install

Skills are added alongside what you already have, so this folder can be installed on its own. From the repo root:

```bash
npx rulesync@43.17.0 generate --global --targets opencode,claudecode --features skills --input-roots skills/md-note-organizer
```

Swap `--targets` for your tools. To keep it in your regular install, add `skills/md-note-organizer` to `inputRoots` in your `rulesync.local.jsonc`.

## Use

Paste the material or attach files and ask for notes: "turn this into meeting notes", "make a how-to from this chat", "stash these thoughts in my inbox". It asks first when it needs to: what a meeting was for, which notes to split mixed material into, or questions for a journal entry.

| Ask | It does |
|---|---|
| A new note from material | Picks the template, or asks |
| "Update this note" with new material | Merges the material in, flags conflicts, and logs what changed |
| "Update this note" with no material, or "check current sources" | Re-checks the note's facts online and merges what changed, citing each source, when the session has a search tool |
| "Process my inbox" or "process these notes" | Suggests an action per note and item, then files notes, moves tasks with their dates and clears emptied daily notes once you approve |
| "Make a shareable version" | A copy without personal details or private remarks, plus a list of what it removed |
| "Brief me on X" | One briefing to paste into any AI chat, built from a project, area or topic map and the notes that link to it: business need, history, why dates slipped, decisions and people. It writes nothing to the vault. |

Notes come back as Markdown blocks to paste. If you name your vault folder, it can find and update notes there instead. It shows every change, move and delete and does them only after you say yes, every time, including one-line fixes and status changes. A yes covers only the changes it showed you. Processing asks twice: once for the triage, once for the exact changes. Nothing is tied to a schedule; it runs when you ask.

In a vault built with the `00 Inbox/`, `03 Resources/`, `02 Areas/` and `04 Topic Maps/` layout described in `reference/work-vault.md`, a note the skill writes goes straight to its folder by type, and the same proposal updates the project, people, topic maps and glossary it touches. Notes you write yourself, daily notes and captures still start in `00 Inbox/`, and processing files whatever is there. Tasks move, open or done, to their project, their area or `02 Areas/Admin.md`, and an idea worth keeping becomes a project with status `proposed`. Processing reads the project's `docs/superpowers/commitments.md` first, when it exists, and follows its decisions on where things go. In any other vault, it asks where each note should go.

For a broader write-up of gathered material for an audience, use [`report`](../report/). For a document another AI session picks up, use [`handoff`](../handoff/).

## For agents: install, remove and update

### Install

- The [`default`](../../groups/README.md#default) and [`work`](../../groups/README.md#work) groups install it globally. For this folder alone, use the command under [Install](#install) above; it skips `rules/routing`.
- The prose pass uses `humanizer`, which the groups above include. Images and scanned files are read with whatever reader or OCR tool the assistant has, such as the Docling MCP server. Checking a note against current sources needs a web search tool.
- In OpenCode's default install, the `build`, `plan` and `general` agents can load it.
- To verify, start a new session and confirm the skills list includes `md-note-organizer`.

### Remove

Follow [Removing or replacing a component](../../AGENTS.md#removing-or-replacing-a-component). `delete: false` leaves `md-note-organizer` in each tool's global skills folder; delete it only with approval. No other folder in this repo provides that name.

This skill replaced `meeting-minutes`, which the repo no longer ships. Older installs still have a `meeting-minutes` skill folder, and its description claims the same meeting-notes requests. After `md-note-organizer` is installed and listed, delete the stale `meeting-minutes` folder from each tool's skills folder, with approval.

### Update

The skill is written for this repo, so there is no upstream commit to check. `reference/obsidian.md` records the plugin syntax the templates rely on, each with its source. Recheck those sources when Obsidian, Tasks or Dataview change their syntax.

## For agents: routing and updates

- Role in [`rules/routing`](../../rules/routing/rules/routing.md): "**Notes** from raw material (meeting notes, how-tos, research, inbox, session recaps, projects, journal): `md-note-organizer`". Audience write-ups stay with `report`, AI-to-AI handoffs with `handoff`, and epics, features and user stories made from notes with `work-item-writer`.
- It doesn't own prose editing: the final pass follows `humanizer`'s rules.
- Don't add a per-skill routing rule to this folder. If its job changes, update `rules/routing`, this section and `report`'s routing section in the same change, and tell the user.

## Origin

Written for this repo. [MIT](../../LICENSE), © 280Zo. Its handling of decisions, action items and reopened points draws on [Scratchpad's `meeting-notes` skill](https://github.com/phillips-jon/note-taking-skills/blob/d8eb3202a1e896f1b3ccaccfea38475e9a7468e7/plugins/everyday-notes/skills/meeting-notes/SKILL.md) (commit `d8eb3202a1e896f1b3ccaccfea38475e9a7468e7`), rewritten rather than copied. [MIT](../../THIRD_PARTY_LICENSES.md#phillips-jonnote-taking-skills), © 2026 Scratchpad (Jon C. Phillips).
