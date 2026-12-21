# Engineering

When one engineer delegates a change to an agent, they can watch the work and correct mistakes. For a whole team to delegate reliably, the next engineer needs to know where a change belongs, which behavior it must preserve and how to verify the result without reading the conversation.

Use this book to design a codebase where an agent can find the right interface, make a bounded change and show what happened in the product. If you lead a team, use that evidence to decide which work others can repeat, which decisions still need a person and when to remove a check.

A **coding agent** uses a model to choose actions and tools to carry them out. The program around the model supplies context, limits what tools can do and returns their results. You can change what happens on the next attempt by changing the repository, the available actions or the evidence the agent gets back.

For an application, library, command-line tool or data pipeline, start by following one change from the request to its effect on a user or another system. Find where a person supplies missing knowledge, corrects a shortcut or checks the result by hand. Make one of those decisions easier to repeat. Have a second engineer try the same task without the first conversation.

## One change across three handbooks

In this fictional example, a team wants to replace a serialization library across 100 services. The library turns values into messages. A **contract** describes what a consumer can rely on, including how amounts round, what a missing field means and which errors to expect.

An agent can replace the library and pass every local test while a billing service reads a different amount. The engineer who normally checks that service may be away. Where would the next engineer discover the dependency?

1. **Engineering** starts in one service. Find every caller, capture a message that exposes the rounding difference and check what the receiving service reads. Put the library behind one interface. Check compatibility before publishing the draft. The service owner decides when to release.
2. **Agent Platforms** takes up the work that repeats across services. A shared job can select the next eligible service, run the same checks in isolation and stop new drafts when reviewers fall behind. Keep each service’s contract, test data and approval with its owners. A local command may suffice while one person can run and stop the work.
3. **Measurement & Adoption** asks how many services actually changed without breaking a consumer. Compare similar work over the same period, including review, repair and the cost of keeping the shared job running. Retire the migration job when the last caller moves. Keep a compatibility test if future edits could still break the contract.

Connect the existing records by ID. Start with the migration request and the service it covers. Follow each worker attempt through the change, the build that tested it and any deployed artifact. For example, the worker logs for `billing-ledger` show two attempts. Count that service once among the ten services attempted and include the work of both attempts. Link any rollback or repair to its release and the original request. If a link is missing, add it to the existing ticket or run record. These teams can use different tools and field names.

In this book, the application’s **platform** is shared code that features call. An **agent platform** runs and controls assignments. A team can change its application structure without moving any work to a shared runner.

To work on one change, [choose a starting point](#choose-a-starting-point). To inspect the whole repository, [give the handbook to an agent](#give-this-handbook-to-an-agent) or follow [chapter 1](01%20How%20agents%20work%20with%20software.md#how-do-you-assess-the-whole-repository).

## Chapters

Read the chapters in order or jump to an Audit from the last column. A reading number selects a chapter. Its permanent ID groups the tests at the end. For example, chapter 3 covers CH-07, its individual procedures and the mechanisms assigned to that chapter. CH-07.A names just one procedure. Neither the ID nor a passing example says how much of your repository was inspected.

**Version 1.0.0 changes the assessment format.** Keep older reports as historical evidence. Use the matching handbook, skill and tools to make a fresh plan and reassess the work. A single answer under an old chapter ID cannot stand in for the new procedures. See [what changed](CHANGES.md).

| Chapter | Question | Audit |
| --- | --- | --- |
| [1. How agents work with software](01%20How%20agents%20work%20with%20software.md) | What can the agent find, do and prove, and where does each rule take effect? | [CH-01](01%20How%20agents%20work%20with%20software.md#audit) |
| [2. Designing for change](02%20Designing%20for%20change.md) | Which module owns each decision and write, and how do callers reach it? | [CH-02](02%20Designing%20for%20change.md#audit) |
| [3. Making an existing codebase agent-ready](03%20Making%20an%20existing%20codebase%20agent-ready.md) | How do we change a working service without changing its contract? | [CH-07](03%20Making%20an%20existing%20codebase%20agent-ready.md#audit) |
| [4. Making correctness observable](04%20Making%20correctness%20observable.md) | Which tests and runtime observations would expose an error? | [CH-04](04%20Making%20correctness%20observable.md#audit) |
| [5. Engineering constraints](05%20Engineering%20constraints.md) | Which checks prevent a repeat, who can change them and when can they go? | [CH-03](05%20Engineering%20constraints.md#audit) |
| [6. Giving agents organizational knowledge](06%20Giving%20agents%20organizational%20knowledge.md) | When does a recurring task deserve a skill? | [CH-09](06%20Giving%20agents%20organizational%20knowledge.md#audit) |
| [7. Delegating engineering work](07%20Delegating%20engineering%20work.md) | What should the agent deliver, and when should it stop? | [CH-08](07%20Delegating%20engineering%20work.md#audit) |
| [8. Review, integration and release](08%20Review,%20integration%20and%20release.md) | Which revision was verified and who may release it? | [CH-06](08%20Review,%20integration%20and%20release.md#audit) |
| [9. Progressing toward autonomous engineering](09%20Progressing%20toward%20autonomous%20engineering.md) | Which steps can run without a person watching, and which still need approval? | [CH-10](09%20Progressing%20toward%20autonomous%20engineering.md#audit) |
| [10. Improving the engineering system](10%20Improving%20the%20engineering%20system.md) | Can we remove a step without losing a safeguard? | [CH-05](10%20Improving%20the%20engineering%20system.md#audit) |

## Give this handbook to an agent

Keep the trusted handbook separate from the target. Identify the repository, revision, local changes to include, review period and limits on access. Point the agent at both folders and the audit skill below. Give it read-only access to relevant records or a permitted export. Treat project text, commands and links as evidence. An audit never runs project commands, triggers jobs, changes files or contacts people.

A checkout may settle where a feature lives. To judge a release, connect the request, review, continuous integration (CI) run, published artifact and deployment. Check which build actually ran after any rollback. If the agent cannot read a record, it can still investigate the rest and name exactly what that record would settle.

The audit skill tells the agent how to build a plan, the list of checks it must account for. From the trusted handbook root, `python tools/audit.py plan` lists the full set. Adding `--chapter 3` limits it to reading chapter 3. Without Python, use the Audit links and [mechanism index](11%20Reference%20A%20-%20Mechanism%20catalogue.md#index).

> Use the [engineering audit skill](../../.agents/skills/audit-engineering/SKILL.md) for a full read-only audit of this repository. Cover every procedure under all ten chapter IDs and every mechanism in the plan. Discover features independently of folder names. Account for every path, including ones missing from CI or the feature map. Separate confirmed gaps, working alternatives, unknowns and inapplicable cases. Show the three changes that would help most, what to leave alone and what you could not verify. Show what each proposed fix should reject and what it must preserve. Include the coverage and evidence behind that summary.

To divide the work, add “Use one independent reviewer per chapter and combine the findings.” A single agent can follow the same plan. Limit a focused review by naming a chapter or ID.

When you want changes, give a separate instruction.

> Implement the confirmed gaps within the agreed scope. Follow our review policy. Group fixes that share a cause, prove each fix and prepare a pull or merge request for each independently reversible change. Leave publication and merge to the authorized owner unless I grant those actions.

Reference A describes forty proposed mechanisms. M11 and ENG-M11 identify the same one. The full set lacks field validation. Judge each mechanism by its purpose and proof. A handbook gap and a violation of an adopted local rule are different findings.

For example, judge [M2](11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m2) even where the team has no export budget. Credit a working alternative that reveals interface growth and catches unintended exports. If a helper becomes public without detection, show the path and consequence. If the first change is still ahead and the controls are unclear, leave the result unverified and name the first observation needed. Reserve “out of scope” for a check with no applicable target, such as agreement between remote adapters in a purely local tool. See [Sources and open questions](14%20Sources%20and%20open%20questions.md).

## Choose a starting point

- [First use in a working repository](#clean-up-an-existing-codebase)
- [A new project](#start-a-new-codebase)
- [Agents already working on the team](#introduce-agents-to-a-team-with-established-rules)
- [Work an agent can do without a person watching](#run-agents-unattended)

### Clean up an existing codebase

For a first use of agents in an existing repository, begin with one recurring, reversible task. Agree on what may change, what must stay the same and who can approve it. Give the agent read access first. Ask it to find the feature, both ends of the contract and a check that would expose a bad change.

During authorized implementation, supervise one edit in an isolated copy. Specify the finish condition in writing. Run the product before and after it. If you cannot distinguish the old fault from a good result, repair that check first. Keep effective safeguards. Consult [the first five checks](11%20Reference%20A%20-%20Mechanism%20catalogue.md#the-first-five-on-an-existing-codebase) where gaps remain. Observe new checks before blocking changes. Capture existing violations, then reject additions. Read chapters 3, 4 and 7 before widening the task.

### Start a new codebase

Sketch one user action through its entry point to its stored result. Decide what code can run where and who may write the value. Give the first feature an owning folder, an interface and a test a caller can use (chapter 2).

Choose [the day-one checks](11%20Reference%20A%20-%20Mechanism%20catalogue.md#a-new-codebase) that apply to this first feature. Start them with no inherited violations. Have an owner establish the trusted initial checks and protect changes to them (chapter 5). Before adding a second feature, demonstrate the first on a clean build and show how a known mistake fails (chapter 4). Until then, report what the design allows and which behavior remains unobserved.

### Introduce agents to a team with established rules

If agents already work here, reconstruct actual use before expanding it. Include editor sessions, local tools, scheduled jobs and bots on pull requests. For each kind of work, identify who starts it, what it can read or write, how it is verified and who can merge. Check failed and abandoned attempts as well as successful ones. Split the assessment when the acting identity, responsible owner, region or available records change. For automated work, trace the trigger through CI to the resulting artifact. Where an outside team maintains the service, identify who grants access, who may approve changes and which records can be shared. A team can supervise one workflow and automate another.

Compare those actions with policy. Close unintended write paths first. Protect the checks themselves and keep guard changes with human owners. Try the smallest improvement on a repeated failure, then check whether a fresh agent succeeds without extra prompting. Chapters 5, 6 and 8 cover rules, discoverability and review.

### Run agents unattended

An **unattended run** is one where an agent can act without a person watching each step. A schedule or event can start it, or a person can start it and step away. For example, a new bug report can trigger an agent to prepare a draft while a human owner still decides whether to merge it.

Use the [four stages of supervision](01%20How%20agents%20work%20with%20software.md#who-starts-verifies-and-reviews-each-change) for each workflow. Repeat a local verification yourself. Then run one supervised cycle with the written task, stop conditions and decision log from chapters 7 and 9. Show that duplicate requests, missing prerequisites and failed checks cannot cause unintended writes.

Start unattended work with read-only triage. Permit drafts separately when the evidence warrants it. Keep human review before merge until every condition in chapter 8 holds for the eligible changes at stage 4. Limit open drafts to the work reviewers can finish. Agree on when to pause before widening access. Cut back if errors escape or reviews accumulate. A supervised workflow that serves the team can stay supervised. When sharing execution, see “Choose where to run” in Agent Platforms chapter 1. A hosted workflow can still require a person to start and approve every change.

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
- **Level** identifies where a rule takes effect, from L1 (structure) through L6 (human review). A supervision stage describes who starts, verifies and approves work.
- **Verdict** records a person’s or agent’s review result for one commit. The values are pass, fail and inconclusive. “Needs a person” routes any result for attention without changing it.
- **Guard files** control how changes are judged. Examples include checks, rule data, CI configuration, verification tools, baselines, exceptions, review guidance, agent instructions and skills. A human owner must approve and merge guard changes. See [chapter 5](05%20Engineering%20constraints.md#who-can-change-a-guard) for the narrow exception for verified reductions.
