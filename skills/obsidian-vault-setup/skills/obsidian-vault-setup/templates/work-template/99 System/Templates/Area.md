---
type: area
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
status: active
owner:
summary:
tags: []
---

%% Everything above Tasks is the area's context: paste it into an AI chat and it can answer questions about it. Spell out an acronym or internal name the first time it appears. %%

## Purpose
%% What this responsibility is and why it's yours. Areas don't end; projects inside them do. %%

## Standards to keep
%% What "fine" looks like, so you can tell when it needs attention. Example: "On-call handoff notes written every Friday." %%

## Decisions
%% Newest first, one line each: "- [[YYYY-MM-DD]] X over Y, because Z ([[decision note]])". %%

## Log
%% Newest first. Typed lines carry the history: "Started:", "Decided:", "Scope:", and plain dated lines for other changes. %%

## Tasks
%% Recurring tasks and loose tasks that belong here but to no project, as task lines. %%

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
%% Other notes that link to this area, newest first. %%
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
