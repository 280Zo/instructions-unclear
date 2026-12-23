Run this once in a fresh copy of the vault, after the setup steps in the vault's `99 System/README.md`. Never open the stored template (the obsidian-vault-setup skill's `templates/work-template` folder) in Obsidian: that writes machine state (`workspace.json`) into the master. The check script can't see these, because they only happen inside Obsidian. Delete the test notes afterwards.

## Plugins and settings
- [ ] Settings, Community plugins shows Tasks, Dataview, Templater, QuickAdd, Hearth, Omnisearch, Editing Toolbar, Linter, Remotely Save, Janitor, Calendar Hub, Natural Language Dates and Open Tab Settings, all enabled.
- [ ] Click a link to a note: it opens in a new tab. Click the same link again: Obsidian switches to that tab instead of opening a second one.
- [ ] Settings, Templater shows Trigger Templater on new file creation switched off, with no folder or file regex rules.
- [ ] Settings, Hearth, Behaviour, Privacy & network: Disable external calls is off. The Today card's Hacker News and World Tension views load.
- [ ] Settings, Linter: only the spacing and paste rules are on, no YAML rules, lint on save is on, and `99 System` is in the ignored folders.
- [ ] Settings, Core plugins: Search is off. Settings, Hotkeys: Alt+C, Alt+D, Ctrl+Shift+8, Ctrl+Shift+F (Omnisearch: Vault search) and Ctrl+Shift+H (Hearth: Open home dashboard) aren't listed as conflicts. If one is, pick another combination and note it in the README.
- [ ] On the first start, no Editing Toolbar popup offers AI editing. Settings, Editing Toolbar shows AI Editor off, and right-clicking in a note shows no AI Tools menu.
- [ ] Settings, Appearance: the theme is Default, and SeaShells is on under CSS snippets. Text is tan and links are cyan on dark blue.
- [ ] Settings, Core plugins: Audio recorder, Footnotes view and Workspaces are on. Record a few seconds from the ribbon's microphone button: the file lands in `99 System/Attachments/` and is embedded in the open note.

## Start page
- [ ] Restart Obsidian. Hearth's dashboard opens. A new tab also shows Hearth.
- [ ] Without running Hearth's wizard, the dashboard, named Work, shows a clock, Today, a calendar, Recent, Vault stats (notes, attachments, folders and day streak), with no title, and a second dashboard, tasks, shows a Tasks board from the Tasks plugin. Settings, Hearth shows card opacity and background opacity at 80%.
- [ ] The dashboard's calendar is Calendar Hub. Give two test notes `date: <today>` and one note `date: <yesterday>`: today shows two dots, yesterday one. Click yesterday: its note opens. Click today: both notes are listed under the calendar, and clicking one opens it. Click a day with no notes: nothing is created.
- [ ] Settings, Daily notes shows Template file location `99 System/Templates/Daily.md` with no "not found" warning.
- [ ] Put two pictures and one mp4 in `99 System/Wallpapers/`, turn on Enable startup templates in Settings, Templater, and restart Obsidian. The dashboard shows one of them as its background, and Settings, Hearth shows that file as the background.
- [ ] Rename the files so a different one sorts first for today (or change the computer's date by a day) and restart: the background changes. A dashboard set to a solid color keeps its color.
- [ ] Janitor doesn't list anything in `99 System/Wallpapers` or `03 Resources/Work Memes`.
- [ ] The Bookmarks pane opens `04 Topic Maps/Home.md` and `03 Resources/References/WTF Is...`. Home's Topic maps list doesn't show Home or Tasks.
- [ ] Command palette, QuickAdd: New topic map. The note lands in `00 Inbox/` with `type: topic-map`.

## Capture
- [ ] With no daily note for today, press Alt+C and type "Idea: test". `00 Inbox/<today>.md` appears, its title and date properties show today's date (not `{{date:YYYY-MM-DD}}`), and the line sits at the end of Items, above Tasks for this day.
- [ ] Press Alt+C again with "Learn: second test". It lands under the first line, still inside Items.
- [ ] Delete today's daily note, then press Alt+D. It's created again and filled from the Daily template (title and date show today's date, not `{{date:YYYY-MM-DD}}`), with Templater's trigger still off.
- [ ] Drop a note containing the text `<% tp.date.now() %>` into `00 Inbox/` from outside Obsidian. The text stays as written.

## Formatting
- [ ] Copy a few paragraphs and a heading from a web page in Firefox and paste them into a test note. Extra blank lines are collapsed and leading or trailing whitespace is gone.
- [ ] Save the note (or run Linter: Lint the current file). Headings get one blank line around them, and three blank lines in a row become one. Spacing around code blocks, blockquotes and tables is left as written. Frontmatter is unchanged.
- [ ] Select some text and use the Editing Toolbar's bold and heading buttons.
- [ ] Type `@tomorrow` in a test note and pick the suggestion: it becomes tomorrow's date as a link, `[[YYYY-MM-DD]]`.
- [ ] Select three plain lines and press Ctrl+Shift+8. Each becomes a bullet. Press it again and the bullets go away.

## Cleanup
- [ ] Paste an image into a test note, so it lands in `99 System/Attachments/`. Delete the embed from the note, keep the note, and restart Obsidian. Janitor lists the image as an orphan and asks first. Choose the Obsidian trash: the image moves to `.trash/`.
- [ ] Janitor doesn't list anything in `99 System/Templates` or `99 System/Bases`.

## New notes
- [ ] Command palette, QuickAdd: New meeting. You're asked for a name, the note is created in `00 Inbox/`, and `date` and `time` are filled in.
- [ ] Do the same for New project and New person. Both land in `00 Inbox/`.
- [ ] The QuickAdd list has no weekly review command.

## Views
- [ ] Today's daily note lists the test meeting under Notes dated today, and doesn't list itself.
- [ ] Add `- [ ] Test task 📅 <today>` to the meeting note. It shows in the daily note's Tasks for this day under the open group, on Home under Today, and in `04 Topic Maps/Tasks.md` under Due today. Tick it: it moves to the done group in the daily note. No placeholder tasks from `99 System/Templates/` show up anywhere.
- [ ] Add `- [ ] Old task 📅 2020-01-01` and `- [ ] Chase vendor #waiting` to a test note. Home's Needs attention lists them under Overdue and Waiting on someone.
- [ ] Set a test project's `status` to `active` with no tasks: it appears under Active projects with no open task. Set it to `done`: it appears under Finished projects not yet archived.
- [ ] Set the meeting's `project` to the test project. The project note lists the meeting under Related notes and the test task under Tasks, Mine.
- [ ] In another test note, write one line that links the test project and two tasks that don't. The project's Tasks lists neither task. Add `- [ ] Check [[<test project>]]` there: only that task appears under Mine. Add `- [ ] [[<test person>]]: test #waiting` to the meeting: it appears under the project's Waiting on others, not under Mine, and on Home under Waiting on someone. Tasks written in the project note itself aren't repeated by either query.
- [ ] Add the test person to the meeting's `attendees`. The person note lists the meeting under Meetings together.
- [ ] Home lists Areas (Admin) and opens the Inbox, Projects, Meetings, People and Timeline views.

## Search
- [ ] Ctrl+Shift+F opens Omnisearch's Vault search, and it finds the test meeting from a misspelled word in its title. Ctrl+Shift+H opens the Hearth dashboard.

## Past days
- [ ] The Timeline view lists the test meeting under today's date.
- [ ] Click a link to a day with no daily note, such as `[[2020-01-01]]`. An empty note appears in `00 Inbox/` and nothing else happens. Delete it.
