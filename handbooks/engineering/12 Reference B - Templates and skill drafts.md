# Reference B: Templates and skill drafts

[Repository layout](#repository-layout) · [Skill drafts](#skill-drafts) · [Kinds of testing](#kinds-of-testing) · [Glossary](#glossary)

## Repository layout

### What does a new repository need?

Set rules to enforce mode with empty baselines. Create these files and folders on day one.

1. Keep `AGENTS.md` short. Include only judgment calls and the rule-to-enforcer table.
2. Split `src/` by zone (one execution environment, such as a server process or client). Give each `features/<feature>/` folder one entry point. Allow only declarations in `shared/`.
3. Allow restricted APIs only in the `primitives/` folders under `platform/`.
4. Put `boundaries`, `state-owners` and `rules` in `architecture/`. Have `tools/arch/` checks read them from the base branch.
5. Create `lint/rules/` and `tests/` even if nearly empty.
6. Pair `tools/control-<app>/` with `.agents/skills/verify-<app>/`. Map the three to five most used features first.
7. Keep evidence in `artifacts/` outside source control unless you need an audit trail.

**Existing repository** — Leave code in place initially. Introduce each new rule in observe mode. For new and existing repositories alike, follow “Adoption order” in Reference A.

### Where does each mechanism live?

Replace names in angle brackets with your own.

```text
repo/
├─ AGENTS.md                          agent instruction file: judgment calls only, plus the rule-to-enforcer
│                                     table (M37); a guard file on a protected path (M35)
├─ architecture/                      rule data; a protected path (M35)
│  ├─ boundaries                      zones, layers, allowed edges, effects list, shared roots (M5, M8, M12, M13, M14)
│  ├─ reserved-files                  reserved file names and what each declares (M12)
│  ├─ ports                           ports, dependency categories, adapters (M7, M24, M25)
│  ├─ state-owners                    durable value -> owning module -> readers (M16)
│  ├─ restricted-apis                 API -> allowed folders -> replacement; workaround class (M20, M22)
│  ├─ capabilities                    external package -> capability -> adapter folder (M21)
│  ├─ generated                       derived artifact -> source -> command (M18)
│  ├─ constraints                     file suffix -> banned references (M15)
│  ├─ rules                           rule id -> mode, owner; legacy marks; protected paths (M31, M32, M35)
│  ├─ baselines/<rule>                known violations per rule (M31)
│  ├─ exceptions.generated            ledger of every exception line (M38)
│  ├─ checklist                       diff trigger -> question -> evidence (M30)
│  ├─ review-guidance/<area>          per-area reviewer notes, read from the base branch (M30, M35)
│  └─ review-evals/                   seeded, real and control cases with answer keys (M40)
├─ platform/                          the platform every feature builds on; never references src/ (M6)
│  ├─ contracts/                      typed contracts for reserved files and zone messages (M12, M14)
│  ├─ <zone-a>/primitives/<module>/   the only place restricted APIs are allowed (M20)
│  ├─ <zone-a>/loader/                receives the generated root at startup (M12)
│  ├─ <zone-b>/
│  └─ fixtures/app/                   fixture application for platform tests (M6)
├─ src/                               the application, split by zone
│  ├─ <zone-a>/                       one execution environment (M14)
│  │  ├─ root.generated               list of discovered reserved files (M12, M18)
│  │  ├─ features/<feature>/          one folder per feature (M11)
│  │  │  ├─ module.manifest           purpose, layer, owner, export budget, legacy flag (M2, M11, M32)
│  │  │  ├─ entry.<ext>               the only file other modules may reference (M1)
│  │  │  ├─ <reserved>.<ext>          contributions discovered by name (M12)
│  │  │  ├─ surface.lock              generated list of exports (M2)
│  │  │  ├─ example.<ext>             caller-view example, run by CI (M29)
│  │  │  ├─ entry.test.<ext>          interface tests (M23)
│  │  │  ├─ core/                     pure decisions, state types (M8, M17)
│  │  │  └─ internal/                 everything else, including write handles (M1, M16)
│  │  └─ adapters/<system>/           one folder per external system, with its parsers (M9, M21)
│  ├─ <zone-b>/
│  └─ shared/                         declarations only: domain types, zone contracts (M9, M14)
├─ lint/rules/<rule-id>/              one rule per past correction: rule, message naming the fix,
│                                     evidence, fixtures/bad, fixtures/good (M36)
├─ tests/                             behavior tests, property tests, fuzzing, benchmarks with baselines
│  └─ contract/<port>/                one suite per port, plus test adapters (M24)
├─ formal/                            models of key flows, proofs of core algorithms
├─ tools/
│  ├─ arch/
│  │  ├─ graph/  surface/             the two extractors: dependency graph and export surface
│  │  ├─ checks/                      direction, platform-alone, zones, layout, surface, drift, clones,
│  │  │                               dependencies, unused, legacy, refactor-pin, design-record, example,
│  │  │                               exceptions, rule-admission, rule-table
│  │  ├─ generate/                    root index, exception ledger, other generators (M12, M18, M38)
│  │  ├─ new/                         scaffold for a feature folder (M11)
│  │  ├─ ratchet/                     baseline tool (M31)
│  │  ├─ report/                      ranked candidates for skills and the nightly job (M4, M10, M34)
│  │  └─ eval/                        reviewer evaluation harness (M40)
│  └─ control-<app>/                  control tool and its tests: drives the real app by accessible
│                                     name, takes snapshots and screenshots
├─ .agents/skills/                    one folder per skill, each with a SKILL.md file; guard files (M35)
│  ├─ verify-<app>/                   verification skill
│  │  ├─ SKILL.md
│  │  └─ references/features/         feature map: index, one file per feature, cross-cutting flows
│  ├─ verify-<area>-formal/           records which files each formal check covers and the last synced commit
│  ├─ deepen/                         M4
│  ├─ seam-audit/                     M10
│  ├─ design-it-twice/                M28
│  ├─ arch-review/                    M30
│  ├─ nightly-deepening/              M34
│  └─ correct-architecture/           M39
└─ artifacts/                         proof output; outside source control unless an audit trail is required
   ├─ <run>/                          screenshots, recordings, accessibility snapshots, statecharts
   ├─ observe/<rule>/                 observe-mode logs (M31)
   ├─ design-records/                 saved design records (M27)
   └─ seam-audits/                    audit reports (M10)
```

Configure M26, M27 and M35 in CI and the change template. Give M3, M13, M22, M23 and M25 separate folders under `lint/rules/`.

### Who can merge a guard change?

Only a human owner can merge a guard change (M35). CI runs checks from the base branch. Guards include checks and rule data (`architecture/`, `lint/rules/`, `tools/arch/checks/`), their CI configuration, baselines, exceptions, review guidance, `AGENTS.md` and `.agents/skills/`. See M35 for all protected paths.

Normal merge conditions apply when the check’s own tool **only removes baseline entries or lowers counts**. Adding an entry or raising a count always requires a human owner.

For layout decisions see Chapters 2 and 3. Chapters 4 and 5 cover runtime evidence, tests and formal checks. Chapters 6 and 7 cover review and design records.

### How should you group skills?

Give each team area its own folder, keep repository-wide skills together and give each person a folder for personal preferences. Check which folders your agents search (Chapter 9).

| Kind | Scope and task |
|---|---|
| Control | One per product surface. Drive it as a user would. |
| Challenge | One per restricted API. Ask “Are you sure you need `<API>`?” and require a reason. |
| Regression | Two per metric. One checks for regressions, the other bisects to find the cause. |
| Migration | One per active migration. List the steps and retire the skill when done. |
| Debug | One diagnostic procedure per problem class. |
| Design | Three skills. Build from a design, check the result against it and review it as a designer. |
| Principle | One file per principle so a routing skill can load each separately. |

## Skill drafts

Copy each block into `.agents/skills/<name>/SKILL.md` and substitute your paths. The glossary defines enforcement levels L1 through L6. See Reference C for procedures and checklists.

### deepen (M4)

```markdown
---
name: deepen
description: "Deepen modules and shrink interfaces in the code a change touched. Use after a change passes its tests and before review, when asked to 'deepen this', or when nightly-deepening hands you one candidate."
---

# Deepen

## Which interfaces can shrink?

Run `tools/arch report --changed`. Look for surface growth, pass-throughs, clones and internal tests. Limit work to modules in the diff or the single assigned candidate. Preserve behavior.

A module’s interface includes everything callers must know. A deeper module gives callers more behavior for each thing they learn.

1. **Deletion test** — Imagine removing the module. Inline a pass-through if callers barely change. Keep it if callers would inherit its complexity.
2. **Caller test** — Read three callers. Move a repeated call sequence behind one entry point.
3. **Copy test** — If two modules repeat logic, choose one owner and move the logic there.

## Preserve behavior through each reshape

1. Check interface tests for the behavior you’ll move. Write missing tests first and commit them alone. These tests pin the behavior.
2. Delete dead exports and one-caller wrappers first.
3. For a non-trivial reshape, run `design-it-twice` before changing code. Commit reshapes separately from feature work. Run the refactor pin after each step and keep it passing.
4. Move callers and delete the old entry point together. For staged migrations or outside contracts, follow chapter 3.
5. Move tests to the new interface. Delete tests for removed modules.
6. Regenerate `surface.lock`.

## Stop rules

- Start with at most three reshapes per pass.
- Never add a single-adapter port without the M7 exception or merge modules that own different state.
- Keep a reshape only when it removes a caller obligation or duplication. Use counts to support the explanation.
- “No change needed” is valid.

When unattended, open a draft pull request labeled `kind: deepening`. Never merge it.

**Reply** — For each candidate, name the test that found it and explain the change or why you skipped it. Give before and after counts for exports, clones and lines, plus the command that verified unchanged behavior.
```

### design-it-twice (M28)

```markdown
---
name: design-it-twice
description: "Produce three or more competing interface designs before code, then pick one. Use before a change that adds a module, a port or more than two exports, or when a design has no precedent in the repo."
---

# Design it twice

## Give designers the same problem

1. Trace affected modules. List each durable value and its owner from `architecture/state-owners`.
2. List shared constraints. Classify dependencies as in-process, local stand-in, remote but owned or true external.
3. Write three to six task-specific checks. Keep this rubric hidden from designers.
4. Write one brief for all designers.

## Ask for distinct designs

Develop three designs in separate contexts, sequentially or in parallel. Use the same brief, a different constraint and a separate output for each. Require each to depart from the obvious design.

- **Smallest interface** — Limit it to one to three entry points.
- **Most flexible** — Cover the most use cases.
- **Most common caller** — Handle the default case in one call.
- **Ports and adapters** — Use for a remote or third-party dependency.

Add designers for additional directions. Use several instances of one model when producing enough designs takes more effort than judging them.

Require six items per design.

1. Interface, invariants, ordering and error modes.
2. Caller-view example.
3. Hidden details.
4. Adapters.
5. Weaknesses.
6. Brief rationale covering alternatives considered and rejected.

Record dropouts and replace them. If designs converge, sharpen their constraints. If they solve different problems, clarify the brief. Do not choose until you have at least three distinct proposals. Report an incomplete comparison if you cannot obtain them.

## Which design can a maintainer extend safely?

1. Run an independent, read-only judge in parallel with your assessment. Use a different model family when available. Give the judge neutrally labeled designs and require scores per check and a recommended base.
2. Read every design in full before scoring any. Score each rubric check separately. Compare depth, locality and seam placement. Count what callers must learn.
3. Choose the easiest design to extend without breaking invariants. Break ties in favor of the smaller interface.
4. If the judge disagrees, read both rationales for bias or ambiguity in the rubric before deciding.
5. Graft at most two ideas from other designs by hand.

## Record the choice before implementation

Write the caller-view `example` file first. Complete the design record in the pull request description. Stop before implementation.

If later verification exposes a problem every design missed, reframe the problem and rerun this skill. If a design caught it, revisit the grafts.

**Reply** — Give the constraints, one paragraph per design and a score table. Explain the chosen base, the judge’s pick (or absence), each graft and its source, and why you rejected alternatives. Include any convergence, reruns, dropouts and the example file path.
```

### arch-review (M30)

```markdown
---
name: arch-review
description: "Review a pull request for architecture faults using the diff-triggered checklist. Use on every pull request update. The reviewer must be an agent that did not write the change."
---

# Architecture review

## Review the head commit

Only a non-author may review. Check structure, skip style and make no edits.

1. Record the head commit hash for the verdict.
2. Read `architecture/checklist` and `architecture/review-guidance/<area>` from the base branch only.
3. Read the pull request’s design record and `tools/arch report --changed` output. Check whether the proposed designs actually differ.
4. Read at least two callers per changed entry point.

## What did the diff trigger?

Run exactly the matching checklist items, with no quota. Record skipped IDs. Cite a file and line or a command and its output for each answer. Always answer these five questions.

1. Does each affected durable value still have exactly one writer?
2. Which interfaces grew? What more must callers know?
3. Did the change introduce a second way to do an existing task?
4. Did feature work touch a shared root or the platform?
5. Would new and changed tests survive an internal rewrite?

## Which findings block a pass?

Drop unsupported findings. Tag the rest `important`, `nit` or `pre-existing`. Only `important` findings block a pass. For each, propose the first mechanism below that would prevent recurrence.

- L1 Structure
- L2 Types
- L3 Static checks (lint rule, CI check or blocking hook)
- L4 Tests and verification (interface test)
- L5 Skills and written rules (diff-triggered item in `architecture/checklist`)

## Return one verdict

- `fail` — List required changes for every `important` finding.
- `inconclusive` — No proven blocker, but required evidence is missing. Name it.
- `pass` — Evidence complete, no blockers. List nits and pre-existing issues separately.

Each round, repeat the five questions, check the current diff and revisit open findings and failures. After three rounds without a pass, stop and flag `needs a person`.

**Reply** — Report commit, checklist IDs run and skipped, tagged findings with evidence, proposed level and mechanism per blocker, verdict and any `needs a person` flag.
```

### seam-audit (M10)

```markdown
---
name: seam-audit
description: "Audit seams, ports, adapters and dependency direction across one area of the repo. Use weekly, before a large feature, or when the baseline for a boundary rule stops shrinking."
---

# Seam audit

## Which area needs an audit?

Use the named area or, by default, the area with the largest boundary baseline. Read `architecture/boundaries`, `architecture/ports`, boundary rule baselines and `tools/arch graph` output. Make no edits.

## Check each seam for four faults

1. **Missing or unnecessary adapter** — Check registration and wiring. Recommend a second adapter with contract tests if a required remote port lacks one. Flag unnecessary local ports for removal. Respect approved plug-in exceptions (M7).
2. **Missing port** — A module calls a remote or third-party system without a port. Look for tests that replace internal functions or require network access.
3. **Leaky** — Look for transport, storage or vendor types in the declarations of exports listed in `surface.lock`, callers catching vendor errors or entry points callers must invoke in a fixed order.
4. **Misplaced** — Three or more callers repeat a call sequence, or recent changes repeatedly touch both sides together.

Classify each dependency crossing a seam. Local code needs no port except controlled clocks and random sources (M25). Remote but owned and true external dependencies each need a port with production and test adapters that pass its contract suite.

Check whether a new reader can answer both questions in under 30 seconds. Ask “Where does this value come from?” and “What can change it?” If they can’t, propose fewer layers or less state.

## Rank fixes by reach and frequency

Keep only findings supported by a path, graph edge or command output. Rank by affected caller count and recent change frequency in the files. Describe each proposed fix in one sentence. Choose the first level that can prevent the fault from recurring. Try L1 Structure, L2 Types, L3 Static checks and L4 Tests and verification (an interface test) in order.

**Reply** — Return a ranked table with fault type, evidence, affected callers, target shape and level. Pick the first three fixes and name the behavior tests must cover before each.
```

### correct-architecture (M39)

```markdown
---
name: correct-architecture
description: "Turn a repeated architecture mistake into a mechanism at the strongest level that prevents it. Use when a reviewer or the operator corrects structure twice, an exception reason repeats, or a baseline grows."
---

# Correct architecture

## Can you show two occurrences?

Check recent reverts, review comments enforcing invariants, `important` findings, exception lines, observe logs and growing baselines. Group mistakes by class. Require two occurrences per class, each visible in a diff.

## Which mechanism prevents recurrence?

Try the levels in order, beginning at L1. Stop at the first effective level and record why each stronger level failed.

1. **L1 Structure** — Hide internals, assign one writer per durable value, remove the old approach or generate lists automatically.
2. **L2 Types** — Make invalid states fail to build.
3. **L3 Static checks** — Add a lint rule, CI check or blocking hook. Name the violation and replacement file or function in the failure message.
4. **L4 Tests and verification** — Test at an interface.
5. **L5 Skills and written rules** — Prefer a diff-triggered `arch-review` checklist item over another agent instruction.
6. **L6 Human review** — Reserve for judgment calls.

## Prove the correction

1. Copy a real occurrence into `fixtures/bad` and show the check fails. Show the corrected `fixtures/good` case passes.
2. For a common pattern, begin in observe mode with a baseline. Log violations. Once in enforce mode, fail only on new cases.
3. Fix what you can and list remaining cases.
4. Update the rule table and remove written rules the mechanism replaces.

## Open a separate guard change

Only a human owner may merge changes to checks, rule data, their CI configuration, baselines (except tool-generated shrink-only updates), exceptions, review guidance, the agent instruction file or skills. Open a separate pull request, as a draft when unattended. A new rule may include mechanical fixes that reduce its violations to zero if no existing check weakens.

**Reply** — List each class, both occurrences, the chosen level and why each stronger level failed. Include the proof command, its output and rule table rows added or removed.
```

### nightly-deepening (M34)

```markdown
---
name: nightly-deepening
description: "Pick overdue architecture maintenance and open small draft pull requests that prove behavior did not change. Use only from the nightly schedule, and only when the main branch is green."
---

# Nightly deepening

## Should tonight’s run stop?

Stop and explain if main is red, the refactor pin is outside enforce mode or the job is paused. Use these suggested starting thresholds.

- Stop if five automation pull requests are already open.
- Stop and pause the job if people rejected its pull requests two nights running.

## Which candidates can run independently?

1. Run `tools/arch report`. Skip excluded areas and any candidate sharing files with an open pull request.
2. Select the highest-ranked candidates with no files in common. Three is the suggested starting count.
3. Give each agent one candidate, its files, a separate branch and the `deepen` skill. Each opens one draft pull request labeled `kind: deepening`. If a removed export breaks compilation of a base test, record the failure and hand off for supervised reshape review (M26).

## Which drafts stay open?

Require a passing refactor pin and a decrease in at least one count (clones, baseline entries, exports or unused code). Have a separate agent run `arch-review`.

- Close drafts with any failed check or a `fail` verdict. Record why.
- Flag `inconclusive` drafts for a person.
- Leave all surviving changes in draft. Never mark them ready for review or merge them.

Never edit guard files or protected paths, add exceptions or change behavior. Report defects you notice and leave them unfixed.

**Reply** — In one summary, give each candidate’s pull request link or closure reason, all before and after counts, the review verdict and whether to pause the job.
```

## Kinds of testing

Choose a check by the question you need to answer. Numbers in the last column refer to chapters. Monitoring appears twice because release health and long-term health answer different questions.

### Before release

| Kind | Question | Where to check | See |
|---|---|---|---|
| Unit | Does one module meet its interface guarantees? | Beside the module, through its entry point | 5, M23 |
| Functional | Does the feature do what users were promised? | Interface tests in the feature folder | 5 |
| Component | Do modules work together behind one interface? | Beside the owner, with local stand-ins | 5, M24, M25 |
| Fuzz | Can malformed or random input break the code? | Scheduled generated inputs in `tests/` | 5, 8 |
| Property-based | Does the rule hold for every generated input? | Beside the stated rule in `tests/` | 5 |
| Formal verification | Does a property hold for every event order or input size? | `formal/`, rerun by a verification skill | 5 |
| Static analysis | Can we detect the mistake without running code? | Compiler, type system and `tools/arch/checks/` | 2, Reference A |
| Lint | Does the code follow a named rule? | One folder per rule in `lint/rules/` with passing and failing fixtures | 3, M36 |
| Mutation | Would tests catch a deliberate fault? | Scheduled code mutations and interface test reruns | 5 |
| Coverage | Which code do tests miss? | CI report to locate gaps. Keep coverage out of merge gates. | 5 |
| Benchmark | How fast is one operation against its baseline? | Performance suite and baselines in `tests/` | 5 |
| Performance | How long does the user wait? | Control tool runs with saved profiles | 5, 8, 6 |
| Contract | Does every adapter honor the port? | `tests/contract/<port>/` | 5, M24 |
| Acceptance | Does the change meet its finish condition? | Verification skill running feature-map journeys | 4, 6 |
| Regression | Does the bug stay fixed? | Reproduce the failure at the affected interface before the fix | 5 |
| Smoke | Can testing proceed on this build? | Verification skill’s health check and one journey | 4 |
| UI and UX | Does the interface look and behave as designed? | Screenshots and recordings in `artifacts/`. Add an image diff for exact matches. | 4 |
| Usability | Can a person finish unaided? | Requires human review | |
| Penetration | Can an attacker get in? | Separate security review | |
| Threat modeling | What failures does the design allow, and who could cause them? | Structural change’s design record | M27 |

### At deploy

Check the build on real infrastructure before moving users to it.

| Kind | Question | Where to check | See |
|---|---|---|---|
| Integration | Do components work with real dependencies? | CI stage with real dependencies or local stand-ins | 5, M24, M25 |
| Tap compare | Do both versions answer identical traffic the same way? | Comparison job using the old version as reference | 5 |
| Load | Can the system handle expected peak traffic? | Scheduled performance job | |
| Soak | Does sustained load expose leaks or failures? | Scheduled long-running job | |
| Shadowing | How does the new version handle copied live traffic without serving users? | Deployment tooling | |
| Config | Is the configuration valid before deployment? | Typed settings module and schema check | 3, M18 |

### At release

| Kind | Question | Where to check | See |
|---|---|---|---|
| Canarying | Do problems appear among the first small group of users? | Release tooling | |
| Monitoring | Is the system healthy now? | Dashboards and alerts | 10 (trigger) |
| Traffic shaping | What share of traffic reaches each version? | Release tooling | |
| Feature flagging | Can we disable the change without deploying? | Flags with owners and expiry dates | 3, M32 (removal) |
| Exception tracking | What fails for real users? | Error reporting | 10 (trigger) |

### After release

| Kind | Question | Where to check | See |
|---|---|---|---|
| Teeing | Does a second version return the same answers to duplicated live requests? | Deployment tooling | |
| Profiling | Where does production code spend time and memory? | Profiler output agents can read | 8 (Performance) |
| Logs and events | What happened? | Structured logs agents can query | 8 (Debug) |
| Chaos testing | Can the system survive injected failures? | Scheduled fault injection | |
| Monitoring | Does the system stay healthy over time? | Dashboards and alerts | 10 (trigger) |
| A/B tests | Which variant serves users better? | Experiment tooling | |
| Tracing | Where did one request spend time across services? | Traces agents can read | 8 (Debug, Performance) |
| Dynamic exploration | Can we answer a new production question without shipping code? | Query tools for production data | |
| Real-user monitoring | How fast is the product for actual users? | Client measurements | |
| Auditing | Who or what made the change? How was it verified? | Commit history with a stamp on every commit | 3, 4 |
| On-call experience | Which past incidents apply to this change? | Diff-triggered incident checklist | 6, M30 |

## Glossary

- **Adapter** — A concrete implementation of a port. The term describes its role at a seam.
- **Agent harness** — Runs the agent and loads skills. Qualify other harnesses by purpose, such as test, measurement or comparison.
- **Agent instruction file** — The root guard file every agent reads (`AGENTS.md`). It contains judgment calls and the rule table.
- **Application** — The features built on the platform.
- **Automated line (staged line)** — A sequence of stages that an event starts. Each stage can stop the run or pass evidence onward. Unattended runs open drafts by default. Chapter 6 sets the conditions for merge.
- **Baseline** — Known violations of one rule, stored for the ratchet to compare against each change.
- **Blocking hook** — An L3 command the agent harness runs at a fixed point, such as task completion. A deterministic check blocks progress on failure.
- **Boundary** — A folder or import rule limiting which code may reference other code. A seam determines where behavior can vary.
- **Change** — One reviewable unit, such as a pull request.
- **Commit stamp** — Records verification on every commit. An explicit “None” is valid. A missing stamp isn’t.
- **Continuous integration (CI)** — The service that builds and checks each change before merge.
- **Contract suite** — The tests every adapter for a given port must pass.
- **Control tool** — A command-line tool that drives the running app as a user would and captures snapshots and screenshots. Code and tests live in `tools/control-<app>/`.
- **Correction ladder** — Try enforcement levels from L1 through L6. Stop at the first that works (Chapter 3).
- **Decision log** — One table per body of work, such as an unattended run. Give each decision one row and cite evidence by pointer only.
- **Deep module** — Hides substantial behavior behind a small interface. A **shallow module** exposes nearly as much complexity as it hides.
- **Dependency category** — Determines how to test the consuming module. Choose in-process, local stand-in, remote but owned or true external.
- **Depth** — How much behavior callers or tests get for each interface detail they must learn.
- **Design record** — Documents the designs considered for a structural change, the choice and the reasons. Include it in the change description and save it under `artifacts/design-records/`.
- **Diff-triggered checklist** — Each question runs only when the diff matches its trigger. Examples include architecture review (M30) and incident review (Chapter 6).
- **Draft** — An open change marked unready. CI and automated checks can run. Never merge a draft. Unattended runs open drafts. Request formal review only after tests, build and lint pass on the committed head.
- **Enforce mode** — A new violation fails the build.
- **Entry point** — The only module file other modules may reference.
- **Exception** — A source line exempts one occurrence from a rule and records a reason and expiry. A generated ledger collects every exception.
- **Feature map** — The files in `.agents/skills/verify-<app>/references/features/`. They hold an index, one file per user-facing feature and the cross-cutting flows. Use the names people use for features. Describe what users can do with each one.
- **Finish condition** — Checks specified before work begins that an agent can run to establish completion.
- **Fixture** — A sample that tests a rule. `fixtures/bad` must fail and `fixtures/good` must pass.
- **Guard file** — A file that checks or directs changes. Only human owners merge guard changes. See “Who can merge a guard change?” for protected files and the baseline exception.
- **Implementation** — The code inside a module. An adapter describes the role that code plays at a port.
- **In-process dependency** — Pure computation or in-memory state without I/O. Needs no seam or adapter.
- **Interface** — Everything callers must know, including names, types, invariants, ordering, error modes, required configuration and performance characteristics.
- **Layer** — A rank within a zone that determines dependency direction.
- **Level** — A step in the order of enforcement (L1 through L6).
- **Leverage** — One deep implementation benefits every caller and test.
- **Local stand-in** — A substitute such as an embedded database that runs inside the test suite. Needs no port.
- **Locality** — Depth concentrates changes, faults, knowledge and verification in one place for maintainers.
- **Merge condition** — A requirement for agent or automated merge (Chapter 6). All must hold, including a pass from a non-author agent. Otherwise only a person may merge.
- **Module** — Any unit with an interface and implementation, from a function, class or package to a slice across tiers.
- **Observe mode** — Log violations to `artifacts/observe/<rule>/` without failing the build.
- **Order of enforcement** — Use the strongest effective level (Chapter 1). L1 Structure, L2 Types and L3 Static checks (lint, CI and blocking hooks) always block violations. L4 Tests and verification fails only for covered cases. L5 Skills and written rules and L6 Human review never fail builds.
- **Platform** — Shared foundation in `platform/` for every feature. Only the platform may use restricted APIs. It never references the application.
- **Port** — An abstract interface declared at a seam.
- **Protected path** — Holds guard files. CI runs base-branch checks and a human owner approves guard changes (M35).
- **Ratchet** — Fails only for violations beyond the baseline. Remove resolved cases from the baseline until every violation fails.
- **Refactor pin** — Interface tests from the base branch, run against a reshape to verify unchanged behavior.
- **Remote but owned dependency** — Your own network service. Use a port with an in-memory test adapter and a production network adapter.
- **Reserved file** — Its name tells the platform what it contributes.
- **Rule file** — Any file containing written rules, including skills and the agent instruction file.
- **Rule table** — Pairs each rule with its enforcer in the agent instruction file.
- **Seam** — Where a module exposes its interface. You can vary behavior without editing that location.
- **Shared root** — A file many features would otherwise edit, such as global settings or a registration list. Only human owners edit it, outside feature work.
- **Structural change** — Adds a module, port, exports, zone or layer edge, state owner or exception, or edits rule data. Requires a design record (M27). Regeneration or baseline shrinkage alone doesn’t qualify.
- **Surface lock** — Committed list of module exports, one per line with name, kind and parameter count. CI regenerates it to expose growth in the diff (M2).
- **Triage marker** — Machine-readable last line of a triage reply. The next stage checks who posted it before acting.
- **Triage reply** — The automated line’s single reply in a report thread. It classifies the report as bug, performance, feature request, question or feedback, or reroute. Classification carries no verdict (Chapter 10).
- **True external dependency** — A third-party service outside your control. Inject a port and use a mock adapter in tests.
- **Verdict** — Verification or review names one commit and returns `pass` (possibly with nonblocking notes), `fail` (list required changes) or `inconclusive` (never a pass). “Needs a person” routes the verdict. A new commit voids the verdict unless it qualifies under Chapter 6’s rules for retaining an earlier verdict.
- **Verification skill** — Launches the app, checks health, drives mapped features through the control tool, captures evidence and cleans up. Lives in `.agents/skills/verify-<app>/`.
- **Zone** — Code running in one execution environment.
