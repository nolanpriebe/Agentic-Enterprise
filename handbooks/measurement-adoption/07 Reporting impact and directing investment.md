# 7. Reporting impact and directing investment

<a id="mea-04"></a>

[Contents](00%20Start%20here.md) · [MEA-04](#audit) · [Research](../../research/README.md) →

A board hears that work is twice as fast and has to decide whether to fund another team. The number describes time to a first draft. It says nothing about how long customers waited, which mistakes reached them or what the next team could deliver with the same investment.

Lead with the decision. Put the strongest contrary evidence next to the gain.

## Give mistakes time to surface

For each group, report what arrived, what reached users and how much follow-up has elapsed by the report date. Match later corrections to the original work even when someone opens a new ticket. On a migration, use the service and deployed revision. On a return, use the return authorization. A customer may have two open returns. Leave ambiguous matches visible.

In the fictional returns pilot, staff paired requests on the same shift by destination count and chose one in each pair to offer help. Compare all 20 requests offered help, even the two unused offers, with the 20 matched requests handled at the same time. Staff could have favored easier cases. Report observed differences and [check assignment before attributing a cause](04%20Measuring%20productivity%20and%20quality.md#decide-how-much-the-comparison-can-explain).

Choose follow-up long enough for the recipient to encounter the error. Customers usually ship within a week. The desk checked whether instructions went out within 24 hours of receipt and needed any routing correction in the next seven days.

![Of 20 requests per group, the group offered help had 18 timely replies and the usual process had 16. Excluding replies needing correction within seven days leaves 15 versus 16.](figures/seven-day-reversal.svg)

<sub>Source · [Replacement instructions pilot](#mea-04) · Hypothetical groups with seven days of follow-up</sub>

| Pilot group | Sent within 24 hours | Timely replies needing correction within seven days | On time without a recorded correction |
| --- | --- | --- | --- |
| Offered help | 18 of 20 | 3 of 18 | 15 of 20 |
| Usual process | 16 of 20 | 0 of 16 | 16 of 20 |

All ten single-destination replies in each group qualified. For returns split across warehouses, five of eight timely replies with an offer held up, against all six timely replies under the usual process. With just 20 selected requests per group, one correction among the usual group's timely replies would erase the overall difference. Investigate the repeated error. Staff traced all three corrections to the original agent drafts and sent replies. Both versions omitted one of the two required warehouses in each case.

The [18 requests on which staff used help](03%20Understanding%20adoption.md#start-from-the-queue) and the 18 timely replies in the offer group overlap on just 17 requests. Only the individual records establish which drafts needed correction. Neither group has a shipment count here. Check warehouse receiving records before claiming correct delivery.

On day three, the desk can report timely replies and any known failures. Mark the rest of the quality results pending until each reply has had a full week. A reply sent on 24 October closes its seven-day window at the same time on 31 October. Keep a late failure attached to the original request even after the window closes. Show it separately and reconsider the window if important errors regularly arrive later.

## Report a speedup someone can use

Divide the time under the usual process by the time under the proposed process between the **same events**. Median time from receipt to first draft was 20 minutes under the usual process and ten with an offer. That is a 2× speedup at that step, or 50% less elapsed time. A count of replies sent within 24 hours cannot tell us how much sooner the typical customer received an answer.

For a company estimate, start from the individual times. Suppose two desks later compare single-destination returns with and without help. Each desk randomly assigns comparable requests in equal numbers to the two routes. Staff send every reply on time and none needs correction in seven days.

| Desk | Requests per route | Mean receipt to send, usual | Mean receipt to send, with help |
| --- | --- | --- | --- |
| North | 60 | 6 hours | 4 hours |
| South | 40 | 10 hours | 10 hours |
| Combined | 100 | 7.6 hours | 6.4 hours |

North saw a 1.5× speedup. South saw none. Across the two desks the total wait fell from 760 to 640 customer hours. Report **1.19× as fast, or about 16% less time waiting**, for these requests. The 120 hours belong to customers. No staff savings follow from that number. For a median, use the individual waits again. Averaging desk medians cannot recover the company median.

## Check the forecast against the next period

In [chapter 4](04%20Measuring%20productivity%20and%20quality.md#find-gains-and-losses-hidden-by-totals), successes fell from 72 to 58 per 100 even though both types of work improved. For a future mix of 50 routine and 50 hard cases, applying the earlier rates projected 60 successes. Applying the later rates projected 70.

Suppose the next period really has that mix. After follow-up, 45 routine cases succeed as projected, but only 20 hard ones succeed against 25 projected. Report 65 actual successes. The improvement on routine work repeated. Hard cases returned to their earlier 40% rate. Check whether an experienced reviewer left, the tool changed or a new failure appeared before extending the workflow to more hard cases.

Forecast only for teams that can use the same process within their review limits. Combine counts where eligibility, deadlines and follow-up agree. Keep untested teams and open windows visible. When a survey question or definition changes, check whether earlier and later results still measure the same thing.

## What to tell the board

> **Limit the returns pilot to one destination at this desk.** Staff chose where to offer help. Median time to first draft halved. After seven days, 15 of 20 requests offered help had a timely reply without a recorded correction versus 16 of 20 under the usual process. Single destinations tied at ten of ten. All three corrections involved split orders. Keep those with staff.
>
> **Decline a second drafting agent.** In a [trial on past requests](05%20The%20economics%20of%20agent%20work.md#what-did-the-extra-agent-buy), clerks had to check competing answers. We required approval within 24 hours of receipt and a batch limit of 100 staff minutes. With two agents, 15 replies met both limits. With one, 18 did.

For single destinations, measure staff time through repair. Drop the extra drafting step if it buys nothing. For split returns, have the desk lead compare the revised drafts for all three errors and a valid case with the orders. Then try fresh split orders under review. Widen only if more replies hold up within the same staff budget, including repairs. Stop if the routing error returns.

## Example board report for the fictional migration

> **Keep automated drafting paused. Require the compatibility repair before another trial.** Eight of the first ten upgrades held for seven days with confirmed consumer use. When a second distinct release rolled back, the campaign owner's preset rule immediately blocked new starts and the operator stopped active jobs. Owners restored both services. Those two and 90 untouched services leave 92 still to upgrade.
>
> **Drafting took 60% less staff time per service attempted**, down from three hours to 1.2. Review time per service rose 20%, from 1.5 to 1.8 hours. With 18 review hours a week, owners could review ten services instead of twelve if they could cover each other's work. We have no evidence of earlier delivery.
>
> **Cost per lasting upgrade stayed at $600.** At $100 per staff hour, 5.5 hours plus $50 in fees per success matched the earlier six hours without fees. We have no demonstrated payroll reduction or extra deliveries.
>
> **The pause limits the disruption we are willing to risk.** Two rollbacks in ten versus one in twelve earlier cannot establish whether the underlying risk changed. The passing tests missed both a rounding error and a message the consumer could no longer read.
>
> **Next decision.** Reproduce each failure and verify the missed inputs and unaffected cases on the actual repairs. Finish all seven-day observations and confirm workers load the tested versions before writing. Only the campaign owner can authorize a [limited restart and second-team test](06%20Scaling%20across%20the%20organization.md#run-a-practical-second-team-test). Stop if either error returns. Require repeatable gains within budget and classify the untouched 90 before expanding or forecasting gains.

The [staff time behind the report](04%20Measuring%20productivity%20and%20quality.md#follow-the-work-into-review-and-repair) includes all worker attempts and restoration work. The ten services took at least eleven worker attempts because `billing-ledger` alone took two. Divide labor by distinct services attempted for the staffing comparison and by lasting upgrades for unit cost. Existing capacity covers ordinary builds and tests on both routes. Fees include only [additional charges](05%20The%20economics%20of%20agent%20work.md#price-the-real-alternative). All 11 manual and eight assisted successes had confirmed consumer use.

| Group | Hours drafting + reviewing + releasing + repairing | Cost per first release that held |
| --- | --- | --- |
| Previous manual work, 12 services attempted | 36 + 18 + 6 + 6 = 66 | ($6,600 + $0 fees) ÷ 11 = $600 |
| Agent drafts, 10 services attempted | 12 + 18 + 5 + 9 = 44 | ($4,400 + $400 fees) ÷ 8 = $600 |

## Choose between investments

When several proposals compete for staff time, show what the next hours would buy.

| Proposal | Decision at this review | Proof for the next decision |
| --- | --- | --- |
| [Test removing a duplicate manual comparison](05%20The%20economics%20of%20agent%20work.md#how-much-can-the-next-improvement-cost) | Keep the check before draft publication. First verify what only the reviewer catches. | If testing safe removal takes six additional staff hours, saving 18 minutes per eligible service recovers that time after 20 services, before upkeep. |
| [Run nightly patch checks across 45 repositories](05%20The%20economics%20of%20agent%20work.md#when-cheaper-drafts-still-cost-too-much) | Hold. Filtering out ten duplicate or failing drafts would still leave 19 specialist hours against 16 available. | Reconsider a smaller queue if it covers important patches within 16 hours including repairs. |
| Search historical returns for mistakes | Price this [new capability](04%20Measuring%20productivity%20and%20quality.md#what-if-nobody-did-the-work-before) by confirmed corrections and review costs. | Check missed errors and whether another search finds enough additional correctable cases to justify repeating it. |

Count shared expenses once. Report extra output only when people use the time to finish more work, and cash savings only if spending falls after fees.

[Return to contents](00%20Start%20here.md) →

**Capability.** Leaders can decide what to fund or stop by comparing verified delivery times, lasting outcomes and total costs with the baseline and testing what could reverse the decision.

## Audit

**Scope.** Read only. Use one item per material claim or investment decision for a workload, population and reporting date. Include proposed expansions, pauses and removals even when a team has yet to publish results.

**Inventory.** Compare board summaries, forecasts and funding requests with rollout lists, dated intake, delivery and correction records, incident reports, staffing allocations and bills. Reconcile omitted teams, failed trials and duplicate claims on shared work.

**Gaps.** Separate a demonstrated misstatement from unavailable access, incomplete observation or unknown attribution. Keep supported narrower claims. If an omitted result could reverse the decision, identify the record or date that would settle it.

**Coverage.** For each item cite the source and cutoff, counts or calculation, exclusions, uncertainty and decision affected. Combine only claims with the same proof. Identify unsampled groups and missing systems. For new work without a baseline, report verifiable results and leave speedup undefined.

### MEA-04.A Reconstruct the result after follow-up

**Trace.** Match first deliveries to actual use where required, corrections, later fixes without rollback and reversals by original ID and date. Trace incidents back to delivered versions. Distinguish first-release outcomes from current completion after repair. Account for multiple services in one rollback, unmatched records and still-open cases.

**Flag.** A new thread hides a correction or a quiet deployment counts as verified use. A pending window alone leaves the later result unknown.

**Keep.** A delivery-only report can stand before follow-up closes. An observed failure can already justify stopping.

**Fix.** Separate confirmed, failed and pending counts for each assignment group. Reconcile to intake and repeat at the last required follow-up date.

### MEA-04.B Verify the speedup as worded

**Trace.** Rebuild each ratio from comparable groups, assignment rules and start and finish records. Verify team weights and units, including whether retries inflated service counts. Check waits, missed deadlines, staff mix and adverse outcomes.

**Flag.** A stage time or modeled monthly volume becomes a company delivery multiplier. Missing end times leave the broader comparison open.

**Keep.** A local stage improvement is reportable with both times and the limits on attributing cause.

**Fix.** Label the measured step. Recompute through the promised endpoint where records permit and show misses beside the timing result.

### MEA-04.C Check combined results and forecasts

**Trace.** Rebuild counts within teams, work types and periods. Compare actual totals with results at a common mix. Trace forecast weights to eligible demand and proven transfer under the receiving teams' limits.

**Flag.** Pooled results bury a recurring fault or a gain, an average gives teams the wrong weights or a forecast counts unsupported groups as proven. Missing group labels limit interpretation.

**Keep.** A combined count can describe actual volume. A clearly labeled scenario can explore a different mix without claiming observed results.

**Fix.** Restore the affected groups, recompute the total and show the estimate separately. Compare the projection with the next closed period using the same definitions.

### MEA-04.D Verify what the organization gained

**Trace.** Match claimed savings to changed invoices, payroll or overtime after added charges. Trace released hours to additional accepted work and new capabilities to confirmed results, staff review and cost.

**Flag.** The same hour becomes both reduced payroll and additional output, or a search no one previously did generates booked savings. Missing spending records leave cash effects unknown.

**Keep.** Staff time available for reuse, documented additional capacity and verified new work can each justify investment on their own terms.

**Fix.** Separate changes in active effort, delivered work, cash and new capability. Reconcile the revised figures with actual spending and completed work in the same period.

### MEA-04.E Challenge the next commitment

**Trace.** Match the recommendation to the owner's limits, alternatives and evidence for continuing, expanding, narrowing or removing the step. Check what happened when a previous stop condition was met.

**Flag.** The request ignores a preset stop, treats that stop as proof the failure rate changed or counts an untested remedy as a measured benefit. Without decision records, leave the response to earlier failures unknown.

**Keep.** A bounded repair, a conditional trial or a decision to leave a working process alone can stand despite uncertainty about wider returns.

**Fix.** Name the smallest supported commitment, responsible owner and next observation. Check the proposal against a known failure and a valid result that should allow continuation.
