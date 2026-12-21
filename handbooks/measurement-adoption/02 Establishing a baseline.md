# 2. Establishing a baseline

<a id="mea-06"></a>

[Contents](00%20Start%20here.md) · [MEA-06](#audit) · [3. Understanding adoption](03%20Understanding%20adoption.md) →

Ticket age makes a poor estimate of labor. A change can wait a week for release while its author works on something else. Two reviewers can spend an hour each on that same change in a single afternoon.

## Build a comparison before the trial

Take a dated copy of the incoming queue and the rules in force at the time. Identify the usual route for each kind of work, including any scripts or local assistance already in use. If people already use agents, compare the proposed change with that mix. Calling the whole earlier period manual would overstate how much changed.

Choose the unit, starting event, deadline and test of success before looking at results. Follow the same arrivals through delivery and later problems. At the returns desk the clock starts when the request arrives. A clerk who picks up an old request inherits the wait. Keep unanswered requests. Count cases already waiting at the start separately so a push to clear old work cannot masquerade as faster service for new arrivals.

Before comparing teams, separate work that faces different constraints. For a migration, check the encoder, consumer, owner and release window. For returns, check split orders, shift and staff experience. A surge of easy orders can lift the average even if each group slows down. Where a group has no comparable work, leave its change unknown.

## Start without history

If past tickets lack hours, choose cases from intake before asking who worked on them. Include ordinary cases, handoffs and failures. Reconstruct short intervals of active work with the people involved, or have them note time on the next cases under the current process. Distinguish measured time from estimates. If you deliberately pick difficult cases, report their burden separately. To estimate the queue total, multiply each group's mean effort by its actual volume and show how the cases were chosen.

For a separate planning example, suppose a week’s 60 requests include 45 simple and 15 split returns. A timed sample averages four and twelve staff minutes respectively. The estimate is 45 × 4 + 15 × 12 = 360 minutes. Averaging equal samples from each group and multiplying by 60 would give 480. If a second reviewer might spend up to five more minutes on each split order, the estimate could reach 435 minutes. That range reflects one missing step. It says nothing about variation between weeks.

When earlier records are unusable, observe the ordinary route alongside the pilot on comparable work. If even that is impossible, report what the new process delivered and cost. [Chapter 4](04%20Measuring%20productivity%20and%20quality.md#what-if-nobody-did-the-work-before) covers work nobody attempted before.

## Comparable baseline

The fictional migration team finds twelve existing services from a previous manual migration, separate from the current 100. The work involved similar custom encoders. Keep the earlier period visible because staff, tooling and traffic may have changed. A service created on the new library never needed an upgrade.

For this comparison an upgrade holds if its first release serves the relevant consumer successfully, preserves the agreed behavior and stays deployed for seven days. The receiving team confirms what it read. The service owner checks incidents and rollbacks before counting the upgrade. A quiet consumer leaves compatibility unverified. For a monthly job, wait through its next normal use and compare on the same longer window. Track serious late failures even after closing the original comparison.

| Previous migration | Evidence in the example |
| --- | --- |
| Existing services attempted | 12 first releases |
| Staff time across all 12 services | 36 hours authoring, 18 reviewing, 6 releasing, 6 repairing |
| First releases that held | 11 of 12 held for seven days with confirmed consumer reads and matching values. One rolled back. |
| Effort per service attempted | 66 ÷ 12 = 5.5 hours |
| Effort per lasting upgrade | 66 ÷ 11 = 6 hours, or $600 at $100 per hour |

The team already pays for ordinary builds and tests on all three routes. Manual and scripted changes fit that allowance. [Chapter 5](05%20The%20economics%20of%20agent%20work.md#price-the-real-alternative) counts additional charges on each route, including extra builds and tests. If manual changes also incur fees, add those before comparing costs.

The six repair hours restored the old version. The service still needed migration. If a repaired release later holds through its own observation window, mark that service complete and account for the added effort. The first release still failed in the original comparison. If no upgrade holds, report the effort and zero successes. Cost per success is undefined.

## Locate the bottleneck

For each case, line up receipt, first draft, review request, decision and release. Measure time waiting for review separately from time spent reviewing. Count both reviewers' active minutes, and allocate shared meetings once across the affected cases. Include help from other teams and later repair. Check unfinished work and the oldest wait alongside completed cases. Faster drafting may simply move the queue to a team that releases every other week.

At the invoice desk, suppose staff spend 15 minutes drafting, ten checking and ten posting. Cutting drafting to five minutes lowers effort from 35 to 25 minutes. If both versions reach the same Tuesday approval batch, the customer waits just as long. For a case that would otherwise miss Tuesday and wait until Friday, the same ten minutes could change delivery by three days. Check how many cases fall near the cutoff.

If the decision depends only on meeting a deadline, reliable send times may settle it. Stop collecting detailed time notes when they no longer affect a staffing or cost decision.

[Continue to chapter 3](03%20Understanding%20adoption.md) →

**Capability.** For similar arrivals, teams can establish what the usual route delivers through follow-up, separating elapsed time from staff effort and measured hours from estimates.

## Audit

**Scope.** Work from read-only records. Use one item per proposed baseline for a team, work type and period. Include groups in the intended rollout even when they lack history. Identify the decision each comparison supports.

**Inventory.** Reconcile intake and the opening backlog with work assignments, prior tool use, release or send records, time samples and downstream incidents. Check missing days against source availability and match renamed services. If people reported their own effort, compare the questions and who answered.

**Gaps.** Flag a known mismatch that changes the comparison. Missing access leaves the affected measure unknown. A team can establish delivery without measuring labor or describe new capacity without a historical rate.

**Coverage.** For each group cite dated counts, selection, clocks, effort source, follow-up and exclusions. Separate measured, estimated, missing and pending results. Combine only groups sharing the same proof and show their weights. For new work identify the first feasible observation.

### MEA-06.A Reconstruct comparable intake

**Trace.** Rebuild the eligible group from arrivals and prior service versions. Compare its mix, staff, tools and selection dates with the trial, including unfinished work.

**Flag.** The baseline counts new services as upgrades, drops unsuccessful assignments or calls an already assisted process manual.

**Keep.** A previous period can describe similar work with its differences stated. An inaccessible roster leaves staff mix open.

**Fix.** Separate mismatched groups and reconcile the remaining counts with intake. Recompute the comparison for groups represented on both sides.

### MEA-06.B Separate effort from elapsed time

**Trace.** Match a normal case and a handoff or repair to timestamps and active minutes by contributor. Group all attempts under the original work and reconcile the stage totals, including shared review. For cost claims, check which fees the baseline includes.

**Flag.** Ticket age becomes labor, simultaneous reviews count as one person, the baseline alone excludes extra fees or another team's repairs disappear from the cost.

**Keep.** A bounded manual sample with stated uncertainty can support an estimate. Reliable timestamps alone can establish elapsed time.

**Fix.** Propose timing the missing step on the next comparable cases. Recalculate total effort at the plausible low and high values and show whether the decision changes.

### MEA-06.C Verify lasting results

**Trace.** Link each first release or reply to actual use, corrections, reversals and the observation cutoff required by the claim. Check what repairs restored and whether the latest verified state differs from the first result.

**Flag.** A silent consumer counts as verified, or a successful retry erases a failed first release and its effort.

**Keep.** A count of recorded rollbacks can stand alone. Leave exposure and open windows unverified with the next check date where known.

**Fix.** Separate confirmed, failed and unresolved cases. Rebuild the rate after equal follow-up and check that one repaired service contributes at most one eventual upgrade.

### MEA-06.D Test the basis for an estimate

**Trace.** Compare the sampling rule and case counts with actual arrivals. Rebuild any extrapolation using the observed workload mix and inspect assumptions where history is absent.

**Flag.** A team scales volunteer recollections to the entire queue or assigns a historical savings figure to work it never did.

**Keep.** A deliberately difficult sample can describe those cases. A new team may plan a concurrent comparison or make no savings claim.

**Fix.** Restrict the estimate to represented work or propose a prospective sample by group. Check the total against the next observed batch before extending it.
