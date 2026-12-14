---
type: inbox
title: "{{date:YYYY-MM-DD}}"
date: "{{date:YYYY-MM-DD}}"
status: open
tags: [daily]
---

## Items

## Tasks for this day
```tasks
(done on {{query.file.filenameWithoutExtension}}) OR (due on {{query.file.filenameWithoutExtension}}) OR (path includes {{query.file.path}})
path does not include 99 System
group by status.name
sort by due
```

## Notes dated today
```base
formulas:
  day: 'if(date, if(date.isType("date"), date))'
filters:
  and:
    - 'if(formula.day, formula.day.format("YYYY-MM-DD") == this.file.basename, false)'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: Notes dated today
    order:
      - file.name
      - type
      - project
      - summary
```
