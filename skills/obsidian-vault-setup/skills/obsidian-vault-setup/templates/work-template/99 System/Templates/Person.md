---
type: person
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
role:
team:
company:
email:
aliases: []
tags: [people]
---

## Context

## Next one-on-one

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
