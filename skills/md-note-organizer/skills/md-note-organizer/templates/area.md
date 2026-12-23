# Area template

A responsibility kept up over time, with a standard to maintain and no end date, such as a service the user owns or a role they hold. Projects inside an area end; the area doesn't. Read top to bottom, everything above Tasks is the context someone pastes into an AI chat.

## Frontmatter

Shared properties, plus:

- `date`: the day the note was written.
- `status`: `active`, or `retired` when the user no longer holds the responsibility.
- `owner`: a quoted link to the person responsible, when stated.
- `summary`: one line on what the area covers.

## Sections, in this order

1. `## Purpose`: what the responsibility is and why it's the user's.
2. `## Standards to keep`: what "fine" looks like, so it's clear when the area needs attention. Only standards the material states.
3. `## Decisions`: one line per choice, newest first: date, the choice, a one-line reason, and a link to its decision note when one exists.
4. `## Log`: dated lines, newest first, each linking the note the news came from. Typed lines follow "The Log is the history" in `SKILL.md`.
5. `## Tasks`, with two parts below it:
   - `### Mine`: the user's recurring tasks and loose tasks that belong to the area but to no project, as task lines.
   - `### Waiting on others`: one `#waiting` line per thing someone else owes the user for this area (`- [ ] [[Person]]: what 📅 YYYY-MM-DD #waiting`), as "Whose task it is" in `SKILL.md` describes. Keep the heading when nothing is waiting.
6. `## Active projects`: the query below, copied as is.
7. `## Recent notes`: the query below, copied as is.

When Purpose or Standards to keep holds only an open question, offer to brainstorm it, as "Brainstorming empty sections" in `SKILL.md` describes.

Query for `## Active projects`:

````markdown
```base
filters:
  and:
    - 'type == "project"'
    - file.hasLink(this.file)
    - 'status != "done"'
    - 'status != "cancelled"'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Active projects
    order:
      - file.name
      - status
      - target
      - summary
```
````

Query for `## Recent notes`:

````markdown
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'type != "project"'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Recent notes
    limit: 20
    order:
      - file.name
      - type
      - date
    sort:
      - property: date
        direction: DESC
```
````

## Example

`````markdown
---
type: area
title: On-call
date: 2026-12-02
status: active
owner: "[[Marco Diaz]]"
summary: The platform team's on-call rota and handoffs.
source: brain dump
tags: [platform]
---

## Purpose
Keep the platform team's on-call rota staffed and every handoff written down. [[Marco Diaz]] owns the area.

## Standards to keep
- Handoff notes written every Friday.

## Decisions
- [[2026-11-20]] Weekly rotation over daily, because daily handoffs lost context ([[On-call retro]]).

## Log
- [[2026-11-20]] Decided: weekly rotation ([[On-call retro]]).

## Tasks
### Mine
- [ ] Publish the January rota 📅 2026-12-20

### Waiting on others
- [ ] [[Marco Diaz]]: the holiday cover list 📅 2026-12-18 #waiting

## Active projects
```base
filters:
  and:
    - 'type == "project"'
    - file.hasLink(this.file)
    - 'status != "done"'
    - 'status != "cancelled"'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Active projects
    order:
      - file.name
      - status
      - target
      - summary
```

## Recent notes
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'type != "project"'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Recent notes
    limit: 20
    order:
      - file.name
      - type
      - date
    sort:
      - property: date
        direction: DESC
```
`````
