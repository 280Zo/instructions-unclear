# Weekly review template

The note for one weekly review, following David Allen's GTD weekly review: get clear, get current, get creative. It's made and filled during weekly review mode, after the user approves the batch.

## Frontmatter

Shared properties, plus:

- `title`: the ISO week, quoted, such as `"2026-W49"`. The file is named the same: `Reviews/2026-W49.md`.
- `date`: the day of the review.
- `week`: the ISO week in `GGGG-[W]WW` form, quoted, such as `"2026-W49"`. Use the ISO week-numbering year, which can differ from the calendar year around New Year.
- `source`: `weekly review`.
- `tags`: `[weekly-review]`.

## Sections, in this order

1. `## Get clear`: the query below, copied as is. Below it, one line per note that was in `Inbox/` and what happened to it ("Filed to Resources/Meetings", "Deleted, emptied").
2. `## Get current`: the queries below, copied as is with their two label lines.
3. `## Get creative`: what the review proposed for `Maps/Someday.md` and what the user chose: items promoted, items deleted, new ideas.
4. `## Wins and lessons`: completed task lines copied from the daily notes deleted in this review, exactly as they were, then wins and lessons the user names. Never add a lesson the user didn't give.
5. `## Next week's focus`: the one to three things the user picks. When proposing, offer candidates from overdue tasks, tasks due next week and active projects, marked "(suggested)", and let the user choose.
6. `## Notes dated this week`: the query below, copied as is.

Query for `## Get clear`:

````markdown
```base
filters:
  and:
    - file.inFolder("Inbox")
formulas:
  day: 'if(date, date, created)'
views:
  - type: table
    name: Inbox
    order:
      - file.name
      - type
      - formula.day
    sort:
      - property: formula.day
        direction: ASC
```
````

Queries for `## Get current`, with their label lines:

````markdown
```tasks
not done
due before in 8 days
path does not include _system
sort by due
group by due
```

Active projects with no open task:
```dataview
LIST
FROM -"_system"
WHERE type = "project" AND status = "active" AND length(filter(file.tasks, (t) => !t.completed)) = 0
```

Waiting on someone:
```tasks
not done
tags include #waiting
path does not include _system
group by filename
```
````

Query for `## Notes dated this week`:

````markdown
```base
formulas:
  day: 'if(date, date, created)'
filters:
  and:
    - 'formula.day <= this.date'
    - 'formula.day > this.date - "7d"'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("_system")
views:
  - type: table
    name: Notes dated this week
    groupBy:
      property: formula.day
      direction: DESC
    order:
      - file.name
      - type
      - project
      - summary
```
````

## Example

````markdown
---
type: review
title: "2026-W49"
date: 2026-12-02
week: "2026-W49"
source: weekly review
tags: [weekly-review]
---

## Get clear
```base
filters:
  and:
    - file.inFolder("Inbox")
formulas:
  day: 'if(date, date, created)'
views:
  - type: table
    name: Inbox
    order:
      - file.name
      - type
      - formula.day
    sort:
      - property: formula.day
        direction: ASC
```
- Inbox/Platform sync 2026-12-01.md: filed to Resources/Meetings.
- Inbox/2026-11-30.md: deleted, emptied.

## Get current
```tasks
not done
due before in 8 days
path does not include _system
sort by due
group by due
```

Active projects with no open task:
```dataview
LIST
FROM -"_system"
WHERE type = "project" AND status = "active" AND length(filter(file.tasks, (t) => !t.completed)) = 0
```

Waiting on someone:
```tasks
not done
tags include #waiting
path does not include _system
group by filename
```

## Get creative
- Moved to [[Someday]]: a dashboard of services without an on-call runbook.

## Wins and lessons
- [x] Renew the staging TLS certificate ✅ 2026-11-30

## Next week's focus
- Cutover plan for [[Audit log migration]]

## Notes dated this week
```base
formulas:
  day: 'if(date, date, created)'
filters:
  and:
    - 'formula.day <= this.date'
    - 'formula.day > this.date - "7d"'
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("_system")
views:
  - type: table
    name: Notes dated this week
    groupBy:
      property: formula.day
      direction: DESC
    order:
      - file.name
      - type
      - project
      - summary
```
````
