# Measurement & Adoption

Start with the result the team needs. If reviews already limit releases, faster drafting may only lengthen the queue.

In a fictional migration of 100 services, owners can [use a script for uniform calls](01%20Finding%20work%20worth%20delegating.md#choose-simpler-tools-when-they-fit) and compare supervised drafts with manual edits on custom encoders. Service owners keep release approval. The [studies](../../research/README.md#evidence-about-scale) suggest what to measure.

## Chapters

Use the middle column for worked examples. From a trusted copy, `python tools/audit.py guide` lists available capabilities. For chapter 3, use its permanent ID in `python tools/audit.py guide MEA-01`. The last column opens the detailed checks.

| Chapter | Guide | Audit |
| --- | --- | --- |
| [1. Finding work worth delegating](01%20Finding%20work%20worth%20delegating.md) | [Choose work for supervised drafting](01%20Finding%20work%20worth%20delegating.md#screen-the-work) | [MEA-05](01%20Finding%20work%20worth%20delegating.md#audit) |
| [2. Establishing a baseline](02%20Establishing%20a%20baseline.md) | [Estimate effort without time records](02%20Establishing%20a%20baseline.md#start-without-history) | [MEA-06](02%20Establishing%20a%20baseline.md#audit) |
| [3. Understanding adoption](03%20Understanding%20adoption.md) | [Explain repeat use and non-use](03%20Understanding%20adoption.md#track-repeat-use-and-legitimate-non-use) | [MEA-01](03%20Understanding%20adoption.md#audit) |
| [4. Measuring productivity and quality](04%20Measuring%20productivity%20and%20quality.md) | [Check timely replies after a week](04%20Measuring%20productivity%20and%20quality.md#compare-the-same-work) | [MEA-02](04%20Measuring%20productivity%20and%20quality.md#audit) |
| [5. The economics of agent work](05%20The%20economics%20of%20agent%20work.md) | [Compare cost per lasting upgrade](05%20The%20economics%20of%20agent%20work.md#price-the-real-alternative) | [MEA-03](05%20The%20economics%20of%20agent%20work.md#audit) |
| [6. Scaling across the organization](06%20Scaling%20across%20the%20organization.md) | [Check review capacity across teams](06%20Scaling%20across%20the%20organization.md#check-whether-both-teams-can-run-at-once) | [MEA-07](06%20Scaling%20across%20the%20organization.md#audit) |
| [7. Reporting impact and directing investment](07%20Reporting%20impact%20and%20directing%20investment.md) | [Compare customer wait across two desks](07%20Reporting%20impact%20and%20directing%20investment.md#report-a-speedup-someone-can-use) | [MEA-04](07%20Reporting%20impact%20and%20directing%20investment.md#audit) |

## Connect the records as work spreads

Design around **one work request → attempts → verified change → accepted outcome**. Count the request once. In the fictional migration, the billing-ledger records cover two attempts, one service and one release. Charge both attempts to that service. Count a lasting upgrade only after the receiving team confirms use and the follow-up window closes.

Before rollout, capture the usual route, opening backlog and assignment rules. Use the records teams already keep. A shared request ID and a dated summary by team and work type may suffice. Preserve local IDs where systems differ. Add a field at its source only if it would change a decision. Omit names and message contents.

| Owner | Existing source | What it can show |
| --- | --- | --- |
| Queue owner | Intake and assignment rules | Eligible arrivals, offers, refusals, repeat opportunities and unstarted work. |
| Job owner | Local and hosted task histories | Requests assisted, steps delegated, retries, handoffs and effort across attempts. |
| Reviewer and release owner | Review and delivery records | How checked revisions map to releases, time waiting for review, active minutes and release dates. |
| Receiving team | Acceptance records | Use, time to acceptance, results that held and follow-up still open. |
| Budget owner | Time records and bills | Staff hours across teams through follow-up and additional fees, counting shared charges once. |

For staffing, [locate the wait](02%20Establishing%20a%20baseline.md#locate-the-bottleneck). Compare similar arrivals with the same deadline and follow-up. Show unfinished demand separately. Divide each route’s total staff hours and fees separately by results that held. With none, report totals only.

In the [fictional invoicing trial](06%20Scaling%20across%20the%20organization.md#run-a-practical-second-team-test), ten assisted services took 22 fewer staff hours and $300 more in fees than ten comparable services. Both groups took a median of 11 days to release and all upgrades held through billing. Hold expansion if speed is the goal. Ten assignments per route capped output. To claim extra capacity in use, show additional accepted work. Claim cash savings only if spending fell after fees.

## Review capabilities with an agent

Use the [Measurement & Adoption audit skill](../../.agents/skills/audit-measurement-adoption/SKILL.md). A chapter focus still reviews capabilities. Use ownership rules, workflow definitions and authorized totals to show how work moves between teams, who can act and what the results support. Keep individual cases outside the review and its notes.

Give leaders a concise **transformation roadmap**. Map their choices first, then show which changes depend on others. Distinguish a missing capability from a source you cannot access.

**Fictional returns desk**

| Capability | Current practice and choice |
| --- | --- |
| Supervised drafting · [MEA-05](01%20Finding%20work%20worth%20delegating.md#choose-simpler-tools-when-they-fit) | Clerks check each destination and send replies. Keep split orders with staff. Use a template where the order already lists every warehouse. |
| Measuring use · [MEA-01](03%20Understanding%20adoption.md#start-from-the-queue) | Shift leads can compare intake, offers, use and sends. Of 40 eligible requests, 20 received offers. Among those 20, staff used help on 18 and sent 18 timely replies. Only 17 requests counted in both totals. |
| Deciding where to expand · [MEA-02](04%20Measuring%20productivity%20and%20quality.md#compare-the-same-work) | Staff replied within 24 hours on 18 of 20 requests offered help and 16 of 20 handled as usual. After seven days, 15 of 20 versus 16 of 20 were timely without a recorded correction. Staff chose the offers, so the cause remains open. |

**What changes first?** Limit drafting help to single destinations, where both routes met the promise on ten of ten orders. Staff savings remain unknown. The desk lead can [pair similar new orders on each shift](04%20Measuring%20productivity%20and%20quality.md#decide-how-much-the-comparison-can-explain) and randomly offer help on one per pair. Include unused offers. Compare clerk minutes and fees per reply that meets the same seven-day standard. Expand only if quality holds and the time saved justifies the fees. Drop drafting help if a template does as well for less.

[Version 1.1.0 adds the roadmap](CHANGES.md). Check older reports with their original tools.
