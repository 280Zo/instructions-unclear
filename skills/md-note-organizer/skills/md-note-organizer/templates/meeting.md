# Meeting template

Record what changed because the meeting happened: what was decided, who will do what by when, and what's still open.

## Before drafting

Ask what the meeting was for when the material doesn't say, and wait. The purpose decides which details are worth keeping.

## Frontmatter

Shared properties, plus:

- `title`: the meeting date, then what it was about: the project, topic or person it lines up with (`2026-05-12 Reading pilot scope`, `2026-05-12 Dana Ruiz one-on-one`). Use the name of the linked project, area or person note as written, so the title sorts and searches with it. The file name is the title.
- `date`: the day of the meeting. When the material doesn't give it, ask.
- `time`: quoted 24-hour time, only when known.
- `kind`: `standup`, `one-on-one`, `sync`, `interview`, `workshop` or `other`. Use `other` when none fits.
- `attendees`: list of links to people who attended. Not people only invited or mentioned, and not `Unknown speaker N` labels.
- `project`: a quoted link to the project the meeting was about, when the material names one.
- `purpose`: one line, only when it adds something the title doesn't.
- `summary`: one line on the outcome, shown in the vault's views.

## Sections, in this order

1. `## Agenda`: only for live notes taken during the meeting, or when the material includes an agenda. The questions the meeting set out to answer. Leave it out otherwise.
2. `## Decisions`: choices that stood at the end of the meeting, with conditions. If a decision was reopened and not settled, it goes under Open questions.
3. `## Action items`: agreed work and explicit commitments, as task lines, and only tasks the user owns, in whole or in part. A due date appears only when stated. The person who raised a task doesn't own it unless they said so. A tentative offer is marked "(tentative)". What someone else agreed to do goes in Details as a sentence, and a waiting line goes to the project or area, as "Whose task it is" in `SKILL.md` describes. When the meeting has no tasks of the user's, keep the heading with nothing under it.
4. `## Open questions`: unsettled proposals and anything still to find out.
5. `## Details`: context that matters for the purpose, such as figures, constraints, risks and attributed positions. Name a speaker when the source names one.
6. The collapsed reasoning callout, when the material gives reasoning.

Steps someone walked through become a separate how-to note (propose the split first). The meeting note links to it.

Elapsed transcript timestamps (`[00:12:03]`) locate a point and aren't clock times. Keep one only when it helps verify a disputed point.

## Example

```markdown
---
type: meeting
title: 2026-05-12 Reading pilot scope
date: 2026-05-12
time: "14:30"
kind: sync
attendees:
  - "[[Alex]]"
  - "[[Quinn]]"
project: "[[Reading pilot]]"
summary: I agreed to run the pilot at two branches; Saturday coverage is still open.
source: meeting transcript
tags: [library]
---

## Decisions
- Run the pilot at two branches.

## Action items
- [ ] Book the training room at the second branch 📅 2026-05-14

## Open questions
- Who covers Saturdays?

## Details
- [[Alex]] will send the schedule by 16:00 on [[2026-05-15]]. I need it to brief the branches, so the project has a waiting line for it.
- [[Quinn]] said one trainer can cover both branches on weekdays.
- Unknown speaker 2 said `[unclear: staffing?]` might delay the start.
- The branch list is in the deck I shared: ![[Pilot branches.pdf]]

> [!note]- Why two branches
> I proposed four. Quinn pointed out there is one trainer, so we settled on two.
```
