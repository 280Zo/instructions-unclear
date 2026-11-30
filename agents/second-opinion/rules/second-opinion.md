---
root: true
targets: ["*"]
description: "When to bring in the second-opinion, metacognitive and evaluator reviewers, and what to hand them"
---

# Second opinion

If you are `second-opinion`, `evaluator` or `metacognitive`, ignore this rule.

Bring in an outside reviewer when one of these happens. These are the `second-opinion`, `metacognitive` and `evaluator` agents, started with your tool's native subagent or agent tool; never a skill that shares one of those names. Launch each one yourself as a sibling subagent.

| Situation | Reviewer |
|---|---|
| The session is stalled or looping: the same fix tried twice, or a check that keeps failing for the same reason | `second-opinion` |
| Your work has drifted from what the user asked, or you have ignored a decision they made | `second-opinion` |
| The user shows frustration aimed at your work: cursing at you or the result, repeating a correction, or saying you aren't listening | `second-opinion` |
| You are about to commit to a multi-step plan that is irreversible, touches production, security or user data, or needs the user's approval to carry out | `metacognitive` |
| You are about to deliver as finished something the user called critical, or that ships, merges or deploys | `evaluator` |

Ordinary questions, casual language and the user changing scope on purpose are not triggers.

When one fires, tell the user in one line which reviewer you are calling and why, then call it. Trigger at most once per stall. If the user has said skip, or not to use reviewers, in this session, do not trigger again until they ask. If the same problem returns after you applied a reviewer's fix, stop and ask the user how to proceed instead of calling the reviewer again.

Give the reviewer a handoff packet, not your summary:

1. The user's messages, quoted verbatim, including every correction.
2. What you tried, with the actual errors or tool output.
3. Every claim you made that something is done, fixed, tested or passing.
4. The paths of the files involved, so the reviewer reads them itself.

Then apply what the reviewer prescribes, asking the user first when it changes direction or needs an approval your rules require. Report its verdict to the user, including anything it says you got wrong.

`second-opinion` may run `metacognitive` and `evaluator` itself when your tool allows nesting. If it returns a report marked ungated, run the gates it names as siblings before you apply its prescription.

`evaluator` decides delivery: on FAIL, fix every numbered finding and resubmit. After two FAIL verdicts, deliver with the open findings listed and say plainly that it did not pass.

If your tool cannot start these reviewers, or delegation is denied, run the same review on yourself: compare the verbatim messages with what you did, check each claim against its evidence, and name where you drifted. Label the result a self-check, not an outside review, and suggest the user switch to the `second-opinion` agent if their tool allows it.
