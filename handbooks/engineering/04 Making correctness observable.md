# 4. Making correctness observable

<a id="ch-04"></a>

[Contents](00%20Start%20here.md) · [CH-04](#audit) · [5. Engineering constraints](05%20Engineering%20constraints.md) →

An agent can edit code and weaken tests in one commit. Verify live execution, stored state, and external contracts independently for the exact candidate revision. Check public interfaces (M23) against base-branch behavior (M26). Keep existing checks if they already reject the same faults.

Run representative, sanitized payloads through the old and new versions of the same public interface to catch unapproved rounding shifts. Run the compatibility test at the downstream consumer with its real parser before release. Include a value at a rounding boundary. Compare the bytes the service emits and the value the consumer reads against the agreed contract.

A shopper can add an item from a product page or from search results. If the agent checks only the product page, the cart change is still **inconclusive**. Run every entry point in the feature map and capture what happens.

## What counts as proof?

### Run the real product and capture the result

Before every commit, run the product’s verification skill. Use the changed feature and inspect the result. Builds, passing tests, cached results and the agent’s own report cannot substitute for evidence from this run.

Give the agent one command to bring up a repeatable environment with seeded data and test users. Pick one control tool per surface.

| Surface | How to exercise the change |
| --- | --- |
| Web | Automate a real browser |
| Mobile | Use device controls on a simulator or emulator |
| Desktop | Operate the application through screen-level controls |
| Backend or service | Start the service locally and call it |
| No screen | Use a test harness that calls the product’s programming interface |

### Check what the test actually observed

When a check fails or passes too easily, inspect the check first and script it so others can repeat it. Wait for the result or the screen’s empty state, never a fixed sleep.

Reading the draft input confirms only what you typed, so check what the product renders after submission. Verify what dry-run and test modes actually skip, since some still contact the network.

Keep the evidence accessible from the change. Identify the build, feature, entry point and verdict. One option is an untracked `artifacts/` directory with a link to the retained run.

| Action | Capture |
| --- | --- |
| Interface action | Accessibility tree snapshot and screenshot showing the product’s identity |
| Command-line action | Command, standard output, standard error and exit code |
| Stored data change | A second, read-only view of the stored value |

### Which verdict fits the evidence?

| Verdict | When to use it |
| --- | --- |
| **Pass** | Every required path ran and produced the expected result. Note any nonblocking follow-ups. |
| **Fail** | The observed behavior broke a requirement. List what must change. |
| **Inconclusive** | Required evidence is missing. For each unreachable path, give the attempted command and unmet precondition. Mark skipped paths as skipped. |

Never hide a failure or count an inconclusive result as a pass. Add “Needs a person” to any verdict that requires human attention. It routes the result without changing the verdict. See Chapter 8 for the evidence reviewers need.

## The verification skill

Keep one shared skill per product beside its code. Generate it as soon as a new product runs. For an existing product without a skill, fix any build or startup failure first, then generate the skill now.

Have the agent inspect the repository to identify the surfaces, launch commands, controls, observable results and isolation options. Ask a person only what the code cannot answer. Write for an agent seeing the product for the first time mid-task. See *Generate the verification skill* in Reference C.

### Build the skill from six parts

| Part | What the skill must specify |
| --- | --- |
| Launch | Give the exact command, observable signs the product is usable and teardown steps. From an empty data directory, run migrations, seed data and sign in. For short-lived terminal programs, build once and isolate each drive in a fresh session. |
| Health check | One read-only command confirms the process is up, the build is right, this run owns the port and sign-in is valid. Require a pass before the first drive, after any failed drive and whenever the instance behaves unexpectedly. |
| Drive | Give actual commands and control identifiers from this repository in the order of preference below. |
| Evidence | Capture the user action and resulting state. Check side effects such as files, rows and messages. Use mocks only where production already isolates the external system. |
| Cleanup | After every attempt, including failures, stop only what the run started as soon as it’s no longer needed. Never stop processes by name. Remove temporary instances and scratch state. Preserve all evidence. |
| Helpers | Make every shipped script executable and show its invocation in the skill. |

If an unrelated missing asset blocks startup, the skill may create it. Label it as verification scaffolding and remove it during cleanup.

### How should the agent find a control?

Use the first available handle in this order.

1. Accessible role and name or a purpose-built data attribute.
2. Registered keyboard shortcut, which also tests the power-user path.
3. Style-class selector as a fallback.
4. Coordinates taken from a fresh screenshot.

Use test-only IDs only when the feature file names them. Never rely on generated style names, changing hashes, child positions or tree position.

### What belongs in the repository?

In `SKILL.md`, name the tasks that trigger the skill and the environments where the agent skips it unless asked. Keep automatic discovery enabled unless the project requires an explicit call. Either way, the committing agent must run the skill before commit if it has not run on the current changes, and report an unavailable check as inconclusive.

Include a quick start with setup, restart, info, diagnose and cleanup commands in order, plus a help flag listing other commands.

```text
.agents/skills/verify-<app>/
├─ SKILL.md                 header, capabilities, flows, quick start
└─ references/
   ├─ features/
   │  ├─ index
   │  ├─ <feature>          one file per user-facing feature
   │  └─ cross-cutting-flows
   └─ ...                   protocol recipes, remote setup, flag overrides,
                            remote reproduction, runtime diagnosis, instance isolation
tools/control-<app>/
├─ control-<app>            single command-line entry point
├─ lib/                     separate modules for paths, launch, connect, watch,
│                           build freshness, profile data and safety
└─ test/                    control tool tests
artifacts/                  run evidence
```

See Chapter 6 for skill discovery and format. In automation, the triggered agent starts the product on its own machine and uses the same skill and tool (Chapter 9).

Keep skill and map edits separate from ordinary product changes. Both are guard files on protected paths (M35). An agent may never merge those edits. A human owner must merge them under Chapters 5 and 8.

## The feature map

Have an agent explore the code and draft files for the three to five most used features. Drive each feature and correct its file. Use the names people say, including aliases, so an agent can match a vague report or screenshot to the right path. Describe what users see and do. Leave implementation details for the agent to discover at runtime.

### Which setup steps apply to every feature?

Give the index five parts.

1. **Purpose** — what the map helps the agent verify.
2. **Baseline** — a healthy signed-in session, a known starting view, no obstructions and the default layout. Feature files can override these defaults.
3. **Driving conventions** — how to wait, when to evaluate scripts and which actions count as manual.
4. **Proof rules** — require a run-specific data directory and an instance the run started, subject to the single-instance exception below. Require the attempted command and missing precondition for unreachable paths. Never credit a skipped path based on another path.
5. **Coverage** — list the features and identify journeys spanning features.

Point to `SKILL.md` for commands and selectors. See *Feature-map index contents* in Reference C.

### What must each feature file cover?

After one opening paragraph, use four fixed sections.

- **Sub-features** lists the user’s tasks.
- **How to get to it** lists every entry point.
- **Driving it** opens with one preconditions line referring to the index baseline and naming overrides. Pair each user action with the exact command and the result an observer can see.
- **Gotchas** records missing preconditions and why a journey failed. Keep the failure visible. Never weaken the journey to get a pass.

Expand the map until it meets this checklist. See *Feature file template and worked example* in Reference C.

- [ ] Every reproducible user-facing feature has a file with a user path, controls and reset.
- [ ] Handles follow the preference order above.
- [ ] Files specify the root selector, gates, edge conditions, platform-specific inputs, states, setup and read-only cross-checks wherever applicable.
- [ ] Each file states screenshot and recording requirements.
- [ ] Files identify wrong surfaces, dead ends and safe environment translations.

## The control tool

Route all product interaction through the surface’s reusable command-line tool. Build on the platform’s debugging or simulator interface. Test the tool itself. Provide a few commands that work together and expose more options through subcommands. For dry runs, errors, help and machine-readable output, follow Chapter 6 and *Script conventions for agents* in Reference C.

### What must the control tool do?

The tool must launch the product, exercise its interface, follow mapped journeys, inspect state, capture evidence, measure performance and clean up. For visual interfaces, include screenshots and video. See *Control tool capability contract* in Reference C for the eight guarantees.

- Before each run, declare capabilities and identify which map sections the tool can and cannot drive.
- Exercise real user actions. Never use internal setters, hidden methods, test-only endpoints or direct storage writes. Never inject changes to create a symptom.
- Fail closed. Cap retries and report startup failures.
- Give the baseline and patched builds identical environment inputs.
- Keep credentials out of logs and captures.
- Use an isolated test environment for writes. Keep production read-only.

### Which instance can the agent drive?

By default, drive only an instance this run started, with its own port and a data directory named for the run ID. **Refuse a second driver** on any instance.

Only if the product cannot run a second copy may runs share an instance. Document that exception in the skill. Remove the run’s leftover state and leave the shared instance running.

For parallel working copies, implement these checks and controls (see Chapter 7).

| Command or check | Required behavior |
| --- | --- |
| Setup | Use the project’s exact pinned runtime version. Exit on mismatch. |
| Context | Use one cheap check to distinguish a secondary working copy from the main checkout. |
| Instance selection | Every command accepts a flag selecting the copy’s derived port and profile directory. In a secondary copy, refuse launch or connection without it to protect the developer’s session. Allow an explicit endpoint option to target another instance deliberately. |
| Diagnosis | One read-only command reports context, port owner, file watcher status, build freshness and whether extensions are compiled. |
| Sign-in | Offer an optional command to clone a signed-in profile into the copy when third-party sign-in requires interaction. |
| Teardown | Stop the run’s instance and support removing its working copy. |

### Can you reproduce the bug in another environment?

Try the reported environment first. If it’s unavailable, describe the behavior without platform names. Would any external browser trigger it? Does the named key invoke a configured shortcut? Does the remote host just need to respond slowly or disconnect?

Substitute only when the same behavior is under test. Label the result **translated evidence**. List any setup steps the substitute performed that the real target won’t. Those steps remain unverified.

If the missing environment is part of the defect, you cannot claim an exact reproduction. Hardware prompts, operating-system permission dialogs, device-only interfaces and unavailable account states block translation.

### When can agents rely on the skill and tool?

Keep the skill in draft until one harmless check works end to end. For a headless product, replace the two visual capture steps with a command trace and an independent read of the resulting state.

1. Launch the product.
2. Confirm the right app is running.
3. Load one feature-map section.
4. Navigate to that feature.
5. Exercise one disposable state.
6. Inspect the result.
7. Take a screenshot.
8. Record a short clip.
9. Clean up.

Keep the smoke test fast enough for every commit. Repeat it under stress and fix every intermittent failure. Apply Chapter 6’s benefit test to the skill and tool against the previous version. Repeat until dependable, then commit the skill.

## When does a reviewer need a live preview?

A recording shows an item added to the cart. The reviewer wants to remove it in a second tab and see what happens in the first. Offer a disposable preview of the exact build under review. Keep the recorded proof with the change so it survives preview expiry.

1. Finish verification and clean up. On demand, launch a fresh isolated copy with the same build and seed. Use test identities. Exclude personal sessions and production data.
2. Display the commit and build identity. Give the authorized reviewer the entry point, test account, steps, expected result and link to saved evidence. Include a one-command reset, expiry time and command to recreate the preview.
3. Give the reviewer exclusive control. To rerun verification, use another copy or wait for release.
4. Save new findings with the commit, steps and expected and observed results. Turn reproducible failures into checks.
5. On release, expiry or failed setup, remove only the preview and its temporary state. Apply normal evidence retention rules.

If the preview is unavailable, replay the check locally. If required evidence is still missing, report the check as inconclusive even if you have a preview link.

## How do you verify a pixel-perfect match?

When an interface must match a reference exactly, require **zero differing pixels** on the real surface. Preserve existing defects during migration. Visual inspection cannot establish parity.

1. Before migration, build a comparison harness and capture each component’s current states as the baseline. When matching two implementations, capture the target too. Without a baseline, make no parity claim.
2. Protect the harness and baselines under M35. Write down and enforce all three restrictions. Nobody may change the harness or the baseline. Nobody may restructure a component to pass the comparison. If the baseline looks wrong, stop and ask.
3. Finish migrating shared building blocks before other components. Then migrate components independently, one owner and checkout per component. They may proceed in parallel.
4. Compare each component against its baseline. Any nonzero difference fails. Investigate the differing pixels and repeat until the difference is zero.
5. Open one change per component or safe batch.

## How does the team keep verification current?

Schedule a maintenance pass. **At least daily** is the suggested initial frequency. Limit edits to the skill folder, including the map, and the control tool. Record product defects for a person to investigate. Leave product code untouched.

Assign one read-only agent per feature to inspect the source. Only the coordinator drives the product. Exercise every feature live even if the source looks unchanged. Enforce health checks, cleanup and evidence retention through every failure.

Report exactly one outcome.

| Outcome | Result |
| --- | --- |
| Clean | Agents inspected the source for every feature and the coordinator ran each one live. Nothing needs changing. Open no change. |
| Changed | Open one draft change containing only proven corrections. The unattended pass never merges it. A human owner merges it. |
| Blocked | Coverage couldn’t finish or a proven fix couldn’t ship safely. Report the exact blocker and ship nothing. |

See *Run the maintenance pass* in Reference C.

## Which test should you write first?

If you can afford only one kind of test, choose **end-to-end**. In a new codebase, cover the main user flow before building the second feature. In an existing codebase, cover the flow that breaks most often.

For checkout, verify both the confirmation and exactly one recorded charge. On a decline, verify that no charge occurred. On failure, report the step trace, a screenshot and one sentence naming the failed step. A timeout alone leaves the agent guessing.

Add **property tests** when a rule must hold across many inputs. Add **comparison tests** when a migration or rewrite must preserve behavior. Both give the agent an independent check on its work. A generator chooses the inputs or the old system supplies the expected results.

Use fast, reliable unit tests for individual pieces of logic. The feature can still fail when those pieces run together. Follow the runtime verification steps above.

### Would the test catch a bug and survive a refactor?

Apply both questions to every test you write, change or keep, starting with five in the area you change most. Rewrite or remove tests that fail either check.

If a brittle test guards a security or legal requirement, preserve its coverage and show that another test catches the same violation in the implementation before removing it. Keep any test the governing policy requires.

| What would you change? | What should the test do? | If it doesn't, look for |
| --- | --- | --- |
| Return a wrong value, skip an effect or trigger it twice | Fail | A loose assertion, an expected value computed by the code under test, or a check on data the test supplied itself |
| Change a private helper, internal call order or intermediate data while preserving observable behavior | Pass | Assertions that depend on implementation details |

Derive expected results from the requirement. Check what callers can observe and act on, including return values, error kinds, state they can read back and effects on outside systems. Check the error kind instead of matching message text. Pair each case where an effect must never occur with one where it must occur.

Avoid tests that depend on timing or unrelated global state, mostly exercise mocks or become obsolete with the fix.

When removing a feature, verify the removal once and skip a lasting test that only records the deletion. If the feature’s return would violate a current requirement, test that violation through the public interface. Keep policy-required tests and the migration check for new references.

When the same agent writes the code and the tests, deliberately break the code and confirm a test fails. Mutation testing automates this check. Use coverage reports to find gaps. Never gate a change on coverage.

### When should you write the failing test first?

If you can reproduce the bug in a quick local test, start there.

1. Describe what should happen, what happens now, the affected path and the smallest way to reproduce the problem.
2. Pick the narrowest runnable check. Prefer the test level already used for that path.
3. Write the smallest test that catches the bug. Run it before the fix. If it passes or fails for the wrong reason, correct the test first.
4. Make the smallest production change that fixes the behavior and preserves nearby contracts. Rerun the test and confirm it passes.

For intermittent bugs, state exactly which behavior the test checks and make it deterministic where possible. Keep fixture changes narrow. If the bug reveals a wider problem, land the focused test and fix before tackling the wider problem. Never weaken an assertion or change the expected result to accommodate a bug.

Skip the new test if it requires extensive harness changes, brittle mocks, slow end-to-end infrastructure or production-only state. Use the closest runnable check, such as a targeted script or a reproduction that drives the product.

Report which check failed before the fix, how it failed and which run passed afterward. If you couldn't demonstrate the original failure, explain why and name the check you used. See the bug-fix workflow in 7. Delegating engineering work.

### Which tests run after each change?

Keep the default suite fast enough to run after every small change so the agent can trace a failure to its cause. Run tests too expensive for that cycle once before committing.

Assign an owner to every intermittent failure. Investigate whether it exposes a product defect. Repair the test or replace its coverage before retiring it. Record why. Never hide a failure with retries, skips or sleeps.

**Merge queue only.** If the change didn't cause the failure, the queue may run one fresh build to unblock that merge alone. Report the intermittent failure immediately and preserve coverage while investigating it. See 8. Review, integration and release.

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

To test recovery under load, monitor a failover in isolated staging that mirrors production. Does the document reopen within the agreed time with every acknowledged edit?

Keep a script if it exercises the same failures and checks both guarantees. Otherwise, let an agent use traces to choose the next permitted disruption while applying chapter 7's stop rules before each action. Investigate any breach and replay the same scenario after the fix.

### Compare against the old system

When a written specification has drifted, use the running system as the reference for a rewrite. A comparison (differential) test will also preserve old bugs.

1. Generate inputs or sample production traffic. Run each input through both systems.
2. Use the old output as the expected result. Normalize irrelevant differences such as whitespace.
3. Fix each remaining difference or obtain approval for a breaking change. List each approved case explicitly. Pass only when the list accounts for every difference.

## Where should tests live?

Make each test easy to find from the behavior it covers. One layout puts module tests beside the entry point and shared helpers and cross-module suites in `tests/`. Use registered adapters for remote dependencies.

For finite-state policies such as merge readiness, put a truth table beside the policy module. For file transformations, keep a **golden corpus** with one folder per case containing the input and every expected output. Check every tool change against it.

### What can a module test call?

| Mechanism in Reference A | Required check |
| --- | --- |
| M23 | Reach the module only through its entry point. Exercise every export. |
| M24 | Run one contract suite per port against every adapter, including the test adapter. |
| M25 | Use real local code or a local stand-in. Use registered test adapters for remote dependencies, clocks and random sources. |
| M26 | Refactors preserve base behavior. If a changed export prevents compilation, stop for supervised reshape review (M26). |

Never export an internal function solely for a test. If the entry point hides behavior you need to check, reconsider the interface. For direct tests of a complex algorithm, consider giving it its own module and entry point. See 2. Designing for change.

Before a refactor, identify the test that would fail if observable behavior changed (M26). If none exists, capture it at the public entry point. Pin the result a caller relies on, leaving private steps free to change.

### What should a production failure change?

An alert or error report can trigger an automated line (9. Progressing toward autonomous engineering). An incident can prompt a new check or a checklist item triggered by relevant diffs (8. Review, integration and release and 5. Engineering constraints). Leave usability testing, penetration testing and threat modeling to people or a separate security practice. Reference B lists the question each test answers and where it belongs.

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

Leave a skill in the codebase so the next agent can find and run affected checks, separate bugs from modeling errors and update checks after intentional behavior changes.

If a separate model could miss a possible order of events, try replaying recorded runs from the covered revision through it. If the model rejects an observed sequence within scope, treat the affected guarantee as unverified until you resolve the mismatch. Matching samples alone cannot establish full agreement. Skip this replay when the verifier checks transitions directly in the implementation.

- State the property and the harm in one plain sentence each. Specify the bounds and exclusions.
- Map model steps to code. Treat a step as indivisible only if the code guarantees it. Record the files and functions each check covers and the commit where you last confirmed the match.
- Provide one command fast enough to rerun on every relevant change.
- Treat failures as findings until investigated. Describe each counterexample as a short sequence of steps using the code's own terms. Never weaken a property or model to get a pass.

Before handoff, break each property in an authorized, isolated copy of the code. If the check misses the fault, fix the check and repeat with the same fault. Discard the copy and confirm the original results return.

On a read-only task, use an existing fixture and mark the skill as a draft until tested on real code.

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

## Audit

**Decision.** Does the evidence support a pass on this build?

**Inspect.** Match the build and feature map to the recorded actions and resulting state for each entry point. A screenshot can show that a notification appeared. If it could have disappeared between screenshots, check the recording of the action. Mark the result inconclusive if the capture could have missed it. Measure duration from run timestamps because playback can shorten pauses.

**Gap.** A pass claims coverage of a path the run explicitly skipped, or the stored state contradicts the reported result.

**Accept.** An independent read confirms the result through each affected path. A headless service can provide a trace and readback.
