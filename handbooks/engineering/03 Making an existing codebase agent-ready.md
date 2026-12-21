# 3. Making an existing codebase agent-ready

<a id="ch-07"></a>

[Contents](00%20Start%20here.md) · [CH-07](#audit) · [4. Making correctness observable](04%20Making%20correctness%20observable.md) →

Start with the service you need to change. Keep a healthy package intact. Trace callers, model annotations and downstream consumers before choosing where to isolate the library. If the service lacks tests, capture current behavior through the public interface before moving code.

## Separate a refactor from a behavior change

For the serialization migration, record which behavior consumers rely on, including rounding, missing fields, date precision and errors. Save representative inputs and expected outputs from the base revision. During the refactor, any difference blocks the change. If the old library contains a defect, agree on the corrected behavior with the owner and consumer, then fix it separately.

Keep the existing serializer behind the public entry point first. If both providers must coexist, get owner approval and give the old one an expiry and a removal plan (M21, M32). Prove the replacement works in one service before widening the rollout.

## How much design does this change need?

Even a one-file change can move a decision or create a public interface. Check the structural triggers below first. For a local, reversible edit with an obvious approach, explain why you can skip a sketch.

| Task | What to do |
| --- | --- |
| Check a small finished change you still doubt | Run an adversarial review alone (Chapter 8) |
| Cross function boundaries or move state to a new owner | Sketch the design. Compare alternatives for large or contested changes |
| Choose a name, format or algorithm that could benefit from independent attempts | Give each worker the same brief |
| Fill a coverage matrix, run parallel checks or race declared options | Run workers in parallel and combine their findings in one report (Chapter 7) |
| Resolve a question you can test | Build a throwaway prototype |
| Settle a contested design that would be expensive to reverse | Sketch alternatives and run an adversarial review before shipping |
| Land several changes in order | Write a plan once the design settles |

## Which design will work for the people who use it?

### Whose work will change?

Consider the person using the product, the colleague importing a library and the next maintainer. Describe what each person will have to do differently. When the easiest implementation makes their work harder, choose the design that serves them better.

Justify each feature, control and option. Keep secondary tasks out of the main workflow. Prefer three finished features to ten rough ones. Check transitions, alignment, spacing, feedback and error states.

### Choose the data shape before the logic

When adding or reshaping data, trace every read and write. Define the core types around the most frequent operations. Remove duplicate structures even if some lines still repeat.

Before sharing state, ask what happens if another actor changes it mid-operation. If the concurrent change affects the outcome, isolate the state (Chapter 2). Include the data shape in every worker's brief before anyone writes logic.

### Does the new requirement change the design?

Read every affected file. What would you build from scratch if you knew this requirement from day one? Work out the whole design, then deliver it in increments. Update the types, documentation, examples and reasons for the original decisions. If the same workaround returns, revisit the design before patching again.

### Compare competing interfaces

Use M28 for decisions that are hard to reverse. Compare **three distinct designs** when adding a module, a port or more than two exports. The export threshold is a suggested starting point. Also use M28 when the codebase has no precedent or the deepening pass finds a nontrivial reshape. That pass hands the decision to M28 (M4, Chapter 2).

Skip competing designs for mechanical work with a fixed approach. Once you choose a design, stop comparing alternatives.

1. Explain the problem to the person choosing. Use the same brief with a different constraint per design. One designer can work through them in turn, or several can work in parallel.
2. Score the results against a rubric the designers haven't seen. If the designs converge, sharpen the constraints and rerun. If they solve different problems, tighten the brief and rerun.
3. Recommend one design and explain why. Incorporate at most two ideas from the others, adapting each by hand to fit the chosen design. Write the caller-view example before implementation.

See *Design an interface several ways* in Reference C and the *design-it-twice* skill draft in Reference B.

### What can a prototype settle?

Name the decision before building anything. An agent can often settle a question about layout, interaction, behavior, timing or architecture by trying alternatives. Ask a person only for product or preference decisions a run cannot settle. If nobody has set a direction, gather examples and let the person choose directions to explore.

1. Build the simplest variants in a scratch folder outside production source. Skip tests, abstractions and polish. Try ideas beyond those requested and discard weak variants freely.
2. Label the variants and put them behind one switcher. With no precedent in the codebase, build two or three.
3. Try each variant where people will use it. Capture each visual version and exercise its interactions. Log the behavior or timing that decides the question.
4. Show the variants, tradeoffs and recommendation. Record the decision and scratch folder path. Mark the code as throwaway and pass the chosen direction to the normal build procedure.

## What must accompany a structural change?

### Record the design before merge

M27 requires a design record in the change description when a change adds a module, port, export, zone or layer edge, state owner or exception, or edits rule data. Regenerated files and baselines that only shrink do not trigger this requirement.

For M27, explain the choice, sketch the exported interface and compare at least two designs. Keeping the current approach counts if viable, and M28 applies if you lack a real alternative.

Record a pure rename as **mechanical** and skip comparison when export count and parameters stay unchanged.

Use *Design record fields* in Reference C. M27 checks for the record. A reviewer who didn't write the change evaluates the decision (M30, Chapter 8).

In a new codebase, add the record to the change description template. In an existing codebase, begin requesting records on structural changes. Run M27 in observe mode before switching to enforce mode.

### Which modules need a caller-view example?

M29 requires an executable example in CI for **every platform module** and **every module referenced by two or more modules**. A non-platform module with one caller needs none.

Before implementation, write the shortest correct use of each main export using only what callers can access. Agents copy nearby examples. Point lint messages that recommend a replacement to its example. Run the example as a test so incompatible export changes fail CI.

If outside users need guidance, you can write a prose tutorial first. Keep it focused on the steps a newcomer follows. M29 still applies to qualifying modules.

See Reference A for the design record gate (M27), design it twice (M28) and executable caller-view example (M29).

## When can implementation begin?

### Give each recurring kind of work a fixed procedure

Copy the procedure into the task list before starting. If none fits, design one first. An investigation comparing alternatives ends with a recommendation and a table of tradeoffs (Chapter 7).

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

Give each worker file paths, the data shape, the organizing structure (for example, a state machine, lookup table or typed model) and success criteria. Where several approaches could work for error handling, an abstraction layer or test structure, commission competing attempts and review each separately.

The coordinator delegates implementation and verifies results where the change takes effect. An inconclusive check or one run on the wrong surface cannot pass. Run an adversarial review before shipping a contested design.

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

Keep reliable regression checks running for the affected areas. Require full static and runtime verification at completion (Chapter 4). For a pure refactor, the tests that pin behavior must pass at every step (Chapter 5).

## Audit

**Decision.** Did this change move a decision to a new owner?

**Inspect.** Trace the same write or retry before and after the change. Look for the reason, alternative and public interface in the change description.

**Gap.** The implementation leaves two owners retrying the same work, or an adopted design gate was bypassed.

**Accept.** One owner handles retries and the change explains why. A short sketch in the change description can suffice.
