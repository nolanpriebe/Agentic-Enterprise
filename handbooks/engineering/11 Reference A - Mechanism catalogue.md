# Reference A: Mechanism catalogue

Look up a chapter's mechanism number (M1 to M40) in the index to find the rule, its implementation and a test that proves it can catch a fault.

## Assess an existing project

Each entry has a permanent ID. M11 here means ENG-M11 across handbooks.

Start from the owning chapter's inventory. The **Audit** line gives a specific test of **Purpose**. Use the affected modules, callers, records or jobs from that inventory, including items absent from the project's own list. For instance, a module's manifest can omit a nightly caller. Search job definitions and runtime entry points before deciding which imports and writers to inspect. The **Trigger** describes when the proposed implementation runs. It cannot define the population for an audit. A changed-file lint can miss a new caller of an unchanged operation.

Keep the target read-only. **Proof** describes a trial for an authorized maintainer in isolation. Look first for existing evidence of both a rejection and an accepted neighboring case. Compare the covered paths, active mode, revision and required result. A configured check in observe mode may detect an error without preventing it.

For each mechanism cite the items covered by the same evidence, a concrete failure path or control and the limit of the conclusion. Distinguish a gap in the outcome from a violation of an adopted implementation rule. Name the smallest correction and how the two cases would distinguish it. Report missing access, incomplete extraction, samples and absent history as limits. Use out of scope only when the underlying situation does not apply.

For example, a first module with no export budget still has an interface to assess (M2). Credit an equivalent review that caught needless growth and accepted a justified addition. Flag a demonstrated fault if a new export forces callers to repeat a decision the module should own. With only the initial interface and no evidence about growth, record the current surface and mark growth control unverified until the first proposed addition. Absence of a budget alone settles none of those questions.

In a new project, inspect the first planned interface, build and grants. A structure can exclude an operation before the first change. A promised review or trial still awaits evidence. Where no old fault exists, propose a constructed counterexample and the valid operation nearest to it (M36).

For example, a package that keeps a feature together and enforces its public interface can meet ENG-M11 under another naming convention. A directory called `features/` proves little if business decisions still live in unrelated handlers. Apply the exact layout below when a team adopts it.

## How to use the catalogue

The index gives the proposed level. Report the actual control. [Chapter 1](01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most) separates structure (L1) and types (L2) within the codebase layer of Lauren Tan's five-layer model. Credit an L3 block only when a static rule rejects the offending change on a required path. A CI job or hook tells you where something ran. Inspect the rule and any bypass before assigning a level. Tests (L4) can fail a build for the behavior they exercise. Agent guidance (L5) and human review (L6) depend on judgment. The host can still refuse a merge until the required verdict or approval arrives. These levels describe enforcement, with no claim about cost or supervision stage.

**Reuse language tooling.** The examples use two queries for dependency and interface checks. Reuse compiler reports or build metadata wherever they answer the same question. Check each supported language and generated root before relying on a complete graph.

- `tools/arch graph` lists the files and external packages each source file references.
- `tools/arch surface` lists each entry point's exports by name, kind and parameter count.

**Locate rule inputs.** In this implementation checks read structured data from `architecture/`. Choose any format and treat the filenames here as placeholders. Editing a rule changes a guard (M35).

**Choose a rollout mode (M31).** Every lint and CI rule uses one of three modes.

| Mode | Behavior |
| --- | --- |
| Off | Skip the rule. |
| Observe | Log violations without failing. |
| Enforce | Record existing violations in a baseline when enforcement begins. Fail on any violation outside it. The baseline may only shrink. |

For applicable rules adopted before the first feature, begin with empty baselines. Tune values marked “suggested” to your codebase.

Reference B locates the mechanisms in an example repository tree and includes skill drafts for M4, M10, M28, M30, M34 and M39.

## How to test each dependency

Choose the row that describes the dependency. See the glossary in Reference B for definitions.

| Category | Dependency | Seam | How to test |
| --- | --- | --- | --- |
| In-process | Pure computation or in-memory state without I/O | None | Call the interface directly without an adapter. |
| Local stand-in | A local substitute exists, such as an embedded database or in-memory file system | Internal, no port | Run the stand-in in the suite. |
| Remote but owned | The team's own network service | Port with injected transport adapter | Use an in-memory adapter in tests and a network adapter in production. |
| True external | A third-party service outside the team's control | Port | Supply a mock adapter in tests. |

## Index

| # | Name | Kind | Level | Protects | Chapter |
| --- | --- | --- | --- | --- | --- |
| [M1](#eng-m1) | One entry point per module | Structure rule | L1, L3 backstop | Hidden internals | 2 |
| [M2](#eng-m2) | Surface snapshot with growth budget | CI check | L3 | Interface size | 2 |
| [M3](#eng-m3) | Pass-through and wrapper lint | Lint rule | L3 | Module depth | 2 |
| [M4](#eng-m4) | Deepening pass on every change | Agent skill | L5 | Depth, duplication | 2 |
| [M5](#eng-m5) | Boundary map with direction and cycle check | CI check | L3 over L1 map | Dependency direction | 2 |
| [M6](#eng-m6) | Platform never references the application | Structure rule | L1, L3 backstop | One-way platform dependency | 2 |
| [M7](#eng-m7) | Two-adapter rule for ports | Lint rule | L3 | Real seams only | 2 |
| [M8](#eng-m8) | Pure core cannot reach I/O | Lint rule | L3 | Pure core, thin shell | 2 |
| [M9](#eng-m9) | Parse at the boundary into domain types | Type-level rule | L2, L3 backstop | Seam hygiene | 2 |
| [M10](#eng-m10) | Seam and boundary audit | Agent skill | L5 | Seam placement | 2 |
| [M11](#eng-m11) | One folder per feature with fixed layout | Structure rule | L1, L3 backstop | Folder structure | 2 |
| [M12](#eng-m12) | Reserved-file discovery, no shared inventories | Structure rule | L1, L3 backstop | Isolated additions | 2 |
| [M13](#eng-m13) | Cross-feature imports, default deny | Lint rule | L3 | Feature isolation | 2 |
| [M14](#eng-m14) | Execution zones in top-level folders | Structure rule | L1, L3 backstop | Zone separation | 2 |
| [M15](#eng-m15) | Constraint suffix in file names | Structure rule | L1, L3 backstop | Execution constraints | 2 |
| [M16](#eng-m16) | One writer per durable value | Structure rule | L1, L3 backstop | State ownership | 2 |
| [M17](#eng-m17) | Closed state variants | Type-level rule | L2, L3 backstop | Legal states only | 2 |
| [M18](#eng-m18) | Generated artifacts with drift check | CI check | L3 over L1 source | Single source of truth | 2 |
| [M19](#eng-m19) | Duplicate-block ratchet | CI check | L3 | Centralization | 2 |
| [M20](#eng-m20) | Restricted API registry | Lint rule | L3, promote to L1 | The platform | 2 |
| [M21](#eng-m21) | One adapter and one provider per external capability | Structure rule | L1, L3 backstop | External seams, one way per task | 2 |
| [M22](#eng-m22) | No workarounds or justifying comments | Lint rule | L3 | Root-cause fixes | 2 |
| [M23](#eng-m23) | Tests import only entry points | Lint rule | L3 | Test surface | 4 |
| [M24](#eng-m24) | Adapter contract suite | Test | L4 | Adapter parity | 4 |
| [M25](#eng-m25) | Test doubles only at declared ports | Lint rule | L3 | Test surface | 4 |
| [M26](#eng-m26) | Refactor pin from the base branch | CI check | L3 selection, L4 behavior | Behavior during reshapes | 4 |
| [M27](#eng-m27) | Design record gate | CI check | L3 guarding L5 | Decisions before code | 3 |
| [M28](#eng-m28) | Design it twice | Agent skill | L5 | Interface choice | 3 |
| [M29](#eng-m29) | Executable caller-view example | Test | L4 | The example agents copy | 3 |
| [M30](#eng-m30) | Architecture review with checklist | Agent skill, review rule | L5 | Judgment calls | 8 |
| [M31](#eng-m31) | Rule lifecycle: mode and baseline | CI check | L3 | Adoption without regressions | 5 |
| [M32](#eng-m32) | Legacy marker with expiry and close-out | CI check | L3 | One way per task | 5 |
| [M33](#eng-m33) | Unused export and orphan detector | CI check | L3 | Deletion | 5 |
| [M34](#eng-m34) | Nightly deepening automation | Automation | L5 | Overdue maintenance | 5 |
| [M35](#eng-m35) | Checks read from the base branch | CI check | L3, pipeline structure | The guards | 5 |
| [M36](#eng-m36) | Rule admission test | Test | L4 | Rule quality | 5 |
| [M37](#eng-m37) | Rule-to-enforcer table check | CI check | L3 | Prose staying small | 5 |
| [M38](#eng-m38) | Exceptions as architecture changes | CI check, review rule | L3 scope, L6 approval | Escape hatches | 5 |
| [M39](#eng-m39) | Correct architecture at the highest level | Agent skill | L5 | The improvement loop | 5 |
| [M40](#eng-m40) | Reviewer eval set | Test | L4 | Review skill quality | 8 |

| Chapter | Title |
| --- | --- |
| 2 | Designing for change |
| 3 | Making an existing codebase agent-ready |
| 4 | Making correctness observable |
| 5 | Engineering constraints |
| 8 | Review, integration and release |

## Theme A. Module depth and interface size

<a id="eng-m1"></a>

### M1. One entry point per module

**ENG-M1 · Audit.** Resolve imports, re-exports and loader paths across each module boundary, including unlisted packages. Show the first private target an outside caller reaches. Accept native visibility or a package API that blocks the same route. Check generated access against its declared scope.

**Kind and level.** Structure rule, L1. Use an L3 import-path lint where language visibility controls cannot hide a folder.

**Purpose.** Give callers one public interface and keep internals private. Owners, surface snapshots, tests and examples all use that interface.

**Trigger.** Recheck changed references and modules whose files were added, deleted, moved or renamed.

1. Each folder with a `module.manifest` has one entry point. M11 permits named siblings such as interface tests, examples and contribution files. Keep other implementation files under `core/` or `internal/`.
2. For every reference from A to B, identify both modules. If they differ, reject the reference unless B is its module's entry point.

```text
entry-point-only: <file A> references <file B>.
<file B> is internal to the <module B> module. Other modules may reference only <module B entry point>.
Reference <module B entry point> instead.
If the entry point lacks what you need, add it there and regenerate surface.lock. Do not move the internal file.
```

**Where it lives.** Module folders under `src/` and `platform/`. Lint in `lint/rules/entry-point-only/`.

**Proof.** Make a fixture reference another module's `internal/` file. Require failure, then replay the rule on a past commit that added such a reference. The same operation through the entry point must still compile.

**Exceptions.** Generated code may reference internals. List its paths in `architecture/generated`. Baseline existing deep references (M31). Single-line exceptions require a reason and expiry (M38).

<a id="eng-m2"></a>

### M2. Surface snapshot with growth budget

**ENG-M2 · Audit.** Compare declared and effective exports, signatures and call sites for each changed interface against its base or first contract. Look for unexplained options hidden behind one name. Keep growth that removes a repeated caller decision and meets any adopted budget.

**Kind and level.** CI check, L3. M1 puts every export in one entry point so CI can count them.

**Purpose.** Show what callers must learn and limit interface growth. A committed inventory helps agents spot exports they might otherwise keep because they cannot see the callers.

**Trigger.** Run before commit and in CI whenever a diff touches an entry point.

1. Run `tools/arch surface` to write `surface.lock` beside each entry point. Record one export per line with its name, kind and parameter count.
2. In CI, regenerate the file and fail if the committed copy is stale.
3. Compare it with the base branch copy. Post additions, removals and parameter changes as a comment on the change.
4. Exclude removals from the growth budget. Check callers and external commitments before removing an export (M32, M33). Allow additions only with a design record (M27) and a total export count within the `module.manifest` budget. Suggested budgets are 7 exports per feature and 12 per platform module.
5. Begin in observe mode. Suggested warnings cover exports with more than 4 parameters or any on/off flag parameter.

```text
surface-budget: this change adds <n> exports to <module>: <names>.
The module now has <count> exports. Its budget is <budget>.
Callers must now learn more to use this module.
First check whether an existing export can do the job with the same parameters.
If not, replace an export instead of adding one, and migrate its callers in this change.
A human owner raises the budget in module.manifest. An agent does not.
```

**Where it lives.** `tools/arch/checks/surface/`. M35 protects budget changes. Only a human owner may raise the budget.

**Proof.** Add one export to a fixture already at budget. Require a budget failure. Separately, edit the entry point without regenerating `surface.lock` and require a stale snapshot failure. Accept a regenerated, justified addition within budget.

**Exceptions.** Export counts miss invariants, ordering and error modes. Check those in architecture review (M30). Avoid measuring depth by dividing implementation lines by interface lines. Padding the implementation improves that score.

<a id="eng-m3"></a>

### M3. Pass-through and wrapper lint

**ENG-M3 · Audit.** Follow forwarding chains from exported functions to the operation they wrap. Identify pass-throughs that force callers to understand two interfaces. Keep a short adapter that enforces a constraint, translates errors or provides required compatibility.

**Kind and level.** Lint rule, L3.

**Purpose.** Flag forwarding layers that callers must trace but that hide no complexity. M10 and M30 check hidden and mutable state.

**Trigger.** A diff adds or changes a function or adds a module.

1. Mark an added or changed function as pass-through if its entire body makes one call, forwards all parameters unchanged and returns the result. Supplying a default argument disqualifies it.
2. Skip registered adapters (M7) and entry point functions that forward to their own module's internals.
3. Mark a module as pass-through if all its exports forward to the same other module.
4. For each new non-feature module, count distinct modules referencing its entry point. Mark it single-caller if exactly one does and the new module is not an adapter.
5. Baseline existing marks. Fail on every new mark.

```text
pass-through: <function> in <file> only forwards to <target>.
Deleting <function> would remove nothing a caller relies on.
Call <target> directly from <callers>, then delete <function>.
If <function> should hide something, move that logic into it in this change.
```

**Where it lives.** `lint/rules/pass-through/`.

**Proof.** Give a fixture module three exports that all forward to another module. Require flags on all three functions and the module. A function supplying a required default must stay unflagged.

**Exceptions.** If later changes in a stack will add callers, grant the single-caller module a line exception with an expiry (M38).

<a id="eng-m4"></a>

### M4. Deepening pass on every change

**ENG-M4 · Audit.** Match touched modules and recurring edits to caller decisions before and after the reshape. Flag an extra layer that spreads the same rule and verify preserved behavior under M26. Leave a cohesive module alone when no simpler interface emerges.

**Kind and level.** Agent skill, L5. M2, M3 and M19 identify candidates.

**Purpose.** Remove unnecessary layers and duplication in the modules the change touches.

**Trigger.** Once tests pass on a source change, the harness runs the skill before requesting review.

1. Read the diff and `tools/arch report --changed`. Apply the deletion, caller and copy tests from Reference B to each touched module.
2. Check where the complexity goes if you delete the module. If it disappears, the module only forwarded calls. If callers inherit it, keep the module.
3. Never merge modules that own different state. Before merging, classify every shared dependency and follow the table below.
4. Start with at most three reshapes per change. Send non-trivial reshapes through Design it twice (M28) before editing code.
5. Pin each reshape with interface tests (M26). Replace old tests at the new interface and commit reshapes separately from feature work.
6. Compare what callers must know before and after each reshape. Revert unless the reshape removes a caller obligation or reduces duplication. Use export, clone or line counts as supporting evidence.

| Shared dependency | When to merge |
| --- | --- |
| In-process | Merge only when ownership agrees and callers need less knowledge. Test through the new interface. |
| Local stand-in | Require a stand-in that runs in the suite. If none exists, stop and report. |
| Remote but owned or true external | Require a registered port and its test adapter. If either is missing, defer the merge and send the candidate to M10. |

In the change, include a table with one row per candidate. Show the test that found it, the action taken and the counts of exports, clones and lines before and after. In the reply, name the command that proved behavior unchanged.

**Where it lives.** `.agents/skills/deepen/SKILL.md`. A harness or CI hook starts the skill.

**Proof.** Run the skill on a change from `architecture/review-evals/` seeded with a known wrapper and clone. It must identify both (M40). Leave a similar-looking wrapper that validates units in place.

**Exceptions.** Follow the stop rules in Reference B to avoid merging too much into one module. “No change needed” is valid. A human may apply `skip-deepen` with a reason.

## Theme B. Seams, adapters and dependency direction

<a id="eng-m5"></a>

### M5. Boundary map with direction and cycle check

**ENG-M5 · Audit.** Resolve source, generated, build and alias edges against intended layer direction. Cite a concrete forbidden path or cycle and its enforcement mode. Preserve permitted shared dependencies. Mark unresolved dynamic edges separately.

**Kind and level.** CI check, L3, over an L1 boundary map. Where the build supports separate units with declared dependencies, declare the same edges there for L1 enforcement.

**Purpose.** Reject dependencies that point in the wrong direction or form cycles.

**Trigger.** A diff changes a reference or edits `architecture/boundaries`, a protected path (M35).

1. In `architecture/boundaries`, list each zone, its folder, its layers and allowed layer-to-layer edges. Give tests and generated files their own layer entries.
2. Run `tools/arch graph`. Include type-only references. Map each file by path to its zone, layer and module. Fail on unmapped files.
3. Reject every reference whose layer pair the map does not allow.
4. Collapse the graph to modules. Find all groups of modules that form cycles. If any exist, fail and print the shortest loop.

| Source | Suggested default destinations |
| --- | --- |
| Generated root | Features, adapters, platform |
| Features | Platform modules, ports, shared declarations |
| Ports | Shared declarations |
| Adapters | Ports, platform modules, shared declarations |
| Platform | Platform only |
| Shared declarations | None |

```text
dependency-direction: <file A> (layer <X>) references <file B> (layer <Y>).
architecture/boundaries does not allow <X> to use <Y>.
Move shared infrastructure down a layer. Keep each business decision with its owner. Register local callbacks at startup. Use a port only for an eligible dependency (M7).
If both need the same logic, move that logic down to <lower layer>.
Do not edit architecture/boundaries in this change.
```

```text
dependency-cycle: <module 1> -> <module 2> -> <module 1>.
The reference <file> -> <file> closes the loop.
Move the shared part into a module both can use, or merge the two modules.
```

**Where it lives.** `tools/arch/checks/direction/`.

**Proof.** Require two fixtures to fail independently. In one, a platform file references a feature. In the other, two modules reference each other. Accept two features depending on the same shared declaration and a port using a shared identifier type. Reject a port importing a feature.

**Exceptions.** Baseline existing violations (M31).

<a id="eng-m6"></a>

### M6. Platform never references the application

**ENG-M6 · Audit.** Trace platform dependencies and product switches to callers. Compare with an isolated build and test record missing the application. Flag reliance on product code. Keep an application supplying data through the public contract. A common word alone proves no dependency.

**Kind and level.** Structure rule, L1, with an L3 backstop.

**Purpose.** Keep the platform usable by every feature. It must build and pass its tests without the application.

**Trigger.** Every CI run and every diff under `platform/`.

1. Separate top-level `platform/` from application code in `src/`. The platform learns about features only through values the generated root passes at startup (M12). Test with `platform/fixtures/app/`. Never use a real feature.
2. **Graph check.** Reject every reference from `platform/` to `src/`, including test files and type-only references.
3. **Absent-application build.** Copy only `platform/` into an empty workspace. Fail if that copy fails to build or any platform test fails.
4. **Name check.** Collect folder names under every `features/` folder. Fail if any appears in platform source.

```text
platform-references-application: <platform file> references <application file>.
The platform must work for any application. It cannot know about <feature>.
Declare what the platform needs as a reserved-file contract in platform/contracts/.
Let <feature> provide it in a reserved file. The generated root will pass it in.
This rule takes no line exceptions.
```

**Where it lives.** `tools/arch/checks/platform-alone/`.

**Proof.** Reference a feature from platform code. Both the graph check and isolated build must fail. Branch on a feature name inside the platform and require the name check to fail. A platform test using only its own fixture must still run.

**Exceptions.** Feature names can match common words. Start the name check in observe mode and keep an ignore list.

The graph check and isolated build allow no line exceptions. To change what they permit, submit a platform design change to the boundary map through M38.

<a id="eng-m7"></a>

### M7. Two-adapter rule for ports

**ENG-M7 · Audit.** Reconcile declared ports with injected dependencies, actual callers and adapter wiring. Identify unused abstractions or a second adapter that never runs. Count a contract-tested fake or approved external extension. Keep a direct call where no substitution is needed.

**Kind and level.** Lint rule, L3.

**Purpose.** Require two working implementations before introducing a port. A production adapter and a test adapter count as two.

**Trigger.** Changes to a port, its adapters, their wiring or the port registry, including deletions.

1. Record each port's name, declaring module, dependency category (see “How to test each dependency”) and adapter paths in `architecture/ports`.
2. Register each exported abstraction that represents a port. A callback signature or data type alone does not define a port.
3. Reject ports for in-process and local stand-in dependencies. Test in-process code directly through its interface. For a dependency with a local stand-in, use the stand-in in tests. Use ports for remote dependencies. M25 also permits ports for controlled clocks and random sources.
4. Count only registered adapters that exist. Fail if a port has fewer than two.
5. Reject any adapter that neither the generated root nor a test wires up.

```text
hypothetical-seam: port <port> has one adapter, <adapter>.
A seam is real only when something varies across it.
For a required remote port, add a second adapter and verify both against the contract suite.
For local work, remove the unnecessary port. See M7 for approved extension points.
```

**Where it lives.** `lint/rules/two-adapters/`.

**Proof.** Require separate failures for a registered port with one adapter and a port registered as in-process. Accept a wired production adapter and an in-memory adapter passing the same contract.

**Exceptions.** With human approval, mark an outside plug-in extension point with one built-in adapter as `external-extension: true` in `architecture/ports`.

In languages with implicit interfaces, the lint sees only registered ports. Use M10 to find missing registrations.

<a id="eng-m8"></a>

### M8. Pure core cannot reach I/O

**ENG-M8 · Audit.** Trace decision paths through helpers, initialization and callbacks to clocks, random sources, mutable globals and I/O. Flag undeclared effects. Accept values passed in by a shell even without a core folder. Name any approved instrumentation.

**Kind and level.** Lint rule, L3, on an L1 folder convention. Where possible, enforce at L1 by compiling `core/` without effect libraries.

**Purpose.** Keep decisions in `core/` and effects in a thin shell. Test decisions directly by passing inputs and checking returned values without doubles.

**Trigger.** Recheck core files when they or their dependencies change. Follow reverse references from changed files to find the core files that depend on them. Recheck all affected paths when the effects list changes.

1. In `architecture/boundaries`, list packages and platform modules under `effects` if they perform I/O, read the clock, draw random values or hold global state.
2. Follow direct and indirect references from each `core/` file. Fail and print the path if it reaches an adapter or an `effects` entry.
3. Reject references from `core/` to files elsewhere in the same module.
4. Fail if a `core/` file declares a variable outside any function and later changes it.

```text
pure-core: <core file> reaches <effect> through <path>.
Pass inputs to core/ and return the decision to the caller that performs I/O.
Have the caller in <module>/internal/ fetch the value and pass it in as a parameter.
Return the decision as a value and let the caller perform the effect.
```

**Where it lives.** `lint/rules/pure-core/`.

**Proof.** Have a fixture in `core/` read the clock through a helper two references away. Require failure with the full path. Passing a timestamp from the shell must preserve a deterministic result.

**Exceptions.** Small modules may omit `core/`. The rule applies only where the folder exists. With human approval, list logging and tracing under `permitted-in-core` in `architecture/boundaries`.

<a id="eng-m9"></a>

### M9. Parse at the boundary into domain types

**ENG-M9 · Audit.** Map request, storage, queue and vendor inputs to their first domain use. Follow malformed and well-formed values through parsing and casts. Flag unchecked aliases or vendor types crossing the boundary. Accept a validated dynamic representation with equivalent rejection evidence.

**Kind and level.** Type-level rule, L2, with an L3 lint. In languages without static types, pair the lint with an L4 boundary test.

**Purpose.** Treat outside data as untrusted until an adapter parses it once. Give distinct meanings distinct types and keep transport, storage and vendor types out of feature interfaces.

**Trigger.** Check types on every build. Recheck the public declarations and the types they reference even if the names and parameter counts in `surface.lock` did not change.

1. Declare a distinct type for each identifier and validated value in its owning zone. Move only declarations used by multiple zones into `src/shared/` (M14).
2. Allow only an adapter's parse function to construct these values. Adapters must return domain types and never raw payloads.
3. Fail the build when a caller supplies raw text or a number where a domain type is required.
4. Use `surface.lock` to find the feature's exports. Inspect their declarations in the entry point. Reject any public type from a transport, storage or vendor package.
5. Register every way to disable checking as a restricted API (M20), including unchecked conversions, untyped values and checker-suppression directives.

The build reports its own type error for raw values. The lint identifies the exposed type and the dependency it creates.

```text
transport-type-in-surface: <module> exports <name>, which exposes <vendor type>.
Callers of <module> would then depend on <vendor package>.
Parse <vendor type> into <domain type> inside <adapter folder> and export the domain type.
```

**Where it lives.** Parsers in `src/<zone>/adapters/<system>/`. Lint in `lint/rules/transport-type-in-surface/`.

**Proof.** Pass raw text to a function requiring an order identifier. The build must fail. Export a feature function returning a vendor response type. The lint must fail. Accept a parsed, validated identifier. In an untyped project check that malformed input fails before the write.

**Exceptions.**

- Collections of plain values need no wrappers if they carry no domain meaning.
- For costly wrappers in hot paths or tiny scripts, use a line exception (M38).
- If the language requires types and constructors together, put them in a domain folder inside each zone instead of `src/shared/`.

<a id="eng-m10"></a>

### M10. Seam and boundary audit

**ENG-M10 · Audit.** Compare ownership, dependencies and tests across feature boundaries. Use co-changes to find callers forced to coordinate on hidden state. Retain a schema and parser that legitimately evolve together. Rank demonstrated coupling separately from uncertain correlations.

**Kind and level.** Agent skill, L5. M5, M7 and M9 enforce the cases that rules can detect.

**Purpose.** Rank seam problems in one area. Seam placement determines where tests attach. Check hidden and mutable state as well as the forwarding layers M3 detects.

**Trigger.** Run weekly, on request before a large feature, or when a boundary baseline (M31) has gone four weeks without shrinking (suggested).

Report findings only. Leave the code unchanged.

1. Read the boundary map, ports registry, baselines and module graph. Classify each dependency crossing a seam (see “How to test each dependency”). Look for fake, missing, leaky and misplaced seams.
2. Count how many layers a reader must trace to answer a question about the code. Identify layers to collapse, including wrappers with one caller, adapters without a second implementation and pass-through methods.
3. Look for ways to narrow the scope of state. Prefer a return value to mutation, a local to a field, a field to module state and module state to a global.
4. Flag synchronized copies that callers could derive from the source. Check that the boundary states each invariant once so consumers need no repeated checks.
5. Ask a new reader “Where does this value come from?” and “What can change it?” If they cannot answer both in **under 30 seconds**, recommend removing layers or reducing state.

Rank findings in a table with columns for fault type, evidence, affected callers, target shape and the enforcement level that would preserve it. Cite a path, graph edge or command output for each finding.

List the three findings to fix first. For each, specify which behaviors to pin with tests before editing.

**Where it lives.** `.agents/skills/seam-audit/SKILL.md` (draft in Reference B). Save reports in `artifacts/seam-audits/`.

**Proof.** Seed one fixture area with a single-adapter port and an exported function that returns a vendor type. The audit must list both. A schema and its matching parser changing together must not count as evidence of poor separation.

**Exceptions.** A schema and its parser may legitimately change together. Drop findings without proof. A human decides which findings become work.

## Theme C. Feature and folder structure

<a id="eng-m11"></a>

### M11. One folder per feature with fixed layout

**ENG-M11 · Audit.** Map every feature in scope to one owning folder per execution zone. Start from commands, screens, routes and jobs so missing folders remain visible. Record the entry point, folder or absence, and test. Trace callers around the owner. Flag scattered decisions and catch-all implementations. Accept a dedicated package. Check adopted naming rules separately.

**Purpose.** Give the next change one obvious home. A package directory or a dedicated service directory can serve as the feature folder.

M11 keeps each business decision in one owning feature folder. Share that rule through its public interface via an approved cross-feature dependency (M13). Confine a vendor library to its registered module (M21).

**When the fixed layout applies.** Check for one owning folder in every project. Enforce the scaffold and naming rules below only where the team has adopted them.

**Kind and level.** L1 structure rule with an L3 CI layout check.

**Trigger.** File or folder additions, deletions, moves or renames under `src/`.

1. Treat each folder directly under `features/` as one feature. Reject source files directly under `features/` and features nested inside features.
2. Require `module.manifest`, the entry point, `surface.lock`, an interface test and reserved files (M12). Allow `core/` and `internal/`. Require `example` where M29 applies. Reject unknown names.
3. Record the feature's purpose in one sentence in `module.manifest`. Include its layer, owner, export budget and legacy flag.
4. Reject folders under `src/` or `platform/` whose names appear on the grab-bag list. Suggested entries include `utils`, `helpers`, `common`, `misc` and `lib`.

**Exceptions.** Baseline existing grab-bag folders (M31). Shared infrastructure belongs in a named platform module.

```text
feature-layout: <path> does not fit the feature layout.
Include the manifest, entry point, surface.lock, interface test, applicable reserved files and any required caller example.
Run "tools/arch new feature <name>" to create a correct folder, then move your code into it.
```

```text
grab-bag-folder: this change adds <path>. Folders named <name> have no owner and collect unrelated code.
Keep business rules in their owning feature. Move only shared infrastructure into a named platform module.
```

**Where it lives.** `src/<zone>/features/<feature>/`. Check in `tools/arch/checks/layout/`. Scaffold in `tools/arch/new/`.

**Proof.** Move one decision outside its feature folder. Confirm a caller trace exposes the move even when the scaffold still passes. Accept a cohesive package under another name. Where the scaffold is required, also reject a missing manifest or new catch-all folder and accept the scaffold output.

<a id="eng-m12"></a>

### M12. Reserved-file discovery, no shared inventories

**ENG-M12 · Audit.** Reconcile feature contributions with startup discovery and generated roots. Look for lost or duplicate registrations, ambiguous order and unrelated additions contending on a shared list. Keep deterministic package discovery or a generated inventory with verified inputs.

**Purpose.** Register contributions in the feature folder so parallel changes can add features without editing a shared list.

**Kind and level.** L1 structure rule with L3 checks for hand-written inventories and generated file drift.

**Trigger.** Reserved file additions or renames, shared root edits and every CI run.

1. Map each reserved filename in `architecture/reserved-files` to a contribution kind, such as a command, screen, scheduled job or settings section.
2. Define one typed contract per kind in `platform/contracts/`. Each reserved file must supply a value of that type.
3. Scan all feature folders and list every reserved file in `root.generated`.
4. At startup, the generated root passes the list to the platform. Never edit `root.generated` by hand. CI regenerates it and rejects drift (M18).
5. Reject hand-written files that reference entry points of three or more features (suggested threshold). Exempt tests that exercise multiple features.
6. Reject changes that both add a feature folder and edit a shared root listed in `architecture/boundaries`. Only human owners edit global settings in shared roots.
7. Reject conditions in shared roots or the platform that compare against feature names (M6 step 4).
8. Where types cannot enforce contracts, load each reserved file in a test and validate its value.
9. For each feature change, report the fraction of changed files that fall within one feature folder. Keep this measure in observe mode.

**Ordering.** For a global order such as menu position, put an order key in the reserved file. Define a stable tie-breaker or reject ties. Reject unknown contribution kinds and duplicate identities before startup.

```text
shared-inventory: this change adds feature <name> and also edits <shared root>.
Features are discovered from reserved files. No shared list needs an edit.
Declare the contribution in <feature folder>/<reserved file>, then run "tools/arch generate root".
If no reserved file fits this kind of contribution, stop.
A new kind is a platform change and needs its own design record.
```

**Where it lives.** `architecture/reserved-files`. Contracts in `platform/contracts/`. Generator in `tools/arch/generate/root/`. Rule in `lint/rules/no-shared-inventory/`. Output at `src/<zone>/root.generated`.

**Proof.** The inventory check must reject a fixture that registers a feature in a hand-written list. Then add a feature using only reserved files and test that the platform loads it. Check that two independent additions load exactly once in a defined order. Reject an unknown kind.

<a id="eng-m13"></a>

### M13. Cross-feature imports, default deny

**ENG-M13 · Audit.** Resolve edges between feature owners including aliases and re-exports. Trace each to its permitted direction and public interface. Flag an indirect private import or unapproved edge under the local contract. Keep explicit, bounded dependencies through public APIs.

**Purpose.** Keep features independent within each execution zone (M14). Deny cross-feature references by default.

**Kind and level.** L3 lint. For L1, make each feature private where build units support visibility controls.

**Trigger.** Reference changes inside a feature folder.

1. Reject references from any file in feature A to any file in feature B unless `architecture/boundaries` lists the pair.
2. For an extension, get human owner approval. Add the pair and a one-sentence reason to `architecture/boundaries` in a separate change.
3. Even with approval, A may reference only B's entry point (M1). Baseline existing references (M31).
4. Nightly, count each feature's dependents and report features with more than three (suggested threshold).

```text
cross-feature: <file in A> references feature <B>.
Use the public entry point of <B> only after the owner approves this dependency in a separate change.
For shared infrastructure, use a named platform module.
If <A> must react to <B>, declare the event in a reserved file and let the platform deliver it.
Do not add the pair to architecture/boundaries in this change.
```

**Where it lives.** Pairs in `architecture/boundaries`. Rule in `lint/rules/cross-feature/`.

**Proof.** The lint must reject a fixture where A references B's entry point without a listed pair. Allow the registered direction through the public API and reject the reverse direction.

<a id="eng-m14"></a>

### M14. Execution zones in top-level folders

**ENG-M14 · Audit.** Derive zones from build targets, processes, privilege and latency requirements. Check imports and exchanges in both directions. Flag a bypass of the agreed boundary. Keep shared declarations or authorized pure helpers. A type reference alone cannot establish runtime delay.

**Purpose.** Separate code that runs in different processes, on different machines, at different privilege levels or under different latency budgets. Keep heavy computation and I/O out of the zone that renders the interface.

**Kind and level.** L1 structure rule with an L3 graph check. Use separate build units per zone where supported.

**Trigger.** Any reference change or new file in a shared declarations folder.

1. Give each execution zone its own top-level folder.
2. List each zone and folder in `architecture/boundaries`.
3. Reject all references between zones, including type-only references. Baseline existing references (M31).
4. Route communication through one contract file per zone pair in `src/shared/` or `platform/contracts/`.
5. Within those two folders, reject references to files outside them.
6. Allow only declarations of types, constants, schemas and message shapes. Reject functions with logic.
7. Report declarations that only one zone references. Move them into that zone.

**Exceptions.** Zones share only the declarations in step 6 by default. With human approval, a team may allow pure helpers such as validators in `src/shared/pure/` if every file passes M8.

```text
cross-zone: <file in zone A> references <file in zone B>.
<zone A> and <zone B> run in different environments. Code from one cannot run in the other.
Declare the message both sides exchange in src/shared/<contract file>.
Send it through the platform's channel between zones.
```

```text
logic-in-shared: <file> under shared declarations contains the function <name>.
Shared folders hold declarations only. Move <name> into the zone that calls it.
```

**Where it lives.** `src/<zone>/`, `platform/<zone>/`, `src/shared/`, `platform/contracts/`. Check in `tools/arch/checks/zones/`.

**Proof.** Test a type-only reference across zones and a function body in `src/shared/` separately. Both must fail. Accept both zones importing the same shared declaration.

<a id="eng-m15"></a>

### M15. Constraint suffix in file names

**ENG-M15 · Audit.** Identify constrained execution paths from real callers, including files without the suffix. Follow indirect calls and callbacks to blocking or nondeterministic operations. Keep an equivalent compiler restriction or verified handoff to an unconstrained worker.

**Purpose.** Use a suffix when the code alone cannot tell readers that a file must never block, must be deterministic or runs before startup completes.

**Kind and level.** L1 file layout makes a constraint visible. Only the required L3 lint in this example rejects a prohibited call.

**Trigger.** Recheck files with registered suffixes whenever their code, a transitive dependency or a constraint changes. Use the dependency graph to find affected callers.

1. Map each suffix in `architecture/constraints` to banned references and the code that requires the constraint. Reject unregistered suffixes.
2. Follow direct and indirect references from each suffixed file. Fail if any path reaches a banned reference. Report unknown packages in observe mode.
3. When code requires a constraint, reject any file it references that lacks the matching suffix.

**Exceptions.** Use a line exception (M38) for a call proven safe.

```text
constraint-suffix: <file> is named <suffix>, which means "<constraint in plain words>".
It reaches <banned reference> through <path>.
Move that work to a file without the suffix and pass its result in.
```

**Where it lives.** `architecture/constraints`. Rule in `lint/rules/constraint-suffix/`.

**Proof.** Give a fixture file a “must not block” suffix and a blocking call two references away. The lint must fail and print the path. Accept the corresponding path after the blocking work moves behind an asynchronous handoff.

## Theme D. Ownership and single sources of truth

<a id="eng-m16"></a>

### M16. One writer per durable value

**ENG-M16 · Audit.** Reconcile stored values and long-lived state with writes from handlers, workers, imports, migrations and repair jobs. Find decisions made outside the owner. Distinguish several callers of one writer from competing writers. Inspect scoped migration authority.

**Purpose.** Give one module exclusive write access to each value that outlives a call, including stored records, files, caches, settings and long-lived in-memory state.

**Kind and level.** L1 structure rule. Keep the write handle in the owner's `internal/` so M1 blocks outside access. An L3 lint checks for writes that bypass the handle.

**Trigger.** Declarations of or writes to stores, tables, cache namespaces, file paths or module-level variables.

1. Register each durable value in `architecture/state-owners` with its handle, kind, owner module and permitted direct readers. Reject duplicate handles.
2. Export named reads and commands from the owner's entry point. Never export the raw handle.
3. Reject literal storage names outside the owner, including table names, key prefixes, file paths and topic names.
4. Reject new mutable module-level variables outside registered owners.
5. When `tools/arch graph` resolves a write to a registered handle, reject calls from non-owners.

**Exceptions.** For approved migrations and admin repairs, identify the temporary writer, exact values and permitted period. A `migrations/` folder alone confers no rights. Check that normal writes cannot race the repair. List reporting code as an allowed reader for each value it reads.

The lint can miss derived copies. Inspect aliases, raw queries and bulk imports in M30 before concluding there is a single writer.

```text
second-writer: <file> writes <state handle>. The owner of <state handle> is <owner module>.
A value with two writers has no single place to check or fix.
Call the command <owner entry point>.<command> instead.
If no command fits, add one to <owner module> in this change.
```

**Where it lives.** `architecture/state-owners`. Rule in `lint/rules/one-writer/`. Write handles in each owner's `internal/`.

**Proof.** The lint must reject a second module that uses a registered table name as a literal. Replay the lint on a past commit where two modules wrote the same value. Accept two clients writing via the same owner. Test a write through an alias separately.

<a id="eng-m17"></a>

### M17. Closed state variants

**ENG-M17 · Audit.** Map state constructors, persisted variants and transitions to handlers. Find a constructible contradiction or silently ignored variant. Preserve independent flags and checked transition tables that reject invalid combinations even without static types.

**Purpose.** Represent only valid states. Define one closed type in the module's `core/` with named variants that carry only the data valid in each state.

**Kind and level.** L2 type check and L3 lint. Without static types, use an L4 table test in place of the type check.

**Trigger.** Check variants on every build. Run the lint when a change adds a field to a state record.

1. Configure the type checker to fail the build on any unhandled variant.
2. Without static types, test every state and event pair. Fail on any unhandled pair.
3. Reject catch-all branches over state types. They hide missing cases when variants change.
4. Flag a second boolean or optional field with a status-like name in a record. Keep the names in a configurable list. Suggested names include `loading`, `error`, `done`, `active` and `pending`.
5. Start the field-name check in observe mode because names can mislead. In enforce mode, a match fails lint.

**Exceptions.** For independent flags, choose names outside the status list or use a line exception (M38).

```text
paired-flags: <record> now has the flags <a> and <b>.
Two flags allow four combinations, and some of them cannot happen.
Replace them with one state type that lists only the valid states.
See <nearest state type in the module> for the shape.
```

**Where it lives.** State types in each module's `core/`. Rules in `lint/rules/paired-flags/` and `lint/rules/no-catch-all/`.

**Proof.** Add an unhandled variant to one fixture and a second status flag to another. The build must fail on the first and the enforced lint on the second. Allow two independent options that can legitimately be true together.

<a id="eng-m18"></a>

### M18. Generated artifacts with drift check

**ENG-M18 · Audit.** Reconcile generated outputs with source inputs, tool versions and build consumers. Inspect regeneration comparisons for stale, missing, extra and hand-edited files. Accept deterministic generation during the build with no checked-in copy when consumers use that output.

**Purpose.** Generate every repeated fact from one source. Edit the source and commit it with the regenerated artifact.

**Kind and level.** L1 single-source design with an L3 CI check.

**Trigger.** Every CI run and, when a source or artifact changes, before commit.

1. List each artifact's path, source and generator command in `architecture/generated`.
2. Run each command in CI with output directed to a scratch folder.
3. Fail on any difference from the committed file. If timestamps or unstable ordering cause drift, fix the generator. Never exempt the file.
4. Begin each generated file with a one-line header naming its source.
5. Reject edits to a generated file without a source change.
6. Report hand-written lists in different files that share at least five members and at least 80% of their content. Both thresholds are suggestions. This report never blocks.

```text
generated-drift: <artifact> differs from what <command> produces from <source>.
<artifact> is generated. Edit <source>, run "<command>", and commit both.
```

**Where it lives.** `architecture/generated`. Check in `tools/arch/checks/drift/`. Generators in `tools/arch/generate/`.

**Proof.** Hand-edit a generated fixture. Separately, change a source without regenerating its artifact. The check must fail in both cases. The unchanged source and matching output must pass on a clean build.

<a id="eng-m19"></a>

### M19. Duplicate-block ratchet

**ENG-M19 · Audit.** Compare repeated decisions and renamed blocks across modules with their base and repair history. Flag a new copy even when another disappears. Keep generated repetition and independently evolving rules that happen to look alike.

**Purpose.** Keep shared logic in its owning module (M11, M16). Use the clone check to catch copied workarounds even when variable names change.

**Kind and level.** L3 CI check.

**Trigger.** Additions to source files. Rank all clone groups nightly.

1. Remove whitespace and comments. Replace names and literal values with placeholders.
2. Index every 50-token window on the base branch. This suggested size limits false matches on boilerplate, test setup and data tables.
3. Compare windows affected by additions against the rest of the candidate, including other new blocks. Use the base index to identify inherited matches and verify moves.
4. Group adjacent matches into blocks. Review false matches from normalization before enforcement.
5. Fail on a match in another module. Warn on a match in the same module.
6. Print the number of existing copies.
7. Baseline existing clone groups. Allow them to shrink and prevent growth.

**Exceptions.** Exclude generated files. Initially check tests in observe mode. Use a line exception (M38) for a justified copy.

```text
duplicate-block: lines <a>-<b> of <file> repeat lines <c>-<d> of <other file>.
This would be copy number <k> of this block.
Do not copy it. Move the block into <owner module> and call it from both places.
For a business decision, identify or create its owning feature. For infrastructure, use a named platform module.
Migrate all <k> copies through approved interfaces and delete the duplicates in this change.
```

**Where it lives.** Check in `tools/arch/checks/clones/`. Baseline in `architecture/baselines/duplicate-block`.

**Proof.** Copy 60 tokens between fixture modules and rename the variables. CI must fail. Replay a past change that copied one workaround into many places. Include two new copies in a single patch. A verified move with no extra copy must pass.

## Theme E. Restricted APIs and the platform

<a id="eng-m20"></a>

### M20. Restricted API registry

**ENG-M20 · Audit.** Match known misuses and restricted operations to actual call sites, including aliases and indirect access. Check the permitted replacement handles the same task. Keep native visibility that prevents the misuse. A registry with a missing replacement leaves callers stranded.

**Purpose.** Confine APIs that require special care to approved platform folders. Name the supported replacement in each lint error.

**Kind and level.** L3 lint. Move to L1 when the build can prevent application code from referencing the API.

**Trigger.** References to registered APIs outside allowed folders and edits to the registry.

1. In `architecture/restricted-apis`, record each API name pattern, allowed folders, replacement, one-sentence reason and two past misuses.
2. Resolve each changed reference through `tools/arch graph` to distinguish unrelated functions with the same name. Reject references to restricted APIs outside their allowed folders.
3. Reject registry changes unless the replacement exists, is exported and has an interface test and an example (M29).
4. Reject entries with fewer than two recorded misuses unless a human marks the entry preventive.
5. Baseline existing uses (M31). A proven need outside the platform requires a line exception (M38).
6. Once no uses remain outside allowed folders, configure the build to block all references to the API from `src/`.

```text
restricted-api: <file> uses <API>. <API> is allowed only in <allowed folders>.
Reason: <one-sentence reason>.
Use <replacement> from <replacement entry point> instead. See <example file> for correct use.
If <replacement> cannot do what you need, extend it in the platform in a separate change.
```

**Where it lives.** `architecture/restricted-apis`. Rule in `lint/rules/restricted-api/`. Replacements in `platform/<zone>/primitives/`.

**Proof.** Run the lint on a fixture copied from a past misuse. It must fail and name the replacement. Registry validation must reject a nonexistent replacement. A local function with the same spelling and a different resolved target must pass.

<a id="eng-m21"></a>

### M21. One adapter and one provider per external capability

**ENG-M21 · Audit.** Trace each external capability through client creation, package manifests, runtime selection and returned types. Flag ungoverned competing paths or leaking vendor types. Keep a contract-tested replacement during a bounded migration and distinguish unrelated capabilities.

**Purpose.** Give each capability one provider. Keep vendor types behind one adapter per external system so a provider change stays in one folder.

**Kind and level.** L1 structure rule where the build can restrict a package to one build unit. Otherwise use an L3 lint and a CI dependency check.

**Trigger.** External package references or changes to declared dependencies.

1. In `architecture/capabilities`, list each external package, its capability, adapter folder and approver. List build-only and test-only tools separately without adapters.
2. Reject package references outside the registered adapter folder.
3. With human approval, mark the standard library or an application-wide third-party framework `everywhere`.
4. Compare dependencies with the base branch. Before adding a package, the human owner must register any new provider in a separate guard change. Registration alone never installs a package.
5. Reject a second provider for an existing capability. To run both during a migration, get owner approval and mark the old provider legacy (M32). Allow both only until the marker expires.
6. When removing a dependency, delete its adapter folder in the same change. Confirm no references remain.
7. Retire the registry row in a separate owner-approved guard change. Keep the migration open until both changes land.
8. Use domain terms at the adapter entry point (M9). For a local library, the registered folder isolates the vendor import without adding a port (M7). Implement a port for the M7 categories *remote but owned* and *true external*.

```text
second-provider: this change adds the dependency <package> for <capability>.
<existing package> already provides <capability> through <adapter folder>.
Use <adapter entry point>. If it lacks what you need, extend that adapter.
Replacing <existing package> is a migration: mark it legacy with an expiry (M32) and get owner approval.
```

```text
external-reference: <file> references <package> directly.
<package> is wrapped by <adapter folder>. Reference <adapter entry point> instead.
```

**Where it lives.** `architecture/capabilities`. Adapters in `src/<zone>/adapters/<system>/`. Rule in `lint/rules/external-reference/`. Gate in `tools/arch/checks/dependencies/`.

**Proof.** Reference a wrapped package from a feature in one fixture. Add a second package for a registered capability in another. Both must fail. Keep the approved adapter working and test an authorized temporary replacement under M32.

<a id="eng-m22"></a>

### M22. No workarounds or justifying comments

**ENG-M22 · Audit.** Trace waits, retries, suppressed failures and comments prescribing call order to the underlying state. Flag timing guesses or copied constants that hide missing coordination. Keep bounded backoff for a demonstrated transient fault and necessary external-contract notes under local policy.

**Purpose.** Fix ordering problems by waiting for a readiness event. Express interface requirements such as ordering in types, tests or the example file (M29).

**Kind and level.** L3 lint.

**Trigger.** Inspect new application comments under `src/` and workaround calls in application, shared and platform code.

1. Reject application comments except exception lines (M38), generated-file headers and legal headers. A note about a defect beyond the team's control may stay as an exception line with a link.
2. Register fixed waits, timed polling, blanket retries, swallowed errors and checker-suppression directives in the M20 `workaround` class.
3. Reject uses outside the registered primitive, including other platform files. Keep bounded network retries with backoff in one approved primitive.
4. Emit `constraint-comment` for comments that state rules, such as “do not remove” or “keep in sync with”.
5. Baseline existing cases (M31).

```text
workaround: <file> adds <call>, a fixed wait.
A wait hides an ordering problem and the next agent will copy it.
Find the event that signals readiness and wait on that through <platform primitive>.
If no such event exists, add one in the owning module.
```

```text
constraint-comment: <file> adds a comment that states a rule: "<first words>".
Nothing fails when a comment is ignored.
Encode the rule as a type, a test or a lint, then delete the comment.
```

**Where it lives.** Rules in `lint/rules/no-comments/` and `lint/rules/no-workarounds/`. Workaround class in `architecture/restricted-apis`.

**Proof.** Use a fixture from a past commit that added a wait with a justifying comment. Both rules must fail. Accept an event-driven wait and an approved bounded retry for a transient failure.

## Theme F. Tests attached to interfaces

<a id="eng-m23"></a>

### M23. Tests import only entry points

**ENG-M23 · Audit.** Match public operations to discovered tests, imports and assertions. Check whether changing private steps breaks the contract suite or a missing effect passes it. Keep targeted internal tests that supplement independent interface proof where permitted.

**Purpose.** Test what callers can observe so a module can change its internals without breaking interface tests.

**Kind and level.** Lint rule, L3. Extends M1's import restrictions to tests.

**Trigger.** A new or changed test file or a change to `surface.lock`.

Classify tests by name and location, then check which exports they cover.

- Interface tests sit beside entry points. Allow references to entry points, registered test adapters and test helpers. Reject any reference into `internal/` or `core/`.
- Tests inside `internal/` or `core/` count as internal tests. Track each module's count in a baseline that can only shrink.
- Check every export in `surface.lock`. Resolve uses in discovered interface tests or examples. Fail when neither exercises the export. Text in a comment cannot establish coverage.
- When files move into another module's `internal/`, rewrite their tests to use the new entry point. Remove redundant tests only after demonstrating equivalent coverage.

```text
test-past-interface: <test file> references <internal file>.
A test that knows the internals fails when someone refactors and passes when behavior breaks.
Drive the same behavior through <entry point> and assert on what a caller can observe.
If the behavior cannot be reached through the entry point, the module has the wrong interface.
```

**Where it lives.** `lint/rules/test-past-interface/`.

**Proof.** An interface test that references an internal helper must fail lint. An export missing from both interface tests and the example must also fail. Keep a public behavior test green through a private rewrite and make it fail when the result disappears.

**Exceptions.** Keep internal tests within the existing baseline. They may test how small, swappable parts fit together behind a deep interface or exercise a complex algorithm in `core/`. Prefer giving the algorithm its own module and entry point.

If callers cannot reach the behavior, reconsider the interface. Never expose an internal detail solely for a test.

<a id="eng-m24"></a>

### M24. Adapter contract suite

**ENG-M24 · Audit.** Reconcile each port's wired adapters with per-adapter run records for success, errors, ordering and readback. Flag divergent results or a joint pass that skips production. Report unavailable cases as unknown. Accept separate runs of equivalent shared cases.

**Purpose.** Check that the in-memory adapter used in feature tests behaves like production adapters. Types check only their shape.

**Kind and level.** Test, L4.

**Trigger.** Run the suite when a port, adapter or contract suite changes. Test the in-memory adapter on every change. Require the sandboxed remote run before merge. Run nightly to check for later drift.

1. For each port listed in `architecture/ports`, put one suite in `tests/contract/<port>/`. Have the suite accept an adapter and use only the port's interface.
2. Run identical cases against every registered adapter. Assert caller-visible outcomes, including errors and ordering.
3. Run remote adapters in a sandbox and record the result in the commit stamp. Fail if any required run is missing.
4. To change behavior, keep the old suite active for the old version. If the versions cannot coexist, stop for a migration design.
   - First add the new suite beside the old one in a human-owned guard change. Run the new suite in observe mode against current adapters.
   - Make each suite block only its own version. Add the new version and all its adapters together.
   - Run both suites, then migrate callers.
   - Once the last old caller and adapter are gone, retire the old suite in a separate guard change.

```text
contract-failure: adapter <adapter> fails case "<case>" of port <port>.
Feature tests use the test adapter, so they no longer predict production.
Fix <adapter> to honor the contract.
For a contract change, stage the new suite first. Keep the old suite active for the old version (M24).
```

**Where it lives.** `tests/contract/<port>/` with test adapters beside the suite.

**Proof.** Make the in-memory adapter return a stale value after a write. Only that adapter must fail. Require separate passing records after correction. Omitting an adapter run cannot count as parity.

**Exceptions.** A remote sandbox may be unreliable or unable to reproduce some errors. List skipped cases by adapter with an expiry.

Investigate a failure against the published contract. If the case itself is wrong, correct or retire it in a separate guard change with evidence and human owner approval (M35). Never rerun a failing case just to get a pass.

<a id="eng-m25"></a>

### M25. Test doubles only at declared ports

**ENG-M25 · Audit.** Find replacements through fixtures, patching helpers and injection sites. Compare assumptions with the real boundary and M24 results. Flag a double that can invent behavior undetected. Preserve tests using real dependencies or explicit deterministic inputs.

**Purpose.** Keep tests independent of internal calls. Use only doubles covered by the port's contract suite (M24).

**Kind and level.** Lint rule, L3. Types cannot distinguish a double from a real value.

**Trigger.** A new or changed test file.

1. Record each port's category and test adapter path in `architecture/ports`. List local stand-ins such as an embedded database or in-memory file system alongside the ports.
2. Detect framework replacements, spies and handwritten stand-ins. Exclude registered local stand-ins running in the suite.
3. Substitute only a remote dependency, clock or random source. Use the test adapter registered for that port. Reject ad hoc doubles.
4. Separately reject assertions about the number or order of calls to internal functions.

```text
double-off-port: <test file> replaces <target>, which is not a registered port.
Replacing an internal module pins the test to the implementation.
Use the real <target>. If it needs a remote system, declare a port for that system in architecture/ports.
Then use the registered test adapter.
```

**Where it lives.** `lint/rules/double-off-port/`.

**Proof.** A test that replaces an internal function and asserts its call count must produce two failures. Allow the same scenario using a contract-tested port adapter and an assertion on the result.

**Exceptions.** Register the clock and random source as ports to control them in tests. Baseline existing tests under M31.

<a id="eng-m26"></a>

### M26. Refactor pin from the base branch

**ENG-M26 · Audit.** Identify behavior-preserving changes from diffs as well as labels. Match prior tests, fixtures and discovery settings to the candidate run. Flag editable expectations or disappearing tests. Keep a trusted external comparison covering the same contract. Route intentional differences to design review.

**Purpose.** Verify that a structural change preserves the behavior covered by the previous interface tests and contract suites.

**Kind and level.** The required static check for the source and identity of the pinned tests is L3. Running those tests against the candidate verifies behavior at L4.

**Trigger.** Run on changes marked `kind: refactor` or `kind: deepening`, every change M34 opens and reshape commits M4 adds to feature changes. Check the diff against the label so a relabeled reshape cannot silently skip the pin.

1. Take interface tests and contract suites from the base commit. For M4 reshape commits, use the feature change's last commit before the reshape.
2. Run those tests against the head commit's source. Check that required tests and fixtures were actually discovered. Normalize only fields demonstrated to be irrelevant to the contract.
3. Fail every unexpected behavior change. Editing an assertion cannot turn a regression into a passing refactor.
4. For an intentional behavior change, reclassify the change as a feature and explain each approved difference in M27.
5. If an export change prevents a base test from building, require `kind: reshape` and human review.

```text
refactor-pin: <test> from the base branch fails on this change.
This change is marked <kind>, so behavior must not change.
Expected: <expected>. Got: <actual>.
Restore the behavior. If the change is intended, this is not a refactor:
mark the change "kind: feature" and list the case under approved behavior changes.
```

**Where it lives.** `tools/arch/checks/refactor-pin/`.

**Proof.** Rerun a past refactor that accidentally changed behavior. The affected test must fail. Keep the legitimate private rewrite green. Changing both behavior and the head test must still fail the base comparison.

**Exceptions.** If a test fails because it depends on internals, rewrite it against the interface in an earlier change (M23).

## Theme G. Design decisions before code

<a id="eng-m27"></a>

### M27. Design record gate

**ENG-M27 · Audit.** Derive structural edits from the diff, including renames and bypasses. Match each to prior ownership, caller obligations, alternatives and approved behavior changes. Distinguish a missing adopted gate from inaccessible deliberations. Accept linked decisions and justified mechanical work.

**Purpose.** Before coding, compare who owns state and what callers must know in each design. Record the choice in the change description. Block structural changes from merging without a complete record.

**Kind and level.** CI check, L3. Design judgment stays at L5. The M30 reviewer checks whether the reasoning holds up.

**Trigger.** Treat a diff as structural if it includes any of the following.

- A new `module.manifest`
- A new row in `architecture/ports` or `architecture/state-owners`
- Growth in `surface.lock`
- A new zone, layer or allowed edge in `architecture/boundaries`
- A new exception line (M38)
- Any other edit to a handwritten file under `architecture/`

Also check renamed modules and public paths. Exclude only verified regeneration and tool-produced baseline reductions under M31. A path alone cannot exempt a change.

1. Read the design record block in the change description. Fail if the block is missing or any required field is empty.
2. Check that the record includes all of these fields.
   - Kind, one of `feature`, `refactor`, `deepening`, `reshape` or `mechanical`
   - State owners touched
   - Shapes considered
   - Chosen shape and reason
   - Interface sketch
   - Dependency category for each new port
   - Approved behavior changes
3. Require at least two shapes except for a verified mechanical rename. In every case, check the interface sketch against the `surface.lock` delta. When M28 applies, the reviewer checks all three alternatives in that same record. A passing two-shape gate alone cannot establish that comparison.
4. Save the block in `artifacts/design-records/` so reviewers can search past decisions for candidate rules.

```text
design-record: this change is structural because it <trigger>.
The change description needs a design record with these fields: <missing fields>.
For a verified rename with unchanged export count and parameters, mark the record mechanical.
Otherwise list at least two shapes and explain the choice. Use M28 if needed.
```

**Where it lives.** `tools/arch/checks/design-record/`. Include the record in the repository's change description template.

**Proof.** Add an export without a record. The check must fail. Add a record with just one shape. It must still fail. Accept a complete prior decision and a verified mechanical rename using the applicable fields.

**Exceptions.** A pure rename changes paths and counts as structural. A `kind: mechanical` record can omit the comparison only for a verified mechanical rename. Check the one-to-one mapping, callers, compatibility, behavior, ownership and unchanged export count and parameters.

<a id="eng-m28"></a>

### M28. Design it twice

**ENG-M28 · Audit.** Locate costly interface commitments and compare real alternatives by state ownership, failure semantics and caller effort. Flag cosmetic variations or a choice that ignores its own constraints. Keep a settled design when assumptions still hold. One author can supply distinct options.

**Purpose.** Compare genuinely different interfaces before committing to one. The full exercise below uses three. [Chapter 3](03%20Making%20an%20existing%20codebase%20agent-ready.md#record-the-design-before-merge) explains when the two-design minimum in M27 suffices.

**Kind and level.** Agent skill, L5.

**Trigger.** Compare designs before coding when a decision is hard to reverse or has no precedent. Also compare designs for substantial reshapes, new modules or ports, and additions of more than two exports (suggested). Skip mechanical work with one fixed solution.

1. Use the same brief with a different constraint for each design. Work in sequence or in parallel.
2. Check that at least three distinct designs remain. If fewer remain, report an incomplete comparison.
3. Score the designs against a rubric the designers have not seen. If all propose the same shape, sharpen the constraints and rerun. If the designs have nothing in common, clarify the brief and rerun.
4. Choose one base design to recommend and borrow at most two ideas from the others. Write the caller-view example (M29) before implementation. The owner confirms the choice in the design record.

See the skill draft in Reference B and 3. Making an existing codebase agent-ready for the full procedure.

Report the constraints, one paragraph per design and a score table. Name the chosen base and the ideas you borrowed. List rejected ideas with reasons and include the example file path.

**Where it lives.** `.agents/skills/design-it-twice/SKILL.md`.

**Proof.** Give the skill a brief whose obvious design repeats a known flaw from the repository's history. The reply must name the flaw and the chosen design must avoid it. Include a mechanical task where the skill should skip the comparison.

**Exceptions.** Skip the comparison and extra agent runs for mechanical work with one fixed solution. Avoid repeating a settled comparison.

<a id="eng-m29"></a>

### M29. Executable caller-view example

**ENG-M29 · Audit.** Trace copied usage from documentation, examples and contract tests to the current public interface. Check the build executes it and observes the result. Flag stale calls or missing prerequisites. Keep an executable caller test that already shows the supported path.

**Purpose.** Give agents a working example to copy and let authors try the interface as a caller before implementing it.

**Kind and level.** Test, L4, with an L1 file convention.

**Trigger.** Check entry point changes in every platform module and any module referenced by at least two other modules.

1. Place one `example` file beside the entry point. For new modules, the design-it-twice skill (M28) writes it before implementation.
2. Show the shortest correct use of each main export. Allow only references available to callers (M1). The suggested cap is 40 lines.
3. Have CI build and run the example as a test. Run with test adapters, including when normal use requires a live external system.
4. Point lint messages that suggest a replacement to this file (M20). The example itself serves as documentation. Omit separate prose beside it.

```text
missing-example: <module> is referenced by <n> modules and has no example file.
Agents copy the nearest working use. Give them a correct one.
Add <module>/example showing the shortest correct call of <main exports>.
```

**Where it lives.** `tools/arch/checks/example/`.

**Proof.** Change an export's parameters without updating the example. The example run must fail. Remove the example from a platform fixture module. The check must fail. Accept a documented public call and verify its expected return value.

**Exceptions.** A non-platform module with one caller needs no example.

<a id="eng-m30"></a>

### M30. Architecture review with checklist

**ENG-M30 · Audit.** Reconcile structural triggers and incident history with independent findings and verdicts for each affected revision. Check newly reachable old faults and removed tests. Keep one qualified independent reviewer and separate unchanged defects from regressions.

**Purpose.** Have an agent who did not write the change review structural decisions that automated checks cannot yet judge.

**Kind and level.** Agent skill and review rule, L5. A required gate can block a missing or failing verdict. For each important finding, propose a stronger mechanism that would catch it automatically.

**Trigger.** On every update, the harness starts a reviewer with fresh context. Supply earlier findings and known failures so later rounds can focus on what changed.

1. Read the checklist and review guidance from the base branch (M35). Each item needs an ID, diff trigger, question and instructions for checking it. It must also identify the past changes that prompted it and the mechanism that would retire it.
2. Run only checklist items whose triggers match the diff. Set no quota. The following changes are suggested triggers.
   - A new export, module, port, state handle, dependency or exception
   - An edit to a shared root
   - A deleted test
   - A file moved between modules
   - A growing baseline
3. Always ask these five questions.
   - **Writers.** Does each durable value the change touches still have exactly one writer?
   - **Interface growth.** Which interfaces grew? What more must callers know?
   - **Second ways.** Does the change introduce a second way to do something the codebase already does?
   - **Shared roots.** Did feature work edit a shared root or the platform?
   - **Test survival.** Would new and changed tests survive a rewrite of the internals?
4. Drop findings without evidence. Tag each remaining finding `important`, `nit` or `pre-existing`. Only important findings block.
5. Issue one verdict for the reviewed commit.

| Verdict | When to use it |
| --- | --- |
| `pass` | Required evidence is complete and no important finding remains open. Notes may record nonblocking follow-ups. |
| `fail` | At least one important finding remains open. List what must change. |
| `inconclusive` | No important fault is proved, but required evidence is missing, for example because a check did not run or the diff was unreadable. Never treat this as a pass. |

Add the routing flag “needs a person” to the verdict if a finding requires human judgment, a guard file changed (M35) or three rounds ended without a pass.

A new commit voids the verdict unless it qualifies under “Decide whether an old verdict survives a new patch” in 8. Review, integration and release.

Report the commit hash and which checklist IDs ran or were skipped. Include each tagged finding with its evidence and propose a mechanism for each important finding. Give the verdict and any routing flag. See the skill draft in Reference B.

**Where it lives.** `.agents/skills/arch-review/SKILL.md` and `architecture/checklist`. Put area-specific notes in the corresponding file under `architecture/review-guidance/`.

**Proof.** Run the reviewer on seeded changes in `architecture/review-evals/`. It must find the planted faults and report no findings on the clean set (M40). Include an existing defect made newly reachable and an unchanged one. Only the former should block on that basis.

**Exceptions.** An authorized person may override a verdict only under the project's policy. Preserve the original decision. An override cannot supply required independent verification or waive guard ownership. Turn each override into an evaluation case. If the reviewer raises too many style issues, improve its guidance before adding a second reviewer.

## Theme H. Keeping architecture from decaying

<a id="eng-m31"></a>

### M31. Rule lifecycle: mode and baseline

**ENG-M31 · Audit.** Compare active modes, trusted baselines and actual findings by rule and occurrence across revisions. Check a verified move, a copy and a replacement despite a falling total. Preserve justified legacy cases and empty baselines. Observation alone cannot establish a block.

**Purpose.** Block new violations while the team clears existing ones. Every L3 rule can use this baseline.

**Kind and level.** CI check, L3.

**Trigger.** Run on every CI build. Update baselines after each merge to main.

1. Record each rule's ID, mode (`off`, `observe` or `enforce`), owner and mode start date in `architecture/rules`. Default to observe. In a new codebase, enforce day-one rules with empty baselines (see 5. Engineering constraints).
2. In observe mode, log violations to `artifacts/observe/<rule>` without blocking changes. Before switching to enforce mode, the owner reviews the log. The suggested threshold is at most 1 false flag in 20.
3. In enforce mode, match each violation against `architecture/baselines/<rule>` by file and normalized content fingerprint. Treat a rename as a candidate match. Verify that the same violation moved without changing scope, then consume its baseline occurrence once. A surviving original plus a copy needs two occurrences. A move into a newly restricted zone needs fresh evaluation. Fail on any unmatched violation, even if the total count fell.
4. After each merge, run the baseline tool to drop resolved cases and open a change. Only verified reductions produced by the check's own tool follow normal merge rules (M35). Compare occurrences, including multiplicity, against the current base.
5. Treat any new entry or count increase as a guard change. Fail it unless a human owner used the baseline tool.
6. Report each baseline's size and trend weekly.

**Message.**
```text
ratchet: this change adds a new case of <rule> at <file>.
<count> older cases remain in the baseline, but the count may only go down.
<the rule's own message>
```

**Where it lives.** `architecture/rules`, `architecture/baselines/` and `tools/arch/ratchet/`.

**Proof.** With three cases in the baseline, introduce a fourth violation. CI must fail. In a separate change, remove one of the three. After merge, the baseline must contain two. Accept a verified move. Reject a copy even if two other violations disappear. If a file had one violation, it cannot claim that same baseline entry for two identical occurrences.

**Exceptions.** If local policy allows a commit-only bypass after two blocks, record why verification was skipped. Required CI, human approvals and merge restrictions still apply.

<a id="eng-m32"></a>

### M32. Legacy marker with expiry and close-out

**ENG-M32 · Audit.** Reconcile superseded paths with references, dynamic callers and external commitments. Find new uses, expired deadlines and incomplete removal of shims, packages or tests. Keep an owned compatibility path for a supported outside caller with an explicit close-out condition.

**Purpose.** Delete a superseded implementation in one change when possible (L1). For larger migrations, block new callers while existing callers switch. Leave no shim or parallel path.

**Kind and level.** CI check, L3.

**Trigger.** Check diffs that reference a legacy target or set `legacy` in a manifest. Check expiry daily.

1. When a design record declares `replaces`, delete the old target or mark it legacy in the same change. The marker names the target, replacement, owner and expiry date. The suggested maximum is 30 days from marking.
2. Record the current callers and reference counts as a baseline. Fail on any new reference after matching verified moves (M31).
3. After expiry, fail CI on main until the target is gone. Extensions require owner approval.
4. Block removal of the mark until all six tasks are complete.
   - Delete the old implementation.
   - Remove its dependency row.
   - Route all callers through the new path and remove the branch.
   - Delete tests specific to the old path.
   - Remove the feature flag definition.
   - Preserve the rule's intent under the new contract. Land required guard edits separately under M35.
5. After close-out, update documentation that mentions the old path. Keep checking the reference count against zero to prevent reintroduction.

**Message.**
```text
legacy-reference: <file> adds a reference to <target>, which is legacy until <date>.
Use <replacement> instead. See <replacement example>.
```
```text
legacy-expired: <target> passed its expiry on <date> and still has <n> references.
<owner> must migrate them and delete <target>. Do not extend the date without owner approval.
```

**Where it lives.** Marks in `module.manifest` or `architecture/rules`. Check in `tools/arch/checks/legacy/`.

**Proof.** Mark a fixture export legacy. Adding a caller must fail. Setting expiry to yesterday must fail CI on main. Keep a migrated caller green. Swapping an old caller for a new one at the same total must fail.

**Exceptions.** Scheduled deletion applies only to internal code. For interfaces with outside users, get human approval to mark `external-contract: true`.

<a id="eng-m33"></a>

### M33. Unused export and orphan detector

**ENG-M33 · Audit.** Compare unreferenced exports and files against real roots, reflection, generated registration and external users. Flag proven orphans and missing roots in deletion checks. Keep published interfaces while support applies. Unknown external use needs investigation before deletion.

**Purpose.** Delete unused code before agents copy it. Structure (L1) and types (L2) alone cannot remove dead code.

**Kind and level.** CI check, L3.

**Trigger.** On each change, check only unused additions and code that became unused in this change. Periodically scan the repository for candidates. Send verified candidates to M34 only if the team has enabled that workflow.

| Item | When to flag it |
| --- | --- |
| Export in `surface.lock` | No other module references it. Ignore tests and the module's own example. Exempt features the generated root loads. |
| Orphan module | No inbound references and the root does not load it. |
| Dead file | Neither the module entry point nor its tests can reach it. |

Fail changes that add an unused export or remove its last caller without deleting the export in the same change.

**Message.**
```text
last-caller-removed: this change removes the last reference to <module>.<export>.
No module uses it now. Verified callers: 0 in source, <n> in tests only.
Delete <export>, its internal code and its tests in this change.
```

**Where it lives.** `tools/arch/checks/unused/`.

**Proof.** Remove a fixture export's only caller. Separately, add an export nobody calls. Both changes must fail. Keep a runtime-discovered feature reachable through a verified registration root.

**Exceptions.** Runtime lookup by name can hide callers. Count reserved files (M12) as reachable through the generated root. List external interfaces, including those marked `external-contract: true` (M32), as roots in `architecture/boundaries`.

<a id="eng-m34"></a>

### M34. Nightly deepening automation

**ENG-M34 · Audit.** Identify all scheduled cleanup tasks and reconcile eligible, skipped, rejected and surviving drafts with the base pin, before and after counts, independent review and pause history. Flag guard edits or behavior changes. Keep manual maintenance when automation adds little.

**Purpose.** Reduce existing violations through small, independently reviewed changes.

**Kind and level.** Automation, L5.

**Trigger.** Enable only after humans trust manual runs (see wave 6). Run nightly only when main is green and M26 and M40 are enforced.

1. Run `tools/arch report` to rank candidates. Include the largest clone groups, baselined violations with the most callers, unused exports and modules over budget. Also include expiring legacy marks (M32) and exceptions (M38). The suggested expiry window is 30 days.
2. Skip excluded areas and files touched by open changes. Select the highest-ranked candidates that share no files. The suggested batch is three. Limit starts to remaining draft slots and owner review capacity.
3. Use a separate agent and branch per candidate. Open a draft marked `kind: deepening` and run M26.
4. If removing an export prevents a base test from compiling, stop automated work. Preserve the failure evidence and refer the change for supervised reshape review.
5. If a fix requires a guard file edit (M35), stop and notify its human owner. The job must never edit guards.
6. Compare the counts of clones, baseline entries, exports and unused code. Close drafts that reduce none of the four.
7. Run M30 independently as a draft check. Close drafts that fail. Flag inconclusive results for a person. Leave surviving changes in draft. A person can take over under chapter 8.
8. Limit open automation changes and pause after consecutive nights of human rejections. Suggested limits are five open changes and two nights in a row.

In each draft description, name the candidate and give the counts before and after, the refactor pin result and the review verdict. Post one nightly summary with counts opened, closed and paused.

**Where it lives.** `.agents/skills/nightly-deepening/SKILL.md`. Schedule in CI config. Ranking in `tools/arch/report/`.

**Proof.** Seed a fixture repository with one clone group of four copies. One nightly run must open a draft that removes the group and passes the refactor pin. Repeat with a conflicting open change and confirm no overlapping draft opens.

**Exceptions.** List areas under active redesign in `exclude` to avoid unnecessary edits.

## Theme I. Guarding the guards

<a id="eng-m35"></a>

### M35. Checks read from the base branch

**ENG-M35 · Audit.** Trace every required check and review input from trusted revision through execution to host enforcement. Include build-selection helpers in the control tool, scripts, dependencies, mutable configuration and alternate merge routes. Flag a candidate able to weaken its own judge. Keep a separately protected equivalent check.

**Purpose.** Prevent a change from passing CI by weakening its own checks.

**Kind and level.** CI check, L3, built into the pipeline.

**Trigger.** Every CI run, with additional checks for protected paths.

1. Protect checks, rule data, baselines, exceptions, review guidance, agent instructions, skills and the CI configuration that runs them. Include all of the following.
   - `lint/`, `architecture/`, `tools/arch/` and `tests/contract/`
   - `.agents/skills/`, including each verification skill's `features/` map
   - The control tool in `tools/control-<app>/`, including the helpers that identify the running build and collect evidence
   - The comparison harness and its visual baselines
   - `AGENTS.md` and CI config

   M38 covers exception lines in source.
2. Run the base commit's guards against the head source. Follow the base configuration through imported scripts, plugins, fixtures and decisions about which jobs run. Keep candidate code away from credentials that can publish a trusted pass. For guard edits, run both versions separately and label the change `changes-guards`. A human owner must approve and merge guard changes. Agents may never merge them. For exceptions, the approving rule owner must also be independent of the author (M38).
3. Reject changes that mix guard and product edits. Both exceptions below require a human owner.
   - **New rule.** Allow only mechanical fixes that clear every violation of the new rule without weakening any existing check.
   - **Inline exception.** If an M38 exception cannot be separated from the statement it covers, allow only that statement and its exception. Reject unrelated edits and check the exception against the base rule.

**Message.**
```text
guard-change: this change edits <protected path> and also application code.
A change cannot edit the checks that judge it. The base-branch version of <rule> was used.
Move the guard edit into a change of its own. A human owner must approve it.
```

**Where it lives.** CI config. Protected paths in `architecture/rules`.

**Proof.** Delete a rule and add code it forbids in one fixture change. The base rule must still fail the change. Also change the control tool's health check to accept a stale process. The trusted tool must still reject the wrong build. A separate owner-approved guard update must still run both versions.

**Exceptions.** A generated mirror such as the exception ledger may accompany its source when trusted regeneration matches exactly (M18). Changes to the source, generator or effective permission retain their own guard requirements. A generated ledger never authorizes an exception.

Baseline edits may merge normally without a human owner only when the check's tool generates them solely to remove occurrences or lower counts within existing entries after verified moves (M31). Any added entry or increased count requires guard review.

<a id="eng-m36"></a>

### M36. Rule admission test

**ENG-M36 · Audit.** Match introduced and revised rules to an observed fault or approved preventive case, a valid near miss and an actionable diagnostic. Flag a rule that accepts its bad case or rejects the supported replacement. Keep an existing check with equivalent discrimination.

**Purpose.** Admit a rule only if it catches a real mistake, accepts valid code and tells the agent how to fix the mistake.

**Kind and level.** Test, L4.

**Trigger.** Any diff under `lint/rules/` or `tools/arch/checks/`.

Each rule folder must contain the rule and all four items below.

| Item | Admission check |
| --- | --- |
| `fixtures/bad/` | Include at least one real past violation and its source commit unless the preventive exception below applies. All bad fixtures must fail with the expected message. |
| `fixtures/good/` | Include a passing example. All good fixtures must pass. |
| Evidence file | Cite two occurrences unless a human marks the rule preventive. |
| Message template | Describe the violation, include a path placeholder, name an existing replacement path or symbol (file, type or function) and give one sentence explaining why. |

Reject phrases on the vague-wording list. Suggested entries include "consider", "may want to" and "as appropriate". The suggested limit for the whole message is 60 words.

**Message.**
```text
rule-admission: rule <id> cannot be added yet.
Missing: <fixtures/bad from a real commit | a replacement that exists | second occurrence>.
A rule must fail on a real past mistake and tell the agent what to do instead.
```

**Where it lives.** `lint/rules/<rule-id>/`. Test in `tools/arch/checks/rule-admission/`.

**Proof.** Submit a fixture rule that passes its bad fixture. Separately, omit the replacement from a message. Admission must fail both times. Also reject a rule that flags its good fixture. Admit the repaired rule with both outcomes verified.

**Exceptions.** For a new boundary with no past mistakes, a human can mark `evidence: preventive`. In that case, one constructed violation can replace the real fixture and two past occurrences (chapter 5).

Before enforcement, the rule owner reads each message once to catch wording the list misses.

<a id="eng-m37"></a>

### M37. Rule-to-enforcer table check

**ENG-M37 · Audit.** Reconcile standing instructions and local overrides with named controls, actual levels, run records and bypasses. Flag a missing or ineffective enforcer and unsupported claims of blocking. Keep explicit human judgment where a fixed check would reject valid work.

**Purpose.** Show what enforces each written rule. Drop rows once the mistake becomes impossible. If an unenforced mistake recurs, encode the constraint in the structure.

**Kind and level.** CI check, L3, over L5 text.

**Trigger.** Changes to `AGENTS.md`, `architecture/rules` or the referenced enforcers, including moves and deletions.

1. Read each rule, level and enforcer path from the table in `AGENTS.md`. Verify every path exists.
2. Check both directions. Every L3 enforcer must appear in `architecture/rules`. Every registered rule must appear in the table.
3. Record the initial L5 count. For each new L5 row, require a reason why stronger controls cannot work. Apply the M31 guard-change process to any increase in the count.
4. Limit lines of prose outside the table. Only a human may raise the budget. Reject new prose documents outside allow-listed folders.

**Message.**
```text
unenforced-rule: the rule "<rule>" names <path> as its enforcer, and <path> does not exist.
A rule that nothing enforces will be skipped.
Build the enforcer with the correct-architecture skill, or mark the row L5 and say why no higher level works.
```

**Where it lives.** Table in `AGENTS.md`. Check in `tools/arch/checks/rule-table/`.

**Proof.** Delete a rule folder named in the table. Separately, add an L5 row with no reason. Both checks must fail. Accept an existing control and a justified judgment call. A reachable file alone proves no enforcement.

**Exceptions.** Keep judgment calls with no enforcer at L5 and count them toward the limit. Put design notes in the change description (M27).

<a id="eng-m38"></a>

### M38. Exceptions as architecture changes

**ENG-M38 · Audit.** Find suppressions in code, configuration, allowlists and ledgers. Match each to its exact rule, affected line, reason, independent owner decision and expiry. Flag broad or stale relief. Keep a narrow current exception after verifying its neighboring line remains checked.

**Purpose.** Review each one-line exception as a guard change, just like a boundary map edit.

**Kind and level.** Static checks enforce scope and expiry (L3). The independent human rule owner judges the reason and must approve and merge (L6).

**Trigger.** Check additions, edits and removals of exception lines. Check expiry daily.

Use `arch-exception: <rule-id>; reason: <text>; expires: <date>; approved-by: <human>`.

1. Cover only the line containing the exception. Reject malformed lines, missing fields, unknown rule IDs and file-wide, folder-wide or all-rule suppressions.
2. Generate `architecture/exceptions.generated` from all exception lines. Fail CI on drift (M18).
3. A new exception makes the change structural (M27). Require a design record explaining why the supported path fails and run M30's "exception added" item. Regenerating the ledger alone does not make a change structural.
4. A human rule owner other than the author must approve and merge the change. Agents may never merge exception changes (M35).
5. Fail expired exceptions and treat renewals as new exceptions. The suggested maximum lifetime is 90 days.
6. Ratchet the count per rule. Open an M39 task when the same reason recurs. The suggested threshold is three exception lines.

**Message.**
```text
exception-review: this change adds an exception to <rule> at <file>.
An exception is an architecture change. It needs a design record and approval from <rule owner>.
First try the supported path: <the rule's replacement>.
If that path cannot work, say why in the design record. The rule may need to change instead.
```

**Where it lives.** Exception lines in source. Ledger at `architecture/exceptions.generated`. Check in `tools/arch/checks/exceptions/`.

**Proof.** Test three fixtures separately. A file-wide suppression, a valid exception without a design record and an exception that expired yesterday must each fail. Accept the properly approved single line and confirm the same fault next to it still fails.

**Exceptions.** M6 steps 2 and 3 never allow exceptions.

For urgent production fixes, `hotfix` may defer only ordinary review. Before merge, record a short expiry (7 days suggested) and create a blocking follow-up. The independent human owner must still approve and merge. Keep every required countersignature.

<a id="eng-m39"></a>

### M39. Correct architecture at the highest level

**ENG-M39 · Audit.** Group corrections, incidents, exceptions and reverts by repeated decision. Find an unaddressed cause or a reminder that leaves the same error reachable. Keep a simpler structural repair if it blocks the fault and preserves valid work. Identify judgment that remains necessary.

**Purpose.** Investigate repeated structural mistakes. Prefer the simplest effective correction that prevents recurrence.

**Kind and level.** Agent skill, L5. Prefer an effective L1 through L4 control where feasible. Record the remaining judgment and responsible reviewer otherwise.

**Trigger.** A reviewer or operator repeats a structural correction, an exception reason recurs (M38), a baseline grows or an important M30 finding recurs.

1. Group occurrences from reverts, review findings, exception lines and observe logs by fault. Confirm two distinct occurrences before calling it a pattern. Rank patterns by total preventable harm and effort.
2. Start at L1 Structure and work through the six levels in order, up to L6 Human review. Stop at the first level that works. Record why each higher level failed.
3. Keep an existing control if it already covers the fault. If a new rule is warranted, prove it on a real case and a valid alternative (M36), update the rule table (M37) and obtain human approval.

Report each class with two occurrences, the chosen level and reasons for rejecting higher levels. Include the proof command, its output and table rows added or removed.

**Where it lives.** `.agents/skills/correct-architecture/SKILL.md`. See Reference B for the skill draft.

**Proof.** Supply two real changes with the same structural fault. A proposed rule must use one as its bad fixture and pass M36. If a structural repair removes the fault, show why no new rule is needed. Replay a similar valid change. A repair that also blocks it needs revision.

**Exceptions.** A single incident does not establish a pattern. Address serious first faults immediately. M36 allows preventive checks. Submit the skill's guard edits separately (M35). A human owner approves and merges them.

<a id="eng-m40"></a>

### M40. Reviewer eval set

**ENG-M40 · Audit.** Match reviewer versions to held-back faults, clean alternatives and overrides. Compare raw findings, verification and final decisions. Flag leaked answers, lost critical findings and new false alarms. Keep equivalent explanations and investigate genuine new faults on presumed clean cases.

**Purpose.** Block skill changes that lower test-set recall or raise the rate of important findings on clean controls.

**Kind and level.** Test, L4, for L5 skills.

**Trigger.** Run monthly and on changes to arch-review, deepen, seam-audit, the checklist or review guidance.

Keep a fixed set of cases in `architecture/review-evals/`. Store the repository commit, diff and a one-sentence answer key per fault. Split cases into tuning and test sets.

| Case | How to choose it |
| --- | --- |
| Real | Use changes reverted or reworked for structural reasons after merge, plus changes a maintainer rejected before merge. Add every human override and every structural rework after an approved review. |
| Seeded | In a disposable evaluation copy, isolate the judgment being tested. Keep real branch protections intact. Include variants whose location the reviewer has to discover. |
| Control | Choose stable merged changes of similar size with no known fault. |

1. Keep answer keys, grading data, revealing history and other candidates outside the reviewer's accessible workspace. Recreate the relevant source and diff in a plainly named folder. Check traces for leaks and repeat any exposed comparison with fresh cases. Run the skill several times per case. Use a different model as judge when available.
2. Measure recall against the answer keys at three stages to see where faults drop out of the review. Score raw findings, verified findings and the final review separately.
3. Give credit only for a correct description of the fault. Count a correct file with the wrong explanation as a miss. A required fix tagged as a nit also counts as a miss.
4. Verify new findings on controls before counting false alarms. Preserve per-case misses and reject any loss on a required critical case. Compare averages across runs. Merge only if test-set recall holds or improves and the control rate holds or falls.

**Message.**
```text
reviewer-eval: this change to <skill> lowers recall on the test set from <a> to <b>.
Missed cases: <ids with answer keys>.
Revise the change. Do not edit the test set to pass.
```

**Where it lives.** `architecture/review-evals/`. Harness in `tools/arch/eval/`.

**Proof.** Delete one checklist item from the skill. Use a case whose only detection path depended on that item. The evaluation must reject a lost finding. If another path still catches it, investigate whether the item is redundant. Include a clean alternative and a harmless wording edit with the same verdict.

**Exceptions.** Before acting on scores, check that every run completed the task and that the scenario matters. Confirm that the gap persists across trials and available models (see 10. Improving the engineering system).

Small sets invite overfitting. Stop tuning when further gains depend on fitting the test set.

## Adoption order

| Codebase | What to do first |
| --- | --- |
| Existing, mature guardrails | Keep the safeguards that guide less experienced contributors. Add checks where agents still make mistakes. |
| Existing, weak guardrails | Use the first five below to prevent regressions, then refactor in waves. |
| New project or fast prototype | Enforce the day-one set before agents establish conflicting patterns. |
| Existing prototype | Refactor to the intended structure before increasing change volume. |

Use this order as a dependency guide. Choose only mechanisms that address a demonstrated risk or adopted requirement. Keep working controls in force and test a simpler alternative before extending the toolchain. See 1. How agents work with software for costs, stages of trust and team adoption.

### The first five on an existing codebase

Check the wave 1 prerequisites below. These five mechanisms require no code moves.

1. **M31 Rule lifecycle.** Observe violations, baseline existing cases and block new ones.
2. **M35 Checks read from the base branch.** Judge changes with checks the author cannot weaken in the same change.
3. **M5 Boundary map with direction and cycle check.** Map intended dependencies. The baseline shows where the code violates them.
4. **M1 One entry point per module.** Choose modules with a natural public file first. Attach surfaces, tests, examples and owners to that entry point.
5. **M19 Duplicate-block ratchet.** Block new copies even before modules have a consistent structure.

### Waves

For a team adopting this entire example, check the dependencies below. A focused change needs only the prerequisites of its own controls.

| Wave | Mechanisms | What must be true first |
| --- | --- | --- |
| 1. Stop new damage | M31, M35, M5, M1, M19 | CI runs on every change. Both `tools/arch graph` and `tools/arch surface` support the codebase's languages. |
| 2. Prove rules and pin behavior | M36, M37, M38, M39, M23, M26, M22, M33 | Wave 1 rules are in enforce mode with baselines. Checks run fast enough for agents to use before each commit. |
| 3. Move the structure | M6, M11, M12, M13, M14, M15, M16, M18, M20, M21, M32 | M26 is in enforce mode to verify unchanged behavior. Human owners have approved the boundary map. The scaffold command exists. |
| 4. Depth, seams and types | M2, M3, M7, M8, M9, M17, M24, M25, M29 | Feature folders have manifests and entry points. The ports registry exists. |
| 5. Judgment skills | M27, M28, M30, M40, M10, M4 | `tools/arch report` works. The eval set includes real, seeded and control cases. |
| 6. Automation | M34 | M26 and M40 are enforced. Human acceptance of manual deepening changes meets the owners' target rate. |

### A new codebase

Consider M1, M5, M6, M11, M12, M14, M16, M31, M35 and M38 as the relevant boundaries appear. Start adopted checks with empty baselines. Have a human owner establish the first trusted guards before relying on a base revision. A single-zone program needs no second zone to demonstrate M14.
