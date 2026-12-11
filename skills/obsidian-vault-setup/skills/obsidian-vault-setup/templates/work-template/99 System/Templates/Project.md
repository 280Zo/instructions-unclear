---
type: project
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
status: proposed
area:
owner:
stakeholders: []
target:
updated: <% tp.date.now("YYYY-MM-DD") %>
summary:
tags: []
---

%% Everything above Deliverables is the project's context: paste it into an AI chat and it can answer questions about the work. Write each section so it makes sense on its own, and spell out an acronym or internal name the first time it appears. %%

## Summary
%% The bottom line in one or two sentences: what this is and where it stands. Copy it into the summary property. %%

## Problem or opportunity
%% The pain point or gap that started this work, with evidence (a number, an incident), why now, and what it costs to leave it alone. %%

## Value
%% Who benefits and what changes for them when it's done. %%

## Done when
%% A finish line someone could check, and how success is measured. "Faster onboarding" can't fail; "a new hire ships a change in their first week" can. %%

## Scope
### In scope
%% What this project delivers. %%

### Out of scope
%% What it deliberately doesn't do, and why. %%

## Stakeholders
| Role | Person | Decides | What they need |
|---|---|---|---|
| Owner |  |  |  |

## Status
%% Where it stands in a line or two. %% Updated: [[<% tp.date.now("YYYY-MM-DD") %>]]

## Blockers
%% "What is blocked: waiting on whom or what, since [[YYYY-MM-DD]]". Delete the line when it clears. %%

## Risks and open questions
%% What could sink or stretch this, and what still has to be found out. %%

## Decisions
%% Newest first, one line each: "- [[YYYY-MM-DD]] X over Y, because Z ([[decision note]])". The full reasoning lives in the decision note. %%

## Log
%% Newest first. Typed lines carry the history: "Started:", "Slipped: target [[old]] → [[new]], because ...", "Decided:", "Scope:", "Done:". Other news is a plain dated line. %%

## Deliverables
%% One task line per deliverable, linking its note: "- [ ] [[Deliverable]]". %%

## Tasks
%% The project's own tasks first. Open tasks in notes that link here are listed below. %%

```dataview
TASK
FROM [[]]
WHERE !completed AND !contains(file.path, "99 System") AND (file.frontmatter.type != "inbox" OR contains(outlinks, this.file.link))
```

## Related notes
%% Meetings, decisions, sessions and how-tos that link to this project. %%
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
