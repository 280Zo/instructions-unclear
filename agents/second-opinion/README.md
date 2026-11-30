# second-opinion

Three agents and a trigger rule that act as a circuit breaker for the main agent.

- **`second-opinion`**: an outside reviewer for stalled, looping or off-track sessions and for frustration or scope drift. It diagnoses what went wrong from your verbatim messages, the evidence and the files, and prescribes the next step. The working agent calls it and applies the fix; you can also select it with `/agents`. It never edits anything.
- **`evaluator`**: a subagent that checks an answer for correctness, evidence, completeness and concision before it's delivered.
- **`metacognitive`**: a subagent that checks the reasoning stays on the question and doesn't go down rabbit holes.

## Install

Agents are added alongside what you already have, so this folder can be installed on its own. From the repo root:

```bash
npx rulesync@43.12.0 generate --global --targets opencode,claudecode --features subagents --input-roots agents/second-opinion
```

Swap `--targets` for your tools. That command installs only the agents, not the trigger rule, because rulesync would replace your whole rules file. The `default` and `work` groups include the rule ([`rules/second-opinion.md`](rules/second-opinion.md)) in the rules file they generate. To keep it in your regular install, add `agents/second-opinion` to `inputRoots` in your `rulesync.local.jsonc`.

If you've installed the [Trail of Bits](../../skills/trailofbits/) `second-opinion` plugin (a different tool that sends code to Codex or Gemini for review), leave that tool out of `--targets`.

These agents are maintained in their own repo, [280Zo/second-opinion](https://github.com/280Zo/second-opinion), which installs them without the rest of this collection.

In OpenCode, `second-opinion` loads only the Superpowers, `package-management`, `search`, `exa-agent`, `opencode` and user-invoked skills, uses only the Exa and PMB servers, and delegates only to `evaluator`, `metacognitive`, `general` and `explore`. [`agents/generate.py`](../generate.py) generates those rules after the edit and shell rules; see [its update steps](../README.md#update) to change them.

## Use

- The rule triggers it: on stalls, loops, drift or frustration with its work the working agent calls `second-opinion`, before an irreversible or approval-gated plan `metacognitive`, and before delivering work that ships, merges or deploys `evaluator`. It names each call as it makes it; say "skip" and it stops calling reviewers for the rest of the session. It fires at most once per stall, stops after two evaluator FAILs and reports what's still open, and hands over your messages verbatim with real tool output.
- Ask directly: "get a second opinion on this", "have the evaluator check this", "run the metacognitive check on this plan".
- To start a review yourself in OpenCode, run `/agents`, pick `second-opinion`, ask "what's going wrong here?", then switch back to your working agent to apply the fix.

When it can, `second-opinion` runs a metacognitive check and requires an
evaluator PASS before reporting. If it can't start them, it marks the report
**ungated** and names the gates the working agent should run. All three
reviewers are read-only. The agent keeps the research, uncertainty, tone and
precedence rules alongside the findings table.

Official docs, specifications and project repositories/changelogs come before
forums or posts. Secondary evidence is labeled; model memory alone cannot
verify an external factual claim. Current tool access and approvals still
apply. Some harnesses cannot delegate from custom agents, so the strict review
protocol needs a compatible harness and both reviewers installed.

## Notes

The reviewer was renamed from `course-corrector` to `second-opinion`. Because
rulesync uses `delete: false`, an old live copy may remain after installing the
new name. Review any local customizations and approve its removal separately;
this repo does not remove live agents automatically.

Tool-only settings stay under `opencode:` (`mode`, `permissions`) and `claudecode:` (`tools`) sections, so each tool gets only its own. The reviewer tool list includes `Agent` and `Task` for harness versions that use those names; the prompt uses the native delegation tool instead of assuming a nesting-depth setting.

OpenCode selection and delegation details: [Agents](https://opencode.ai/v2/docs/agents/)
and [TUI](https://opencode.ai/v2/docs/cli/tui/).

## For agents: install, remove and update

Install. The `default` and `work` groups include this
folder (see [`groups/README.md`](../../groups/README.md)). To add it alone, use
the command under [Install](#install) with the user's `--targets`. It installs
three agents and, in group installs, the trigger rule; no skills, commands or
MCP servers, and nothing rulesync doesn't install. The strict review needs a harness that lets custom
agents delegate, with all three agents installed. Before generating for
`claudecode` or `codexcli`, run `claude plugin list` or `codex plugin list`; if
it lists `second-opinion@trailofbits`, leave that target out and tell the user
why. In a group or Everything install, dropping the target would drop every
folder for that tool, so instead run that tool's generation separately with a
`rulesync.local.jsonc` whose `inputRoots` leave out `agents/second-opinion`.
To verify, ask the user to
open a new session and check that `second-opinion`, `evaluator` and
`metacognitive` are available as subagents (in OpenCode, `second-opinion` is
also selectable with `/agents`), and that the generated rules file contains
the "Second opinion" section.

Remove. Take `agents/second-opinion` out of the user's selection and
regenerate, then follow
[Removing or replacing a component](../../AGENTS.md#removing-or-replacing-a-component).
Because of `delete: false`, the `second-opinion`, `evaluator` and
`metacognitive` agent files stay behind in each tool they were installed into;
delete them only with approval. An old `course-corrector` copy may also remain
from before the rename (see [Notes](#notes)); review it for local changes and
remove it only with separate approval. The `local-model` agent suggests these
reviewers, so tell the user if they keep `local-model` installed.

Update. The source is [280Zo/second-opinion](https://github.com/280Zo/second-opinion);
make changes there first. To refresh this copy, follow
[Check for updates](../../AGENTS.md#check-for-updates): compare the commit under
[Origin](#origin) with upstream, then copy the files in `subagents/` and
`rules/` over this folder's. Upstream's `second-opinion.md` ships without the
generated permission block, because it names skills and servers from this
collection, so put the two markers back right after its shell `ask` rule
(`# BEGIN generated by agents/generate.py` and
`# END generated by agents/generate.py`, indented four spaces) and run
`python3 agents/generate.py`, which fills them in and fails if they are missing. Record the new commit under
Origin. `SECOND_OPINION_UPSTREAM=<checkout> python3 -B -m unittest tests.test_second_opinion_upstream`
checks that this copy matches upstream apart from that block.

## Origin

Written by 280Zo, maintained at <https://github.com/280Zo/second-opinion>,
copied from commit `6787f74ee450ba0addac349776941625a26b10d9`. [MIT](../../LICENSE).
