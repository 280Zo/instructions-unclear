# Map template

A map of content: an overview that links the notes on one topic. Make one when a topic has grown too big to hold in your head, and only when the user asks for it or agrees to it. `Maps/Someday.md` is also a map, holding kept ideas; it has `## Items` instead of these sections and is only ever added to or trimmed.

## Frontmatter

Shared properties, plus:

- `date`: the day the note was written.
- `summary`: one line on what the topic covers.

## Sections, in this order

1. `## Overview`: what the topic covers and how its parts fit together, in a short paragraph.
2. `## Key notes`: hand-picked links, grouped and ordered so a reader knows where to start, with a line of context beside each. Link only notes that exist or that the material names.
3. `## Open questions`: what isn't understood yet about the topic.
4. `## All notes on this topic`: the query below, copied as is.

Query for `## All notes on this topic`:

````markdown
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("_system")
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
```
````

## Example

`````markdown
---
type: map
title: Audit logging
date: 2026-12-02
summary: Where audit logs live, how long they're kept, and the migration.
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
        - file.inFolder("_system")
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
```
`````
