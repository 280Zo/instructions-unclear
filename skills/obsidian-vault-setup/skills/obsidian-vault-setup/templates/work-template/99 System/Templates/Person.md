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
%% Who they are, what they're working on, what they care about. How they like feedback (in the moment or saved for one-on-ones), how they like recognition (public or private), and what makes them grumpy. %%

## Next one-on-one
%% A running agenda, newest on top. Their items first, then yours, then something forward-looking (growth, next quarter). Clear items once discussed; outcomes go in the meeting note. %%

## Meetings together
%% Meetings that link to this person, usually through attendees. %%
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
%% Open tasks anywhere in the vault that link to this person. %%
```dataview
TASK
WHERE !completed AND contains(outlinks, this.file.link) AND !contains(file.path, "99 System")
```
