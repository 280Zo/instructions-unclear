# archify

Two skills from [Archify](https://github.com/tt-a1i/archify). `archify` turns a description, a Mermaid draft or a repository into a checked, interactive diagram saved as one standalone HTML file: architecture, workflow, sequence, data flow, lifecycle, ERD, class, tree, timeline or waterfall. It can also answer a question as a one-page explainer, add a guided story with 1080p video export, and run Code Analysis on a repository (dependency cycles, coupling, hotspots). `archify-pr` explains a branch, diff or pull request with change-marked diagrams. Included in `default` and `work`.

## Install

The [`default`](../../groups/README.md#default) and [`work`](../../groups/README.md#work) groups install both skills into your home folder. To install them alone into a folder, from the repo root:

```bash
mkdir -p ~/AI/archify
npx rulesync@43.17.0 generate --features skills --input-roots skills/archify --output-roots ~/AI/archify
```

Never add `--global` to that folder-scoped command. Install the two skills together: `archify-pr` runs the core skill's CLI from the folder beside it (`../archify/bin/archify.mjs`), or from `ARCHIFY_BIN`.

### What it needs

- Node.js 18 or newer. No `npm install` is needed: the Code Analysis dependencies ship inside the folder, and upstream's `package.json` lists only development dependencies.
- To check the setup, run `node <skills folder>/archify/bin/archify.mjs doctor`. In OpenCode the skills folder is `~/.config/opencode/skills`.

## Use and boundaries

Ask for a diagram ("use archify to diagram a web request through the API, Redis and Postgres"), a page ("answer as one page"), Code Analysis on a repository, or a walkthrough of a branch or pull request. When `archify`, `diagram-design` or `visual-explainer` could each do the job and you haven't named one, the routing rule has the agent ask which to use.

- Each request writes a new folder, `.archify/<type>-<slug>-<timestamp>/`, in the working folder unless you name another location.
- After each finished diagram, `finalize` asks `tt-a1i.github.io` whether a newer release exists and may show a notice. It never installs anything. Set `ARCHIFY_UPDATE_CHECK_DISABLED=1` to turn the check and the notice off.
- By default `archify` answers in chat and may offer an explainer page once per conversation. A line such as `[archify explainer: on-demand]` in your agent's global rules file changes that; the skill writes that line only when you ask it to switch modes. This repo regenerates the global rules file on every run, so add the line to a rule in this repo instead if you want it kept.
- `archify-pr` offers diagrams only while you prepare a pull request with material changes. It posts to a GitHub pull request or GitLab merge request only when you agree, and your rules still require approval for anything externally visible.
- Code Analysis reads a repository's source without running the project and writes its results to an output folder (a temporary one unless `--out` is given). Its interactive mode serves the page from a local web server on a loopback address until you stop it.

## For agents: install, remove and update

To install, use the `default` or `work` group, or the folder command above. Check that Node.js 18 or newer is on `PATH`; don't install it without the user's approval and the package-management skill. To verify, start a new session in the install location, check that `archify` and `archify-pr` are listed, and run `node <skills folder>/archify/bin/archify.mjs doctor`. Don't generate a diagram as a test.

Use one installer per destination. Upstream's own installer (`npx skills add https://archify.si --skill archify --skill archify-pr ...`) writes the same two folders, and for some tools it writes to `~/.agents/skills`, which rulesync also writes for Codex. Don't run it on top of this copy; if it already installed these names, find out which installer owns each copy before deleting anything.

To remove, follow [Removing or replacing a component](../../AGENTS.md#removing-or-replacing-a-component). `delete: false` leaves the `archify` and `archify-pr` skill folders behind; delete them with approval. `.archify/` folders it already wrote are the user's files and stay. If the user keeps `rules/routing`, its Diagram and pull request lines still name these skills, so tell them.

To update, follow [Check for updates](../../AGENTS.md#check-for-updates). Upstream publishes releases, so compare the tag in [Updating and origin](#updating-and-origin) with the latest release and copy both folders from that tag.

## For agents: routing and updates

- Role in [`rules/routing`](../../rules/routing/rules/routing.md): one of three skills on the "**Diagram**, chart or interactive visual" line, with `diagram-design` and `visual-explainer`. On the "**Page**" line `archify`'s one-page explainers share the job with `visual-explainer`, and on the "**Pull request or branch walkthrough**" line `archify-pr` shares it with `visual-explainer`'s diff reviews. Wherever two or more fit and the user hasn't named one, the agent asks which to use.
- Why: upstream's description claims diagrams (owned alone by `diagram-design` before) and one-page explainers (`visual-explainer`'s pages). The user chose to keep all three and decide per request. `visual-explainer` still owns full report pages; prose in a pull request stays with `humanizer`.
- In OpenCode both skills are in the `visual` bundle in [`agents/generate.py`](../../agents/generate.py), so the agents that get `diagram-design` get these too.
- On upstream updates, don't edit the upstream skill text to change routing, and don't add a per-skill routing rule to this folder.
- After a refresh, re-read both `description` fields. If one now claims a job another item owns, or drops one it owned, update `rules/routing`, this section and the neighbors' READMEs in the same change and tell the user.

## Updating and origin

[tt-a1i/archify](https://github.com/tt-a1i/archify), folders `archify/` and `archify-pr/`, tag `v3.3.4`, commit `0bca221f87be336615c56f1e93dcb16a038e5ec7`, copied 2026-12-04. Unchanged, including the bundled Code Analysis dependencies (about 17 MB of the 25 MB total). Upstream documents only the generic Skills CLI as its installer, and its `integrations/` folder covers DeepSeek Harness and Hermes Agent only, so rulesync distributes the same files.

Apache License 2.0, © 2026 tt-a1i (Archify) and © 2025 Cocoon AI; code from before upstream's license change stays available under MIT (`LICENSE-MIT`). `NOTICE` and `THIRD_PARTY_NOTICES.md` are kept in the core skill folder. Full texts in [`THIRD_PARTY_LICENSES.md`](../../THIRD_PARTY_LICENSES.md#tt-a1iarchify). Wrapper written for this repo by 280Zo.
