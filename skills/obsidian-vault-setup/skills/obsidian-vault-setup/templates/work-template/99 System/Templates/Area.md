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

## Standards to keep

## Decisions

## Log

## Tasks
### Mine

### Waiting on others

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
