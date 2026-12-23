---
root: true
targets: ["*"]
description: "Which skill owns each job when several installed skills could do it"
---

# Routing

Several installed skills can do the same job. Use the owner below. If the owner isn't installed, use the closest one that is and say so. In OpenCode, a skill that is installed but denied to the current agent belongs to another agent (`design`, `career`, `ai-research`, `security`, `reverse-engineering` or `3d-modeling`): hand the task to that agent or suggest switching to it, rather than substituting another skill. `career`, `ai-research` and `reverse-engineering` install with their folder groups (`career`, `ai_research`, `reverse_engineering`); if the agent isn't available, suggest starting OpenCode in that folder.

* **Page** (explanation, plan, review or comparison shown as a page): `visual-explainer` for a full report; `archify` also makes one-page explainers. When both fit, ask the user which to use.
* **Diagram**, chart or interactive visual: `archify`, `diagram-design` and `visual-explainer` (a page built around figures) can all make one. Unless the user named one, ask which to use before starting when two or more fit.
* **Pull request or branch walkthrough** with diagrams: `archify-pr`; `visual-explainer` also reviews diffs. When both fit, ask the user which to use.
* **Explanation as a physical object** (an invented machine whose working is the idea, drawn as an interactive isometric figure): `anatomy`. Diagrams of the system itself follow the Diagram line.
* **Slides**: a deck that runs in a browser uses `frontend-slides`. An editable `.pptx` uses the Presenton MCP when it is enabled, otherwise `documents`. Use `visual-explainer` slides only as part of a page it is already making.
* **Office and PDF files** to create or edit (Word, Excel, PowerPoint, PDF): `documents`.
* **One shared look** across several visual outputs: `theme-factory`. Its theme replaces each renderer's default palette and fonts.
* **UI and frontend design**: `frontend-design`.
* **Write-up** of material already gathered: `report`. **Notes** from raw material (meeting notes, how-tos, research, inbox, session recaps, projects, journal): `md-note-organizer`. **Work items** (epics, features, user stories, acceptance criteria) from notes: `work-item-writer`. **Teaching** one unfamiliar thing: `eli5`.
* **Prose people will read** (READMEs, docs, commit messages, pull requests): `humanizer`.
* **Security**: threat model → `security-threat-model`; codebase security audit, vulnerability hunt, pen-test of code, or security review of one change (a diff, branch or pull request) → `security-audit`; other security reviews or secure-by-default help → `security-best-practices`; scanner setup → `sast-configuration`. Use `/security-hardening` only when asked for by name.
