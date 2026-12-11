---
type: inbox
title: "{{date:YYYY-MM-DD}}"
date: "{{date:YYYY-MM-DD}}"
status: open
tags: [daily]
---

## Items
%% Capture here with Alt+C. One line per item. Labels: "Idea:", "Learn:", "Look up:", "Ephemeral:" (and when it stops mattering), "For [[Note]]:". Tasks as "- [ ] text 📅 YYYY-MM-DD". Plain lines are fine too. Sorted whenever you process the inbox; each task then moves, with its done date, to the project or area it belongs to. %%

## Tasks for this day
%% Tasks finished this day, tasks due this day, and tasks written in this note, grouped into done and open. Overdue tasks are on Home. %%
```tasks
(done on {{query.file.filenameWithoutExtension}}) OR (due on {{query.file.filenameWithoutExtension}}) OR (path includes {{query.file.path}})
path does not include 99 System
group by status.name
sort by due
```

## Notes dated today
%% Every note whose date is this day, wherever it lives. %%
```base
formulas:
  day: 'if(date, if(date.isType("date"), date), if(created, if(created.isType("date"), created)))'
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
