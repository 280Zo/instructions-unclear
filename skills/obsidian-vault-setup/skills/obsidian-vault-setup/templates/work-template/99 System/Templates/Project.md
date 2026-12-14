---
type: project
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
status: proposed
area:
owner:
stakeholders: []
target:
updated: <% tp.date.now("YYYY-MM-DD") %>
summary:
tags: []
---

## Summary

## Problem or opportunity

## Value

## Done when

## Scope
### In scope

### Out of scope

## Stakeholders
| Role | Person | Decides | What they need |
|---|---|---|---|
| Owner |  |  |  |

## Status
Updated: [[<% tp.date.now("YYYY-MM-DD") %>]]

## Blockers

## Risks and open questions

## Decisions

## Log

## Deliverables

## Tasks

```dataview
TASK
FROM [[]]
WHERE !completed AND !contains(file.path, "99 System") AND (file.frontmatter.type != "inbox" OR contains(outlinks, this.file.link))
```

## Related notes
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Related notes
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
