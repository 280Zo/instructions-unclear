# Project template

An effort with a finish line that the user leads or co-leads. Read top to bottom, everything above Deliverables is the context someone pastes into an AI chat, so each fact lives in one section only. Status, Blockers, Decisions, Log and Tasks are what update mode keeps current.

## Frontmatter

Shared properties, plus:

- `date`: the day the project started, or the day the note was written when no start is given.
- `status`: `proposed`, `active`, `blocked`, `on-hold`, `done` or `cancelled`. Use `blocked` only when the whole project is stuck. A blocked part goes under Blockers.
- `area`: a quoted link to the area it belongs to, when known.
- `owner`: a quoted link to the one accountable person, when stated.
- `stakeholders`: list of links to the people with a stake in it, when named.
- `target`: the current target date, when stated. When it moves, the Log gets a `Slipped:` line.
- `updated`: the date of the last update.
- `summary`: the same text as the Summary section.

## Sections, in this order

1. `## Summary`: the bottom line in one or two sentences: what this is and where it stands.
2. `## Problem or opportunity`: the pain point or gap that started the work, with evidence from the material (a number, an incident), why now, and the cost of leaving it alone.
3. `## Value`: who benefits and what changes for them when it's done.
4. `## Done when`: a finish line someone could check, and how success is measured.
5. `## Scope`, with `### In scope` and `### Out of scope` below it.
6. `## Stakeholders`: a table with the columns Role, Person, Decides and What they need.
7. `## Status`: where it stands, in a line or two, ending with `Updated: [[YYYY-MM-DD]]`.
8. `## Blockers`: one line each: what's blocked, what or whom it's waiting on, and since when. Keep the heading when nothing is blocked. Delete a line when it clears.
9. `## Risks and open questions`: what could sink or stretch it, and what's still unknown.
10. `## Decisions`: one line per choice, newest first: date, the choice, a one-line reason, and a link to its decision note when one exists.
11. `## Log`: dated lines, newest first, each linking the note the news came from. Typed lines (`Started:`, `Slipped:`, `Decided:`, `Scope:`, `Done:`) follow "The Log is the history" in `SKILL.md`.
12. `## Deliverables`: one task line per deliverable, linking its note.
13. `## Tasks`, with two parts below it:
    - `### Mine`: the user's own task lines for the project, then the first query below, copied as is.
    - `### Waiting on others`: one `#waiting` line per thing someone else owes the user for this project (`- [ ] [[Person]]: what 📅 YYYY-MM-DD #waiting`), as "Whose task it is" in `SKILL.md` describes, then the second query below, copied as is. Keep the heading when nothing is waiting.
14. `## Related notes`: the query below, copied as is.

A section the material says nothing about stays in place with an open question, such as "- What's out of scope?". Don't fill it from general knowledge. When Problem or opportunity, Value, Done when or Out of scope keeps an open question, offer to brainstorm it, as "Brainstorming empty sections" in `SKILL.md` describes.

The two task queries list open tasks from other notes that belong to the project: task lines that link it, and tasks in notes whose `project` property is it (except inbox notes). The project's own task lines are already above each query, so the queries leave them out. A note that only mentions the project doesn't bring its other tasks along.

Query for `### Mine`:

````markdown
```dataview
TASK
WHERE !completed AND !contains(tags, "#waiting") AND file.path != this.file.path AND !contains(file.path, "99 System") AND (contains(outlinks, this.file.link) OR (project = this.file.link AND file.frontmatter.type != "inbox"))
```
````

Query for `### Waiting on others`:

````markdown
```dataview
TASK
WHERE !completed AND contains(tags, "#waiting") AND file.path != this.file.path AND !contains(file.path, "99 System") AND (contains(outlinks, this.file.link) OR (project = this.file.link AND file.frontmatter.type != "inbox"))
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

Most project notes change through update mode. New material from a meeting, a session or a quick dump does the following. When the material describes the project's problem, value, finish line or scope, including a project the material only names or links, it also fills or extends those sections, each line citing its source note, as step 6 of "Updating a note" in `SKILL.md` describes:

- updates Summary, Status and `summary`
- adds a Log line at the top, typed when it fits; a moved target date gets a `Slipped:` line with its cause and a new `target`
- adds a Decisions line for each choice the material records
- adds or clears blockers and updates Risks and open questions
- checks off a finished task only after the user's yes to that task, as step 4 of `SKILL.md` describes (`- [x] Task 📅 YYYY-MM-DD ✅ YYYY-MM-DD`, keeping the line's text and due date), and adds new ones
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
target: 2027-01-31
updated: 2026-12-20
summary: Nightly local and offsite backups for both homelab hosts, with a tested restore. Local backups run; offsite waits on the provider.
source: project updates
tags: [homelab]
---

## Summary
Nightly local and offsite backups for both homelab hosts, with a tested restore. Local backups run; offsite waits on the provider.

## Problem or opportunity
A disk failed on host A in October and two weeks of photos were lost. Without offsite copies, one more failure or a fire loses everything.

## Value
Nothing on either host is more than a day from recovery.

## Done when
Both hosts back up nightly to local and offsite storage, and a full restore of host A has been tested.

## Scope
### In scope
- Hosts A and B.

### Out of scope
- Laptops. They sync to the network-attached storage (NAS) already.

## Stakeholders
| Role | Person | Decides | What they need |
|---|---|---|---|
| Owner | [[Sam]] | Budget and tools | A restore that works without notes |

## Status
Both hosts back up nightly to local storage. Offsite isn't set up yet. Updated: [[2026-12-20]]

## Blockers
- Offsite backups: waiting on [[Backblaze]] to approve the account, since [[2026-11-14]].

## Risks and open questions
- What's the offsite storage budget?

## Decisions
- [[2026-11-05]] Restic over Borg, because restic writes straight to Backblaze ([[Pick a backup tool]]).

## Log
- [[2026-12-20]] Slipped: target [[2026-12-31]] → [[2027-01-31]], because Backblaze still hasn't approved the account ([[Backup check-in]]).
- [[2026-11-17]] Restic set up on host B.
- [[2026-11-05]] Decided: restic over Borg ([[Pick a backup tool]]).
- [[2026-11-01]] Started: the October disk failure on host A.

## Deliverables
- [ ] [[How to restore from restic]]

## Tasks
### Mine
- [x] Set up restic on host B ✅ 2026-11-17
- [ ] Test a full restore

```dataview
TASK
WHERE !completed AND !contains(tags, "#waiting") AND file.path != this.file.path AND !contains(file.path, "99 System") AND (contains(outlinks, this.file.link) OR (project = this.file.link AND file.frontmatter.type != "inbox"))
```

### Waiting on others
- [ ] [[Priya Shah]]: a maintenance window for the host A restore test 📅 2027-01-10 #waiting

```dataview
TASK
WHERE !completed AND contains(tags, "#waiting") AND file.path != this.file.path AND !contains(file.path, "99 System") AND (contains(outlinks, this.file.link) OR (project = this.file.link AND file.frontmatter.type != "inbox"))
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
`````
