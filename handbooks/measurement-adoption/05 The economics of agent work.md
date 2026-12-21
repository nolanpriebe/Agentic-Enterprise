# 5. The economics of agent work

<a id="mea-03"></a>

[Contents](00%20Start%20here.md) · [MEA-03](#audit) · [6. Scaling across the organization](06%20Scaling%20across%20the%20organization.md) →

An extra agent can finish its part faster and leave people with more work than they can clear.

If speed matters, time both approaches to the **same checked result**, including setup, coordination and review. If a deadline matters, count **checked results by that deadline** with the same staff budget. Report misses in either case. If the current approach already meets the objective, skip the trial unless another outcome would change the decision.

## What did the extra agent buy?

At the fictional returns desk a second agent drafted a competing reply. Clerks expected to pick the better answer quickly. When drafts named different warehouses, a clerk had to check both against the order.

Suppose the staffing plan reserves 100 clerk minutes for this batch. The same clerks tried each setup on the 20 past requests offered help. They recorded when each reply passed review and the total staff minutes used so far. This was a replay. No reply went to a customer.

| Replay | Ready within 24 hours | Agent and tool charges | Total staff minutes | Ready within 24 hours and 100 staff minutes |
| --- | --- | --- | --- | --- |
| One agent | 18 of 20 | $24 | 100 | 18 of 20 |
| Two agents | 19 of 20 | $60 | 140 | 15 of 20 |

The full replay cost an extra $36 and 40 staff minutes for one more reply ready on time. Requiring both clearance within 24 hours of receipt and at most 100 staff minutes for the batch left 15 qualifying replies with two agents versus 18 with one. That is enough to hold the purchase.

The replay order is unknown. Remembering a destination could have helped the second pass. Treat the size of the difference as provisional. If the choice is close, divide fresh cases between setups and alternate which setup each clerk uses first.

That leaves a question about quality. Disagreement could have exposed a missing destination. Compare each cleared reply with **all** destinations on the order, including cases where both drafts agreed. Count correct replies meeting both limits separately for single destinations and returns split across warehouses. The replay totals alone cannot establish which setup routes more orders correctly. See [Give mistakes time to surface](07%20Reporting%20impact%20and%20directing%20investment.md#give-mistakes-time-to-surface) for what happened to the live replies.

Independent checks on different services can run together. Two drafts of the same reply create another decision for one clerk. The [studies on agent teams and costs](../../research/README.md#evidence-about-scale) illustrate why the comparison matters. In Anthropic's training experiment, 20 agents reached the five-agent team's final improvement in about half the time. Four times as many agents need not mean lower cost. In one HarnessTax experiment on Terminal-Bench 2.0, changing Codex's instructions to allow delegation without an explicit request tripled mean cost per run with no statistically detectable gain in success. Hold the model, tools and task fixed to isolate the effect of adding agents. If several things change, price the combination.

## Follow the costs back to the work

Start with the request, including requests nobody finished. Match the original run, any agents it started, retries and discarded drafts to the bill for the same period. If the parent total includes its children, use the breakdown to explain that total and count it once.

Include time spent directing, comparing, approving, releasing and repairing, even when staff take the task back. Two clerks reviewing together for five minutes use ten staff minutes. A draft waiting overnight uses no active minutes while unattended, but the customer keeps waiting.

Separate charges that change with the decision from existing commitments. Another run under a prepaid allowance may cost no extra cash today. If it displaces a scheduled batch or requires a larger plan at renewal, price that choice separately. Where a shared bill is hard to divide, show how much of the unmatched amount would erase the apparent gain.

## Price the real alternative

Value staff time in the fictional migration at $100 per hour. On every route count a first release only if it stays deployed for seven days and the consumer reads the messages with the agreed rounding. All successes below have confirmed reads. For each service attempted, include every worker attempt, review and repair in its cost. If none qualify, report the spend and zero results. Leave unit cost undefined.

![Drafting time fell by 60%. Fees offset the staff time saved, leaving both routes at $600 per lasting upgrade.](figures/cost-per-lasting-upgrade.svg)

<sub>Source · [Migration cost example](#price-the-real-alternative) · Custom encoders at $100 per staff hour. The script in the table handled simpler work.</sub>

| Option | Hours per service attempted | First releases that held | Total staff hours and additional fees | Cost per lasting upgrade |
| --- | --- | --- | --- | --- |
| Previous manual work (custom encoders) | 3.0 draft, 1.5 review, 0.5 release, 0.5 repair (5.5 h) | 11 of 12 | 66 hours and $0 | 6 hours at $100 = $600 |
| First agent wave (custom encoders) | 1.2 draft, 1.8 review, 0.5 release, 0.9 repair (4.4 h) | 8 of 10 | 44 hours and $400 | 5.5 hours at $100 plus $50 = $600 |
| Script on simpler services (outside the 100) | 2.5 h total (not comparable to custom encoders) | 6 of 6 | 15 hours and $0 | 2.5 hours at $100 = $250 |

The [manual baseline](02%20Establishing%20a%20baseline.md#comparable-baseline) cost $6,600. In the agent wave, staff spent 12 hours drafting, 18 reviewing, five releasing and nine repairing. Repair includes restoring service after the two failures. A replacement can complete the migration after its own verified window. Keep the original rollback in this comparison.

Count additional charges on the same basis for every route. In this example, existing capacity covers ordinary builds and tests on all three. The $400 covers agent runs, tools and extra builds and tests across six hosted and four local cases, counting shared charges once. A limit on one run covers only part of that bill. If each build incurs a fee, count every build on each route.

Dividing $4,800 by eight gives $600. Staff used half an hour less per lasting upgrade. That time is worth $50 at this rate, exactly the fees per lasting upgrade. At $80 per hour, the half hour would be worth $40 and the assisted route would cost $10 more per lasting upgrade. If senior reviewers and authors cost different amounts, price their hours separately. Reassigning salaried staff leaves payroll unchanged.

Suppose owners can devote 18 hours a week to these reviews. Review time across all revisions averaged 1.5 hours per service attempted manually and 1.8 with assistance. At those rates, owners could review 12 manually prepared services or ten assisted ones each week. This estimate assumes the owners can cover one another's work. [Check whether both teams can run at once](06%20Scaling%20across%20the%20organization.md#check-whether-both-teams-can-run-at-once) tests that assumption. To review 12 assisted services in 18 hours would require saving 18 minutes per service.

The script, called a codemod, rewrites code by fixed rules. Its six schema-only services sit outside the 100 and lack the custom encoders that made the pilot difficult. Test it on comparable services before using $250 in a forecast. If a script handles routine edits, price assistance on the exceptions alone.

## How much can the next improvement cost?

The independent consumer tests already run before a draft can open. Suppose reviewers then compare the same messages by hand. First check [what only the reviewer catches](06%20Scaling%20across%20the%20organization.md#decide-what-to-change). Keep the automated check and release approval.

Suppose it takes six additional staff hours to test whether reviewers can safely drop that repetition. If removing only the duplicate comparison saves 18 minutes per service, 20 eligible services at $30 each recover the $600 trial cost in staff time. With 12 such services, the saving is 3.6 hours. With 30, it is nine hours before upkeep. Count only services where the manual comparison still occurs and can safely be removed.

Measure the time actually recovered on fresh work before projecting savings. If the goal is fewer broken releases, measure failures caught, mistakes that escaped and repair work.

## When cheaper drafts still cost too much

Consider a separate proposal to run a nightly agent across 45 repositories. In a fictional month it opens 30 patch requests. The reviewing specialists have 16 hours for triage, review and repairs combined.

| Work that reached specialists | Time used |
| --- | --- |
| 12 duplicates or failed checks | 12 × 15 minutes = 3 hours |
| 18 patches reviewed and released | 18 × 35 minutes = 10.5 hours |
| Two of those releases reverted and repaired | 2 × 4 hours = 8 hours |

If the other 16 patches hold through follow-up, the monthly cost is 21.5 hours at $100 plus $180 in fees, or $2,330. That is about $145.63 per lasting patch. Only 13.5 hours went to triage and review. Charging repairs to another team's budget would hide the overrun. Reconcile the scan list with the repository changes too. Thirty requests tell us little about important patches the job missed.

Suppose existing tests could screen out ten of the 12 noisy requests without losing any useful ones. Even at zero extra cost, that would recover only 2.5 hours, leaving 19 against a budget of 16. Hold the proposed schedule. Check the two regressions. For a smaller trial, leave routine version changes with a script and compare agent assistance with manual edits on the same kinds of exceptions. Count patches that hold, total charges and specialist time on both routes.

[Continue to chapter 6](06%20Scaling%20across%20the%20organization.md) →

**Capability.** Teams can weigh extra runs against simpler options using costs through review and repair, lasting results and the work reviewers can clear before release.

## Audit

**Scope.** Use read-only evidence. Take each workload and proposed change in spending or staffing as one comparison. Bound it by team, period, alternatives, deadline, follow-up and available money and staff time.

**Inventory.** Find options in job definitions, purchasing records and pilot proposals. Reconcile them with queues, schedules, local and hosted runs, invoices, reviews and accepted results. Include abandoned trials, manual fallback and scripts absent from agent bills.

**Gaps.** Missing charges, effort or open follow-up leave dependent figures unverified. Identify the missing record or bound its effect. A known limit can settle a decision to decline even when other benefits remain uncertain.

**Coverage.** For each comparison cite source IDs, matched and unmatched costs, outputs and constraints. Group only comparisons sharing the same proof. Keep inaccessible options and unsampled teams visible. Before first use, assess the proposed budget separately and leave realized returns open.

### MEA-03.A Reconcile the full cost

**Trace.** Join requests to attempts and child runs in both directions. Check that all routes use the same billing boundary for builds and tools. Match charges to invoices and staff effort to review, handoffs, release and repair. Check whether parent charges include children.

**Flag.** A failed run disappears from spend, a child is counted twice or a manual rescue counts as free. Unallocated charges alone leave the split uncertain.

**Keep.** A reconciled batch bill or even a defensible upper bound on charges can suffice when the uncertainty cannot change the choice.

**Fix.** Restore omitted work or remove duplicate charges. Reconcile the revised total to the same bill and trace a failed or handed-off case through its last repair.

### MEA-03.B Test the extra agent within limits

**Trace.** Compare the same work with and without the added agent or tool. Verify the budget source and replay order. Use approval times, quality checks and cumulative staff effort to count results meeting both the deadline and staff budget. Reconcile the remaining queue. Compute the changes in spend, effort and results.

**Flag.** The gain requires reviewers outside the budget, counts competing drafts twice or excludes attempts that missed the target. Missing timestamps leave the cutoff count open.

**Keep.** A replay can rule out the option on review load alone. A costlier setup can earn its place if it meets a valuable deadline within the agreed limits.

**Fix.** Recount both queues at the same limits. If the decision turns on one case type, propose a comparison on that type and check later corrections before widening use.

### MEA-03.C Compare lasting outcomes fairly

**Trace.** For each feasible manual, scripted and assisted route, match task difficulty, acceptance rules and follow-up. Divide total inputs by surviving results. Check review demand against each owner's hours using all review time per distinct service or request, including retries.

**Flag.** A forecast prices custom work from a uniform script sample, divides cost by launches or treats possible reviews as finished releases. A missing comparable group leaves the relative advantage unknown.

**Keep.** Separate estimates for different work are useful. A documented incompatibility can exclude a script without a trial.

**Fix.** Restrict the comparison to overlapping cases and recompute unit costs and review capacity. Show the excluded work and any route with zero survivors.

### MEA-03.D Check whether the investment pays back

**Trace.** Check what already runs before pricing a change. Match new setup, support, renewal costs and displaced work to remaining eligible volume. Recalculate how much reuse would recover the investment.

**Flag.** The proposal assumes every repository can reuse the improvement or treats prepaid capacity as cash saved. Unknown future demand leaves a forecast conditional.

**Keep.** A low-volume check can protect a required outcome. An existing runner may suffice when a new service adds no measured benefit.

**Fix.** Price the smallest viable option. Recalculate with observed reuse and upkeep at the next batch or renewal and identify when to stop paying for the extra layer.
