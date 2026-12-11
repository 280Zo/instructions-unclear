# Topic map template

A topic map (Nick Milo's map of content): an overview that links the notes on one topic the user follows but doesn't lead. Make one when a topic has so many notes that the user no longer knows which matter, and only when the user asks for it or agrees to it. It stays light: the history and decisions live in the notes it links, and "brief me" turns them into a briefing.

## Frontmatter

Shared properties, plus:

- `date`: the day the note was written.
- `summary`: one line on what the topic covers.

## Sections, in this order

1. `## Overview`: what the topic covers and how its parts fit together, in a short paragraph.
2. `## Key notes`: hand-picked links, grouped and ordered so a reader knows where to start, with a line of context beside each. Link only notes that exist or that the material names.
3. `## Open questions`: what isn't understood yet about the topic.
4. `## All notes on this topic`: the query below, copied as is.

No Log and no Decisions section. A topic that needs its own history usually means someone now leads it: see "Keeping categories current" in `SKILL.md`.

Query for `## All notes on this topic`:

````markdown
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: All notes on this topic
    groupBy:
      property: note.type
      direction: ASC
    order:
      - file.name
      - date
      - summary
    sort:
      - property: date
        direction: DESC
```
````

## Example

`````markdown
---
type: topic-map
title: Audit logging
date: 2026-12-02
summary: Where audit logs live, how long they're kept, and the move to Postgres.
source: existing notes
tags: [platform]
---

## Overview
Audit logs are moving from the legacy store to Postgres. Retention and the cutover are the open parts.

## Key notes
- [[Audit log migration]]: the project, start here.
- [[Use Postgres for the audit log]]: why Postgres.

## Open questions
- Who signs off on the retention period?

## All notes on this topic
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: All notes on this topic
    groupBy:
      property: note.type
      direction: ASC
    order:
      - file.name
      - date
      - summary
    sort:
      - property: date
        direction: DESC
```
`````
