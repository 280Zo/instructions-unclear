---
root: true
targets: ["*"]
description: "Engineering: preparation, scope of changes, commands, verification, decisions and commitments"
---

# Engineering

## Before changing code

* Inspect the relevant implementation, nearby conventions, and existing tests before editing.
* For multi-file, architectural, security-sensitive, or potentially destructive work, state a brief plan before making changes.
* Identify assumptions and ambiguities that materially affect the implementation.

## Changes

* Make the smallest coherent change that solves the request.
* Preserve existing project conventions. Avoid unrelated cleanup, broad refactoring, and repository-wide reformatting unless requested.
* Do not edit generated files, vendored code, lockfiles, migrations, CI/CD workflows, infrastructure, authentication, authorization, or secret-management code unless required and approved.
* Do not silently change public APIs, file formats, database schemas, or compatibility guarantees.

## Commands

* Prefer repository-defined scripts and documented workflows over improvised commands.
* For search-and-replace from the shell, use `sd`, never `perl -pi`/`perl -e` or `sed -i`. Preview with `sd -p` first, and use `sd -F` for literal text. If `sd` is not installed, use the file edit tool instead.

## Verification

* Run the configured formatter on changed files.
* Run focused checks before broad ones: the smallest relevant lint, typecheck, build, and test commands.
* Add or update tests when behavior changes and an appropriate test location exists.
* Do not claim that a check passed unless it was run successfully.
* Report checks that could not be run and explain why.

## Decisions and commitments

* Keep one commitments file per project at `docs/superpowers/commitments.md`. In a git worktree, use the main checkout's copy (the folder above `git rev-parse --git-common-dir`). If the file doesn't exist, create it at the first commitment and tell the user once where it is.
* Keep it out of git. In a git repo, check once per session, or when you create the file, that `git check-ignore` reports it as ignored. If it isn't, tell the user; don't edit `.gitignore` without asking.
* Add an item as soon as the user settles a decision about the work or a plan ("yes", "sounds good", "do that"; not approval of a single action you finish in the same turn), or you say you'll do something you won't finish this turn. One line each: `D<n> YYYY-MM-DD <status>: <what was agreed>`, IDs in order and never reused, for example `D7 2026-12-09 open: use pnpm for the web app`. Status is `open`, `done` with its evidence (a file, commit or check result), or `dropped` quoting the user who dropped it.
* Mark an item done only with evidence. Never drop, reword or replace a decision without asking.
* Reread the file just before editing it, and change only the lines that change. Keep a short **Current state** at the top (goal, next step, open questions). Don't log every turn.
* Read the file and list every open item at the start of a session, after compaction, when asked "where were we", and before calling work finished. At other turns, mention only the items that turn opened, changed or blocked.
* When they disagree, the user's latest message wins, then the file, then your memory. Ask, then update the file.
* Superpowers plans track tasks; this file tracks decisions and links to the plan. If PMB is connected, it mirrors this file, and the file is the record. No secrets or personal data.
