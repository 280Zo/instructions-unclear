This is a work vault for Obsidian. You capture everything into today's daily note as you go. Whenever you like, an AI assistant processes the inbox: it turns each item into the right kind of note, moves tasks to where they belong, and files notes into their folders. You never move files yourself, and nothing is tied to a schedule.

The clean master of this vault is the obsidian-vault-setup skill's `templates/work-template` folder. Make a real vault by asking the assistant to set one up, and never work in the master itself. The check script and the manual checklist live outside the vault, in the skill's `checks/work-template` folder.

## Setting up a new vault

Do these once per vault. Steps 5 to 9 are per device, so repeat them on each computer.

1. Ask the assistant to set up a new work vault and say where it should live, for example `~/Work`. The obsidian-vault-setup skill copies the master, downloads the latest release of each plugin, checks every file against GitHub's SHA-256 digest or a known hash recorded for that release, and runs the check script.
2. In Obsidian, choose Open folder as vault and pick the copy.
3. Obsidian asks whether to trust the plugins. Choose Trust author and enable plugins. If you missed it, go to Settings, Community plugins and turn off Restricted mode.
4. Check that Templater's Trigger Templater on new file creation is off (Settings, Templater). Nothing in this vault needs it: the daily note uses Obsidian's plain date placeholders, and QuickAdd fills in the other templates itself. With it off, Templater never runs code on a file just because it appeared in the vault, including notes you import or sync.
5. Check Hearth, the start dashboard. It comes preset, so there's no need to run Set up Hearth (first-run wizard); running it replaces the preset board.
   1. Open Settings, Hearth, Behaviour, Privacy & network, and check that Disable external calls is on. It stops weather, market, Jira, RSS and web cards from reaching the internet.
   2. The board has a clock, Today, a calendar, recent files and vault stats. The title is hidden, and cards and the background are at 80% opacity.
   3. If you want Needs attention on the dashboard too, add a card that embeds `04 Topic Maps/Home.md`.
   4. For a background that changes each day, put pictures or short videos in `99 System/Wallpapers/` (see Wallpapers below). Then open Settings, Templater and turn on Enable startup templates. Templater warns that startup templates can be dangerous; this vault has one, `99 System/Scripts/Wallpaper of the day.md`, and it only picks a file from that folder and sets it as Hearth's background. The switch is stored per device.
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
9. Let Omnisearch build its index. It indexes the vault in the background the first time Obsidian opens. Try Vault search from the command palette, and give it a hotkey in Settings, Hotkeys if you like it.
10. Check Janitor, which removes recordings and images that no note uses any more. Obsidian only offers this when you delete a whole note, not when you delete an embed from a note you keep. It comes preset, so in Settings, Janitor you'll find:
    1. Run at startup is on, and it asks before removing anything.
    2. It looks for orphan files (images, PDFs and audio recordings) and empty notes. Ignore frontmatter is on, so a note holding only properties counts as empty. Big files and expired notes are off.
    3. `99 System/Templates`, `99 System/Bases`, `99 System/Wallpapers` and `99 System/Scripts` are excluded; no note links to a wallpaper, so Janitor would otherwise call every one unused. `99 System/Attachments` isn't excluded: that's where recordings and images are stored.
    4. Removed files go to the Obsidian trash, so a mistake can be undone.
11. Check the hotkeys (Alt+C, Alt+D and Ctrl+Shift+8, below) and that the SeaShells colors loaded: tan text and cyan links on a dark blue background.
12. Work through `manual-checklist.md` in the skill's `checks/work-template` folder once.

## How the flow works

As you work:

- Press Alt+C anywhere to add a line to today's daily note. The note is created if it doesn't exist yet.
- Press Alt+D to open today's daily note.
- New notes of any kind start in `00 Inbox/`. Meeting notes and other exports from the md-note-organizer skill go there too.

Whenever the inbox needs it, ask the assistant to process it, or to process just the notes you name. It proposes one action per note or item: make it a note of its own, merge it into an existing note, file it, make it a task, or delete it. An idea worth keeping becomes a project with status `proposed`. Once you say yes, it makes the changes and deletes daily notes that are now empty.

Tasks are never lost when a daily note is deleted. Every task, done or not, moves with its due and done dates to the project or area it belongs to, or to `02 Areas/Admin.md` when nothing fits. To see what you did last week, ask the assistant: everything has a date, and finished tasks carry the day they were done. The Timeline view groups every note by date.

Other notes still link to dates such as `[[2026-12-01]]`. Clicking one after its daily note is gone creates an empty note in `00 Inbox/`, and the next processing run deletes it.

Start processing with a request like "process my inbox" or "process 00 Inbox/2026-12-02.md". The md-note-organizer skill knows this vault's filing rules.

## Folders

| Folder | What lives there |
|---|---|
| `00 Inbox/` | Everything not yet processed: daily notes, captures, exports, new notes |
| `01 Projects/` | One note per project. A project has a goal and an end. Ideas worth keeping start here with status `proposed`. |
| `02 Areas/` | One note per ongoing responsibility, such as a team, on-call or hiring. `02 Areas/Admin.md` catches tasks that belong nowhere else. |
| `03 Resources/Meetings/` | Meeting notes |
| `03 Resources/How-tos/` | Steps you'll follow again |
| `03 Resources/Research/` | Options compared against needs |
| `03 Resources/Decisions/` | Decision records |
| `03 Resources/Sessions/` | Recaps of AI chat sessions |
| `03 Resources/People/` | One note per person |
| `03 Resources/References/` | Notes on articles, docs, books and talks |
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

Older md-note exports have `created` instead of `date`. Every view that matches on date falls back to `created`, so they still show up.

## Templates

Each template lives in `99 System/Templates/`. Make a new note with the command palette (QuickAdd: New meeting, New project, and so on). Every new note starts in `00 Inbox/`. Gray `%% ... %%` comments in a template explain what goes in each section and are hidden in reading view.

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

Notes the assistant writes are in the first person, as if you'd written them yourself.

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

Say you have 25 notes that touch AI security: meetings, tool evaluations, two decisions and some articles. You don't lead it, so there's no project note. Then your boss asks, "What's our position on AI coding assistants?" Search turns up all 25 notes, and you'd have to read them to find the 3 that answer it. In an AI Security topic map, you've already written which 3 notes to start with, and its query lists the rest by date.

A vendor you deal with often, or a system you use but don't own, also makes a good topic map. A topic you lead gets a project or area note instead. The assistant proposes a topic map once three notes link the same topic.

## Tasks

Write tasks as `- [ ] Send the schedule 📅 2026-12-05`. Add `#waiting` when you're waiting on someone else. Mark a task done with the checkbox; the Tasks plugin adds `✅` and the date.

- `04 Topic Maps/Tasks.md` lists every unfinished task: Overdue, Due today, Due this week, Waiting, No due date, and what you finished in the last week.
- Home shows what needs attention and what's due today. Each daily note shows that day's tasks.
- A project note lists open tasks from every note that links to it.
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

Core plugins: Daily notes (saving to `00 Inbox/` as `YYYY-MM-DD`), Bases, Properties, Backlinks, Bookmarks, File recovery and others. The core Templates plugin is off because Templater replaces it. Readable line length (Settings, Editor) is off, so notes use the full width of the window. Also on:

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
| Hearth | Start and new-tab dashboard. External calls are off. |
| Omnisearch | Ranked, typo-tolerant search (command: Vault search). Its outside-access server stays off. |
| Editing Toolbar | A formatting toolbar: select text and click bold, headings, lists and so on. Its AI editor (PKMer AI) is off, and the startup popup offering it is already answered. |
| Linter | Cleans up formatting. On paste it removes extra blank lines, stray whitespace and hyphens left from line breaks. On save it fixes spacing around headings, lists, code blocks and blockquotes, turns bullets such as • into `-`, removes empty list markers and spaces inside links, makes italic markers consistent (`*` or `_`, whichever the note uses first), and lines up table columns. It leaves runs of blank lines and the space around tables alone. Frontmatter rules are off, `99 System/` is skipped, and it says nothing when a file needed no changes. |
| Remotely Save | Sync to a cloud service. Ships unconfigured; see setup step 8. |
| Janitor | At startup, finds attachments no note uses and empty notes, and moves the ones you pick to the trash. See setup step 10. |

Templater, QuickAdd, Hearth, Linter, Editing Toolbar and Janitor come preset. Tasks, Dataview, Omnisearch and Remotely Save start with their defaults.

## Theme

The vault uses the SeaShells CSS snippet on Obsidian's Default theme: tan text, cyan links and accents, dark blue surfaces. The colors come from odysseyalive/omarchy-seashells-theme (Apache-2.0). It has a light version too: switch the base color scheme in Settings, Appearance. It's plain CSS, uses only Obsidian's documented CSS variables and loads nothing from the internet. It asks for the Inter and JetBrains Mono fonts and falls back to system fonts when they aren't installed. The file is `.obsidian/snippets/SeaShells.css`; turn it off under Settings, Appearance, CSS snippets.

## Wallpapers

Put pictures (jpg, png, webp, gif, avif) or short videos (mp4, webm, mov) in `99 System/Wallpapers/`. Motion wallpapers usually download as mp4 files and play as video. Add or remove files whenever you like.

Each time Obsidian starts, `99 System/Scripts/Wallpaper of the day.md` picks one file for the day, in name order, and makes it Hearth's background. It shows the same file all day and moves to the next one the following day. It needs Templater's Enable startup templates on (setup step 5). It changes the global background and any dashboard that shows Hearth's own wallpaper or a file from this folder. A dashboard you've set to a color, the weather or another background keeps it. The script reads only that folder and never goes online, so Disable external calls stays on.

Videos use more battery than pictures. Wallpapers stay in the vault, so they sync and back up with it; keep the folder small if you use Remotely Save.

## Hotkeys

| Keys | Does |
|---|---|
| Alt+C | Adds a line to the end of Items in today's daily note |
| Alt+D | Opens today's daily note |
| Ctrl+Shift+8 (Cmd+Shift+8 on a Mac) | Turns the selected lines into a bullet list, or back |

Change them in Settings, Hotkeys.

## Checking the vault

From the obsidian-vault-setup skill's folder, `python3 checks/work-template/check_vault.py <vault>` checks the structure: folders, settings, plugins, templates, views and this README. Add `--template` to check the master in `templates/work-template` itself. `checks/work-template/manual-checklist.md` covers what only Obsidian can show.
