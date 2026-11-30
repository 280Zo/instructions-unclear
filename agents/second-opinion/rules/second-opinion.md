---
root: true
targets: ["*"]
description: "When to bring in the second-opinion, metacognitive and evaluator reviewers, and what to hand them"
---

# Second opinion

Bring in an outside reviewer when one of these happens. Use your tool's native subagent or agent tool, and launch each reviewer yourself as a sibling subagent; do not ask one reviewer to start another.

| Situation | Reviewer |
|---|---|
| The session is stalled, looping or off-track: the same fix tried twice, a check that keeps failing, or work drifting from what was asked | `second-opinion` |
| The user shows frustration or confusion, curses, repeats a correction, or the scope is drifting | `second-opinion` |
| You are about to commit to a strategy for a high-stakes, multi-step task | `metacognitive` |
| You are about to deliver critical code, research or a deliverable as finished | `evaluator`; deliver only after it returns PASS |

Before delegating, tell the user in one line what you are doing and why. If they say skip, continue without it. Trigger at most once per stall; if the same problem returns after you applied a reviewer's fix, stop and ask the user how to proceed instead of calling the reviewer again.

Give the reviewer a handoff packet, not your summary:

1. The user's messages, quoted verbatim, including every correction.
2. What you tried, with the actual errors or tool output.
3. Every claim you made that something is done, fixed, tested or passing.
4. The paths of the files involved, so the reviewer reads them itself.

Then apply what the reviewer prescribes, asking the user first when it changes direction or needs an approval your rules require. Report the reviewer's verdict to the user, including anything it says you got wrong.

If your tool cannot start these reviewers, or delegation is denied, run the same review on yourself: compare the verbatim messages with what you did, check each claim against its evidence, and name where you drifted. Label the result a self-check, not an outside review, and suggest the user switch to the `second-opinion` agent if their tool allows it.
