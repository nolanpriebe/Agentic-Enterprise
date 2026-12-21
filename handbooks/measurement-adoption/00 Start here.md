# Measurement & Adoption

This handbook helps team leads, engineers and people introducing agents at work decide which tasks to delegate next. Trace what an agent does on a laptop or shared system to the result people receive. Count everyone’s time, including review and repairs. Use that evidence to decide when to offer help more widely, keep a decision with a person or drop an extra step.

Start with one recurring task. Follow a recent case with the person who handled it. Ask the next person what they had to check or redo. Find the record that would show a mistake later. With no history, follow the next few ordinary cases before changing the process.

At a returns desk, senior staff pick 20 requests for which clerks can ask an agent to draft instructions. The median wait for a draft falls by half. Clerks reply within 24 hours on 18 of those requests, compared with 16 of 20 handled as usual. Within a week, three returns in the first group need corrected instructions. Check what went wrong, then [compare similar orders arriving on the same shift](04%20Measuring%20productivity%20and%20quality.md#decide-how-much-the-comparison-can-explain) before attributing the difference to the tool.

The book follows that desk and a software group replacing the serialization library that turns values into messages for 100 existing services. The worked examples are fictional. The [studies](../../research/README.md#evidence-about-scale) suggest what to check.

## Chapters

Follow the links before each audit to keep reading. Choose audits by chapter number. Each has a permanent ID. Chapter 3 (MEA-01) asks who used agent help. Its tests begin at MEA-01.A. Chapters 5 and 6 ask how much that help costs per request and whether another team should adopt it.

| Chapter | Question | Audit |
| --- | --- | --- |
| [1. Finding work worth delegating](01%20Finding%20work%20worth%20delegating.md) | Which task should an agent try first and who can check it? | [MEA-05](01%20Finding%20work%20worth%20delegating.md#audit) |
| [2. Establishing a baseline](02%20Establishing%20a%20baseline.md) | What do teams deliver today and how much time does it take? | [MEA-06](02%20Establishing%20a%20baseline.md#audit) |
| [3. Understanding adoption](03%20Understanding%20adoption.md) | Who used help again, who declined and why? | [MEA-01](03%20Understanding%20adoption.md#audit) |
| [4. Measuring productivity and quality](04%20Measuring%20productivity%20and%20quality.md) | Did the work hold up and what explains the change? | [MEA-02](04%20Measuring%20productivity%20and%20quality.md#audit) |
| [5. The economics of agent work](05%20The%20economics%20of%20agent%20work.md) | Would a second agent clear the backlog? | [MEA-03](05%20The%20economics%20of%20agent%20work.md#audit) |
| [6. Scaling across the organization](06%20Scaling%20across%20the%20organization.md) | Will a second team see the same result? | [MEA-07](06%20Scaling%20across%20the%20organization.md#audit) |
| [7. Reporting impact and directing investment](07%20Reporting%20impact%20and%20directing%20investment.md) | What should we fund, expand or stop? | [MEA-04](07%20Reporting%20impact%20and%20directing%20investment.md#audit) |

## Connect the records as work spreads

| Question | Where to look | What to carry forward |
| --- | --- | --- |
| What work could receive help? | Intake queue or dated service list | Original ID, team, work type, eligibility and offer |
| What did people delegate? | Local task note, shared or scheduled job history | Original ID on each attempt, version used, step attempted and work people took back |
| What left the team? | Sent reply or deployed revision | Exact result and time, including cases still waiting at the deadline |
| What happened next? | Receiving team's checks, corrections and rollbacks | Failures and repair effort linked to the original, plus the last date observed |

Keep each system’s existing IDs. In the migration, the job history links task `ser-mig-billing-ledger` to two attempts. The second attempt (`job-57`) opened draft 418 in the service repository. The code host links that draft to merged revision `a94c21e`. Deployment records link the revision to release `2026.05.14-3` and its rollback. Count one service attempted and retain both worker attempts. A dated list of these links is enough when the tools cannot follow them directly.

For the same migration, **Engineering** explains how to test the messages in “Making correctness observable”. **Agent Platforms** traces a release to the attempt and explains how to stop further work in “Observability and operational control”. Here, those records tell you which upgrades held and what each one cost.

When teams repeatedly reconcile the same exports, share the rule for matching IDs and counting results. Check a handoff, a failure and a case with no agent after each change to the rule. Agree which team counts each shared outcome and include everyone’s effort. Teams can share dated counts without exporting messages or ranking employees. Retire a special log when an existing record answers the same question.

## Check a claim with an agent

Give the agent this book, the matching skill, a decision, the teams and dates in scope, and authorized read access or exports. With no existing claim, ask where a first trial would help.

> Use the [Measurement & Adoption audit skill](../../.agents/skills/audit-measurement-adoption/SKILL.md) to assess where we could delegate more work. Keep the target read-only. Find workloads inside and outside the pilot. Rebuild the comparisons and show the evidence for each judgment. Identify what to keep, what to change first and which missing result could reverse the decision. Propose a test with an owner and a stopping condition. Do not run it.

Check the inventory against the teams that receive the work. A complete list of audit IDs can still miss a queue. A sample supports conclusions about the cases it covers.

[Version 1.0.0 changes the assessment format](CHANGES.md). Check old reports with their original tools and reassess the new procedures before comparing coverage.
