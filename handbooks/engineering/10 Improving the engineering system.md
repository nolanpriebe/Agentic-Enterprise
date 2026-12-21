# 10. Improving the engineering system

<a id="ch-05"></a>

[Contents](00%20Start%20here.md) · [CH-05](#audit) · [Mechanism catalogue](11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) →

Use the task, candidate revision, release and outcome to find what the team missed. In the migration, one release changed rounding. Another produced messages the consumer could no longer read. First check whether the consumer tests ran on the shipped revision. A skipped run calls for a change in the release process. In this case the tests passed, but the fixtures missed both inputs. Add them to the test suite. Run each against the faulty revision and its fix. Verify that a correct change still passes.

When a model improves, try the same work without one optional instruction, skill or review step. Compare failures caught, false alarms and human effort before retiring it. Keep required approvals and permissions in force. The campaign owner uses **Measurement & Adoption** to weigh review capacity, cost and quality before resuming.

## Benchmarks and costs

### Would a failing result turn the dashboard red?

A release index can mark every requirement passed while a linked report shows a failure. Test an empty report, an explicit failure, a pass from another build and a genuine pass. Only the genuine pass for this build establishes a pass.

Verify the result and its revision before counting a success. Keep skipped or unavailable runs in the denominator of attempted work and outside the success count.

### Did the benchmark measure successful requests?

A server that rejects requests quickly can look faster. Before acting on throughput, latency, a reported speedup or a regression, check what the run actually measured.

- Before running, write the claim as you'd publish it, the result that would change your decision and the noise floor.
- Read the script. Identify what it times, counts and ignores. Check machine load. If you can't stop competing work, interleave the alternatives so both see the same noise and disclose the interference.
- Check the method and counts first. If either is unreliable, the comparison is inconclusive. For a valid comparison, report no measurable difference when the spread exceeds the effect.

For evaluations, including reviewer scores in chapter 8, check that the task matters and that each run completed it. Does the difference hold across trials and models?

Resolve disputed expectations from the brief or the repository available to the agent at the starting revision. If the grader contradicts the task, imposes a hidden requirement or accepts a partial fix, mark affected comparisons inconclusive. Correct the case between comparisons and rerun all candidates.

### How many benchmark runs do you need?

For a comparison, alternate at least five runs per option. Compare the medians and ranges. If the results are close, use a rank-based test or the benchmark tool's statistics.

Use **The benchmark checklist** in Reference C for all seven checks before you recommend an option, report a regression or publish a speedup.

One run is enough only when someone asks for a rough estimate. Say you ran it once. Still count errors and verify that the timed code did the work (checks 4 and 7).

### Report the conclusion first

Lead with **faster**, **slower**, **no measurable difference** or **inconclusive**. Explain what's missing if the result is inconclusive.

Report an inconclusive result if either option ran untuned, you could not verify the error or work counts, or you cannot explain the claimed difference. An untuned comparison cannot justify choosing a tool.

Report the value, unit, run count, range and limiting factor together. Use one headline number in the change description and link the full results. Name the operation that improved and disclose any slowdown or increase in resource use that could change the decision. Leave other measurements in the linked report.

### Measure cost per accepted task

Two configurations try the same ten fixes. Each fix must pass frozen checks on time. The target is 90%.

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

## Audit

**Decision.** Would the test detect both a missing effect and an extra one?

**Inspect.** For one operation, compare a permitted case with a prohibited one. Find what the tests observe after each call.

**Gap.** Checkout reports success while the test would accept zero or two charges. A confirmation screen alone cannot establish the count.

**Accept.** The assertions count charges for approved and declined payments and still work after a private helper changes.
