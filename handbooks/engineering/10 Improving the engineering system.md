# 10. Improving the engineering system

<a id="ch-05"></a>

[Contents](00%20Start%20here.md) · [CH-05](#audit) · [Mechanism catalogue](11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) →

When a defect reaches users after a passing review, adding another review can repeat the same mistake. Trace the request back from the affected release. Where did the team first have enough information to tell a good change from a bad one? Which decision would have stopped the release?

## Where did the defect get through?

Reconcile incidents, abandoned attempts, human corrections and accepted work. Include repairs made without rollback. Group by the first decision that failed, even when several teams reported different symptoms. Contain serious faults immediately, including existing ones. Rank recurring causes by the harm and effort a correction could prevent. Count a new regression only when comparison with the previous version supports it.

| Evidence | Likely repair | How to challenge it |
| --- | --- | --- |
| The candidate passed, but another package shipped. | Bind publication to the verified artifact (chapter 8). | A different digest must trigger fresh verification. |
| The required check never ran on this revision. | Repair the required gate and its trigger (L3). | An empty, skipped or stale report must hold the release. |
| The right check ran and missed a real input. | Replay that input at the public contract (L4). | The shipped failure must recur before the fix. Include a nearby valid input. |
| Several callers made the same conversion incorrectly. | Move the conversion to one owner (L1) or distinguish the units in types (L2). | Check every writer, including generated clients and repair jobs, for a remaining bypass. |
| The rule depends on an ambiguous promise to customers. | Route the decision to the contract owner (L6) and record the result where the next reviewer will look (L5). | Give the next reviewer the ambiguous case and a routine one. Check which reaches the owner. |

In the fictional migration two of the first ten services rolled back. The consumer checks passed on the candidates that actually shipped. The fixtures missed one input that changed rounding and another that produced an unreadable message. Save the triggering values in permitted test data. Compare exact amounts under the agreed rounding rule and use the affected consumer's parser. A writer reading its own output could miss both faults.

Confirm that each missed input fails on its faulty revision and passes on the actual repaired candidate. Verify unaffected messages too. Follow [the pilot restart conditions](09%20Progressing%20toward%20autonomous%20engineering.md#what-happens-when-several-services-fail) before widening the rollout.

## Which step can the team retire?

When the model, tool, policy or workload changes, identify one optional step and the specific error it prevented. Compare the current procedure with that step omitted on the same starting revisions, keeping required safeguards in both. Include the original defect, a clean alternative, a case that must stop and a new variant withheld during editing. Look for missed faults, extra interventions, human repair work and late failures before recommending removal.

Count cases where the step had a chance to catch the problem. Before the trial name the eligible population, follow-up period and maximum risk the owner will accept. Suppose a step catches a fault in one of five eligible cases. With independent cases at that same rate, four cases give about a 41% chance of never seeing the fault (0.8 multiplied by itself four times). Several retries of the same input supply much less information. Keep the protection if the evidence cannot exclude an unacceptable loss. For rare serious faults, require deliberate challenges in isolation as well as evidence from routine work.

In this pilot, consumer checks already run before draft publication. Keep them. If reviewers manually repeat the same comparison, test whether they can skip just that repetition. Include a case with an omitted reader. If the build takes its list from the change itself, both versions can miss the omission. Protect the source of that list first. Consider dropping the duplicate comparison only if both procedures catch the omission and accept a legitimate retirement. Measure the review time actually saved. Keep required approvals and the regression cases. Change protected guidance through M35 and evaluate reviewer changes through M40.

After removal, compare the next similar changes over the same observation period. Restore the protection or narrow the eligible work if the fault returns or repairs move to another team. For a second team, see “Check whether both teams can run at once” in **Measurement & Adoption**, chapter 6.

## Benchmarks and costs

### Would a failing result turn the dashboard red?

A release index can mark every requirement passed while a linked report shows a failure. Test an empty report, an explicit failure, a pass from another build and a genuine pass. Only the genuine pass for this build establishes a pass.

Verify the result and its revision before counting a success. Keep skipped or unavailable runs in the denominator of attempted work and outside the success count.

### Did the benchmark measure successful requests?

A server that rejects requests quickly can look faster. Before acting on throughput, latency, a reported speedup or a regression, check what the run actually measured.

- Before running, write the claim as you'd publish it, the result that would change your decision and the noise floor.
- Read the script. Identify what it times, counts and ignores. Check machine load. If you can't stop competing work, interleave the alternatives so both see the same noise and disclose the interference.
- Check the method and counts first. If either is unreliable, the comparison is inconclusive. If the result changes direction between repeats, examine paired differences and uncertainty before claiming an improvement.

For evaluations, including reviewer scores in chapter 8, check that the task matters and that each run completed it. Does the difference hold across trials and models?

Resolve disputed expectations from the brief or the repository available to the agent at the starting revision. If the grader contradicts the task, imposes a hidden requirement or accepts a partial fix, mark affected comparisons inconclusive. Correct the case between comparisons and rerun all candidates.

### How many benchmark runs do you need?

Alternate matched runs per option. Five per side is an initial example. Compare the medians and ranges. If the results are close, use a rank-based test or the benchmark tool's statistics.

Use **The benchmark checklist** in Reference C for all seven checks before you recommend an option, report a regression or publish a speedup.

One run is enough only when someone asks for a rough estimate. Say you ran it once. Still count errors and verify that the timed code did the work (checks 4 and 7).

### Report the conclusion first

Lead with **faster**, **slower**, **no measurable difference** or **inconclusive**. Explain what's missing if the result is inconclusive.

Report an inconclusive result if either option ran untuned, you could not verify the error or work counts, or you cannot explain the claimed difference. An untuned comparison cannot justify choosing a tool.

Report the value, unit, run count, range and limiting factor together. Use one headline number in the change description and link the full results. Name the operation that improved and disclose any slowdown or increase in resource use that could change the decision. Leave other measurements in the linked report.

### Measure cost per accepted task

In a separate illustrative comparison, two configurations try the same ten fixes. Each fix must pass frozen checks on time. The target is 90%.

| Measure | A | B |
| --- | --- | --- |
| Initial attempts | USD 20 | USD 40 |
| Retries, tools, compute and verification | USD 16 | USD 5 |
| Total spend | USD 36 | USD 45 |
| Accepted on time | 6 of 10 | 9 of 10 |
| Cost per accepted fix | USD 6 | USD 5 |

Only B meets the target. Repeat the comparison before choosing a default (chapter 7).

1. Set the cases, pass criteria, time limit, retry limit and minimum pass rate in advance.
2. Assign one ID per case, configuration and trial. Keep it through retries, repairs and model switches. Count one acceptance at most per ID.
3. Count all attempts, tools, compute and verification. Count shared charges once. Track human review and repair separately unless you use a common labor rate.
4. Divide spend by accepted tasks. With no acceptances, report spend and zero passes. The ratio is undefined.

Report acceptance rate, elapsed time, human minutes and cost, and check whether savings shifted work to people. Count a retry success only if the workflow can identify and use the correct result within budget.

To assess reliability, report how many cases passed every independent trial and the trial count per case.

Before relying on a benchmark, verify that its tests count the effects the user cares about. The [interface tests in chapter 4](04%20Making%20correctness%20observable.md#which-test-should-you-write-first) should catch a missing action and a duplicate, even if both runs report success.

**Capability.** Teams can trace failures to the first missed decision and compare simpler workflows on the same cases, counting all attempts, repairs and accepted outcomes.

## Audit

**Scope.** Keep the audit read-only. Each Fix is a proposal for separately authorized work. Cover the engineering decisions to add, change, keep or retire a check, skill, tool or delegation step. Include recurring failures with no proposed repair, benchmark claims and any rollout decisions they support in the review window.

**Inventory.** Reconcile incident and correction histories with changes to checks, task records, raw results, release and repair histories and any cited cost data. Work back from failures as well as forward from reported gains. Use read-only records.

**Gaps.** Separate a demonstrated defect from unknown attribution, missing trials or incomplete follow-up. A team without a cost comparison has no cost claim to verify. Missing production history leaves a promised benefit unverified.

**Coverage.** Use one unit per failure class or improvement decision and link related trials and outcomes. Group only identical evidence. Report unresolved cases and withheld data. For a new system identify the baseline and first comparison that would justify a change.

### CH-05.A Find the first failed decision

**Trace.** Trace each escaped fault or repeated correction from the observed outcome through the delivered artifact, verification inputs and decision to proceed. For a rollback, look for the triggering input class, its failure on the shipped revision and its result on the proposed fix. Compare with a healthy case.

**Flag.** A skipped check earns a duplicate test, a stale build gets credit or multiple symptoms disguise one unprotected decision.

**Keep.** An existing gate may need only a corrected input. Keep judgment with an owner where no automatic distinction is reliable.

**Fix.** Recommend the smallest effective change at the responsible level (M39). Specify the original failure, the corrected result and a valid case the change must leave alone.

### CH-05.B Challenge the success signal

**Trace.** Match each reported pass to its revision, raw output and observed effect. Inspect how the result handles a missing, duplicated or forbidden action and a failed or empty report.

**Flag.** A confirmation screen counts as exactly one charge, a fast rejection counts as completed work or a pass from another build satisfies the decision.

**Keep.** An interface test that observes one approved charge and zero declined charges survives a private rewrite. Use chapter 4 for the detailed test design.

**Fix.** Specify a bad report and missing and extra effects alongside a true pass. Require the same reporting path to reject the false successes and retain the valid one.

### CH-05.C Check the comparison

**Trace.** Inspect starting revisions, task mix, hidden answers, grader, actual timed work, resources and repeated results. Compare relevant user paths, adverse outcomes and the planned decision threshold.

**Flag.** A new case mix, skipped work, changed limit or leaked answer explains the gain. A single estimate presented as a reliable improvement lacks support.

**Keep.** A labeled exploratory run can locate a bottleneck. Matched production observations may already answer the question.

**Fix.** Recommend restoring the missing control and describe interleaved repeats on the affected workload. Name the useful result and tradeoff that could reverse the choice.

### CH-05.D Recompute accepted work

**Trace.** Join every attempt, retry, verification and repair to the original task and configuration. Compare unique on-time acceptances to total charges and human effort over the same window.

**Flag.** Failures vanish from spend, a retry becomes a second success, zero acceptances yield a price or review labor shifts unseen to another team.

**Keep.** A local comparison may report time and charges separately. An unavailable rate limits monetization without invalidating observed time.

**Fix.** Recompute with one acceptance per task per trial. Specify a retry success, an exhausted task and a zero-pass group to verify the calculation.

### CH-05.E Check a proposed removal

**Trace.** Compare existing trials with one optional step omitted on matched prior defects, clean cases and required stops. Count eligible opportunities and compare follow-up with the agreed risk limit. Inspect downstream repairs and the approval path for guard changes.

**Flag.** An average gain hides a lost protection, both variants skip the disputed step or a required approval disappears.

**Keep.** A shorter procedure can keep the same rejection and acceptance behavior. Retain a unique safeguard when proof is thin.

**Fix.** Propose a bounded comparison with a held-back variant and a follow-up window. Name the result that would restore the step or return the task to supervision.
