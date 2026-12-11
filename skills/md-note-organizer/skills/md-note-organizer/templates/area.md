# Area template

A responsibility kept up over time, with a standard to maintain and no end date, such as a service the user owns or a role they hold. Projects inside an area end; the area doesn't.

## Frontmatter

Shared properties, plus:

- `date`: the day the note was written.
- `status`: `active`, or `retired` when the user no longer holds the responsibility.
- `owner`: a quoted link to the person responsible, when stated.
- `summary`: one line on what the area covers.

## Sections, in this order

1. `## Briefing`: the eight lines described under "Briefings" in `SKILL.md`.
2. `## Purpose`: what the responsibility is and why it's the user's.
3. `## Standards to keep`: what "fine" looks like, so it's clear when the area needs attention. Only standards the material states.
4. `## Active projects`: the query below, copied as is.
5. `## Tasks`: recurring tasks and loose tasks that belong to the area but to no project, as task lines.
6. `## Recent notes`: the query below, copied as is.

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

## Briefing
What: the platform team's on-call rota and handoffs.
Why: the rota has to stay staffed and every handoff written down.
Who: [[Marco Diaz]] owns the area.
Where: the platform team.
When: ongoing, with handoff notes due every Friday.
Where it stands: Not known yet.
Decided so far: Not known yet.
Open questions: Not known yet.

## Purpose
Keep the platform on-call rota staffed and handoffs written.

## Standards to keep
- Handoff notes written every Friday.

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

## Tasks
- [ ] Publish the January rota 📅 2026-12-20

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
