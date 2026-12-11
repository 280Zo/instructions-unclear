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

## Briefing
%% Everything an AI chat needs to answer questions about this project, so you can paste this section in on its own. Plain sentences in the first person, full names with each person's role, real dates, no "see below". The assistant keeps it current when it processes notes about this project. Write "Not known yet" rather than guess. %%
What:
Why:
Who:
Where:
When:
Where it stands:
Decided so far:
Open questions:

## Summary
%% One plain sentence: what this is and why it matters. Copy it into the summary property. %%

## Problem or opportunity
%% The pain point, bottleneck or gap that triggered this work. One concrete example or number, and why now. %%

## Value
%% Who benefits (org, team, stakeholders) and what changes for them when it's done. %%

## Scope
### In scope
%% What this project delivers. %%

### Out of scope
%% What it deliberately doesn't do, and why. This is where arguments start, so write it down. %%

## Deliverables
%% One task line per deliverable, linking its note: "- [ ] [[Deliverable]]". %%

## Done when
%% A finish line someone could check. "Faster onboarding" can't fail; "a new hire ships a change in their first week" can. %%

## Stakeholders
| Role | Person | What they need |
|---|---|---|
| Owner |  |  |

## Risks and open questions
%% What could sink or stretch this, and what still has to be found out. %%

## Status
%% Where it stands in a line or two. %% Updated: [[<% tp.date.now("YYYY-MM-DD") %>]]

## Blockers
%% "What is blocked: waiting on whom or what, since [[YYYY-MM-DD]]". Delete the lines when cleared. %%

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

## Log
%% Dated lines, newest first: "- [[YYYY-MM-DD]] What happened ([[source note]])". %%

> [!note]- Why it's going this way
> %% Decisions about direction, the alternatives, and why they lost. %%
