---
type: area
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
status: active
owner:
summary:
tags: []
---

## Purpose
%% What this responsibility is and why it's yours. Areas don't end; projects inside them do. %%

## Standards to keep
%% What "fine" looks like, so you can tell when it needs attention. Example: "On-call handoff notes written every Friday." %%

## Active projects
%% Open projects that link to this area. %%
```base
filters:
  and:
    - 'type == "project"'
    - file.hasLink(this.file)
    - 'status != "done"'
    - 'status != "cancelled"'
    - not:
        - file.inFolder("_system")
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
%% Recurring tasks and loose tasks that belong here but to no project, as task lines. %%

## Recent notes
%% Other notes that link to this area, newest first. %%
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'type != "project"'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("_system")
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
