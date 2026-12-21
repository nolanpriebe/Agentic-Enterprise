# 4. Runtime verification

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

If a check fails or passes too easily, inspect the check first. Script it so others can repeat it. Wait for the result or the screen’s empty state instead of sleeping for a fixed interval. Check what the product renders after submission. Reading the draft input only confirms what you typed. Check what dry-run and test modes actually skip. Some still contact the network.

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

Never hide a failure or count an inconclusive result as a pass. Add “Needs a person” to any verdict that requires human attention. It routes the result without changing the verdict. See Chapter 6 for the evidence reviewers need.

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

In `SKILL.md`, name the tasks that trigger the skill and environments where the agent skips it unless asked. Keep automatic discovery enabled unless the project requires an explicit call. In either case the committing agent must invoke the skill before commit if it has not run on the current changes. Report an unavailable check as inconclusive. Give a quick start with setup, restart, info, diagnose and cleanup commands in order, plus a help flag listing other commands.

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

See Chapter 9 for skill discovery and format. In automation, the triggered agent starts the product on its own machine and uses the same skill and tool (Chapter 10).

Keep skill and map edits separate from ordinary product changes. Both are guard files on protected paths (M35). An agent may never merge those edits. A human owner must merge them under Chapters 3 and 6.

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

Route all product interaction through the surface’s reusable command-line tool. Build on the platform’s debugging or simulator interface. Test the tool itself. Provide a few commands that work together and expose more options through subcommands. For dry runs, errors, help and machine-readable output, follow Chapter 9 and *Script conventions for agents* in Reference C.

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

For parallel working copies, implement these checks and controls (see Chapter 8).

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

Keep the smoke test fast enough for every commit. Repeat it under stress and fix every intermittent failure. Apply Chapter 9’s benefit test to the skill and tool against the previous version. Repeat until dependable, then commit the skill.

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

## Audit

**Decision.** Does the evidence support a pass on this build?

**Inspect.** Match the build and feature map to the recorded actions and resulting state for each entry point. If a required notification could disappear between screenshots, inspect a recording that covers the action. Leave the result inconclusive if the capture could have missed it. When duration matters, check timestamps from the run because playback can shorten pauses. A screenshot can establish that the notification appeared if timing is irrelevant.

**Gap.** A pass claims coverage of a path the run explicitly skipped, or the stored state contradicts the reported result.

**Accept.** An independent read confirms the result through each affected path. A headless service can provide a trace and readback.
