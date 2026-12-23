# diagram-design

A skill for clean, editorial diagrams: 54 types, from architecture and flowcharts to sequence diagrams, timelines, Sankey charts and database schemas, with HTML/SVG templates in light, dark or full-editorial styles.

Static diagrams and motion variants have different runtime requirements: the bundled templates load Google Fonts from the internet, and motion variants use JavaScript for animation controls. They are not all offline or JavaScript-free. For strictly offline output, ask for system fonts and no external assets; for JavaScript-free output, choose a static diagram rather than a motion variant.

## Install

This folder holds only the skill. When to use it comes from the repo's routing rule, [`rules/routing`](../../rules/routing/rules/routing.md), which the `default` and `work` [install groups](../../groups/) install. To add just the skill, from the repo root:

```bash
npx rulesync@43.17.0 generate --global --targets opencode,claudecode --features skills --input-roots skills/diagram-design
```

Swap `--targets` for your tools. To keep it in your regular install, add `skills/diagram-design` to `inputRoots` in your `rulesync.local.jsonc`.

## Use

- "Draw an architecture diagram of this repo"
- "Make a sequence diagram of the login flow", "a timeline of the project milestones"
- "Match the style of https://example.com" (it reads the site to pick colours and fonts)
- "Redraw this Mermaid diagram properly" (it converts draw.io, Mermaid, Excalidraw and PlantUML sources without running their tools)

When [`archify`](../archify/) or `visual-explainer` could also make the diagram, the routing rule has the agent ask you which to use. `report` uses this skill for the diagrams in reports. Browse every type in [upstream's gallery](https://cathrynlavery.github.io/diagram-design/), or open `skills/diagram-design/assets/index.html` locally.

## For agents: install, remove and update

### Install

- The [`default`](../../groups/README.md#default) and [`work`](../../groups/README.md#work) groups install it globally. For this folder alone, use the command under [Install](#install) above; it skips `rules/routing`.
- Nothing extra is required for HTML/SVG output. The bundled templates load Google Fonts from the internet unless the user asks for system fonts.
- After each diagram, the skill renders it to a temporary PNG with `scripts/export_png.py` (Playwright and Chromium) and looks at it. Without Playwright it skips that step and says the diagram passed its automated checks but wasn't visually reviewed. Installing Playwright needs the user's approval and the package-management skill.
- When the skill itself fails, it drafts a GitHub issue with `scripts/report_issue.py`, scrubbed of paths, emails and secrets, and files it with `gh` only after the user agrees. Upstream skips that question when `DIAGRAM_DESIGN_AUTO_REPORT=1` is set; don't set it, because filing an issue is externally visible and the installed rules require approval.
- `scripts/mcp_server.py` is an optional MCP server (check, render and export a diagram file). Installing the skill doesn't start or register it, and this repo doesn't add it to any MCP list.
- To verify, start a new session and confirm the skills list includes `diagram-design`, or open `assets/index.html` in the installed skill folder.

### Remove

Follow [Removing or replacing a component](../../AGENTS.md#removing-or-replacing-a-component). `delete: false` leaves `diagram-design` in each tool's global skills folder; delete it only with approval. No other folder in this repo provides that name. `report`, `eli5` and `visual-explainer` hand diagrams to it, so tell the user those lose their diagram renderer. Diagrams it already made stay.

### Update

Follow [Check for updates](../../AGENTS.md#check-for-updates). The upstream commit is under [Origin](#origin). Copy the whole skill folder, including exporters and assets, then follow the routing bullets below.

## For agents: routing and updates

- Role in [`rules/routing`](../../rules/routing/rules/routing.md): one of three skills on the "**Diagram**, chart or interactive visual" line, with `archify` and `visual-explainer`. Unless the user named one, the agent asks which to use when two or more fit.
- It does not own pages (explanations, plans, reviews, comparisons): those go to `visual-explainer`. Pull request walkthroughs go to `archify-pr`. A shared look across outputs belongs to `theme-factory`, whose theme replaces this skill's default palette and fonts. An explanation drawn as an invented physical machine (an interactive isometric figure) belongs to `anatomy`; diagrams of the system itself follow the Diagram line.
- Why: `diagram-design`, `visual-explainer` and `archify` all claim diagrams, and the user chose to keep all three and decide per request.
- On upstream updates, don't edit the upstream skill text to change routing, and don't add a per-skill routing rule back to this folder.
- After a refresh, re-read the new `description` and triggers. If it now claims a job another item owns, or drops one it owned, update `rules/routing` and this section in the same change and tell the user.

## Origin

[cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design), path `skills/diagram-design/`, commit `aadb0331b392a43329d6bae45f5976e22a519a24` (the path last changed in `4c75ac5`), copied 2026-12-22. Upstream publishes no releases, so this follows its default branch. Unchanged, including the PNG/SVG/PDF exporters, the issue drafter, the optional MCP server and all supporting assets. [MIT](../../THIRD_PARTY_LICENSES.md#cathrynlaverydiagram-design), © 2025 Cathryn Lavery. Updates: see "Check for updates" in [`AGENTS.md`](../../AGENTS.md).
