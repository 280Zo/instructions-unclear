# Project template

An effort with a finish line. The top of the note says why it exists and what done looks like. Status, blockers and tasks follow, and they're what update mode keeps current.

## Frontmatter

Shared properties, plus:

- `date`: the day the project started, or the day the note was written when no start is given.
- `status`: `proposed`, `active`, `blocked`, `on-hold`, `done` or `cancelled`. Use `blocked` only when the whole project is stuck. A blocked part goes under Blockers.
- `area`: a quoted link to the area it belongs to, when known.
- `owner`: a quoted link to the one accountable person, when stated.
- `stakeholders`: list of links to the people with a stake in it, when named.
- `target`: the target date, when stated.
- `updated`: the date of the last update.
- `summary`: the same sentence as the Summary section.

## Sections, in this order

1. `## Briefing`: the eight lines described under "Briefings" in `SKILL.md`.
2. `## Summary`: one plain sentence on what this is and why it matters.
3. `## Problem or opportunity`: the pain point, bottleneck or gap that triggered the work, with a concrete example or number from the material, and why now.
4. `## Value`: who benefits and what changes for them when it's done.
5. `## Scope`, with `### In scope` and `### Out of scope` below it.
6. `## Deliverables`: one task line per deliverable, linking its note.
7. `## Done when`: a finish line someone could check.
8. `## Stakeholders`: a table with the columns Role, Person and What they need.
9. `## Risks and open questions`: what could sink or stretch it, and what's still unknown.
10. `## Status`: where it stands, in a line or two, ending with `Updated: [[YYYY-MM-DD]]`.
11. `## Blockers`: one line each, saying what's blocked, what or whom it's waiting on, and since when (as a linked date). When nothing is blocked, keep the heading and leave it empty. Delete a blocker's line when it clears.
12. `## Tasks`: the project's own task lines, then the query below, copied as is.
13. `## Related notes`: the query below, copied as is.
14. `## Log`: dated lines, newest first, each linking the note the news came from when there is one.
15. A collapsed callout titled "Why it's going this way" with decisions about direction and the alternatives. Leave it out when the material gives no reasoning.

A section the material says nothing about stays in place with an open question, such as "- What's out of scope?". Don't fill it from general knowledge.

Query for `## Tasks`:

````markdown
```dataview
TASK
FROM [[]]
WHERE !completed AND !contains(file.path, "99 System") AND (file.frontmatter.type != "inbox" OR contains(outlinks, this.file.link))
```
````

Query for `## Related notes`:

````markdown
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
````

## Updating

Most project notes change through update mode. New material from a meeting, a session or a quick dump does the following, and nothing else unless the material changes scope or value:

- updates Status and `summary`
- brings the Briefing up to date, at least Where it stands, Decided so far and Open questions
- adds or clears blockers
- checks off finished tasks (`- [x] Task ✅ YYYY-MM-DD` when the finish date is known)
- adds new tasks
- adds a log line at the top of the Log
- sets `updated`

The change log callout isn't needed here, because the Log is the record.

## Example

`````markdown
---
type: project
title: Homelab backup overhaul
date: 2026-11-01
status: active
area: "[[Homelab]]"
owner: "[[Sam]]"
stakeholders: []
target: 2026-12-31
updated: 2026-11-18
summary: Nightly local and offsite backups for both hosts, with a tested restore.
source: project updates
tags: [homelab]
---

## Briefing
What: nightly local and offsite backups for the two homelab hosts, A and B, with a tested restore.
Why: a disk failed on host A in October and two weeks of photos were lost.
Who: [[Sam]], the project owner.
Where: hosts A and B, backed up with restic to local storage and offsite to [[Backblaze]].
When: started [[2026-11-01]], with a target of [[2026-12-31]].
Where it stands: both hosts back up nightly to local storage. Offsite has waited on Backblaze to approve the account since [[2026-11-14]].
Decided so far: laptops are out of scope, because they already sync to the NAS.
Open questions: what's the offsite storage budget? Does a full restore work? It hasn't been tested yet.

## Summary
Nightly local and offsite backups for both hosts, with a tested restore.

## Problem or opportunity
A disk failed on host A in October and two weeks of photos were lost.

## Value
Nothing on either host is more than a day from recovery.

## Scope
### In scope
- Hosts A and B.

### Out of scope
- Laptops. They sync to the NAS already.

## Deliverables
- [ ] [[How to restore from restic]]

## Done when
Both hosts back up nightly to local and offsite storage, and a full restore has been tested.

## Stakeholders
| Role | Person | What they need |
|---|---|---|
| Owner | [[Sam]] | A restore that works without notes |

## Risks and open questions
- What's the offsite storage budget?

## Status
Both hosts back up nightly to local storage. Offsite isn't set up yet. Updated: [[2026-11-18]]

## Blockers
- Offsite backups: waiting on [[Backblaze]] to approve the account, since [[2026-11-14]].

## Tasks
- [x] Set up restic on host B ✅ 2026-11-17
- [ ] Test a full restore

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

## Log
- [[2026-11-17]] Restic set up on host B.
- [[2026-11-10]] Restic set up on host A.
`````
