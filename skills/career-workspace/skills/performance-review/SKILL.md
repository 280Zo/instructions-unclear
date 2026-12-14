---
name: performance-review
description: 'Use when the user wants their performance review, self-assessment or promotion request written from their work log, asks how they are tracking against yearly performance or promotion goals, or wants a mid-year or year-end goal check.'
---

# Performance review

## Overview

Turn one review cycle's work log (written by `performance-log`) into paste-ready answers for each goal, a working file that shows every decision, and a handoff of major accomplishments to `career-intake`. Pick the **strongest** evidence for each goal, never all of it. Use only facts in the entries. All paths are relative to the career workspace.

## Inputs

- **Cycle:** the one the user names. Otherwise the `performance/<cycle>/` folder whose dates contain today. Use the most recently ended cycle instead, with the as-of date set to its `cycle_end`, when any of these is true: no cycle contains today; the cycle containing today has no entries yet; or the user asks for a year-end review and that ended cycle has no `reviews/review-<its cycle_end>.md` yet. Confirm the choice in step 13's message. One cycle per review: entries from earlier cycles are never assigned to goals. The working file may cite them as context ("sustained since FY2025"), and they reach paste-ready text only if the user agrees.
- **As-of date:** today unless the user gives one. "Year end" means the cycle's `cycle_end`. Entries dated after the as-of date are left out.
- **Files:** `goals.md`, `entries/`, `calendar.md` if present, and the newest `reviews/review-*-working.md` written by an earlier run (same-day ones included), whose assignments and holding area carry forward.
- **Job change:** if `profile/work-history.md` shows a different employer or role inside the cycle, ask whether the goal sets changed with it before scoring.
- **Missing goals:** for each set this run would write that has no goals in `goals.md` (or no `goals.md` at all), ask before scoring, so the review can be built around them. Offer three ways on: paste the goals (load `performance-log` and record them with its step 0), draft them with `performance-goal-setting`, or go on without them. Then resume. Going on without them means that set gets no section in `review-<as-of>.md` and is not scored; the working file still gets its counts, inferred metrics and correlations, and a `Skipped: no goals` line for that set.

## Helper gate

Before anything else: load `performance-log` and follow its `## Helper gate`. If it fails, stop and report; never count by hand. Then run `python3 performance/tools/perf_count.py stats performance/<cycle> --as-of <date>` and use its numbers for every count in this review.

## Audiences

| Set | Read by | Write for |
|---|---|---|
| Performance | AVP, sometimes the CISO | Measured results against each goal; some technical and security detail is fine |
| Promotion | CIO and above | Business and organizational impact, scope beyond the role, decisions driven; light on technical detail |

The form answers are not letters: no addressee, no greeting.

## Process

1. **Counts.** From the helper output: workdays and workdays with entries, entries per goal, project, person and topic, project spans, near-duplicate tags, invalid entries.
2. **Inferred metrics.** Find what the log shows but the user never stated: notes on X of Y workdays (strong attendance), a project worked across N months, M distinct collaborators across teams, a duty done every week, a trend across reported numbers (queue 63 → 3). Each gets its computation and source entries and status `unconfirmed`. **Unconfirmed metrics never appear in paste-ready text.** A day without notes isn't proof of absence; attendance is claimed only after the user confirms it.
3. **Score, per set.** Every entry, or a group of linked entries forming one initiative, gets 1–3 on each of: **impact** (size of the measured result and its scope), **applicability** (how directly it meets the goal's requirement or measure), **visibility** for that set's audience. Score the two sets separately; the same work can rank high for one and low for the other.
4. **Assign, per set.** Give each goal its highest-scoring evidence: as many items as it takes to make the case (usually one to three), no more. Within a set an item supports one goal only, unless it's the only way to cover a goal or a goal has too little data; record which reason. Reuse across the two sets is fine. Note real overlap between goals.
5. **Swap.** Start from the earlier working file's assignments. If an item fits a goal better than one already there, swap it in and move the displaced item to the **holding area** with a note: use elsewhere, or drop.
6. **Correlate.** Look for entries that share people, projects or topics but aren't linked; sequences that make one larger initiative (kickoff → pilot → approval); near-duplicate tags that are the same person or project; work that supports a goal it isn't tagged with. Use them in scoring and list them in the working file. Don't edit entries.
7. **Progress and gaps.** For each goal: the evidence, its strength (strong / partial / thin / none) and what's missing. When the as-of date is before `cycle_end`, give concrete suggestions to close each gap before then, grounded in the goal text and work already under way. A suggestion is never written as done.
8. **Draft the paste-ready text** as a short narrative for each goal: what the user achieved, told in more than a sentence and well under a page. The senior leaders who read it want that account above all. A framework such as STAR may shape it but never outranks it. Bullets and raw figures are optional: use them in one answer when they make that account clearer, and leave them out of another when they don't. Name the real people, systems and numbers the entries give.

   Only facts from the assigned entries and confirmed inferred metrics. `[verified]` and `[reported]` numbers are used exactly; `[estimate]` numbers are worded as approximate ("about 30%"); quotes are exact, with who said them. Tags don't appear in paste-ready text. A goal with no evidence says plainly that it isn't met yet; it gets no placeholder.
9. **Humanize.** Load the `humanizer` skill and apply it to the paste-ready text only. Then **fact-check** the result against the draft: every number, name, date, ticket ID and quote must be unchanged ("14 critical tickets" stays 14, never "over a dozen"), and the result must add no claim, detail or example the draft doesn't contain. Restore any that drifted, remove any that were added, and record both in the working file. If `humanizer` can't be loaded, save the draft as `reviews/review-<as-of>-draft.md` with the first line `Draft, not humanized: not ready to paste.`, write the working file, then stop and report the missing skill as a blocker. Never humanize by hand instead.
10. **Requirements review.** Start the `evaluator` reviewer agent with your tool's subagent tool (it is an agent, not a skill). Hand it the humanized text, the goals from `goals.md`, the assigned entries, and this skill's requirements for the text: the narrative guidance in step 8, the fact rules in steps 8 and 9, the Audiences table and the `review-<as-of>.md` contract. Ask it to check each answer against those requirements and the entries. Fix every finding the entries support. A finding that needs a fact the entries don't hold becomes a question for step 13; never fill it in. On a FAIL, fix and resubmit; after a second FAIL, go on and list the open findings in the working file. If no `evaluator` agent is available, check the text against the same list yourself and record it in the working file as a self-check.
11. **Audience review.** For each set, find the person skills (`colleague-<name>`, made by `distilly`) of the people in that set's "Read by" column, matching the role in each skill's description. When more than one skill could fit a role, or you can't tell, ask the user which person reads that set before loading any. Load each matching skill and ask it, as that reader, how each answer lands: what is unclear, what matters most to them, what they would ask. Revise for clarity, order and emphasis using only facts already in the entries; a gap the reader points out becomes a question for step 13. When no matching person skill is installed, skip this step for that set and say so in the working file.
    After steps 10 and 11, run step 9 again (humanizer, then the fact check against the draft) on any answer that changed.
12. **Write the working file** and **the intake handoff** (contracts below).
13. **Ask, in one message:** the unconfirmed inferred metrics as one list ("confirm, reword or drop"), "File these with career-intake now?", and at most two other questions that change the text. Never ask for proof, sources or measurements. When the user confirms metrics, add them to the paste-ready text and re-run step 9's fact check. On yes to the handoff, load `career-intake` and file the handoff's items.
14. **Clean up.** Once the user's answers are applied, delete the files this run made that are no longer needed: the `-draft.md` file once a humanized review exists, and any scratch copies, prompts or reviewer outputs saved along the way. Keep `review-<as-of>.md`, the working file and the handoff. Never delete a file an earlier run wrote. Name each deleted file in your final message.

## Output contracts

All in `performance/<cycle>/reviews/`. A run never overwrites files an earlier run wrote: when `review-<as-of>.md` already exists, this run's three files take a suffix (`review-<as-of>-2.md`, `review-<as-of>-2-working.md`, `intake-handoff-<as-of>-2.md`, then `-3`). Within one run, step 13's confirmations update that run's own files.

**`review-<as-of>.md`** (paste-ready), in this order:

```markdown
# <cycle> review, as of <as-of>

## Performance (AVP / CISO)

### <goal name>
<story>
Above and beyond: <only when an assigned item has above_and_beyond: true>

### Above and beyond
<the strongest above-and-beyond work for this audience>

## Promotion (CIO and above)

### <goal name>
<story>
Above and beyond: <only when real>

### Above and beyond
<summary>
```

No other sections: no summary, no "additional contributions", no next-cycle goals, no brackets or placeholders. A set with no above-and-beyond work leaves out its `### Above and beyond` summary, and the working file says so.

**`review-<as-of>-working.md`**, sections in this order: Counts (helper output, as-of, range) · Inferred metrics (metric, computation, entries, status) · Scores (per set) · Assignments (per set: goal, entries, why, exception reason) · Holding area (entry, displaced from, use elsewhere or drop) · Overlaps · Correlations · Progress and gaps (per goal, with suggestions before `cycle_end`) · Fact check (what the humanizer changed, what was restored and what it added that was removed) · Reviews (the evaluator's verdict and findings, or the self-check; each audience reader consulted, or why none was; and what changed because of each).

**`intake-handoff-<as-of>.md`:** the major accomplishments (the top-scoring items across both sets), each in the workspace's `templates/accomplishment.md` format with a `Source entries:` line linking the entries. Facts from entries only. `[reported]` numbers become `[estimate]`, because intake tags only `[verified]` (a filed document shows it) and `[estimate]`.

## Scope

Writes only in `performance/<cycle>/reviews/`, and deletes only the files step 14 names. Never edits entries, `goals.md`, `people/`, `projects/`, `profile/` or `accomplishments/`; career records change only through `career-intake` after the user says yes to the handoff.

## Common mistakes

| Mistake | Instead |
|---|---|
| Putting every accomplishment in, or an "Additional contributions" section | Strongest per goal; the rest stays in the working file |
| Promotion work in the performance answers, or the reverse | Each set from its own assignments, framed for its audience |
| No above-and-beyond lines or summary | Per-goal line when real, plus one summary per set |
| A computed trend or coverage figure in paste-ready text before the user confirms it | Working file, `unconfirmed`, ask |
| Never offering attendance or coverage as an accomplishment | Always compute it and offer it |
| Writing wins into `accomplishments/` or editing `projects/` directly | The handoff file, then ask; intake files on yes |
| `[reported]` tags in the handoff | Map to `[estimate]` |
| Humanizer missing, so "I wrote it plainly myself instead" | Draft file, working file, stop, report the blocker |
| Humanizing, then pasting without checking numbers and names | Fact-check against the draft and restore |
| Adding a detail because the evaluator or an audience reader asked for it | Only facts in the entries; the rest becomes a question |
| Guessing which colleague skill is the AVP or CIO | Match the role in the skill's description, or ask |
| Leaving the draft and scratch files behind, or deleting an earlier run's files | Step 14 deletes only this run's leftovers |
| Addressing the promotion request to the manager, or writing a letter | Form answers for the CIO, no addressee |
| `[target title]`, `[Add when ...]` or next-cycle goal ideas in paste-ready text | Gaps and suggestions go in the working file |
| Asking for pre-change measurements, dashboards or other proof | Use what the entries say |
| Mentioning entries dated after the as-of date | Leave them out |
| Scoring and writing every file, then asking about a set with no goals, or inventing categories for it | Ask before scoring; if the user goes on without goals, skip that set |
| A year-end review run after the cycle ended picks the new, empty cycle | Most recently ended cycle, as of its `cycle_end`, confirmed with the user |
