# 3. Making an existing codebase agent-ready

<a id="ch-07"></a>

[Contents](00%20Start%20here.md) · [CH-07](#audit) · [4. Making correctness observable](04%20Making%20correctness%20observable.md) →

An agent can replace every import it finds and break a worker that loads a class by name. The first job in an existing service is to find the smallest change you can verify from the outside. Keep healthy packages and effective checks in place. Pick a path the team actually needs to change. For a repository assessment, start with [the whole inventory](01%20How%20agents%20work%20with%20software.md#how-do-you-assess-the-whole-repository). Keep stable and rarely edited subsystems in view. A nightly importer may still depend on an old serializer even when no recent change mentions it.

## Find the callers a search misses

1. Start at a route, command, job or public export. Follow calls to the decision, external effect and test. Compare the path with build targets, deployment files and the artifact in use. Follow aliases and generated code back to the source a maintainer edits.
2. Work backwards from database triggers, schema registrations, subscriptions and scheduled jobs. Look for framework hooks, model annotations, reflection, string keys and templates. A missing import cannot establish that an export is unused (M33).
3. Find a public interface that covers those callers. If there is none, choose one path, capture its behavior and route it through a narrow interface before migrating the rest. Keep other paths visible until they move. A consumer outside the checkout needs a contract, a test or confirmation from its owner.
4. Check the change history for attempts to fix the same problem elsewhere. For example, a delayed release might have spread from a screen into a shared resource manager. Trace both owners through a rapid close and reopen. Confirm whether a stale release can close the new resource. Retain deliberate scheduling that serves a tested requirement.

If a caller or owner remains unknown, narrow the change to the proven path or stop before breaking a public contract. There is no reason to reorganize a stable neighboring module to get started.

## Separate a refactor from a behavior change

A **refactor** changes the implementation while preserving what callers rely on. A **behavior pin** records a result at a public interface before editing the implementation. It can be an existing test. When one is missing, save representative inputs, outputs and error kinds from an identified working revision and confirm them with the owner. Protect those expectations from the change that must satisfy them (M26).

For the serialization example, record which readers depend on rounding, missing fields, date precision, ordering or errors. Keep the original writer behind the public entry point first. Change the writer and compare what the real consumer reads from the same inputs. Compare exact bytes when they matter to signatures or a wire contract. If order or whitespace is immaterial, show why before normalizing it. Any unexplained difference blocks the refactor. Fix defects in the old behavior separately with the owner’s agreement.

### Decide what to automate

| Caller | First change | Evidence needed before continuing |
| --- | --- | --- |
| Uniform calls with the same signature | Try a bounded mechanical rewrite. List the matched and skipped sites. | Each old test still runs, its assertion still matters and the consumer result holds. |
| Custom annotation or converter | Give the agent one exception to investigate under supervision. | The owner can explain the conversion and a fixture distinguishes it from the default. |
| Independently deployed reader | Keep the old contract while both versions are needed. | The deployed reader accepts the new message and the previous writer remains usable if the service reverts. |

A green build after migrating a test framework can mean the runner stopped discovering old tests. Compare discovered test identities, skips and outcomes before and after. Where necessary, support both formats while callers move. This check follows the migration problem described in [Uber’s JUnit migration](https://www.uber.com/us/en/blog/junit-migration/).

When two providers must coexist, identify the human approver, expiry and removal check (M21, M32). If the team has no previous implementation, start from agreed examples and a failing case. Record that compatibility with a previous release has no target yet.

In the fictional migration, freeze the list of 100 services. Before admitting each of the first ten, verify its writer, supported readers, compatibility checks and release owner. A first service chosen for its good fixtures proves only the paths exercised there. The remaining 90 can still be unclassified during the pilot. Identify their formats, test gaps and release constraints before forecasting how much work can be shared or expanding the campaign.

## How much design does this change need?

Even a one-file change can move a decision or create a public interface. Check the structural triggers below first. For a local, reversible edit with an obvious approach, explain why you can skip a sketch.

| Task | What to do |
| --- | --- |
| Check a small finished change you still doubt | Run an adversarial review alone (Chapter 8) |
| Cross function boundaries or move state to a new owner | Sketch ownership and caller obligations. Apply [the structural triggers](#record-the-design-before-merge) before choosing the comparison |
| Choose a name, format or algorithm that could benefit from independent attempts | Give each worker the same brief |
| Fill a coverage matrix, run parallel checks or race declared options | Run workers in parallel and combine their findings in one report (Chapter 7) |
| Resolve a question you can test | Build a throwaway prototype |
| Settle a contested design that would be expensive to reverse | Sketch alternatives and run an adversarial review before shipping |
| Land several changes in order | Write a plan once the design settles |

## Which design will work for the people who use it?

### Whose work will change?

Consider the person using the product, the colleague importing a library and the next maintainer. Describe what each person will have to do differently. When the easiest implementation makes their work harder, choose the design that serves them better.

Justify each feature, control and option. Keep secondary tasks out of the main workflow. Check transitions, alignment, spacing, feedback and error states.

### Choose the data shape before the logic

When adding or reshaping data, trace every read and write. Define the core types around the most frequent operations. Remove duplicate structures even if some lines still repeat.

Before sharing state, ask what happens if another actor changes it mid-operation. If the concurrent change affects the outcome, isolate the state (Chapter 2). Include the data shape in every worker's brief before anyone writes logic.

### Does the new requirement change the design?

Read every affected file. What would you build from scratch if you knew this requirement from day one? Work out the whole design, then deliver it in increments. Update the types, documentation, examples and reasons for the original decisions. If the same workaround returns, revisit the design before patching again.

### Compare competing interfaces

The full [M28 exercise](11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m28) compares **three distinct designs**. Use it for a new module or port, a decision that is hard to reverse or lacks precedent, or a substantial reshape from M4. Adding more than two exports is another suggested trigger.

Skip competing designs for mechanical work with a fixed approach. Once you choose a design, stop comparing alternatives.

1. Explain the problem to the person choosing. Use the same brief with a different constraint per design. One designer can work through them in turn, or several can work in parallel.
2. Score the results against a rubric the designers haven't seen. If the designs converge, sharpen the constraints and rerun. If they solve different problems, tighten the brief and rerun.
3. Recommend one design and explain why. Incorporate at most two ideas from the others, adapting each by hand to fit the chosen design. Have the owner confirm the choice. Write the caller-view example before implementation.

For example, compare three ways to control rounding. Every caller can pass a mode, each message type can declare one or the writer can enforce a single mode. Try a new caller with no mode and a legacy reader requiring a different one. If all messages share a rule, the writer can remove that choice from callers. If the contract varies by message, a single global mode will break a reader. A comparison is useful when it exposes that difference before the edits spread.

See *Design an interface several ways* in Reference C and the *design-it-twice* skill draft in Reference B.

### What can a prototype settle?

Name the decision before building anything. An agent can often settle a question about layout, interaction, behavior, timing or architecture by trying alternatives. Ask a person only for product or preference decisions a run cannot settle. If nobody has set a direction, gather examples and let the person choose directions to explore.

1. Build the simplest variants in a scratch folder outside production source. Skip tests, abstractions and polish. Try ideas beyond those requested and discard weak variants freely.
2. Label the variants and put them behind one switcher. With no precedent in the codebase, build two or three.
3. Try each variant where people will use it. Capture each visual version and exercise its interactions. Log the behavior or timing that decides the question.
4. Show the variants, tradeoffs and recommendation. Record the decision and scratch folder path. Mark the code as throwaway and pass the chosen direction to the normal build procedure.

## What must accompany a structural change?

### Record the design before merge

M27 requires a design record in the change description when a change adds a module, port, export, zone or layer edge, state owner or exception, or edits rule data. Check renamed modules and public paths too. Exclude only verified regeneration and [tool-generated reductions that qualify under M31](05%20Engineering%20constraints.md#can-a-smaller-baseline-hide-a-new-violation).

Make the choice before coding. M27 requires a sketch and at least two designs for a nonmechanical decision. Keeping the current approach counts if viable. When M28 also applies, put its three designs in that same record. For example, a new module triggers M28 even if the record check accepts two designs. Adding a single export to an existing module following an established pattern can use two if it triggers only M27.

For a pure rename, confirm unchanged behavior, export count and parameters. Verify all callers have moved or retain compatible access. Record it as **mechanical** and skip comparison.

Use [Design record fields](13%20Reference%20C%20-%20Procedures%20and%20checklists.md#design-record-fields) in Reference C. The [L3 gate](01%20How%20agents%20work%20with%20software.md#where-does-a-rule-actually-hold) in M27 checks for a record. Comparing designs in M28 still requires L5 judgment. A reviewer who didn't write the change evaluates the decision (M30, Chapter 8).

In a new codebase, add the record to the change description template. In an existing codebase, begin requesting records on structural changes. Run M27 in observe mode before switching to enforce mode.

### Which modules need a caller-view example?

M29 requires an executable example in CI for **every platform module** and **every module referenced by two or more modules**. A non-platform module with one caller needs none.

Before implementation, write the shortest correct use of each main export using only what callers can access. Agents copy nearby examples. Point lint messages that recommend a replacement to its example. Run the example as a test so incompatible export changes fail CI.

If outside users need guidance, you can write a prose tutorial first. Keep it focused on the steps a newcomer follows. M29 still applies to qualifying modules.

See Reference A for the design record gate (M27), design it twice (M28) and executable caller-view example (M29).

## When can implementation begin?

### Give each recurring kind of work a fixed procedure

Reuse an existing check or task list if it already identifies the scope, stop conditions and proof. For a small reversible edit, the request and a runnable acceptance test may suffice. An investigation comparing alternatives ends with a recommendation and a table of tradeoffs (Chapter 7).

For large migrations, ambitious multi-part changes and work someone will review after stepping away, deliver the procedure before writing code. Every unattended run begins with this step (Chapter 9).

- Define a runnable finish check, quantify the scope and specify the checks and evidence the risk warrants.
- Tackle the riskiest unknown first. Set up verification before building features.
- Log decisions from the first step. Treat each unit as an experiment and use the evidence to keep or revert it. Fix a faulty gate in its own change before proceeding.
- Verify the finished work on the real product.

See *Design an auditable procedure* in Reference C.

### What goes in a plan for several changes?

State the quality bar in the request. For example, require small migration steps with visual regression checks for each. Resolve open questions with prototypes before writing the plan. Save adversarial review for the implementation.

Open with the goal, landing order and explicit dependency graph. Give each change one section covering its dependencies, files, single behavior change, observable result and verification. The owner agent executes one section at a time and provides evidence for a person to audit.

Choose the checks before implementation. Require evidence on the affected surface. For each inapplicable check, give a reason. Measure performance when the change affects a budget or could slow a user path. Keep any stricter local requirements.

| Check | Evidence |
| --- | --- |
| Unit | Results of the named tests |
| Live | A scenario exercised on the real product with a clear pass condition |
| Performance | Metric, probe, main-branch baseline measured first and numerical failure threshold |

**Wait for a person's review before merging any change to an interaction.** See *Plan template for work spanning several changes* in Reference C.

### Should the agent stop after writing the plan?

**By default, hand back the plan and stop.** If the person asked for a plan, wait for explicit permission to execute it. If they requested the work itself and every step is reversible, proceed. For a run lasting several hours, hold one checkpoint with the person after outlining the work.

Keep the plan in the change description or hand it back directly. Commit it temporarily only if work spans many days and other agents need to consult it. Delete it when the work lands.

## How should the team split and verify the work?

### What must the coordinator settle before delegating a feature?

For a feature large enough to delegate, trace the subsystem and decide the types, signatures and module boundaries. Write the **throughput checkpoint** before splitting work and rewrite it at each phase boundary. Keep every row. Mark any that don't apply with `n/a` and a reason.

| Item | Decision |
| --- | --- |
| Blocking first steps | Which gates must run before work splits? |
| Independent workstreams | Which files, services or layers can change independently? Schedule writes to the same files in series |
| Shared changeable state | Can workers split the state? Serialize access only when a specific invariant requires it |
| Smallest safe split | If one worker is best, why? |

Give each worker file paths, the data shape, the organizing structure (for example, a state machine, lookup table or typed model) and success criteria. Where several approaches could work for error handling, an abstraction layer or test structure, compare alternatives if the choice is costly to reverse. Keep one worker for tightly coupled edits.

When work splits, the coordinator delegates implementation and verifies results where the change takes effect. An inconclusive check or one run on the wrong surface cannot pass. Run an adversarial review before shipping a contested design.

Report what the team built, the choice and reasons, the checkpoint and open decisions, comparing alternatives in a table. Chapter 7 covers delegation and handovers.

### Verify each change before starting the next

For sweeps, migrations, repeated edits and commit stacks, begin from a known-good state. Make one change, build, verify and commit it before starting the next. Check each unit even when a tool makes the edits. Order follow-up commits so each serves one purpose and can land independently.

| First | Then | What reviewers can verify |
| --- | --- | --- |
| Capture the failing test output | Fix the bug and rerun | Submit the test and fix together once both checks show the expected results |
| Removal | Reshape | Which code disappeared and which moved |
| Baseline | Treatment | The comparison uses the unchanged starting state |

### When may a check fail between steps?

A regression test should fail locally before the fix. Commit it with the fix once it passes.

Only a planned rewrite or migration with explicit phase boundaries may allow temporary failures. Declare in advance which checks may fail and between which boundaries, avoiding compatibility code added solely to keep intermediate steps stable.

Keep reliable regression checks running for the affected areas. Require full static and runtime verification at completion (Chapter 4). For a pure refactor, the tests that pin behavior must pass at every step (Chapter 5). A planned intermediate failure grants no exception to a merge gate.

[Contents](00%20Start%20here.md) · Continue reading [4. Making correctness observable](04%20Making%20correctness%20observable.md) →

**Capability.** Teams can change existing code in small steps, verify each caller’s contract from outside the module and hand off the remaining migration work.

## Audit

**Scope.** Cover every subsystem in the target revision, including those unchanged during the review period. Include the period’s structural changes, migrations and refactors, plus abandoned attempts, mixed versions and planned work where applicable.

**Inventory.** Start with shipped targets, routes, jobs and public exports. Compare packages, schemas, dependency locks and owners with history, change descriptions, tests and deployment records. Match call sites with annotations, scheduled names, subscriptions and schema consumers. Investigate changes hidden under maintenance labels.

**Gaps.** Missing external records, a shallow history or an unobserved first migration limits only the affected conclusion. On a new project assess available design and caller examples. Distinguish no previous contract from an inaccessible one. Use existing evidence only.

**Coverage.** Identify each subsystem and change by public interface and revision. Tie callers, owner, decisions and checks to the relevant step. Group mechanical edits with identical proof and list skipped cases. Do not extend one service’s result to the rest.

### CH-07.A Locate the smallest safe change

**Trace.** For each public interface, follow callers from entry points and back from storage, dynamic registration and deployed consumers, even without a recent diff. For changed decisions, compare the same write or retry before and after.

**Flag.** A live registration bypasses the owner, two layers retry the same operation or a planned removal overlooks a supported caller. If the consumer’s contract, tests and owner records are inaccessible, leave compatibility unverified.

**Keep.** A stable public entry point with tested dynamic callers needs no migration. A temporary forwarding entry can protect a supported caller.

**Fix.** Put one decision behind the narrowest shared interface. Check an ordinary call, a dynamic caller and a retry after a lost response for exactly the intended effects.

### CH-07.B Establish what must stay the same

**Trace.** Match public examples, input data and expected results to a named pre-change build or agreed contract. Compare with the candidate and actual reader versions. Check error cases and the origin of any approved differences.

**Flag.** A refactor changes an observable result, replaces its own expected output or compares only the new writer with its own reader.

**Keep.** An existing external contract suite can pin behavior. Ignore formatting only when it is outside the contract and no supported reader depends on it.

**Fix.** Recover the missing case from the base or owner. Require the original and replacement to agree through the reader and a deliberately wrong value to fail. Separate intended behavior changes.

### CH-07.C Check structural decisions before implementation

**Trace.** Derive M27 triggers from actual module, port, export, zone, edge, ownership and guard changes. Compare the timing and substance of the design record with the diff, alternatives and owner’s decision. Check the M28 triggers separately, including new modules and ports.

**Flag.** An adopted gate was bypassed, a record omits a new caller obligation or competing designs merely rename the same state owner.

**Keep.** A short sketch can settle a local decision outside these triggers. Keeping the current design can be a real alternative. A mechanical rename with unchanged shape needs no competing implementations.

**Fix.** Document the unresolved choice from the caller’s view. Compare ownership and failure behavior on the same example, then check that the selected interface matches the change.

### CH-07.D Verify the example an agent will copy

**Trace.** Find platform and multiply referenced modules from the actual caller graph. Follow each example through its imports and the CI run that built and exercised it (M29).

**Flag.** The example requires private access, shows an obsolete call or appears in a passing suite that never discovered it.

**Keep.** Retain a public usage test serving as the executable example where conventions allow. A local non-platform module with one caller need not acquire one.

**Fix.** Expose the shortest supported call. Show a compatible build succeeds and an incompatible signature or result fails that example.

### CH-07.E Check sequencing and handoff

**Trace.** Reconstruct dependencies between changes from touched files, shared state, protocol versions and builds. Match the plan and authorization to the order of work, checkpoints and checks at each boundary.

**Flag.** Workers edit the same state without coordination, a plan-only request becomes an implementation or a supposedly safe intermediate release lacks a compatible reader.

**Keep.** A single worker and a short task list are sufficient for coupled edits. A declared temporary failure within an isolated rewrite can be legitimate if required checks still protect integration.

**Fix.** Serialize the conflicting step or prove the shared interface first. Check each landing point against its predecessor, the deployed reader and the recovery path.

### CH-07.F Account for unfinished migration work

**Trace.** Reconcile intended targets by identity with actual rewrites, skipped cases, discovered tests, active provider versions, rollback needs and old references. Check which formats and readers were absent from the pilot. Find the approver and retirement condition for coexistence.

**Flag.** A passing migration replaced a test with a different one while claiming unchanged coverage, silently excluded custom callers or left a second provider beyond its approved window.

**Keep.** Retain a reliable script for uniform cases and supervised work for exceptions. An approved outside contract may remain until its consumers migrate.

**Fix.** Restore the missing test or isolate the skipped caller. Require both supported versions to pass during transition and confirm no remaining dependency before deleting the old path.
