# 4. Making correctness observable

<a id="ch-04"></a>

[Contents](00%20Start%20here.md) · [CH-04](#audit) · [5. Engineering constraints](05%20Engineering%20constraints.md) →

If an agent can change the program, the test and the expected answer together, all three can agree while users get the wrong result. Start at the person or system that relies on the change. Decide what they must be able to observe, where an independent expectation comes from and which candidate produced the observation.

A shopper adds an item from a product page or from search. Checking only the product page leaves the search path **inconclusive**. Both buttons can display a confirmation while the cart still loses the item on refresh. Read the cart back in a new session for the same test account. Check another account if isolation is part of the requirement.

Use the same reasoning when the product has no screen. Keep the observations together so a second engineer can repeat the check without the author.

| Claim | Action | Evidence that could contradict it |
| --- | --- | --- |
| A command converts every input | Run the built command on a known directory. | Compare the expected files and contents with the output directory. An exit code of zero can hide a skipped file. |
| Checkout charges once | Submit an order, interrupt after dispatch and retry the same attempt in an isolated test environment. | Check the provider’s ledger for one charge, then verify a distinct authorized purchase can create another. A call count cannot settle either question. |
| A reader accepts the writer’s messages | Give supported reader versions the bytes emitted for a known input. | Check parser errors, missing fields and exact decoded amounts against the contract. Require identical bytes where the contract depends on them. |

### When the right build still passes the wrong test

In the fictional migration, consumer checks before draft publication passed on the candidates that shipped. The fixtures missed one input that changed rounding and another that produced an unreadable message. Two of the ten services rolled back, including `billing-ledger`. Eight held for seven days. The two reversions and 90 unattempted services left 92 unresolved.

When a second distinct release rolls back, the controller immediately blocks new starts. Count by service and deployed release ID. A new release at the same service counts again. Repeated alerts for one rollback count once. The operator confirms the hold, stops active work and can pause earlier to contain harm.

Save permitted reproductions of both inputs. For rounding, record exact decimal digits and the agreed rule. If the contract rounds ties away from zero to two places, `-1.005` must become `-1.01`. Include values on either side. For readability, give the emitted bytes to the affected consumer’s parser.

Confirm each reproduction fails for the original reason on the faulty build. Require each actual repaired candidate to pass its missed case and unaffected cases. Verify the restored deployments and match running writer and reader versions to build records. Once the observation windows close, only the campaign owner can authorize a [limited restart](09%20Progressing%20toward%20autonomous%20engineering.md#what-happens-when-several-services-fail). Before writes resume, the operator checks that workers loaded the tested versions and policy.

Use the instructions below for authorized work in isolation. The [read-only audit](#audit) uses existing records and proposes missing tests.

## What counts as proof?

### Run the real product and capture the result

A **verification skill** is a reusable set of instructions for launching, exercising and checking the product. Before committing a product change, run it on the affected build. Use the changed feature and inspect the result. Builds, passing tests, cached results and the agent’s own report cannot substitute for evidence from this run.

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
| Final interface state | Accessibility tree snapshot and screenshot showing the product’s identity |
| Transient or timed behavior | A recording or timestamped event trace covering the whole interval at a resolution that can reveal the fault. Measure duration from run timestamps. |
| Command-line action | Command, standard output, standard error and exit code |
| Stored data change | A second, read-only view of the stored value |

Two screenshots can show the list before and after refresh. Neither can establish that the list stayed visible between them. A recording can also miss a flicker shorter than its frame interval. Check the capture rate or use a rendering trace. If the evidence could miss the reported fault, mark that claim inconclusive. Edited playback can shorten pauses.

### Which verdict fits the evidence?

| Verdict | When to use it |
| --- | --- |
| **Pass** | Every required path ran and produced the expected result. Note any nonblocking follow-ups. |
| **Fail** | The observed behavior broke a requirement. List what must change. |
| **Inconclusive** | Required evidence is missing. For each unreachable path, give the attempted command and unmet precondition. Mark skipped paths as skipped. |

Never hide a failure or count an inconclusive result as a pass. Add “Needs a person” to any verdict that requires human attention. It routes the result without changing the verdict. See Chapter 8 for the evidence reviewers need.

## The verification skill

Keep one shared procedure per product beside its code. If an existing script and short instructions already let a fresh worker reproduce a result, point to them. Build a dedicated skill when repeated setup or missed paths justify it. Begin with one working journey. Resolve startup failures before claiming that verification works.

Have the agent inspect the repository to identify the surfaces, launch commands, controls, observable results and isolation options. Ask a person only what the code cannot answer. Write for an agent seeing the product for the first time mid-task. See [Generate the verification skill](13%20Reference%20C%20-%20Procedures%20and%20checklists.md#generate-the-verification-skill) in Reference C.

### Build the skill from six parts

| Part | What the skill must specify |
| --- | --- |
| Launch | Give the exact command, observable signs the product is usable and teardown steps. From an empty data directory, run migrations, seed data and sign in. For short-lived terminal programs, build once and isolate each drive in a fresh session. |
| Health check | One read-only command confirms the process is up, the build is right, this run owns the port and sign-in is valid. Require a pass before the first drive, after any failed drive and whenever the instance behaves unexpectedly. |
| Drive | Give actual commands and control identifiers from this repository in the order of preference below. |
| Evidence | Capture the user action and resulting state. Check side effects such as files, rows and messages. Use mocks only where production already isolates the external system. |
| Cleanup | After every attempt, including failures, stop only what the run started as soon as it’s no longer needed. Never stop processes by name. Remove temporary instances and scratch state. Retain permitted evidence under the project’s retention rules. |
| Helpers | Make every shipped script executable and show its invocation in the skill. |

If an unrelated missing asset blocks startup in a disposable environment, the skill may supply a temporary one. Record the substitution and remove it during cleanup. If the shipped product requires that asset, report the packaging failure.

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

Protect the skill, feature map and verification control tool, including helpers that select the build, check freshness, capture results or decide a pass. A product edit could otherwise change the freshness helper to accept a stale process. Run trusted versions of these checks against the candidate. Handle changes to them separately under [M35](05%20Engineering%20constraints.md#who-can-change-a-guard). A human owner must approve and merge them.

## The feature map

Discover features independently from routes, screens, commands, flags, job triggers, public exports and consumer subscriptions. Compare this inventory with the index, actual feature files and recently changed surfaces. Start with frequently used or costly paths and mark the rest uncovered. Drive each selected feature and correct any mistaken instructions. If the application violates the contract, preserve the failing journey and report a product defect. Use the names people say, including aliases, so an agent can match a vague report or screenshot to the right path. Describe what users see and do. Leave implementation details for the agent to discover at runtime.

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

Use a repeatable command for each surface. A product’s own command line or existing test driver may suffice. When several journeys need the same setup, build one control tool on the platform’s debugging or simulator interface. Test the tool itself. Provide a few commands that work together and expose more options through subcommands. For dry runs, errors, help and machine-readable output, follow Chapter 6 and *Script conventions for agents* in Reference C.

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
| Instance selection | Every command accepts a flag selecting the copy’s derived port and profile directory. In a secondary copy, refuse launch or connection without it to protect the developer’s session. Accept an explicit endpoint only after verifying the target is authorized and reserved for this run. |
| Diagnosis | One read-only command reports context, port owner, file watcher status, build freshness and whether extensions are compiled. |
| Sign-in | Use an authorized test identity. If interactive sign-in is unavoidable, copy only a disposable test profile within its permitted scope. Keep personal sessions out. |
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

One successful journey establishes the driver works for that journey alone. Before allowing parallel use, compare two runs with distinct seeds and build identities. Each should see only its own state, logs and captures. Ending one must leave the other intact.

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

Check the map when routes or controls change. If frequent changes make drift hard to spot, schedule a maintenance pass. A daily pass is one option. Limit edits to the skill folder, including the map, and the control tool. Record product defects for a person to investigate. Leave product code untouched.

One reviewer can cover a small product. If work splits by feature, give source reviewers read-only access. Only the coordinator drives the product. Separate missing prerequisites, a broken driver, stale instructions and actual product regressions before proposing a correction. Exercise every feature live even if the source looks unchanged. Enforce health checks, cleanup and evidence retention through every failure.

Report exactly one outcome.

| Outcome | Result |
| --- | --- |
| Clean | Agents inspected the source for every feature and the coordinator ran each one live. Nothing needs changing. Open no change. |
| Changed | Open one draft change containing only proven corrections. The unattended pass never merges it. A human owner merges it. |
| Blocked | Coverage couldn’t finish or a proven fix couldn’t ship safely. Report the exact blocker and ship nothing. |

See *Run the maintenance pass* in Reference C.

## Which test should you write first?

Choose the shortest check that can expose the failure. A rounding error may take one deterministic example. A mismatch between a writer and a reader needs both ends. In a new codebase, cover the main flow end to end before building the second feature. In an existing codebase, address serious failures first, then target recurring problems where a check can prevent the most harm and effort.

For checkout, verify both the confirmation and exactly one recorded charge. On a decline, verify that no charge occurred. On failure, report the step trace, a screenshot and one sentence naming the failed step. A timeout alone leaves the agent guessing.

Add **property tests** when a rule must hold across many inputs. Add **comparison tests** when a migration or rewrite must preserve behavior. Both give the agent an independent check on its work. A generator chooses the inputs or the old system supplies the expected results.

Use fast, reliable unit tests for individual pieces of logic. The feature can still fail when those pieces run together. Follow the runtime verification steps above.

### Would the test catch a bug and survive a refactor?

Apply both questions as you write or change a test. For an existing suite, start in the area you change most. Rewrite or remove tests that fail either check.

If a brittle test guards a security or legal requirement, preserve its coverage and show that another test catches the same violation in the implementation before removing it. Keep any test the governing policy requires.

| What would you change? | What should the test do? | If it doesn't, look for |
| --- | --- | --- |
| Return a wrong value, skip an effect or trigger it twice | Fail | A loose assertion, an expected value computed by the code under test, or a check on data the test supplied itself |
| Change a private helper, internal call order or intermediate data while preserving observable behavior | Pass | Assertions that depend on implementation details |

Derive expected results from the requirement. Check what callers can observe and act on, including return values, error kinds, state they can read back and effects on outside systems. Check the error kind instead of matching message text. Pair each case where an effect must never occur with one where it must occur.

Avoid tests that depend on timing or unrelated global state, mostly exercise mocks or become obsolete with the fix.

When removing a feature, verify the removal once and skip a lasting test that only records the deletion. If the feature’s return would violate a current requirement, test that violation through the public interface. Keep policy-required tests and the migration check for new references.

When the same agent writes the code and the tests, deliberately break the code and confirm a test fails. Mutation testing automates this check. Use coverage reports to find gaps. A percentage alone cannot establish correctness. Keep any thresholds required by local policy.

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

1. Generate inputs or use permitted, sanitized samples. Supply both versions with the same external replies, clock and seed where relevant. Capture intended writes without sending a second real request.
2. Use the old output as the expected result for compatibility. Compare errors, side effects and ordering too. Normalize only differences proven irrelevant to every covered consumer.
3. Fix each remaining difference or obtain approval for a breaking change. List each approved case explicitly. Pass only when the list accounts for every difference.

A copy can pass a comparison today and fail after the next update. In [Anthropic’s API migration](https://www.anthropic.com/research/migrating-api-to-rust), an agent proposed copying a tool description that the original service fetched. Vary the description at the test source without changing either implementation. Both should reflect the update under the same cache policy. Keep the simpler implementation if it still honors that contract.

If the reference changed during migration, identify its revision for every comparison. Repeat affected checks before release. Record which cases were attempted, rejected, skipped or unsupported. A matching pair of results says nothing about inputs neither version saw.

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

Check the test runner’s list of cases against public exports. Inspect substitutions in setup code as well as imports. A test adapter that always returns success can hide a real timeout. Give it and the production adapter the same success, error and ordering cases. Use an authorized sandbox for the remote adapter. A missing remote run leaves agreement open.

Never export an internal function solely for a test. If the entry point hides behavior you need to check, reconsider the interface. For direct tests of a complex algorithm, consider giving it its own module and entry point. See 2. Designing for change.

The [enforcement levels](01%20How%20agents%20work%20with%20software.md#where-does-a-rule-actually-hold) explain why both parts matter. The L3 gate in M26 selects trusted expectations. The L4 tests can reveal only differences they observe. Before a refactor, identify the test that would fail if observable behavior changed (M26). If none exists, capture it at the public entry point. Pin the result a caller relies on, leaving private steps free to change.

### What should a production failure change?

An alert or error report can trigger an automated line (9. Progressing toward autonomous engineering). An incident can prompt a new check or a checklist item triggered by relevant diffs (8. Review, integration and release and 5. Engineering constraints). Leave usability testing, penetration testing and threat modeling to people or a separate security practice. Reference B lists the question each test answers and where it belongs.

## Formal verification

### Which failure would hurt users most and rarely show up in tests?

Verify that behavior first. Look at concurrency, retries, state machines, parsers and unsafe code. A passing L4 check can support this decision only within its scope. For a simple local rule, a table of cases may already expose every relevant fault. Add a model when interacting states make those cases hard to enumerate.

Choose the least costly tool that answers your question. Prefer one the developers can install and run. Tell the person who requested the work which tool you chose, why and whether the language lacks a verifier.

| Question | Tool |
| --- | --- |
| Can events arrive in a harmful order, as with notifications across devices? | Use a model checker to explore a small design model and check that the design handles every state. |
| Does the implementation handle every input? | Run a verifier on the code itself. If the language has none, test generated inputs against the real code. Report only the tested cases and leave the universal claim open. |
| Must the property hold at every size, as when a list renderer must never flicker? | If a bound won't suffice, prove the implementation correct one logical step at a time. |

### What must the next agent be able to verify?

Leave a skill in the codebase so the next agent can find and run affected checks, separate bugs from modeling errors and update checks after intentional behavior changes.

If a separate model could miss a possible order of events, try replaying recorded runs from the covered revision through it. If the model rejects an observed sequence within scope, treat the affected guarantee as unverified until you resolve the mismatch. Matching samples alone cannot establish full agreement. Skip this replay when the verifier checks transitions directly in the implementation.

- State the property and the harm in one plain sentence each. Specify the bounds and exclusions.
- Map model steps to code. Treat a step as indivisible only if the code guarantees it. Record the files and functions each check covers and the commit where you last confirmed the match.
- Provide one command fast enough to rerun on every relevant change.
- Treat failures as findings until investigated. Describe each counterexample as a short sequence of steps using the code's own terms. Never weaken a property or model to get a pass.

Before handoff, break each property in an authorized, isolated copy of the code. If the check misses the fault, fix the check and repeat with the same fault. Discard the copy and confirm the original results return.

In a read-only audit, inspect existing fixture results. If the check has never been tested against the implementation, report that limit without running the fixture or changing the skill.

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

For example, “payment pending” might combine a request still in transit with a charge already recorded but awaiting acknowledgement. Retry can be safe in one state and harmful in the other. Identify whether a rule fails in some or all of the states behind a label. Show hidden transitions and rules left unchecked.

Replay each failing path against the real code. If the failure does not reproduce, check the model, the build and the replay conditions before diagnosing a product bug. Test the statechart tool itself with a golden corpus. See [Statechart review](13%20Reference%20C%20-%20Procedures%20and%20checklists.md#statechart-review) in Reference C.

[Contents](00%20Start%20here.md) · Continue reading [5. Engineering constraints](05%20Engineering%20constraints.md) →

**Capability.** An independent reviewer can tie each tested path to a build and session and compare the observed result at its destination with the agreed behavior.

## Audit

**Scope.** Assess each observable requirement by feature, entry path, supported environment and candidate build. Include negative outcomes, stored effects, consumers and any performance, visual or formal guarantees the team claims.

**Inventory.** Reconcile routes, flags, jobs, exports, schemas, subscriptions and reported defects with the map index, feature files, test discovery, CI selection, retained runs and actual releases. Start from both changed code and independently discovered user paths.

**Gaps.** Inspect existing evidence only. A pass contradicted by a skipped path or wrong build is a gap. Missing access, absent first runs and unobserved effects leave distinct claims unverified. On a new product assess the runnable surface and expectations already available.

**Coverage.** Give each path’s preconditions, candidate, action, independent expectation, observed result and verdict or precise missing evidence. Group identical proof only across the paths it covers. Preserve failures and inconclusive results separately even when another path passes.

### CH-04.A Check the feature map against the product

**Trace.** Follow each reachable path, alias and cross-feature journey from the actual registration to setup, controls, expected result and reset. Compare recent changes with recorded runs and maintenance decisions.

**Flag.** A path disappears from the map, a report credits search from a product-page test or someone weakens the journey to match a regression.

**Keep.** Retain an existing script or case catalogue that covers the same paths. A partial map can support a clearly bounded result.

**Fix.** Restore the omitted path. Require independent observations from both entries and a visible blocked result when one prerequisite is absent.

### CH-04.B Identify the build and session

**Trace.** Connect source, build inputs and artifact to the process or preview actually driven. Check the revision supplying the driver and its freshness check. Inspect launch, health, port, profile and cleanup records, including overlapping runs and failed attempts.

**Flag.** The candidate can override the freshness check, or a session drives another build, inherits personal state, has a second driver or removes a neighbor’s files. A preview link alone leaves execution unverified.

**Keep.** Retain a proven single-instance setup with exclusive access and reset, or a headless command trace tied to a fresh process.

**Fix.** Bind selection to the run and build. Propose two distinct seeds or sequential resets. Each run must observe only its own state and leave unrelated sessions intact.

### CH-04.C Verify what the observer could see

**Trace.** Match actions through the public surface to results after submission. Check recordings for transient behavior, run timestamps for duration and comparable conditions for visual or performance claims.

**Flag.** A test reads its own input, uses a hidden setter, infers continuous visibility from a capture that could miss the fault or measures elapsed time from edited playback.

**Keep.** A final snapshot can prove a final state. A substitute environment can establish shared behavior if its limits are explicit. Exact visual parity needs the protected baseline and zero differing pixels.

**Fix.** Capture the missing interval or use a timestamped event trace. Require a brief disappearance to fail and an uninterrupted display to pass. Leave device-specific claims open until observed there.

### CH-04.D Count effects at their destination

**Trace.** Follow each write through confirmation, rejection, timeout and retry to a separate read of the file, row, queue or provider ledger. Check the observation window against delayed processing.

**Flag.** Checkout reports success with zero or two charges, a decline causes a charge or a retry creates an extra effect. Missing ledger access leaves the charge count unknown.

**Keep.** An independent sandbox receipt can establish a recorded effect. Distinct intentional requests with equal values can legitimately produce two records.

**Fix.** Check one request, its retry after lost acknowledgement, a separate equivalent request and a decline. Require one effect for each accepted request and none for the decline.

### CH-04.E Inspect test selection and expectations

**Trace.** Compare exports and changed behavior with discovered tests, assertions, failures before repair, skips and retries. Trace expected values to the requirement and inspect evidence from wrong results and harmless internal changes (M23).

**Flag.** A known defect passes, private call order determines success without a contract reason, coverage vanished or retries conceal an unresolved failure.

**Keep.** Retain tests of public behavior and supplemental internal tests where allowed. A deterministic reproduction can cover a bug without a large new harness.

**Fix.** Strengthen the narrowest assertion. Require an omitted or doubled effect to fail and an equivalent refactor to pass. Retain required coverage while investigating intermittent failures.

### CH-04.F Compare real and substitute dependencies

**Trace.** Match production wiring with test injection, mocks, spies and adapters. Compare actual run results for success, error, ordering and readback cases across each port (M24, M25).

**Flag.** The substitute invents success, callers bypass the declared boundary or the report claims agreement after running only the substitute.

**Keep.** Retain real local code, deterministic input or a tested local substitute. Equivalent contract cases can run separately against a sandboxed remote adapter.

**Fix.** Add the missing case at the shared boundary. Compare both adapters under a rejected request and a successful request. Check that the caller handles each correctly.

### CH-04.G Check refactors against an independent reference

**Trace.** Follow comparison tests to the protected base, actual candidate and supported consumer parsers. Check fixture provenance, normalization, changed external replies and any explicitly approved differences (M26).

**Flag.** The candidate can rewrite expectations, normalization removes a meaningful difference or a copied constant passes even though it stops following a required source.

**Keep.** A stable contract suite suffices where it covers the change. Accept differences in irrelevant formatting when supported consumers and the contract allow them.

**Fix.** Propose replaying the missed input and an unaffected case through the supported reader. Require the original failure on the faulty build and both cases to pass on the actual repair. Verify the running versions.

### CH-04.H Bound generated and formal evidence

**Trace.** For each invariant, trace generated inputs or modeled transitions to implementation steps, current revision, assumptions and bounds. Inspect minimized failures, proof dependencies, excluded states and replay evidence.

**Flag.** A generator lacks an observable assertion, a model rules out a real event order, an unfinished proof is reported complete or a merged chart state hides a failure.

**Keep.** Retain a small exhaustive table for a finite policy or a bounded result with accurate exclusions. A model counterexample alone leaves the product fault unconfirmed.

**Fix.** Restore the missing transition or assertion. Propose replaying the shortest failure and a valid neighboring sequence on the same build. Recheck assumptions after the next relevant change.
