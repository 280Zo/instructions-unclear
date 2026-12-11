---
type: topic-map
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
summary:
tags: []
---

## Overview
%% What this topic covers and how its parts fit together, in a short paragraph. Make a topic map when you no longer know which notes on a topic matter. %%

## Key notes
%% Hand-picked links, grouped and ordered so a reader knows where to start, with a line of context beside each. %%

## Open questions
%% What you don't understand yet about this topic. %%

## All notes on this topic
%% Every note that links here, newest first. %%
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
    sort:
      - property: date
        direction: DESC
```
