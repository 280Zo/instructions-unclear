This is a work vault for Obsidian. You capture everything into today's daily note as you go. Whenever you like, an AI assistant processes the inbox: it turns each item into the right kind of note, moves tasks to where they belong, and files notes into their folders. You never move files yourself, and nothing is tied to a schedule.

The clean master of this vault is the obsidian-vault-setup skill's `templates/work-template` folder. Make a real vault by asking the assistant to set one up, and never work in the master itself. The check script and the manual checklist live outside the vault, in the skill's `checks/work-template` folder.

## Setting up a new vault

Do these once per vault. Steps 5 to 9 are per device, so repeat them on each computer.

1. Ask the assistant to set up a new work vault and say where it should live, for example `~/Work`. The obsidian-vault-setup skill copies the master, downloads the latest release of each plugin, checks every file against GitHub's SHA-256 digest or a known hash recorded for that release, and runs the check script.
2. In Obsidian, choose Open folder as vault and pick the copy.
3. Obsidian asks whether to trust the plugins. Choose Trust author and enable plugins. If you missed it, go to Settings, Community plugins and turn off Restricted mode.
4. Check that Templater's Trigger Templater on new file creation is off (Settings, Templater). Nothing in this vault needs it: the daily note uses Obsidian's plain date placeholders, and QuickAdd fills in the other templates itself. With it off, Templater never runs code on a file just because it appeared in the vault, including notes you import or sync.
5. Check Hearth, the start dashboard. It comes preset, so there's no need to run Set up Hearth (first-run wizard); running it replaces the preset board.
   1. The Today card has two views that go online: Hacker News headlines (RSS) and Kagi News' World Tension index, so Settings, Hearth, Behaviour, Privacy & network, Disable external calls comes off. Hearth sends no notes and no telemetry; each request shows only your IP address and what it asks for (the feed, or the day's index). On a work machine, check that this traffic is allowed. To keep the dashboard offline, turn Disable external calls on; the two views then stay empty.
   2. The Work board has a clock, Today, a calendar, recent files and vault stats; a second board, tasks, holds a Tasks board. The title is hidden, and cards and the background are at 80% opacity.
   3. The calendar is Calendar Hub. A dot marks each day with notes, going by each note's `date`. Click a day: one note opens, several are listed under the calendar. Clicking a day with no notes only selects it.
   4. If you want Needs attention on the dashboard too, add a card that embeds `04 Topic Maps/Home.md`.
   5. For a background that changes each day, put pictures or short videos in `99 System/Wallpapers/` (see Wallpapers below). Then open Settings, Templater and turn on Enable startup templates. Templater warns that startup templates can be dangerous; this vault has one, `99 System/Scripts/Wallpaper of the day.md`, and it only picks a file from that folder and sets it as Hearth's background. The switch is stored per device.
6. Set up note history (File recovery):
   1. Open Settings, Core plugins, File recovery.
   2. Set the history length to 30 days. The default keeps 7 days, with a snapshot at most every 5 minutes.
   3. To restore an old version later: Settings, File recovery, Snapshots, View, then type the note's name.

   Snapshots are stored on this computer, outside the vault, and Obsidian doesn't sync them. They protect against mistakes, not a lost disk. Step 7 covers that.
7. Back up the vault. Copy the whole vault folder somewhere that isn't this computer, on a schedule you'll keep, and test a restore once. Check what your employer allows before storing work notes anywhere new.
8. Set up sync with Remotely Save, only if you need the vault on more than one device and your employer allows the service:
   1. Back up the vault first (step 7). The plugin's own docs insist on it.
   2. Open Settings, Remotely Save and choose a service (S3, WebDAV, Dropbox, OneDrive and others).
   3. Enter the account details the service asks for, then use the check-connection button.
   4. Set an encryption password, so files are encrypted before they leave this computer. Keep it in your password manager; without it the synced copy can't be read.
   5. Run one manual sync from the ribbon button, check the files arrived, then turn on scheduled sync if you want it.

   Once connected, the account details are stored in `.obsidian/plugins/remotely-save/data.json` inside this vault. Treat a configured vault as private, and never copy it back into the template.
9. Let Omnisearch build its index. It indexes the vault in the background the first time Obsidian opens. Then press Ctrl+Shift+F to try Vault search.
10. Check Janitor, which removes recordings and images that no note uses any more. Obsidian only offers this when you delete a whole note, not when you delete an embed from a note you keep. It comes preset, so in Settings, Janitor you'll find:
    1. Run at startup is on, and it asks before removing anything.
    2. It looks for orphan files (images, PDFs, audio, video, Office files, CSVs and zips), empty notes, files over 1 MB, and notes whose `expires` date has passed. Ignore frontmatter is on, so a note holding only properties counts as empty. A file counts as used only when a note embeds or links it by its exact name.
    3. `99 System/Templates`, `99 System/Bases`, `99 System/Wallpapers`, `99 System/Scripts` and `03 Resources/Work Memes` are excluded; no note links to a wallpaper or a meme, so Janitor would otherwise call every one unused. `99 System/Attachments` isn't excluded: that's where recordings and images are stored.
    4. Removed files go to the Obsidian trash, so a mistake can be undone.
11. Check the hotkeys (Alt+C, Alt+D, Ctrl+Shift+8, Ctrl+Shift+F and Ctrl+Shift+H, below) and that the SeaShells colors loaded: tan text and cyan links on a dark blue background.
12. Work through `manual-checklist.md` in the skill's `checks/work-template` folder once.

## How the flow works

As you work:

- Press Alt+C anywhere to add a line to today's daily note. The note is created if it doesn't exist yet.
- Press Alt+D to open today's daily note.
- Notes you make by hand start in `00 Inbox/`. Notes the md-note-organizer skill writes, such as meeting notes, go straight to their folder, and the same change updates the project, people, topic maps and glossary they touch. You see every change and say yes first.

Whenever the inbox needs it, ask the assistant to process it, or to process just the notes you name. It proposes one action per note or item: make it a note of its own, merge it into an existing note, file it, make it a task, or delete it. An idea worth keeping becomes a project with status `proposed`. Once you say yes, it makes the changes and deletes daily notes that are now empty.

Tasks are never lost when a daily note is deleted. Every task, done or not, moves with its due and done dates to the project or area it belongs to, or to `02 Areas/Admin.md` when nothing fits. To see what you did last week, ask the assistant: everything has a date, and finished tasks carry the day they were done. The Timeline view groups every note by date.

Other notes still link to dates such as `[[2026-12-01]]`. Clicking one after its daily note is gone creates an empty note in `00 Inbox/`, and the next processing run deletes it.

Start processing with a request like "process my inbox" or "process 00 Inbox/2026-12-02.md". The md-note-organizer skill knows this vault's filing rules.

## Folders

| Folder | What lives there |
|---|---|
| `00 Inbox/` | Everything not yet processed: daily notes, captures, exports, notes you made by hand |
| `01 Projects/` | One note per project. A project has a goal and an end. Ideas worth keeping start here with status `proposed`. |
| `02 Areas/` | One note per ongoing responsibility, such as a team, on-call or hiring. `02 Areas/Admin.md` catches tasks that belong nowhere else. |
| `03 Resources/Meetings/` | Meeting notes |
| `03 Resources/How-tos/` | Steps you'll follow again |
| `03 Resources/Research/` | Options compared against needs |
| `03 Resources/Decisions/` | Decision records |
| `03 Resources/Sessions/` | Recaps of AI chat sessions |
| `03 Resources/People/` | One note per person |
| `03 Resources/References/` | Notes on articles, docs, books and talks |
| `03 Resources/Work Memes/` | Memes and other images worth keeping. Janitor skips this folder, so they don't need to be linked from a note. |
| `04 Topic Maps/` | Home, Tasks, and topic maps |
| `05 Archive/` | Finished or cancelled projects, retired areas |
| `99 System/` | Templates, Bases, Attachments (recordings and images), Wallpapers (dashboard backgrounds), Scripts and this README |

Projects, Areas and Archive follow Tiago Forte's PARA method: they sort by how actionable something is. Supporting notes are filed by type, and they belong to a project through a link in their `project` property rather than through their folder. A note that serves two projects doesn't need two homes, and finishing a project moves one note.

Processing files notes by type:

| Type | Goes to |
|---|---|
| meeting, how-to, research, decision, session, person, reference | the matching `03 Resources/` folder |
| project | `01 Projects/`, or `05 Archive/` when done or cancelled |
| area | `02 Areas/`, or `05 Archive/` when retired |
| topic-map | `04 Topic Maps/` |
| inbox (daily note or capture) | deleted once every item is processed |
| journal or anything unknown | left alone; the assistant asks you |

## Properties

Every note has these properties:

- `type`: what kind of note it is (inbox, meeting, project, area, how-to, research, decision, session, person, reference or topic-map).
- `title`: the note's title.
- `date`: the day the note is about, or the day it was written when it isn't about a particular day. A meeting written up on Friday about Tuesday's call has Tuesday's date, so it shows on Tuesday's daily note.
- `tags`: a list.

Many notes also have `status`, `project`, `area`, `related` and `summary`. Notes the assistant makes from raw material carry `source`, which records what they were made from (a meeting transcript, a brain dump, an AI chat session) so you know how much to trust them. Notes you write yourself leave it out.

## Templates

Each template lives in `99 System/Templates/`. Make a new note with the command palette (QuickAdd: New meeting, New project, and so on). A note you make this way starts in `00 Inbox/`. The templates hold only headings and queries; [What goes in each section](#what-goes-in-each-section) below says what to write under each heading.

- Daily: Items (what you capture), Tasks for this day (finished that day, due that day, or written in the note, grouped into done and open), Notes dated today. It has one job, catching the day, so it stays short.
- Inbox capture: a brain dump that isn't tied to one day.
- Meeting: Agenda (for live notes), Decisions, Action items, Open questions, Details. Properties include `kind` (standup, one-on-one, sync, interview, workshop, other), `purpose`, `attendees` and `project`. Decisions, actions and discussion stay apart, and every action has one owner.
- Project: Summary, Problem or opportunity, Value, Done when, Scope, Stakeholders, Status, Blockers, Risks and open questions, Decisions and Log, then Deliverables, Tasks and Related notes. Based on Atlassian's project poster, Basecamp's Shape Up pitch and one-page project briefs.
- Area: Purpose, Standards to keep, Decisions and Log, then Tasks, Active projects and Recent notes. An area is a standard you maintain with no end date (Forte).
- How-to: Goal, Before you start, Steps, Check it worked, Undo, Troubleshooting. Written from what the reader is trying to get done (Diátaxis).
- Research: Answer, Needs, Options compared, Open questions, Revisit when, Sources. The answer comes first, and the needs are what you re-check later.
- Decision: Decision, Context and problem, Decision drivers, Options considered, Consequences, Confirmation. Based on Michael Nygard's decision records and the MADR template.
- Session: Outcome, Decisions, Where things are, Open items, Approach, Reopen. A recap of an AI chat session, so you can pick it back up.
- Person: Context, Next one-on-one (a running agenda), Meetings together, Open tasks. Includes Lara Hogan's questions on how someone likes feedback and recognition.
- Reference: Summary in my own words, Key points, Quotes, How I'll use it. Writing the gist in your own words is how you check you understood it (Sönke Ahrens).
- Topic Map: Overview, Key notes, Open questions, All notes on this topic. Nick Milo calls these maps of content.

Notes the assistant writes are in the first person, as if you'd written them yourself. A meeting note's title starts with its date, then the project, topic or person it's about: `2026-05-12 Reading pilot scope`.

## What goes in each section

### Daily

- Items: Capture here with Alt+C. One line per item. Labels: "Idea:", "Learn:", "Look up:", "Ephemeral:" (and when it stops mattering), "For [[Note]]:". Tasks as "- [ ] text 📅 YYYY-MM-DD". Plain lines are fine too. Sorted whenever you process the inbox; each task then moves, with its done date, to the project or area it belongs to.
- Tasks for this day: Tasks finished this day, tasks due this day, and tasks written in this note, grouped into done and open. Overdue tasks are on Home.
- Notes dated today: Every note whose date is this day, wherever it lives.

### Inbox capture

- Items: A brain dump that isn't tied to one day. One line per item, same labels as the daily note: "Idea:", "Learn:", "Look up:", "Ephemeral:", "For [[Note]]:", and task lines. Don't develop items here; processing the inbox sorts them.

### Meeting

- Agenda: For live notes: the two or three questions this meeting should answer. Delete this section if empty.
- Decisions: Choices that stood at the end of the meeting, with any conditions. A decision reopened and not settled goes under Open questions.
- Action items: Agreed work only, and only tasks you own, in whole or in part, as "- [ ] Do the thing 📅 YYYY-MM-DD". Add a due date only when one was stated. A tentative offer gets "(tentative)". Work someone else agreed to do goes in Details as a sentence; when you need its result, it also gets a line under Waiting on others in the project or area it serves.
- Open questions: Unsettled proposals and anything still to find out.
- Details: Context that matters for the purpose: figures, constraints, risks, who said what. Steps someone walked through become a separate how-to note.
- Why it went this way (collapsed): Alternatives raised, why they lost, and any dissent. Delete if there was none.

### Project

Everything above Deliverables is the project's context: paste it into an AI chat and it can answer questions about the work. Write each section so it makes sense on its own, and spell out an acronym or internal name the first time it appears.

- Summary: The bottom line in one or two sentences: what this is and where it stands. Copy it into the summary property.
- Problem or opportunity: The pain point or gap that started this work, with evidence (a number, an incident), why now, and what it costs to leave it alone.
- Value: Who benefits and what changes for them when it's done.
- Done when: A finish line someone could check, and how success is measured. "Faster onboarding" can't fail; "a new hire ships a change in their first week" can.
- Scope, In scope: What this project delivers.
- Scope, Out of scope: What it deliberately doesn't do, and why.
- Status: Where it stands in a line or two.
- Blockers: "What is blocked: waiting on whom or what, since [[YYYY-MM-DD]]". Delete the line when it clears.
- Risks and open questions: What could sink or stretch this, and what still has to be found out.
- Decisions: Newest first, one line each: "- [[YYYY-MM-DD]] X over Y, because Z ([[decision note]])". The full reasoning lives in the decision note.
- Log: Newest first. Typed lines carry the history: "Started:", "Slipped: target [[old]] → [[new]], because ...", "Decided:", "Scope:", "Done:". Other news is a plain dated line.
- Deliverables: One task line per deliverable, linking its note: "- [ ] [[Deliverable]]".
- Tasks, Mine: Your own tasks for the project. Below them, open tasks from other notes that belong here: task lines that link the project, and tasks in notes whose project property is this project, such as meetings and sessions. A note that only mentions the project doesn't bring its other tasks along.
- Tasks, Waiting on others: What someone else owes you for this project, one line each: "- [ ] [[Person]]: what you're waiting for #waiting". Waiting lines from other notes that belong here are listed below.
- Related notes: Meetings, decisions, sessions and how-tos that link to this project.

### Area

Everything above Tasks is the area's context: paste it into an AI chat and it can answer questions about it. Spell out an acronym or internal name the first time it appears.

- Purpose: What this responsibility is and why it's yours. Areas don't end; projects inside them do.
- Standards to keep: What "fine" looks like, so you can tell when it needs attention. Example: "On-call handoff notes written every Friday."
- Decisions: Newest first, one line each: "- [[YYYY-MM-DD]] X over Y, because Z ([[decision note]])".
- Log: Newest first. Typed lines carry the history: "Started:", "Decided:", "Scope:", and plain dated lines for other changes.
- Tasks, Mine: Recurring tasks and loose tasks that belong here but to no project, as task lines.
- Tasks, Waiting on others: What someone else owes you for this area, as "#waiting" lines.
- Active projects: Open projects that link to this area.
- Recent notes: Other notes that link to this area, newest first.

### How-to

- Goal: One line on what you end up with, from the reader's point of view. Title starts with "How to".
- Before you start: Access, files and versions needed. Credentials as a pointer to where they live, never the value.
- Steps: Numbered, one action per step, each command in its own code block. Explain a placeholder like <server-name> the first time. Put "Expected: ..." after the step that produces it. Mark unconfirmed steps "(not confirmed)". Split into linked notes past about 12 steps.
- Check it worked: How to tell it succeeded.
- Undo: How to roll back. Delete if there is no way back.
- Troubleshooting: Problems that came up and their fixes.
- Alternatives and dead ends (collapsed): What was tried and why it lost.

### Research

- Answer: The pick, or the current leaning and what it depends on. Link the how-to for setting it up when there is one.
- Needs: Must-haves first, then nice-to-haves. These are what a revisit re-checks.
- Options compared: Options as columns, needs as rows. Prices and versions as of "checked". Mark uncertain values. If needs differ in importance, add a weight to each need. One line per option after the table for anything that doesn't fit, with opinions attributed.
- Open questions: What still has to be found out before deciding.
- Revisit when: What would change the answer: a price change, a new version, changed needs.
- Sources: Where each fact came from, with the date read.
- Rejected options (collapsed): Each rejected option and why it lost, plus any dissent.

### Decision

- Decision: The chosen option and the one-line reason. Title the note after the problem and the answer, e.g. "Use Postgres for the audit log".
- Context and problem: Two or three sentences, or a short story, on the situation that forced a choice. Say what is and isn't in scope.
- Decision drivers: The forces that matter: constraints, qualities wanted, concerns.
- Options considered: One line per option, with what was good and bad about it.
- Consequences: "Good, because ..." and "Bad, because ..." lines. What becomes easier, what becomes harder.
- Confirmation: How we'll know the decision is being followed or is working, and when to look again.

### Session

- Outcome: What the session achieved, in a line or two.
- Decisions: Each decision with a one-line reason.
- Where things are: Repo, branch, commits, file paths and URLs, exactly as given.
- Open items: What's left, as task lines.
- Approach: What was done and why, briefly. Steps worth repeating go in a how-to note.
- Reopen: Session ID, tool and folder. For OpenCode, from that folder: "opencode session list", or "opencode mini --session <id>".
- Alternatives (collapsed): What was considered or tried and why it lost.

### Person

- Context: Who they are, what they're working on, what they care about. How they like feedback (in the moment or saved for one-on-ones), how they like recognition (public or private), and what makes them grumpy.
- Next one-on-one: A running agenda, newest on top. Their items first, then yours, then something forward-looking (growth, next quarter). Clear items once discussed; outcomes go in the meeting note.
- Meetings together: Meetings that link to this person, usually through attendees.
- Open tasks: Open tasks anywhere in the vault that link to this person.

### Reference

- Summary in my own words: The gist in two to four sentences, written without looking at the source. If you can't, you haven't understood it yet.
- Key points: The ideas worth keeping, each in your own words, with a page or section reference.
- Quotes: Only lines worth having word for word, each with its location. Quotes don't replace understanding.
- How I'll use it: Which project, decision or note this feeds, as links.

### Topic Map

- Overview: What this topic covers and how its parts fit together, in a short paragraph. Make a topic map when you no longer know which notes on a topic matter.
- Key notes: Hand-picked links, grouped and ordered so a reader knows where to start, with a line of context beside each.
- Open questions: What you don't understand yet about this topic.
- All notes on this topic: Every note that links here, newest first.

### Notes that come with the vault

- `02 Areas/Admin.md`, Tasks: Loose tasks land under Mine when the inbox is processed, as task lines, open or done. Loose waiting lines go under Waiting on others.
- `04 Topic Maps/Tasks.md`, Waiting: Tasks tagged #waiting: something you're waiting on someone else for.
- `03 Resources/References/WTF Is...`: One line per term, in alphabetical order: a list item that starts with the term in bold, then a colon, the definition in plain text and a link to the note it came from in parentheses. Internal names and uncommon acronyms only; common ones such as IT or API go in when you ask. The assistant proposes a line whenever a note it writes uses a term that isn't here yet.

## Pasting a note into an AI chat

A project or area note, read top to bottom, is enough for an AI chat to answer questions about the work. Copy everything above Tasks or Deliverables and paste it in. Each section makes sense on its own, and an acronym or internal name is spelled out the first time it appears.

The Log is the history, newest first. Typed lines record what a later question needs:

- `Started:` why the work began and who raised it
- `Slipped: target [[2026-06-30]] → [[2026-09-15]], because ...` why a date moved
- `Decided:`, `Scope:` and `Done:` for choices, scope changes and finishing

Decisions holds one line per choice; the full reasoning is in its decision note.

For a fuller picture, say "brief me on" a project, area or topic map. It reads the note, its Log and every note that links to it, then writes one briefing you can paste anywhere: business need, history, why dates slipped, decisions and people. It writes nothing to the vault.

`03 Resources/References/WTF Is...` defines internal names and uncommon acronyms once. When a note the assistant writes uses a new one, it offers to add the definition. Common acronyms such as IT or API go in only when you ask.

## When to make a topic map

Make one when a topic has so many notes that you no longer know which ones matter.

Say you have 25 notes that touch vendor risk: meetings, vendor reviews, two decisions and some articles. You don't lead it, so there's no project note. Then your boss asks, "What's our position on vendors hosting our data overseas?" Search turns up all 25 notes, and you'd have to read them to find the 3 that answer it. In a Vendor Risk topic map, you've already written which 3 notes to start with, and its query lists the rest by date.

A system you use but don't own also makes a good topic map. A topic you lead gets a project or area note instead. The assistant proposes a topic map once three notes link or name the same topic, and links the plain-text mentions.

## Tasks

Write tasks as `- [ ] Send the schedule 📅 2026-12-05`. Mark a task done with the checkbox; the Tasks plugin adds `✅` and the date.

A task line is for work you own, in whole or in part. When you're waiting on someone else, write it under Waiting on others in the project or area it serves, naming them first and ending with `#waiting`: `- [ ] [[Dana Ruiz]]: the signed contract #waiting`. Check it off when it arrives. The tag is what puts it on Home and in the Tasks hub's Waiting section, and the link puts it on that person's note.

- `04 Topic Maps/Tasks.md` lists every unfinished task: Overdue, Due today, Due this week, Waiting, No due date, and what you finished in the last week.
- Home shows what needs attention and what's due today. Each daily note shows that day's tasks.
- A project note lists open tasks that link to it, and open tasks in notes whose project property is that project.
- A person note lists open tasks that link to that person.
- Tasks that belong to no project go in an Area note, or in `02 Areas/Admin.md`.

## Home and views

Home (`04 Topic Maps/Home.md`) is the vault's start page. Its Needs attention section is always current, with nothing to run:

- overdue tasks
- tasks waiting on someone
- active projects with no open task
- finished projects not yet moved to `05 Archive/` (ask the assistant to process that project note)
- inbox notes older than 30 days

Below that come today's tasks, your areas and your topic maps. Home links to the Bases views in `99 System/Bases/`:

- Inbox: everything in `00 Inbox/`, oldest first.
- Projects: open projects grouped by status, plus a view of all projects.
- Meetings: newest first.
- People.
- Timeline: every note grouped by date.

Project, area, person and topic map notes also contain their own small views of related notes.

Hearth is the dashboard that opens when Obsidian starts and when you open a new tab. Home is bookmarked, so it's one click away in the Bookmarks pane.

## Plugins

Core plugins: Daily notes (saving to `00 Inbox/` as `YYYY-MM-DD`), Bases, Properties, Backlinks, Bookmarks, File recovery and others. The core Templates plugin is off because Templater replaces it. Readable line length (Settings, Editor) is off, so notes use the full width of the window, and Indent using tabs is off, so lists indent with spaces. Also on:

- Audio recorder: the microphone button in the ribbon, or the command Audio recorder: Start recording, records into `99 System/Attachments/` and embeds the recording in the open note.
- Footnotes view: a sidebar listing the open note's footnotes.
- Workspaces: save a window layout and switch back to it later (command palette, Manage workspace layouts).

Community plugins. Setup downloads the latest release of each from the project's GitHub releases and checks every file against the SHA-256 digest GitHub publishes, or, for an older release without one, against a known hash recorded in the template's manifest. The setup reply lists the versions it installed.

| Plugin | What it does here |
|---|---|
| Tasks | Due and done dates, and every task list |
| Dataview | Open tasks from notes that link to a project or person; projects with no open task |
| Templater | Fills in dates and titles when QuickAdd creates a note from a template |
| QuickAdd | Alt+C capture and the New note commands |
| Hearth | Start and new-tab dashboard. External calls are on for the Hacker News and World Tension views. |
| Omnisearch | Ranked, typo-tolerant search, on Ctrl+Shift+F. It replaces Obsidian's own search, which is off, so search tags by typing `#tag` here; clicking a tag in a note does nothing. Its outside-access server stays off. |
| Editing Toolbar | A formatting toolbar: select text and click bold, headings, lists and so on. Its AI editor (PKMer AI) is off, and the startup popup offering it is already answered. |
| Linter | Cleans up formatting. On paste it removes extra blank lines, stray whitespace and hyphens left from line breaks. On save it collapses runs of blank lines into one, puts a blank line around headings, turns bullets such as • into `-`, removes empty list markers and spaces inside links, makes italic markers consistent (`*` or `_`, whichever the note uses first), and lines up table columns. It leaves the space around tables, code blocks and blockquotes, and after list markers, as you wrote it. Frontmatter rules are off, `99 System/` is skipped, and it says nothing when a file needed no changes. |
| Remotely Save | Sync to a cloud service. Ships unconfigured; see setup step 8. |
| Janitor | At startup, finds attachments no note uses and empty notes, and moves the ones you pick to the trash. See setup step 10. |
| Calendar Hub | The dashboard's calendar: dots on days with notes, by `date`; click a day to open or list its notes. |
| Open Tab Settings | Opens every note in a new tab, and switches to a note's existing tab instead of opening it twice. |
| Natural Language Dates | Type `@` and a phrase such as `@next friday` to insert a linked date like `[[2026-12-25]]`. On task lines use the Tasks plugin's `📅` suggestions instead, because a due date must be plain. |

Templater, QuickAdd, Hearth, Linter, Editing Toolbar, Janitor, Calendar Hub and Open Tab Settings come preset. Tasks shows its suggestions only once you start typing a keyword such as `due`. Dataview, Omnisearch, Natural Language Dates and Remotely Save start with their defaults.

## Theme

The vault uses the SeaShells CSS snippet on Obsidian's Default theme: tan text, cyan links and accents, dark blue surfaces. The colors come from odysseyalive/omarchy-seashells-theme (Apache-2.0). It has a light version too: switch the base color scheme in Settings, Appearance. It's plain CSS, uses only Obsidian's documented CSS variables and loads nothing from the internet. It asks for the Inter and JetBrains Mono fonts and falls back to system fonts when they aren't installed. The file is `.obsidian/snippets/SeaShells.css`; turn it off under Settings, Appearance, CSS snippets.

## Wallpapers

Put pictures (jpg, png, webp, gif, avif) or short videos (mp4, webm, mov) in `99 System/Wallpapers/`. Motion wallpapers usually download as mp4 files and play as video. Add or remove files whenever you like.

Each time Obsidian starts, `99 System/Scripts/Wallpaper of the day.md` picks one file for the day, in name order, and makes it Hearth's background. It shows the same file all day and moves to the next one the following day. It needs Templater's Enable startup templates on (setup step 5). It changes the global background and any dashboard that shows Hearth's own wallpaper or a file from this folder. A dashboard you've set to a color, the weather or another background keeps it. The script reads only that folder and never goes online, so it works the same whether Disable external calls is on or off.

Videos use more battery than pictures. Wallpapers stay in the vault, so they sync and back up with it; keep the folder small if you use Remotely Save.

## Hotkeys

| Keys | Does |
|---|---|
| Alt+C | Adds a line to the end of Items in today's daily note |
| Alt+D | Opens today's daily note |
| Ctrl+Shift+8 (Cmd+Shift+8 on a Mac) | Turns the selected lines into a bullet list, or back |
| Ctrl+Shift+F (Cmd+Shift+F) | Opens Omnisearch's Vault search |
| Ctrl+Shift+H (Cmd+Shift+H) | Opens the Hearth dashboard |

Change them in Settings, Hotkeys.

## Checking the vault

From the obsidian-vault-setup skill's folder, `python3 checks/work-template/check_vault.py <vault>` checks the structure: folders, settings, plugins, templates, views and this README. Add `--template` to check the master in `templates/work-template` itself. `checks/work-template/manual-checklist.md` covers what only Obsidian can show.
