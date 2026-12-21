# Measurement & Adoption

If drafts already wait for review, faster drafting may just lengthen the queue. Follow **one work request → attempts → verified change → accepted outcome**. Count the request once and include every attempt, review and repair in its cost.

In a fictional migration of 100 services, [try a script for uniform calls](01%20Finding%20work%20worth%20delegating.md#choose-simpler-tools-when-they-fit) if it preserves the messages consumers expect. For a custom encoder, first agree on the expected rounding, who can check it and when to stop. The service owner keeps release approval. The [studies](../../research/README.md#evidence-about-scale) suggest what to check.

## Chapters

Open a guide for a worked example or an ID for the audit. Plan by chapter number. Browse by permanent ID with `python tools/audit.py guide MEA-01` for chapter 3 or `python tools/audit.py guide MEA-01.A` for its first procedure.

| Chapter | Guide | Audit |
| --- | --- | --- |
| [1. Finding work worth delegating](01%20Finding%20work%20worth%20delegating.md) | [Choose work for supervised drafting](01%20Finding%20work%20worth%20delegating.md#screen-the-work) | [MEA-05](01%20Finding%20work%20worth%20delegating.md#audit) |
| [2. Establishing a baseline](02%20Establishing%20a%20baseline.md) | [Estimate effort without time records](02%20Establishing%20a%20baseline.md#start-without-history) | [MEA-06](02%20Establishing%20a%20baseline.md#audit) |
| [3. Understanding adoption](03%20Understanding%20adoption.md) | [Explain repeat use and non-use](03%20Understanding%20adoption.md#track-repeat-use-and-legitimate-non-use) | [MEA-01](03%20Understanding%20adoption.md#audit) |
| [4. Measuring productivity and quality](04%20Measuring%20productivity%20and%20quality.md) | [Check timely replies after a week](04%20Measuring%20productivity%20and%20quality.md#compare-the-same-work) | [MEA-02](04%20Measuring%20productivity%20and%20quality.md#audit) |
| [5. The economics of agent work](05%20The%20economics%20of%20agent%20work.md) | [Compare cost per lasting upgrade](05%20The%20economics%20of%20agent%20work.md#price-the-real-alternative) | [MEA-03](05%20The%20economics%20of%20agent%20work.md#audit) |
| [6. Scaling across the organization](06%20Scaling%20across%20the%20organization.md) | [Check review capacity across teams](06%20Scaling%20across%20the%20organization.md#check-whether-both-teams-can-run-at-once) | [MEA-07](06%20Scaling%20across%20the%20organization.md#audit) |
| [7. Reporting impact and directing investment](07%20Reporting%20impact%20and%20directing%20investment.md) | [Explain the migration pause to the board](07%20Reporting%20impact%20and%20directing%20investment.md#example-board-report-for-the-fictional-migration) | [MEA-04](07%20Reporting%20impact%20and%20directing%20investment.md#audit) |

## Connect the records as work spreads

Before rollout, save the opening backlog and assignment rules. Follow all eligible arrivals, including work handled as usual. Reuse existing records. Add a field at its source only if it could change the decision. Use work IDs and team totals. Omit names and message contents.

| Who records it | Where | What to keep |
| --- | --- | --- |
| Queue owner | Intake | Request ID, arrival, team, work type, eligibility, usual route, offer and role responsible for assignment. Keep unstarted work and known reasons for declining help. |
| Engineer or job owner | Local or shared task history | Request ID, step, version, result and effort for each attempt, including retries, handoffs and abandoned work. |
| Reviewer | Review record | Revision checked, result, review request and decision times, active minutes and rejections. |
| Release owner | Delivery record | Verified revision, delivery time and release effort. |
| Recipient and repair team | Acceptance and correction records | Use, acceptance time, corrections, rollbacks, repair hours and last date checked, linked to the delivered revision. |
| Budget owner | Bills and time records | Reconcile charges across attempts once, by batch if needed. Include staff effort across teams. |

Keep each system’s IDs. In the migration, task `ser-mig-billing-ledger` took two attempts. The second (`job-57`) opened draft 418. The code host links it to merged revision `a94c21e`, and deployment records link that revision to release `2026.05.14-3` and its rollback. A dated list suffices if owners can reconcile intake and corrections in both directions. Count one service, two attempts and no lasting upgrade. Include both attempts in the cost.

For this migration, **Engineering** covers testing the messages in “Making correctness observable”. **Agent Platforms** covers tracing and stopping runs in “Observability and operational control”. Here, those records tell you which upgrades held and what each cost.

For staffing, [find where work waits](02%20Establishing%20a%20baseline.md#locate-the-bottleneck). Compare similar arrivals with the same deadline and follow-up. Show time to acceptance, unfinished work and corrections. Divide each route’s staff hours and fees separately by results that held. With none, report totals only. If hours could change the decision, sample missing effort by work type on both routes and label estimates.

In the [migration comparison](05%20The%20economics%20of%20agent%20work.md#price-the-real-alternative), staff used 44 hours for eight lasting upgrades against 66 for eleven in the earlier manual group. At $100 per hour, 5.5 hours plus $50 in fees matched six hours of manual work. Both cost $600 per lasting upgrade. Review took longer per service and [two rollbacks triggered the agreed pause](07%20Reporting%20impact%20and%20directing%20investment.md#example-board-report-for-the-fictional-migration).

## Check a claim with an agent

Use the [Measurement & Adoption audit skill](../../.agents/skills/audit-measurement-adoption/SKILL.md) with authorized read-only records. Reconcile intake with what recipients see, including manual queues and local jobs outside the pilot. State access and sampling limits.

Lead with a **transformation roadmap** even without incidents. Show what to delegate, keep or pause. Order changes by what they enable. Give each owner a local example, a worked section and a way to check the result. Keep individual repairs and inventories in the evidence.

**Transformation roadmap for a fictional returns desk**

> **Keep clerks in charge of sending.** If the order lists every warehouse, [try a template](01%20Finding%20work%20worth%20delegating.md#choose-simpler-tools-when-they-fit). Where interpretation matters, compare supervised drafts with usual replies on similar orders. Clerks check each destination.
>
> **Hold expansion until follow-up closes.** Shift leads [match offers, attempts and first sends to all 40 intake IDs](03%20Understanding%20adoption.md#start-from-the-queue). Staff replied within 24 hours on 18 of 20 requests offered help and 16 of 20 handled as usual. Of the 18 requests that used help, only 17 got timely replies.
>
> **Pause agent drafting for split orders.** [Match corrections by return authorization](07%20Reporting%20impact%20and%20directing%20investment.md#give-mistakes-time-to-surface). On three split orders, both draft and reply omitted a warehouse. After seven days, 15 of 20 requests offered help had timely replies without a recorded correction, against 16 of 20 handled as usual. Staff chose the offers, so the cause remains open.
>
> **Keep drafting help limited to single destinations.** All ten replies on each route were timely with no recorded correction. Staff savings remain unknown. The desk lead can [pair similar new orders on each shift](04%20Measuring%20productivity%20and%20quality.md#decide-how-much-the-comparison-can-explain) and randomly offer help on one per pair. Include unused offers. Sample clerk minutes through repair on both routes. Keep help if quality holds and the time saved justifies the fees. Drop it if a template does as well for less.

[Version 1.1.0 adds the roadmap](CHANGES.md). Check older reports with their original tools.
