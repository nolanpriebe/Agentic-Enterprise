# 5. Tests, formal checks and measurement

## Which test should you write first?

If you can afford only one kind of test, choose **end-to-end**. In a new codebase, cover the main user flow before building the second feature. In an existing codebase, cover the flow that breaks most often.

For checkout, verify both the confirmation and exactly one recorded charge. On a decline, verify that no charge occurred. On failure, report the step trace, a screenshot and one sentence naming the failed step. A timeout alone leaves the agent guessing.

Add **property tests** when a rule must hold across many inputs. Add **comparison tests** when a migration or rewrite must preserve behavior. Both give the agent an independent check on its work. A generator chooses the inputs or the old system supplies the expected results.

Use fast, reliable unit tests for individual pieces of logic. The feature can still fail when those pieces run together. See 4. Runtime verification for how to exercise the real product.

### Would the test catch a bug and survive a refactor?

Apply both questions to every test you write, change or keep. Start with five in the area you change most. Rewrite or remove tests that fail either check. If a brittle test guards a security or legal requirement, preserve its coverage. Before removing it, show that another test catches the same violation in the implementation. Keep any test the governing policy requires.

| What would you change? | What should the test do? | If it doesn't, look for |
| --- | --- | --- |
| Return a wrong value, skip an effect or trigger it twice | Fail | A loose assertion, an expected value computed by the code under test, or a check on data the test supplied itself |
| Change a private helper, internal call order or intermediate data while preserving observable behavior | Pass | Assertions that depend on implementation details |

Derive expected results from the requirement. Check what callers can observe and act on, including return values, error kinds, state they can read back and effects on outside systems. Check the error kind instead of matching message text. Pair each case where an effect must never occur with one where it must occur.

Avoid tests that depend on timing or unrelated global state, mostly exercise mocks or become obsolete with the fix. When removing a feature, verify the removal once. Skip a lasting test that merely records the deletion. If the feature’s return would violate a current requirement, test that violation through the public interface. Keep policy-required tests and the migration check for new references.

When the same agent writes the code and the tests, deliberately break the code and confirm a test fails. Mutation testing automates this check. Use coverage reports to find gaps. Never gate a change on coverage.

### When should you write the failing test first?

If you can reproduce the bug in a quick local test, start there.

1. Describe what should happen, what happens now, the affected path and the smallest way to reproduce the problem.
2. Pick the narrowest runnable check. Prefer the test level already used for that path.
3. Write the smallest test that catches the bug. Run it before the fix. If it passes or fails for the wrong reason, correct the test first.
4. Make the smallest production change that fixes the behavior and preserves nearby contracts. Rerun the test and confirm it passes.

For intermittent bugs, state exactly which behavior the test checks and make it deterministic where possible. Keep fixture changes narrow. If the bug reveals a wider problem, land the focused test and fix before tackling the wider problem. Never weaken an assertion or change the expected result to accommodate a bug.

Skip the new test if it requires extensive harness changes, brittle mocks, slow end-to-end infrastructure or production-only state. Use the closest runnable check, such as a targeted script or a reproduction that drives the product.

Report which check failed before the fix, how it failed and which run passed afterward. If you couldn't demonstrate the original failure, explain why and name the check you used. See the bug-fix workflow in 8. Direct the work.

### Which tests run after each change?

Keep the default suite fast enough to run after every small change so the agent can trace a failure to its cause. Run tests too expensive for that cycle once before committing.

Assign an owner to every intermittent failure. Investigate whether it exposes a product defect. Repair the test or replace its coverage before retiring it. Record why. Never hide a failure with retries, skips or sleeps.

**Merge queue only.** If the change didn't cause the failure, the queue may run one fresh build to unblock that merge alone. Report the intermittent failure immediately and preserve coverage while investigating it. See 6. Review and merge.

## How do you test inputs the author missed?

### Generate inputs and actions that could break a rule

Write each property in one sentence the behavior's owner agrees must hold for every input. Try thousands of generated inputs as a starting point. Report the smallest input that breaks the property.

| Property | What must hold? | Where to use it |
| --- | --- | --- |
| Round-trip | Decoding an encoded value returns the original | Parsers, serializers, storage formats |
| Invariant | After every operation, a condition still holds, such as a nonnegative balance | State machines, ledgers, counters |
| Idempotency | Running an action twice has the same effect as running it once | Migrations, normalization, retries |
| Equivalence | Optimized code returns the same result as a simple, correct implementation | Caches, fast paths, rewritten algorithms |

Keep the simple reference implementation in the test folder. A reviewer should be able to verify it by reading it.

For a running product, let the generator type long strings with mixed scripts and symbols, toggle settings, open dialogs over the screen or leave drafts unsent. Check every property after every action. Report the shortest sequence that triggers the failure.

When a service must preserve data through failures under load, try a monitored rehearsal before release in isolated staging that mirrors production. Let the agent use diagnostic traces to choose the next permitted disruption. For example, after a failover, check that a document reopens within the agreed time and still contains every acknowledged edit. Have the agent investigate each breach and replay the same scenario after a fix. Pause for human approval before any change that is hard to reverse. Keep a scripted test if it already exercises the same failures and checks the same guarantees.

### Compare against the old system

When a written specification has drifted, use the running system as the reference for a rewrite. A comparison (differential) test will also preserve old bugs.

1. Generate inputs or sample production traffic. Run each input through both systems.
2. Use the old output as the expected result. Normalize irrelevant differences such as whitespace.
3. Fix each remaining difference or obtain approval for a breaking change. List each approved case explicitly. Pass only when the list accounts for every difference.

## Where should tests live?

Make each test easy to find from the behavior it covers. One layout puts module tests beside the entry point and shared helpers and cross-module suites in `tests/`. Use registered adapters for remote dependencies. For policies with finitely many states, such as merge readiness, put a truth table beside the policy module. For file transformations, keep a **golden corpus** with one folder per case containing the input and every expected output. Check every tool change against it.

### What can a module test call?

| Mechanism in Reference A | Required check |
| --- | --- |
| M23 | Reach the module only through its entry point. Exercise every export. |
| M24 | Run one contract suite per port against every adapter, including the test adapter. |
| M25 | Use real local code or a local stand-in. Use registered test adapters for remote dependencies, clocks and random sources. |
| M26 | Refactors preserve base behavior. If a changed export prevents compilation, stop for supervised reshape review (M26). |

Never export an internal function solely for a test. If the entry point hides behavior you need to check, reconsider the interface. For direct tests of a complex algorithm, consider giving it its own module and entry point. See 2. Structure the codebase.

Before a refactor, identify the test that would fail if observable behavior changed (M26). If none exists, capture it at the public entry point. Pin the result a caller relies on, leaving private steps free to change.

### What should a production failure change?

An alert or error report can trigger an automated line (10. Automation). An incident can prompt a new check or a checklist item triggered by relevant diffs (6. Review and merge and 3. Guardrails and corrections). Leave usability testing, penetration testing and threat modeling to people or a separate security practice. Reference B lists the question each test answers and where it belongs.

## Formal verification

### Which failure would hurt users most and rarely show up in tests?

Verify that behavior first. Look at concurrency, retries, state machines, parsers and unsafe code. Treat a formal check as one more L4 check. Its result covers only the stated property and bounds.

Choose the least costly tool that answers your question. Prefer one the developers can install and run. Tell the person who requested the work which tool you chose, why and whether the language lacks a verifier.

| Question | Tool |
| --- | --- |
| Can events arrive in a harmful order, as with notifications across devices? | Use a model checker to explore a small design model and check that the design handles every state. |
| Does the implementation handle every input? | Run a verifier on the code itself. If the language has none, test generated inputs against the real code. Never substitute a hand-written model of the function. |
| Must the property hold at every size, as when a list renderer must never flicker? | If a bound won't suffice, prove the implementation correct one logical step at a time. |

### What must the next agent be able to verify?

Leave a skill in the codebase so the next agent can find and run affected checks, distinguish bugs from modeling errors and update checks when behavior changes intentionally. When a separate model could omit a possible event order, try replaying recorded runs from the covered revision through the model. If it rejects an observed sequence within scope, treat the affected guarantee about the code as unverified until you resolve the mismatch. Matching samples alone cannot establish full agreement. Skip this replay when the verifier checks the transitions directly in the implementation.

- State the property and the harm in one plain sentence each. Specify the bounds and exclusions.
- Map model steps to code. Treat a step as indivisible only if the code guarantees it. Record the files and functions each check covers and the commit where you last confirmed the match.
- Provide one command fast enough to rerun on every relevant change.
- Treat failures as findings until investigated. Describe each counterexample as a short sequence of steps using the code's own terms. Never weaken a property or model to get a pass.

Before handoff, break each property in an authorized, isolated copy of the code. If the check misses it, fix the check and repeat with the same fault. Discard the copy and confirm the original results return. On a read-only task, use an existing fixture and mark the skill as a draft until tested on real code.

Report what you verified, the tool and why you chose it, the bounds, findings in plain language, the command and what remains unchecked. Leave product files untouched unless the task authorizes edits.

For a theorem, show which smaller claims the result depends on. Flag unfinished steps, unproved assumptions and checks the tool skipped. A diagram helps a reviewer read a proof. Rebuild the proof and inspect its assumptions before relying on it.

### When does a passing check need another review?

After a merge or refactor touches verified code without rechecking it, run the **Formal verification maintenance pass** in Reference C. A stale check can still pass.

1. Run each check unchanged. Compare its description with the current code. Write any necessary updates from the code before rerunning.
2. Keep the bounds unless the change invalidates them. Report any reduction.
3. For a pass, demonstrate that the check can still fail. For a failure, replay the counterexample against the real code before calling it a bug.
4. Mark each check **in sync**, **updated**, **bug** or **blocked**. An updated check can also reveal a bug. Advance the recorded commit only after confirming the check matches that revision. Never advance it for a blocked check.

Submit verification updates separately from any requested product fix.

## Statecharts

### Can a sequence of user actions break the owner's rules?

For a flow with many states, such as checkout, ask the owner to state each rule in their own words. Use a model checker to explore every order of actions within the bounds and find the shortest sequence that breaks each rule.

Draw the chart from the checked model so the owner can judge each path without reading code. Label steps as user actions such as “You press Pay.” Aim for about 20 arrows initially. Keep the model small and bounded, but never merge states that break different rules. If the model can't express a rule, extend the model. Never weaken the rule.

Replay each failing path against the real code. If the failure doesn't reproduce, assume the model is wrong until shown otherwise. Test the statechart tool itself with a golden corpus. See **Statechart review** in Reference C.

## Benchmarks and costs

### Would a failing result turn the dashboard red?

A release index can list every requirement as passed while a linked report says the run failed. Try an empty report, an explicit failure and a pass from another build. None establishes a pass for this build. Also try a genuine pass. Check the result and its revision before counting a success. A skipped or unavailable run belongs in the denominator of attempted work and outside the count of successes.

### Did the benchmark measure successful requests?

A server that rejects requests quickly can look faster. Before acting on throughput, latency, a reported speedup or a regression, check what the run actually measured.

- Before running, write the claim as you'd publish it, the result that would change your decision and the noise floor.
- Read the script. Identify what it times, counts and ignores. Check machine load. If you can't stop competing work, interleave the alternatives so both see the same noise and disclose the interference.
- Check the method and counts first. If either is unreliable, the comparison is inconclusive. For a valid comparison, report no measurable difference when the spread exceeds the effect.

For evaluations, including reviewer scores in chapter 6, check whether every run completed the task, the gap holds across trials and models, and the scenario matters. Before a disputed coding case decides which agent to use, trace the expected behavior to the brief or the repository available to the agent at the starting revision. Keep the check if that evidence resolves the ambiguity. If the grader contradicts the task, imposes an undiscoverable requirement or accepts an incomplete fix, treat any comparison that depends on the case as inconclusive. Correct the case between comparisons and rerun all candidates.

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

Only B meets the target. Repeat the comparison before choosing a default (chapter 8).

1. Set the cases, pass criteria, time limit, retry limit and minimum pass rate in advance.
2. Assign one ID per case, configuration and trial. Keep it through retries, repairs and model switches. Count one acceptance at most per ID.
3. Count all attempts, tools, compute and verification. Count shared charges once. Track human review and repair separately unless you use a common labor rate.
4. Divide spend by accepted tasks. With no acceptances, report spend and zero passes. The ratio is undefined.

Report acceptance rate, elapsed time, human minutes and cost. Check whether savings shifted work to people. When an agent must handle the same task consistently, also report how many cases passed every independent trial and how many trials each had. One success among several attempts can establish that a case was solved within budget only if the workflow can identify and use a correct result within those limits.

## Audit

**Decision.** Would the test detect both a missing effect and an extra one?

**Inspect.** For one operation, compare a permitted case with a prohibited one. Find what the tests observe after each call.

**Gap.** Checkout reports success while the test would accept zero or two charges. A confirmation screen alone cannot establish the count.

**Accept.** The assertions count charges for approved and declined payments and still work after a private helper changes.
