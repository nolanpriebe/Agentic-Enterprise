# 4. Measuring productivity and quality

<a id="mea-02"></a>

[Contents](00%20Start%20here.md) · [MEA-02](#audit) · [5. The economics of agent work](05%20The%20economics%20of%20agent%20work.md) →

A team can halve drafting time and still give customers worse instructions.

## Compare the same work

Choose the question first. If speed matters, measure elapsed time to the same accepted result and report what never finished. If capacity matters, hold staff time and the deadline fixed and count usable results. For productivity, divide lasting results by all staff hours spent on that work. For quality, look for errors even among the cases that met the deadline. If both groups finish every case, [a fixed batch can hide a difference in capacity](06%20Scaling%20across%20the%20organization.md#run-a-practical-second-team-test).

Before starting, the person who can expand the trial and the receiving team should agree on what would justify expansion, who verifies the result after delivery and which failures require a stop.

The returns desk paired requests arriving on the same shift by whether they involved one warehouse or several. Each group had ten of each kind. Senior staff chose which request in each pair received an offer. Keep all 20 offers, including the two nobody used. Dropping unused offers could remove the very cases that made help unattractive.

| Result in the fictional pilot | Offered help | Usual process | Difference |
| --- | --- | --- | --- |
| Median minutes from receipt to first draft | 10 | 20 | 50% shorter |
| Sent within 24 hours of receipt | 18/20 | 16/20 | 10 percentage points higher |
| Timely with no recorded routing correction in seven days after sending | 15/20 | 16/20 | 5 points lower |
| Same seven-day result for split orders | 5/10 | 6/10 | 10 points lower |
| Same seven-day result for single destinations | 10/10 | 10/10 | Tied |

Draft time is an early signal. It helps locate a delay. Three timely replies omitted a warehouse. All were split orders offered help. Matching the sent messages to their agent drafts shows the same omission in all three. Have staff draft split replies while investigating. For single destinations, look for a reduction in staff effort before keeping an extra step.

Neither group has a count of goods shipped or received within seven days. To claim correct routing, compare the order with the receiving records at each warehouse, including cases without complaints.

## Decide how much the comparison can explain

Each request changes a group rate by five percentage points. One more timely reply needing correction in the usual group would erase the overall seven-day difference. That sensitivity explains why the desk cannot rank future performance confidently. The three observed omissions still warrant action.

A match on shift and warehouse count leaves room for staff judgment. Staff may choose unusually easy orders, or ask for help only when they expect trouble. The [Generative AI at Work study](../../research/README.md#evidence-about-scale) examined a chat assistant introduced over time. Less experienced support workers gained more, while the most skilled and experienced group showed small quality declines. Check experience and quality together before applying an average to a new team.

Where either route is acceptable, pair fresh requests of the same type on the same shift. Randomly offer help on one in each pair before work begins. Keep staff, checks and deadlines comparable. Record assignment, actual use and interventions. Count which pairs favor each route and which tie. This tests the effect of offering help under those conditions. It cannot isolate the effect on people who chose to use it.

If a shared reviewer spends the shift clearing agent drafts, even the usual queue changes. Compare whole shifts or teams assigned to different routes when that is where the work competes. Track spillover into the next shift. Plan how many independent shifts to observe and when to decide with the people responsible for the risk. Show variation across shifts. Hundreds of attempts on one shift still share one staffing decision.

When rollout is already staggered, compare the change in early teams with the change over the same dates in similar teams still waiting. Check several earlier periods for similar trends. Look for a looming project, extra staff or new scripts that could have driven both adoption and performance. If the teams were already diverging or shared the new workflow, describe what happened and leave cause open.

## Find gains and losses hidden by totals

Both kinds of work improved. Why did the team complete fewer cases? Hard cases grew from one fifth of the queue to four fifths. To compare performance, apply both months’ success rates to the same mix of work. [Chapter 7](07%20Reporting%20impact%20and%20directing%20investment.md#check-the-forecast-against-the-next-period) checks that forecast against the next period.

![Both success rates rose by ten percentage points. The larger share of hard cases pulled total successes from 72 down to 58.](figures/mix-shift-totals.svg)

<sub>Source · [Workload mix example](#find-gains-and-losses-hidden-by-totals) · Two fictional months of 100 cases each. Equal shares are a projection.</sub>

| Case group | Month 1 | Month 2 | Change |
| --- | --- | --- | --- |
| Routine cases (observed) | 64 of 80 (80%) | 18 of 20 (90%) | +10 percentage points |
| Hard cases (observed) | 8 of 20 (40%) | 40 of 80 (50%) | +10 percentage points |
| Pooled monthly total (observed) | 72 of 100 (72%) | 58 of 100 (58%) | −14 percentage points (mix shifted from 20 to 80 hard) |
| Common 50/50 mix (projected) | 40 + 20 = 60 of 100 | 45 + 25 = 70 of 100 | +10 percentage points (estimate only) |

Look for tradeoffs within a task too. At 14:44 in [Lauren Tan’s presentation](../../research/README.md#engineering-sources), the time to start the chat application fell from 2,304 to 1,395 milliseconds. The slide separates opening a long chat from a fresh start (cold) and opening it again (warm). Warm opening improved from 138 to 86 milliseconds. Cold opening took 165 milliseconds, up from 153. Idle memory rose from 488 to 545 MiB. The slide alone cannot tell us how much agents contributed. Before claiming a better experience, check which path users take and what happens on devices with little memory.

A new way to find defects can also make quality look worse. At 16:32 the report in the same talk groups duplicate findings into 50 distinct bugs. Three were new and 47 predated the change, including the only high-severity issue. Check a suspected regression on the previous version under the same conditions. Keep severe existing issues visible. To count a repair, check the affected behavior on the version users actually received.

## Follow the work into review and repair

The migration owners chose ten services with custom encoders, available reviewers and saved test inputs. That selection limits what the first ten can tell us about the other 90. To compare with the [previous manual migration](02%20Establishing%20a%20baseline.md#comparable-baseline), add the staff time for all worker attempts, including retries and discarded drafts. Count each service once.

| Staff effort | Manual, 12 services | Agent drafts, 10 services |
| --- | --- | --- |
| Authoring per service attempted | 36 ÷ 12 = 3 hours | 12 ÷ 10 = 1.2 hours |
| Review per service attempted | 18 ÷ 12 = 1.5 hours | 18 ÷ 10 = 1.8 hours |
| Release and repair, total | 6 + 6 = 12 hours | 5 + 9 = 14 hours |
| Total hours across all services | 36 + 18 + 12 = 66 | 12 + 18 + 14 = 44 |
| All hours per first release that held | 66 ÷ 11 = 6 hours | 44 ÷ 8 = 5.5 hours |

Per service attempted, drafting time fell 60% and review time rose 20%. Two releases, including one on `billing-ledger`, rolled back within seven days. One changed rounding and the other broke a downstream parser. The tests passed on the released candidates but lacked the two inputs that exposed the faults. The nine repair hours include restoring the old versions. The second rollback blocked new starts under the preset rule. The operator stopped active work. Eight upgrades held with observed consumer use. Two still need migration and 90 remain unattempted, leaving 92 unresolved.

The observed rollback rates are 2/10 (20%) and 1/12 (about 8%). These small, selected groups cannot establish a change in the underlying risk or rule one out. The pause follows the agreed limit. Before the campaign owner authorizes a limited restart, finish the observation windows. Service owners must show each missed input fails on the faulty revision and passes on its repair, alongside unaffected examples. The operator checks that the next jobs will use the tested versions.

The half hour per lasting upgrade is a difference between samples. If one of those eight lacked a confirmed consumer read, the same 44 hours would buy only seven confirmed upgrades so far, or about 6.29 hours each. The same check matters for the baseline. One unconfirmed read among the earlier eleven would leave ten confirmed upgrades, or 66 ÷ 10 = 6.6 hours each. To claim more capacity in use, identify additional accepted work the team finished within its budget. Check whether another team's backlog grew. [Chapter 5](05%20The%20economics%20of%20agent%20work.md) adds fees and review limits.

## What if nobody did the work before?

An agent searches a year of returns for routing mistakes that nobody had time to investigate. Count the records eligible, successfully searched, flagged, reviewed, confirmed and repaired. Include review minutes and charges. Check an independently selected sample of unflagged records for missed errors. With only positive flags reviewed, the share of all errors found is unknown. Record which fixes reached customers.

If the next staffing decision needs an estimate of equivalent human effort, give qualified staff the same inputs and acceptance rule on cases held back from tuning. Compare predictions with their timed work or labeled estimates by case type and in total. Exclude agent detours and work already supplied by staff. Large errors can cancel in the total. If plausible errors reverse the choice, collect better evidence or narrow the claim. There was no prior search to speed up.

[Anthropic's scaling study](../../research/README.md#evidence-about-scale), Figure 8, estimates October 2026 agent work volume at 195× March's. For about 20,000 sampled sessions per month, a model estimated the time a person would need to do each session’s work. The researchers extrapolated to monthly volume across agents. October had 31 × 24 = 744 hours. At the combined rate of all those agents working in parallel, matching March's estimated volume would take 744 ÷ 195 ≈ 3.8 hours. That calculation excludes waits for people and experiments. It cannot tell us how long March's actual projects would take. Agent numbers, software and models changed. Figure 6 instead groups output tokens, and Figure 7 groups sessions involving people that the model judged successful. None of those denominators measures the staff hours this desk saved or how many customers received correct instructions.

[Continue to chapter 5](05%20The%20economics%20of%20agent%20work.md) →

**Capability.** Teams can compare time to acceptance, corrections and lasting results per staff hour across teams and show how case selection or missing outcomes affect the conclusion.

## Audit

**Scope.** Work from read-only records. Use one item per claimed change or proposed comparison for a workload, team and period. Include possible effects on receiving teams and new work without an earlier counterpart.

**Inventory.** Reconcile proposals and reports with intake, assignment rules, shift records, releases, recipient checks, complaints and time samples. Look for abandoned cases, metrics dropped between versions and outcomes absent from the report.

**Gaps.** Flag claims contradicted by the records or stronger than the design supports. Separate an acknowledged unknown from a claim that ignores it. A result can justify stopping for harm before a causal estimate is available.

**Coverage.** For each comparison cite assignments, events, numerator, denominator, observation dates and limits. Identify missing sources and pending follow-up. Keep groups with different exposure or risks visible. For new work report observed output and the first feasible check.

### MEA-02.A Match the clock to the promised result

**Trace.** Compare start and end events across groups. Match drafts, actual sends or releases and later acceptance to the original assignments, including unfinished cases.

**Flag.** Faster drafts become faster delivery, a replay becomes a live outcome or a change in deadline disappears from the comparison.

**Keep.** A verified draft-time gain can stand alone. Missing delivery records leave the later result open.

**Fix.** Recalculate each stage on the same clock with unfinished counts. Check whether the difference survives at the promised endpoint.

### MEA-02.B Test the explanation for a difference

**Trace.** Reconstruct who chose the route and when. Compare experience, difficulty, prior trends, unused offers, human steering and shared reviewers across groups.

**Flag.** A causal claim relies on volunteers choosing easier work, drops unused assignments or overlooks a concurrent change affecting one group.

**Keep.** Observed differences can stand without a causal claim. A credible comparison may use independent shifts or a staggered rollout with its assumptions checked.

**Fix.** Restore original groups and compare similar cases over the same dates. If selection remains plausible, narrow the wording and propose random offers within comparable pairs or shifts for the next safe trial.

### MEA-02.C Check quality where the work lands

**Trace.** Identify who verifies the result for the recipient. Follow delivered versions to actual use, corrections, silent failures and reversals over equal windows. Compare adverse measures and severity by task type.

**Flag.** A passing check conceals an observed failure, or a combined rate masks recurring harm in a group slated for expansion.

**Keep.** A count of known corrections can stand without proof of correct routing. Unknown use leaves stronger quality claims unresolved.

**Fix.** Separate affected cases, compare the missed inputs with existing checks and distinguish regressions from older faults. Propose a fresh recipient check before expanding that group.

### MEA-02.D Recalculate productivity across teams

**Trace.** Group retries by original assignment. Match lasting results to total active hours, including failed attempts, direction, review, release and repair. Check added output and queues at the team absorbing the work.

**Flag.** Drafting hours alone support a team productivity figure, or estimated spare time becomes completed work without evidence of delivery.

**Keep.** A lower effort per accepted result can be reported even if the release schedule fixes throughput.

**Fix.** Rebuild both ratios with comparable results and all contributors. Check extra completions under the original budget or leave realized capacity open.

### MEA-02.E Test whether the decision survives uncertainty

**Trace.** Restore counts behind percentages. Compare within groups and at a common workload mix. Vary unresolved outcomes and examine variation across independent teams or shifts.

**Flag.** A forecast treats selected cases as representative, counts retries as independent trials or promises a gain that reverses under plausible missing results.

**Keep.** A prearranged stop after a serious failure needs no projection. A small sample can describe its own results.

**Fix.** Show the smallest change that would reverse the decision. Name the missing observation or independent comparison that would settle it and keep projections labeled.

### MEA-02.F Verify new capability and estimated effort

**Trace.** Compare the search population with reviewed flags, checked negatives, confirmed errors and verified repairs. Inspect the inputs and held-back cases behind any human effort estimate.

**Flag.** A forecast becomes hours saved, every finding counts as a fix or a review of positive flags alone establishes that no errors were missed.

**Keep.** Report confirmed new work and review effort on their own. Leave missed errors unknown without independent checks.

**Fix.** Separate estimates from actual delivery. Propose checking unflagged cases and comparing predicted effort with independent judgments by case type before relying on the estimate.
