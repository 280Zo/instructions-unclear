---
type: map
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
summary:
tags: []
---

## Briefing
%% Everything an AI chat needs to answer questions about this topic, so you can paste this section in on its own. Plain sentences in the first person, full names with each person's role, real dates, no "see below". The assistant keeps it current when it processes notes about this topic. Write "Not known yet" rather than guess. %%
What:
Why:
Who:
Where:
When:
Where it stands:
Decided so far:
Open questions:

## Overview
%% What this topic covers and how its parts fit together, in a short paragraph. Make a map when a topic gets too big to hold in your head, not before. %%

## Key notes
%% Hand-picked links, grouped and ordered so a reader knows where to start. A line of context beside each link. %%

## Open questions
%% What you don't understand yet about this topic. %%

## All notes on this topic
%% Every note that links here. %%
```base
filters:
  and:
    - file.hasLink(this.file)
    - 'file.path != this.file.path'
    - not:
        - file.inFolder("99 System")
views:
  - type: table
    name: All notes on this topic
    groupBy:
      property: note.type
      direction: ASC
    order:
      - file.name
      - date
      - summary
```
