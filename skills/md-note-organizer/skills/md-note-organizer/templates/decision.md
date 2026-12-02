# Decision template

One decision per note, in the MADR shape, with the decision first. Use it for a choice people will refer back to on its own, such as an architecture or policy choice. A decision made in passing in a meeting stays in the meeting note. Weighing products or tools against needs is a research note.

## Frontmatter

Shared properties, plus:

- `date`: the day it was decided, or the day it was proposed while `status` is `proposed`.
- `status`: `proposed`, `accepted`, `rejected` or `superseded`.
- `deciders`: list of links to the people who made the decision.
- `consulted`: list of links to the people whose opinion was sought.
- `informed`: list of links to the people kept up to date.
- `project`: a quoted link to the project, when there is one.
- `supersedes`: a quoted link to the decision this one replaces, when there is one.
- `superseded_by`: a quoted link to the decision that replaced this one. Set it, and set `status: superseded`, when a later decision replaces it.
- `summary`: the decision in one line.

Leave a people list empty (`[]`) when the material doesn't name anyone for it.

## Sections, in this order

1. `## Decision`: the chosen option and the one-line reason. Title the note after the problem and the answer, such as "Use Postgres for the audit log".
2. `## Context and problem`: the situation that forced a choice, in two or three sentences, and what is and isn't in scope.
3. `## Decision drivers`: the forces that mattered, such as constraints, qualities wanted and concerns.
4. `## Options considered`: one line per option, with what was good and bad about it.
5. `## Consequences`: "Good, because ..." and "Bad, because ..." lines.
6. `## Confirmation`: how anyone will know the decision is being followed or is working, and when to look again. When the material doesn't say, an open question.

The note needs no separate reasoning callout: Options considered and Consequences hold the reasoning.

## Example

```markdown
---
type: decision
title: Use Postgres for the audit log
date: 2026-11-25
status: accepted
deciders: ["[[Marco Diaz]]"]
consulted: ["[[Priya Shah]]"]
informed: []
project: "[[Audit log migration]]"
summary: Postgres replaces the legacy audit store.
source: meeting transcript
tags: [platform]
---

## Decision
Use Postgres, because the team already runs it in production.

## Context and problem
The legacy audit store is out of support next year. Moving the reporting tools is out of scope.

## Decision drivers
- No new database to operate.
- 13 months of retention.

## Options considered
- Postgres: already run by the team; partitioning needs setting up.
- A managed log service: no operations work; data leaves the network.

## Consequences
- Good, because backups and monitoring already exist.
- Bad, because the team owns partition maintenance.

## Confirmation
- How will we check retention once it's live?
```
