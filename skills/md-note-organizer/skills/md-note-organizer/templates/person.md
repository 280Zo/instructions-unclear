# Person template

Someone the user works with: who they are, what they care about, and a running agenda for the next one-on-one. Write only what the material says about them. Never guess a role, team or preference.

## Frontmatter

Shared properties, plus:

- `title`: the person's name as the material gives it.
- `date`: the day the note was written.
- `role`, `team`, `company`: when stated.
- `email`: a work address only, when the material gives one. Never a personal address, phone number or anything secret.
- `aliases`: list of other names the material uses for them, such as a first name or a handle.
- `tags`: include `people`.

## Sections, in this order

1. `## Context`: who they are, what they're working on and what they care about. How they like feedback and recognition, and what frustrates them, only when the material says.
2. `## Next one-on-one`: a running agenda, newest on top. Their items first, then the user's, then anything forward-looking. Tasks don't go here: a task that involves this person goes to its project, or to its area.
3. `## Meetings together`: the query below, copied as is.
4. `## Open tasks`: the query below, copied as is.

Query for `## Meetings together`:

````markdown
```base
filters:
  and:
    - 'type == "meeting"'
    - file.hasLink(this.file)
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Meetings together
    order:
      - file.name
      - date
      - kind
      - summary
    sort:
      - property: date
        direction: DESC
```
````

Query for `## Open tasks`:

````markdown
```dataview
TASK
WHERE !completed AND contains(outlinks, this.file.link) AND !contains(file.path, "99 System")
```
````

## Example

`````markdown
---
type: person
title: Priya Shah
date: 2026-11-28
role: Data engineer
team: Platform
aliases: [Priya]
source: meeting transcript
tags: [people]
---

## Context
Owns the legacy audit store and knows its retention rules.

## Next one-on-one
- How she wants to split the audit log retention work

## Meetings together
```base
filters:
  and:
    - 'type == "meeting"'
    - file.hasLink(this.file)
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Meetings together
    order:
      - file.name
      - date
      - kind
      - summary
    sort:
      - property: date
        direction: DESC
```

## Open tasks
```dataview
TASK
WHERE !completed AND contains(outlinks, this.file.link) AND !contains(file.path, "99 System")
```
`````
