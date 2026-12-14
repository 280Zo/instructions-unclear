---
type: topic-map
title: "<% tp.file.title %>"
date: <% tp.date.now("YYYY-MM-DD") %>
summary:
tags: []
---

## Overview

## Key notes

## Open questions

## All notes on this topic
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
