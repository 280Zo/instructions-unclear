This is a work vault for Obsidian. You capture everything into today's daily note as you go. Whenever you like, an AI assistant processes the inbox: it turns each item into the right kind of note, moves tasks to where they belong, and files notes into their folders. You never move files yourself, and nothing is tied to a schedule.

The clean master of this vault is the obsidian-vault-setup skill's `templates/work-template` folder. Make a real vault by asking the assistant to set one up, and never work in the master itself. The check script and the manual checklist live outside the vault, in the skill's `checks/work-template` folder.

## Setting up a new vault

Do these once per vault. Steps 5 to 9 are per device, so repeat them on each computer.

1. Ask the assistant to set up a new work vault and say where it should live, for example `~/Work`. The obsidian-vault-setup skill copies the master, downloads the latest release of each plugin, checks every file against GitHub's SHA-256 digest or a known hash recorded for that release, and runs the check script.
2. In Obsidian, choose Open folder as vault and pick the copy.
3. Obsidian asks whether to trust the plugins. Choose Trust author and enable plugins. If you missed it, go to Settings, Community plugins and turn off Restricted mode.
4. Check that Templater's Trigger Templater on new file creation is off (Settings, Templater). Nothing in this vault needs it: the daily note uses Obsidian's plain date placeholders, and QuickAdd fills in the other templates itself. With it off, Templater never runs code on a file just because it appeared in the vault, including notes you import or sync.
5. Set up Hearth, the start dashboard:
   1. Open Settings, Hearth, Behaviour, Privacy & network, and check that Disable external calls is on. The template ships with it on. It stops weather, market, Jira, RSS and web cards from reaching the internet.
   2. Open the command palette (Ctrl+P) and run Set up Hearth (first-run wizard). Pick a look and let it lay out a board.
   3. Add a card that embeds `04 Maps/Home.md`, so Needs attention and Today show on the dashboard.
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
10. Set up Janitor, which removes recordings and images that no note uses any more. Obsidian only offers this when you delete a whole note, not when you delete an embed from a note you keep. Its settings aren't preset, so in Settings, Janitor:
    1. Turn on the scan at startup and ask for confirmation, so nothing is removed without your say-so.
    2. Scan only for orphan files. Turn off empty files, big files and expired notes; the assistant already deals with empty daily notes.
    3. Exclude `99 System/Templates` and `99 System/Bases`. Don't exclude `99 System/Attachments`: that's where recordings and images are stored.
    4. When it shows what it found, choose the Obsidian trash, so a mistake can be undone.
11. Check the hotkeys (Alt+C, Alt+D and Ctrl+Shift+8, below) and that the Seashell theme loaded.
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
| `04 Maps/` | Home, Tasks, and maps of content for topics |
| `05 Archive/` | Finished or cancelled projects, retired areas |
| `99 System/` | Templates, Bases, Attachments and this README |

Projects, Areas and Archive follow Tiago Forte's PARA method: they sort by how actionable something is. Supporting notes are filed by type, and they belong to a project through a link in their `project` property rather than through their folder. A note that serves two projects doesn't need two homes, and finishing a project moves one note.

Processing files notes by type:

| Type | Goes to |
|---|---|
| meeting, how-to, research, decision, session, person, reference | the matching `03 Resources/` folder |
| project | `01 Projects/`, or `05 Archive/` when done or cancelled |
| area | `02 Areas/`, or `05 Archive/` when retired |
| map | `04 Maps/` |
| inbox (daily note or capture) | deleted once every item is processed |
| journal or anything unknown | left alone; the assistant asks you |

## Properties

Every note has these properties:

- `type`: what kind of note it is (inbox, meeting, project, area, how-to, research, decision, session, person, reference or map).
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
- Project: Briefing, Summary, Problem or opportunity, Value, Scope (in and out), Deliverables, Done when, Stakeholders, Risks and open questions, then Status, Blockers, Tasks, Related notes and Log. The brief comes first; the tracking follows. Based on Atlassian's project poster, Basecamp's Shape Up pitch and one-page project briefs.
- Area: Briefing, Purpose, Standards to keep, Active projects, Tasks, Recent notes. An area is a standard you maintain with no end date (Forte).
- How-to: Goal, Before you start, Steps, Check it worked, Undo, Troubleshooting. Written from what the reader is trying to get done (Diátaxis).
- Research: Answer, Needs, Options compared, Open questions, Revisit when, Sources. The answer comes first, and the needs are what you re-check later.
- Decision: Decision, Context and problem, Decision drivers, Options considered, Consequences, Confirmation. Based on Michael Nygard's decision records and the MADR template.
- Session: Outcome, Decisions, Where things are, Open items, Approach, Reopen. A recap of an AI chat session, so you can pick it back up.
- Person: Context, Next one-on-one (a running agenda), Meetings together, Open tasks. Includes Lara Hogan's questions on how someone likes feedback and recognition.
- Reference: Summary in my own words, Key points, Quotes, How I'll use it. Writing the gist in your own words is how you check you understood it (Sönke Ahrens).
- Map of Content: Briefing, Overview, Key notes, Open questions, All notes on this topic. Make one when a topic gets too big to hold in your head, not before (Nick Milo).

Project, area and map notes (but not the Home and Tasks dashboards) start with a Briefing: what, why, who, where, when, where it stands, what's decided and what's open, written so you can paste that one section into an AI chat and ask it anything about the subject. The assistant keeps each briefing current when it processes notes about that subject. Notes the assistant writes are in the first person, as if you'd written them yourself.

## Tasks

Write tasks as `- [ ] Send the schedule 📅 2026-12-05`. Add `#waiting` when you're waiting on someone else. Mark a task done with the checkbox; the Tasks plugin adds `✅` and the date.

- `04 Maps/Tasks.md` lists every unfinished task: Overdue, Due today, Due this week, Waiting, No due date, and what you finished in the last week.
- Home shows what needs attention and what's due today. Each daily note shows that day's tasks.
- A project note lists open tasks from every note that links to it.
- A person note lists open tasks that link to that person.
- Tasks that belong to no project go in an Area note, or in `02 Areas/Admin.md`.

## Home and views

Home (`04 Maps/Home.md`) is the vault's start page. Its Needs attention section is always current, with nothing to run:

- overdue tasks
- tasks waiting on someone
- active projects with no open task
- finished projects not yet moved to `05 Archive/` (ask the assistant to process that project note)
- inbox notes older than 30 days

Below that come today's tasks, your areas and your maps of content. Home links to the Bases views in `99 System/Bases/`:

- Inbox: everything in `00 Inbox/`, oldest first.
- Projects: open projects grouped by status, plus a view of all projects.
- Meetings: newest first.
- People.
- Timeline: every note grouped by date.

Project, area, person and map notes also contain their own small views of related notes.

Hearth is the dashboard that opens when Obsidian starts and when you open a new tab. Homepage adds a ribbon button and an Open homepage command that open `04 Maps/Home.md` in reading view. Hearth is on trial: if you don't like it, turn it off in Settings, Community plugins, and set Homepage's Open on startup to on instead.

## Plugins

Core plugins: Daily notes (saving to `00 Inbox/` as `YYYY-MM-DD`), Bases, Properties, Backlinks, Bookmarks, File recovery and others. The core Templates plugin is off because Templater replaces it.

Community plugins. Setup downloads the latest release of each from the project's GitHub releases and checks every file against the SHA-256 digest GitHub publishes, or, for an older release without one, against a known hash recorded in the template's manifest. The setup reply lists the versions it installed.

| Plugin | What it does here |
|---|---|
| Tasks | Due and done dates, and every task list |
| Dataview | Open tasks from notes that link to a project or person; projects with no open task |
| Templater | Fills in dates and titles when QuickAdd creates a note from a template |
| QuickAdd | Alt+C capture and the New note commands |
| Hearth | Start and new-tab dashboard. External calls are off. |
| Homepage | Ribbon button and command that open Home |
| Omnisearch | Ranked, typo-tolerant search (command: Vault search). Its outside-access server stays off. |
| Editing Toolbar | A formatting toolbar: select text and click bold, headings, lists and so on |
| Linter | Cleans up formatting: on paste it removes extra blank lines and stray whitespace; on save it fixes spacing around headings, lists, tables and code blocks. Frontmatter rules are off, and `99 System/` is skipped. |
| Remotely Save | Sync to a cloud service. Ships unconfigured; see setup step 8. |
| Janitor | Finds attachments no note uses and moves the ones you pick to the trash. Set up in step 10. |

Templater, QuickAdd, Hearth, Homepage and Linter come preset. Tasks, Dataview, Omnisearch, Editing Toolbar, Remotely Save and Janitor start with their defaults.

## Theme

The vault uses Seashell 0.2.0 by gabrielfrimodig, unchanged (MIT license, https://github.com/gabrielfrimodig/obsidian-seashell, commit `54f09be`), a dark-only theme with blue surfaces and warm headings. It's plain CSS and loads nothing from the internet. The base color scheme is set to Dark, which Seashell needs. Its files sit in `.obsidian/themes/Seashell/`. To go back to the default look, pick Default under Settings, Appearance, Themes.

## Hotkeys

| Keys | Does |
|---|---|
| Alt+C | Adds a line to the end of Items in today's daily note |
| Alt+D | Opens today's daily note |
| Ctrl+Shift+8 (Cmd+Shift+8 on a Mac) | Turns the selected lines into a bullet list, or back |

Change them in Settings, Hotkeys.

## Checking the vault

From the obsidian-vault-setup skill's folder, `python3 checks/work-template/check_vault.py <vault>` checks the structure: folders, settings, plugins, templates, views and this README. Add `--template` to check the master in `templates/work-template` itself. `checks/work-template/manual-checklist.md` covers what only Obsidian can show.
