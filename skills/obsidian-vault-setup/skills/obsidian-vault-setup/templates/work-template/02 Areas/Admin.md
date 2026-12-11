---
type: area
title: Admin
date: 2026-12-01
status: active
owner:
summary: Catch-all for tasks that belong to no project or other area.
tags: []
---

## Purpose
My catch-all for tasks that belong to no project or other area: renewals, expense reports, access requests, one-off favors. It keeps a task from being lost when a daily note is processed and nothing else fits.

## Standards to keep
- Nothing here stays overdue for long; Home lists anything that is.
- A task that keeps coming back gets its own area.

## Decisions

## Log
- [[2026-12-01]] Started: the vault's catch-all area for loose tasks.

## Tasks
%% Loose tasks land here when the inbox is processed, as task lines, open or done. %%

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
