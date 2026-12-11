# Inbox template

Fleeting capture: quick, unrelated items with no home yet, or items that belong to a note the user doesn't want changed until the picture is complete. Sort them so they're easy to process later. Don't develop them.

An inbox note is one of two kinds:

- A daily note: the day's capture, named by its date. Use it when the material is for a particular day, or when the user doesn't say.
- A capture note: a brain dump the user wants kept on its own, or one that isn't tied to a day.

## Frontmatter

Shared properties, plus:

- `status`: `open`, or `processed` once every item has been dealt with.

A daily note has `title` and `date` both set to the day, with the title quoted so it stays text (`title: "2026-12-02"`), and `tags: [daily]`. Its file is `00 Inbox/YYYY-MM-DD.md`.

A capture note has a short descriptive title and `tags: [inbox]`.

## Sections

`## Items`: one line per item, starting with its label:

- `Idea:` something to build or try. Name the project it might belong to as a link when the material does.
- `Learn:` something to find out or study.
- A to-do is a task line, with `📅` when a date is stated.
- `For [[Existing note]]:` material that belongs to an existing note. Linking it puts it in that note's backlinks without changing the note. Keep "not confirmed" when the material says so.
- `Ephemeral:` a short-lived item, with when it stops mattering. A one-time code or password is still a secret: write where it's kept, or that it was received, never the value.
- `Look up:` a book, product or name to identify later, kept exactly as the user wrote it. Don't complete a title or name from memory.

Plain lines without a label are fine when no label fits.

A daily note has two more sections after Items, holding these queries copied as is: `## Tasks for this day` and `## Notes dated today`. A capture note has only Items.

Query for `## Tasks for this day`. Its `{{query.file...}}` placeholders belong to the Tasks plugin, which fills them when the note is shown, so copy them exactly. They aren't date placeholders: the note's `title` and `date` still get real values.

````markdown
```tasks
(done on {{query.file.filenameWithoutExtension}}) OR (due on {{query.file.filenameWithoutExtension}}) OR (path includes {{query.file.path}})
path does not include 99 System
group by status.name
sort by due
```
````

Query for `## Notes dated today`:

````markdown
```base
formulas:
  day: 'if(date, if(date.isType("date"), date), if(created, if(created.isType("date"), created)))'
filters:
  and:
    - 'if(formula.day, formula.day.format("YYYY-MM-DD") == this.file.basename, false)'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Notes dated today
    order:
      - file.name
      - type
      - project
      - summary
```
````

## Adding to a daily note that exists

When the day's daily note already exists, the new items go at the end of its `## Items` section. That's an edit, made through update mode. Never create a second note for the same day.

## Processing items

Only `## Items` is processed. The other sections are queries. See "Processing notes" in `SKILL.md`.

## Example

`````markdown
---
type: inbox
title: "2026-11-18"
date: 2026-11-18
status: open
source: brain dump
tags: [daily]
---

## Items
- Idea: a local dashboard for homelab backups, maybe part of [[Homelab]]
- Learn: how [[Obsidian]] Bases formulas work
- [ ] Renew the domain before December 1 📅 2026-12-01
- For [[How to rotate the VPN key]]: the phone app may also need a restart (not confirmed)
- Ephemeral: an ISP reset code was received; it's only valid on [[2026-11-18]]
- Look up: a book by Cal Newport whose title starts with "Slow"

## Tasks for this day
```tasks
(done on {{query.file.filenameWithoutExtension}}) OR (due on {{query.file.filenameWithoutExtension}}) OR (path includes {{query.file.path}})
path does not include 99 System
group by status.name
sort by due
```

## Notes dated today
```base
formulas:
  day: 'if(date, if(date.isType("date"), date), if(created, if(created.isType("date"), created)))'
filters:
  and:
    - 'if(formula.day, formula.day.format("YYYY-MM-DD") == this.file.basename, false)'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Notes dated today
    order:
      - file.name
      - type
      - project
      - summary
```
`````
