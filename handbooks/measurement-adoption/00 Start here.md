# Measurement & Adoption

Decide what to delegate, expand, hold or stop. Follow **one work request → attempts → verified change → accepted outcome**. Count each request once. Include every attempt, review and repair in the cost.

Lead with a **transformation roadmap** even for “audit this repo” or a project with no incidents. Show what the team can delegate today and which change would let it go further. With no history, choose a step the owner can check and stop. Follow comparable work on the usual route until the recipient has had time to use it and report a mistake.

At a returns desk, [compare similar orders arriving on the same shift](04%20Measuring%20productivity%20and%20quality.md#decide-how-much-the-comparison-can-explain). For a library migration across 100 services, match the message formats their consumers expect. Both examples are fictional. The [studies](../../research/README.md#evidence-about-scale) suggest what to check.

## Chapters

Choose audits by chapter number. Each chapter has a permanent ID. Chapter 3 (MEA-01) begins with procedure MEA-01.A.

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

From day one, follow every eligible request, including work handled as usual. Use existing records. Add a missing field at its source only if it could change the decision. Use work IDs and team totals. Omit names and message contents.

| Who records it | Where | What to keep |
| --- | --- | --- |
| Queue owner | Intake | Request ID, arrival, team, work type, eligibility, offer and usual route. Keep requests nobody starts. |
| Engineer or job owner | Local or shared task history | Request ID, step, version, result and effort for each attempt, including retries, handoffs and abandoned work. |
| Reviewer | Review record | Revision checked, result, review request and decision times, active minutes and rejections. |
| Release owner | Delivery record | Verified revision, delivery time and release effort. |
| Recipient and repair team | Acceptance and correction records | Use, acceptance time, corrections, rollbacks, repair hours and last date checked, linked to the delivered revision. |
| Budget owner | Bills and time records | Reconcile charges across attempts once, by batch if needed. Include staff effort across teams. |

Keep each system’s IDs. In the migration, task `ser-mig-billing-ledger` took two attempts. The second (`job-57`) opened draft 418. The code host links it to merged revision `a94c21e`, and deployment records link that revision to release `2026.05.14-3` and its rollback. A dated list of these links suffices while it reconciles intake and corrections. Check that the totals include one service and the cost of both attempts.

For this migration, **Engineering** covers testing the messages in “Making correctness observable”. **Agent Platforms** covers tracing and stopping runs in “Observability and operational control”. Here, those records tell you which upgrades held and what each cost.

Compare similar arrivals on the usual and proposed routes with the same deadline and follow-up. Show time to acceptance, unfinished work and corrections to date. For a staffing decision, check which queue limits delivery. Divide each route’s staff hours and fees separately by the number of results that held. With none, report totals only. If hours are missing, sample ordinary cases by work type on both routes and label estimates.

## Check a claim with an agent

Use the [Measurement & Adoption audit skill](../../.agents/skills/audit-measurement-adoption/SKILL.md) with authorized read-only records. Reconcile intake with what recipients see, including manual queues and local jobs outside the pilot. State access and sampling limits.

Group changes once in dependency order. For each, name the capability, evidence, owner, affected records and proof that would justify going further. Keep working alternatives. Use incidents as evidence and leave the trace by ID behind the roadmap.

**Transformation roadmap for a fictional returns desk**

> **Keep split returns with staff.** Median time to first draft fell from 20 minutes to ten. Of 20 requests offered help, 18 got replies within 24 hours. Three of those needed correction within a week, all on split orders. That leaves 15 of 20 against 16 of 20 on the usual route. Staff chose the offers, so the cause remains open.
>
> **Measure effort before expanding.** Single destinations tied at ten of ten. Have clerks link drafting, review and repair minutes to the original request on both routes. The desk lead can extend supervised drafting to similar orders if it lowers hours per timely, uncorrected reply within budget and quality holds. Drop the extra step on a tie. Stop if an omission recurs.

[Version 1.1.0 adds the roadmap](CHANGES.md). Check older reports with their original tools.
