# Start here

A customer earns exactly 100 points. Checkout gives them free delivery. The weekly email tells them to earn one more point. Two teams wrote the same rule in different places. Both teams have passing tests.

An agent can fix the email in minutes. Next month the threshold changes and the two paths drift again. What would let you hand off the next change with confidence?

Use **Engineering** to trace the disagreement through the code and verify the fix. If an agent authorized only to open drafts can also merge them, use **Agent Platforms** to find out why. To test a claim that agents helped teams deliver fixes sooner, use **Measurement & Adoption**.

## What changes for the team

**Give the decision a home.** Put eligibility in the delivery feature’s folder. Checkout and the email job both ask it the same question. A new engineer or agent can find the rule and everyone who relies on it.

**Make success observable.** Ask the agent to reproduce the disagreement, then show both paths at 99, 100 and 101 points. A reviewer can tell whether the fix worked without reconstructing the conversation. Make that check part of the next change.

**Delegate one more decision at a time.** Start with a draft. Let the agent run checks once you have seen them catch a wrong answer. Keep release authority with whoever owns it. When a check fails, the agent needs to know whether to repair, pause or ask.

**Measure the work you got back.** Compare accepted changes, escaped errors and minutes of human review. If one tool can replace three steps, replay the old failure before removing them. Keep the smallest process that still earns the team’s trust.

For a first rollout, pick one recurring task that someone still checks by hand. Read [Principles](01%20Principles.md), [Runtime verification](04%20Runtime%20verification.md) and [Direct the work](08%20Direct%20the%20work.md). Use the remaining chapters when that task exposes a problem.

[Start a new codebase](#start-a-new-codebase) · [Clean up an existing codebase](#clean-up-an-existing-codebase)

## Give this handbook to an agent

Unpack the handbook separately from the project and point the agent at both folders. For a question about code layout, that may be enough. To find out why customers still get the wrong email, let the agent follow the fix from the original report to the version the email job actually ran. Both tests could have passed before someone rolled back the release.

Give the agent read-only access to the relevant records or share an export. Start with this request.

> Use the [engineering audit skill](../../.agents/skills/audit-engineering/SKILL.md) for a full read-only audit of this repository. Cover all ten chapters and every active mechanism. Include the feature folders. Show the three changes that would help most, what to leave alone and what you could not verify. Keep full coverage behind that summary.

To divide the work, add “Use one independent reviewer per chapter and combine the findings.” A single agent can follow the same plan. Limit a focused review by naming a chapter or ID.

When you want changes, give a separate instruction.

> Implement the confirmed gaps within the agreed scope. Follow our review policy. Group fixes that share a cause, prove each fix and prepare a pull or merge request for each independently reversible change. Leave publication and merge to the authorized owner unless I grant those actions.

The chapter examples teach the reasoning. Each chapter ends with its audit check. Reference A supplies detailed tests. A team can adopt stricter rules. Its permission limits and required approvals always apply.

## Choose a starting point

### Start a new codebase

1. Before the first feature, define module boundaries, feature folders and ownership (chapters 1–2).
2. Enforce the [day-one checks in Reference A](11%20Reference%20A%20-%20Mechanism%20catalogue.md#a-new-codebase) with empty baselines. Run checks from the base branch so agents cannot change how CI judges their work (chapter 3).
3. As soon as the product runs, have the agent demonstrate each change in it (chapter 4). Read chapter 7 before the first large feature.

### Clean up an existing codebase

1. Keep effective checks in place. Where safeguards are weak, start with [the first five checks in Reference A](11%20Reference%20A%20-%20Mechanism%20catalogue.md#the-first-five-on-an-existing-codebase). Observe each new check, correct false alarms, then record existing violations and block new ones before moving code.
2. Have the agent run the product and capture current behavior in tests at the interfaces (chapters 4–5).
3. Restructure one change at a time. Verify that each preserves behavior (chapter 2).

### Introduce agents to a team with established rules

1. Identify rules that rely on documentation or review alone. Enforce them through structure, types or static checks wherever possible (chapters 1, 3 and 9).
2. Restrict the agent’s credentials. Protect guard files from unauthorized edits. Only a human owner may approve and merge guard changes (chapters 3, 6 and 10).
3. Begin at stage 1 with one agent. Have it run the product and show what happened. Verify every change yourself before merge (chapter 4).

### Run agents unattended

1. Confirm that you trust local verification at stage 2 (chapters 1 and 4).
2. Run one cycle manually with the four-part written contract and a decision log. Turn recurring failures into tools, skills or checks (chapters 8 and 10).
3. Trigger only triage at first. Allow drafts only. Keep human review before merge until stage 4, when every merge condition in chapter 6 must still hold.

See chapter 1 for the four stages of supervision. Reference A explains the numbered checks and skills (M1 to M40).

## Find a chapter or reference

| Section | Question |
|---|---|
| [1. Principles](01%20Principles.md) | Where should I enforce a rule? When can I give agents more autonomy? |
| [2. Structure the codebase](02%20Structure%20the%20codebase.md) | Which module should own this code or state? |
| [3. Guardrails and corrections](03%20Guardrails%20and%20corrections.md) | How do I prevent a mistake from recurring? |
| [4. Runtime verification](04%20Runtime%20verification.md) | What should the agent run and show me? |
| [5. Tests, formal checks and measurement](05%20Tests,%20formal%20checks%20and%20measurement.md) | Which tests matter? Can I trust this measurement? |
| [6. Review and merge](06%20Review%20and%20merge.md) | What evidence do I need? Who may merge? |
| [7. Design and plan](07%20Design%20and%20plan.md) | How much design does this change need? |
| [8. Direct the work](08%20Direct%20the%20work.md) | How do I assign, debug or hand off work? |
| [9. Rules and skills](09%20Rules%20and%20skills.md) | When should I write a rule or skill? How do I test it? |
| [10. Automation](10%20Automation.md) | What permissions and limits does an unattended run need? |
| [Reference A — Mechanism catalogue](11%20Reference%20A%20-%20Mechanism%20catalogue.md) | How do I build and adopt M1 to M40? |
| [Reference B — Templates and skill drafts](12%20Reference%20B%20-%20Templates%20and%20skill%20drafts.md) | Where are the repository layout, skill drafts, testing guide and glossary? |
| [Reference C — Procedures and checklists](13%20Reference%20C%20-%20Procedures%20and%20checklists.md) | Where are the steps, checklists and worked examples? |
| [Sources and open questions](14%20Sources%20and%20open%20questions.md) | Which assumptions and recommendations still need testing? |

## Five terms used throughout

- **Change** means one reviewable unit of work, such as a pull request.
- **Platform** in this book means the layer that features build on. You can build and test it without the application (chapter 2).
- **Level** identifies where a rule takes effect, from L1 (structure) through L6 (human review).
- **Verdict** records a reviewer’s decision on one commit. The values are pass, fail and inconclusive. Any verdict can carry the “Needs a person” flag.
- **Guard files** include checks, rule data, CI configuration for those checks, baselines, exceptions, review guidance, the agent instruction file and skills. A baseline update made by the check’s own tool that only removes entries or lowers counts follows normal merge rules (M31, M35).
