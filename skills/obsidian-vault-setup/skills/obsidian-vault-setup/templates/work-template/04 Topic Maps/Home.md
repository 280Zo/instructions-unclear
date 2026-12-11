---
type: topic-map
title: Home
date: 2026-12-01
summary: Start page for the work vault.
tags: [home]
---

## Start here
- Capture a thought: Alt+C adds a line to today's daily note. Alt+D opens it.
- [[Tasks]]: every unfinished task.
- [[Inbox.base|Inbox]]: everything not yet processed.
- [[Projects.base|Projects]], [[Meetings.base|Meetings]], [[People.base|People]], [[Timeline.base|Timeline]]
- [[Admin]]: tasks that belong to no project.
- [[WTF Is...]]: what internal names and uncommon acronyms mean.
- How this vault works: [[99 System/README|README]]

## Needs attention
Overdue:
```tasks
not done
due before today
path does not include 99 System
sort by due
group by filename
```

Waiting on someone:
```tasks
not done
tags include #waiting
path does not include 99 System
group by filename
```

Active projects with no open task:
```dataview
LIST
FROM -"99 System"
WHERE type = "project" AND status = "active" AND length(filter(file.tasks, (t) => !t.completed)) = 0
```

Finished projects not yet archived:
```base
filters:
  and:
    - file.inFolder("01 Projects")
    - 'type == "project"'
    - or:
        - 'status == "done"'
        - 'status == "cancelled"'
views:
  - type: table
    name: Finished, not archived
    order:
      - file.name
      - status
      - updated
```

Inbox notes older than 30 days:
```base
formulas:
  day: 'if(date, if(date.isType("date"), date), if(created, if(created.isType("date"), created)))'
filters:
  and:
    - file.inFolder("00 Inbox")
    - 'formula.day'
    - 'formula.day < today() - "30d"'
views:
  - type: table
    name: Old inbox notes
    order:
      - file.name
      - type
      - formula.day
    sort:
      - property: formula.day
        direction: ASC
```

## Today
```tasks
not done
due today
path does not include 99 System
group by filename
```

## Areas
```base
filters:
  and:
    - 'type == "area"'
    - 'status != "retired"'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Areas
    order:
      - file.name
      - owner
      - summary
```

## Topic maps
```base
filters:
  and:
    - 'type == "topic-map"'
    - 'file.basename != "Home"'
    - 'file.basename != "Tasks"'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Topic maps
    order:
      - file.name
      - summary
```
