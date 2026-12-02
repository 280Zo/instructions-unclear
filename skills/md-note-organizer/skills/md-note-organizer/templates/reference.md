# Reference template

Notes on something the user read, watched or listened to: an article, book, doc, talk or video. The point is the gist in the user's own words, not a copy of the source.

## Frontmatter

Shared properties, plus:

- `date`: the day the user read or watched it, or the day the note was written when that isn't known.
- `kind`: `article`, `book`, `doc`, `talk` or `video`.
- `url`: when the material gives one.
- `author`: list of authors or speakers, even when there is one.
- `published`: the publication date, only when the material gives a full date. A year alone goes in the body.
- `project`: a quoted link to the project it feeds, when there is one.

## Sections, in this order

1. `## Summary in my own words`: the gist in two to four sentences, from what the user said or wrote about it. If the material only quotes the source, say the summary is still to write.
2. `## Key points`: the ideas worth keeping, each with a page, section or timestamp reference when the material gives one.
3. `## Quotes`: only lines the material gives word for word, each with its location.
4. `## How I'll use it`: the project, decision or note it feeds, as links. An open question when the material doesn't say.

Never add points, quotes or facts about the source that aren't in the material, even when the source is well known.

## Example

```markdown
---
type: reference
title: Runbooks people actually use
date: 2026-11-29
kind: article
url: https://example.com/runbooks
author: ["[[Dana Lee]]"]
project: "[[On-call handbook]]"
source: reading notes
tags: [on-call]
---

## Summary in my own words
A runbook gets used when it starts from the alert someone is looking at and ends with how to tell it's fixed. Background goes at the bottom.

## Key points
- Name each runbook after the alert it answers (section "Naming").
- Every runbook ends with a check step (section "Closing the loop").

## Quotes
- "If it needs a meeting to understand, it isn't a runbook." (section "Naming")

## How I'll use it
- The template section of [[On-call handbook]].
```
