# Engineering

When one engineer delegates a change to an agent, they can watch the work and correct mistakes. For a whole team to delegate reliably, the next engineer needs to know where a change belongs, which behavior it must preserve and how to verify the result without reading the conversation.

For a first rollout, read chapters 1, 4 and 7. Start with one recurring change in an existing service. Keep the parts that already work. Give the agent a way to run the product, show what changed and stop when it lacks evidence or authority.

## One change across three handbooks

In this fictional example, a team wants to replace a serialization library across 100 services. Downstream consumers must still read the messages and get the same rounding. Agents open drafts. Service owners release them.

**Engineering** follows one change from design to release. **Agent Platforms** shows how to repeat it across services and stop a rollout. **Measurement & Adoption** asks whether the team delivered more once review and repairs are counted.

## Chapters

Use the chapter number to read or run a focused audit. The audit ID stays with its decision when chapters move.

| Chapter | Question | Audit |
| --- | --- | --- |
| [1. How agents work with software](01%20How%20agents%20work%20with%20software.md) | Where can an agent get convincing but incomplete evidence? | [CH-01](01%20How%20agents%20work%20with%20software.md#audit) |
| [2. Designing for change](02%20Designing%20for%20change.md) | Which feature owns this decision? | [CH-02](02%20Designing%20for%20change.md#audit) |
| [3. Making an existing codebase agent-ready](03%20Making%20an%20existing%20codebase%20agent-ready.md) | How do we change a working service without changing its contract? | [CH-07](03%20Making%20an%20existing%20codebase%20agent-ready.md#audit) |
| [4. Making correctness observable](04%20Making%20correctness%20observable.md) | Which tests and runtime observations would expose an error? | [CH-04](04%20Making%20correctness%20observable.md#audit) |
| [5. Engineering constraints](05%20Engineering%20constraints.md) | Where can we prevent the next occurrence? | [CH-03](05%20Engineering%20constraints.md#audit) |
| [6. Giving agents organizational knowledge](06%20Giving%20agents%20organizational%20knowledge.md) | When does a recurring task deserve a skill? | [CH-09](06%20Giving%20agents%20organizational%20knowledge.md#audit) |
| [7. Delegating engineering work](07%20Delegating%20engineering%20work.md) | What should the agent deliver, and when should it stop? | [CH-08](07%20Delegating%20engineering%20work.md#audit) |
| [8. Review, integration and release](08%20Review,%20integration%20and%20release.md) | Which revision was verified and who may release it? | [CH-06](08%20Review,%20integration%20and%20release.md#audit) |
| [9. Progressing toward autonomous engineering](09%20Progressing%20toward%20autonomous%20engineering.md) | What can safely run unattended? | [CH-10](09%20Progressing%20toward%20autonomous%20engineering.md#audit) |
| [10. Improving the engineering system](10%20Improving%20the%20engineering%20system.md) | Can we remove a step without losing a safeguard? | [CH-05](10%20Improving%20the%20engineering%20system.md#audit) |

## Give this handbook to an agent

Unpack the handbook separately from the project and point the agent at both folders. For code layout questions, that may be enough.

For a release, follow the original request through review, CI, the published artifact and deployment. Check which version actually ran after any rollback.

Give the agent read-only access to the relevant records or share an export. Start with this request.

> Use the [engineering audit skill](../../.agents/skills/audit-engineering/SKILL.md) for a full read-only audit of this repository. Cover all ten chapters and every active mechanism. Include the feature folders. Show the three changes that would help most, what to leave alone and what you could not verify. Keep full coverage behind that summary.

To divide the work, add “Use one independent reviewer per chapter and combine the findings.” A single agent can follow the same plan. Limit a focused review by naming a chapter or ID.

When you want changes, give a separate instruction.

> Implement the confirmed gaps within the agreed scope. Follow our review policy. Group fixes that share a cause, prove each fix and prepare a pull or merge request for each independently reversible change. Leave publication and merge to the authorized owner unless I grant those actions.

The chapter examples teach the reasoning. Each chapter ends with its audit check. Reference A supplies detailed tests. A team can adopt stricter rules. Its permission limits and required approvals always apply.

## Choose a starting point

### Start a new codebase

1. Before the first feature, define module boundaries, feature folders and ownership (chapters 1–2).
2. Enforce the [day-one checks in Reference A](11%20Reference%20A%20-%20Mechanism%20catalogue.md#a-new-codebase) with empty baselines. Run checks from the base branch so agents cannot change how CI judges their work (chapter 5).
3. As soon as the product runs, have the agent demonstrate each change in it (chapter 4). Read chapter 3 before the first large feature.

### Clean up an existing codebase

1. Keep effective checks in place. Where safeguards are weak, start with [the first five checks in Reference A](11%20Reference%20A%20-%20Mechanism%20catalogue.md#the-first-five-on-an-existing-codebase). Observe each new check, correct false alarms, then record existing violations and block new ones before moving code.
2. Have the agent run the product and capture current behavior in tests at the interfaces (chapter 4).
3. Restructure one change at a time. Verify that each preserves behavior (chapters 2, 3 and 5).

### Introduce agents to a team with established rules

1. Identify rules that rely on documentation or review alone. Enforce them through structure, types or static checks wherever possible (chapters 1, 5 and 6).
2. Restrict the agent’s credentials. Protect guard files from unauthorized edits. Only a human owner may approve and merge guard changes (chapters 5, 8 and 9).
3. Begin at stage 1 with one agent. Have it run the product and show what happened. Verify every change yourself before merge (chapter 4).

### Run agents unattended

1. Confirm that you trust local verification at stage 2 (chapters 1 and 4).
2. Run one cycle manually with the four-part written contract and a decision log. Turn recurring failures into tools, skills or checks (chapters 7 and 9).
3. Trigger only triage at first. Allow drafts only. Keep human review before merge until stage 4, when every merge condition in chapter 8 must still hold.

See chapter 1 for the four stages of supervision. Reference A explains the numbered checks and skills (M1 to M40).

## Reference

| Section | Question |
| --- | --- |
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
