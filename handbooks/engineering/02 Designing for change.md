# 2. Designing for change

<a id="ch-02"></a>

[Contents](00%20Start%20here.md) · [CH-02](#audit) · [3. Making an existing codebase agent-ready](03%20Making%20an%20existing%20codebase%20agent-ready.md) →

If checkout and a weekly email disagree about free delivery, an agent asked to repair checkout can make every local test pass and leave the email wrong. A maintainer needs to find who decides eligibility and how every caller reaches that decision. When several agents work at once, they also need to know which files and stored values they can change independently.

A **feature** is a capability someone uses, such as checking eligibility for free delivery. A **module** owns a decision behind a public interface. A **zone** groups code with the same execution constraints, such as the browser or a server. One feature can span several zones. Keep a home for its work in each and decide which one has authority to make the business decision.

Start with one user action. Trace its entry point through calls and messages to the resulting state. Then work back from that state to every writer and reader. Use the same exercise on the first planned action of a new project. The design below is a concrete way to make those paths visible. Keep equivalent boundaries and naming conventions that already work.

## Which checks should run first?

Write one boundary map listing execution zones, their folders, the layers in each zone and the references each layer allows (M14, M5). Check for references between zones first.

- **New codebase.** Map the first feature and its permitted dependencies. Start applicable [day-one checks](11%20Reference%20A%20-%20Mechanism%20catalogue.md#a-new-codebase) with empty baselines. Add a platform layer when shared infrastructure needs a home. A single process can start with one zone.
- **Existing codebase.** Build the dependency graph. Run each check in observe mode first. When switching it to enforce mode, record existing violations as its baseline and fail only on new ones (M31, chapter 5).

Next, enforce one folder per feature (M11) and one entry point per module (M1). Register durable values and their owners, beginning with values involved in past incidents (M16). Parse outside data into domain types (M9). Investigate repeated API misuse. If a simpler interface still leaves the unsafe call available, test the restriction and its replacement before registering it (M20, M36).

Use [L1 structure](01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most) such as build targets or language visibility controls wherever possible. Where the language still permits a forbidden reference, require an L3 lint or graph check on every route to merge. Reference A gives build specifications for M1 through M22. Use the terms below consistently in skills, rules and messages. Reference B has the full glossary and repository tree.

## Which modules may depend on each other?

### Separate execution environments

Give code its own top-level folder whenever its process, machine, privilege level or latency budget differs. Each folder defines an execution **zone**. Fail the build on any reference between zones, including type-only references. This keeps heavy computation and I/O out of the zone that renders the interface.

Zones communicate through one contract file per pair in a shared declarations folder. Allow only types (including domain types), constants, schemas and message shapes there. Nothing runs there. Move declarations used by just one zone into that zone.

- If two zones need the same pure helper, such as a validator, an owner may approve one shared folder of pure code. It must pass M8.
- If the language requires a type and its constructor to live together, keep a domain folder inside each zone (M9).

### Where cross-zone contracts belong

A browser requests an export, the server checks permission and a worker builds the file. The server owns the decision to admit an export. A disabled button helps the user, but a caller can send the same request without the button. Test denial at the server and check that no job appears.

| Exchange | Share | Keep local |
| --- | --- | --- |
| Browser to server | Request fields, response variants and export ID | Display choices in the browser, authorization and job creation on the server |
| Server to worker | Versioned job message, completion and failure messages | Queue handling in infrastructure, file format in the worker feature |
| Worker back to server | Result keyed by export ID | One owner on the server checks whether completion still applies before updating status |

Keep transport and generic codecs in the platform. Put the message declarations where each party can use them without importing the other’s implementation. When a declaration changes, test a new writer against every reader version still in service. A package-local rename should leave all three builds and the messages unchanged.

Resolve aliases, generated imports and re-exports before deciding which zone a reference reaches. A direct type import violates the separation above even if the compiler erases it. A claim about a slow screen needs a runtime observation of work on that screen.

### Reject cycles and unlisted references

A **layer** ranks code within a zone and determines which dependencies it may use. Fail the build on any module cycle or reference the boundary map omits. Where the build supports dependencies between units, declare the same edges there.

Use this map as a default.

| Layer | May reference |
|---|---|
| Generated root | Features, adapters, the platform |
| Features | Platform modules, ports, shared declarations |
| Adapters | Ports, platform modules, shared declarations |
| Ports | Shared declarations |
| Platform | Only itself |
| Shared declarations | Nothing |

A mail port can use a shared message ID in its signature. Importing the mail feature into that port would reverse the dependency. Keep the implementation in an adapter.

Move shared infrastructure down a layer. Keep business policy with its feature. For an in-process callback, have the higher layer register a typed contribution at startup. The lower layer never imports the higher one. For a remote dependency, define a small interface that you can supply with a network client or a test implementation. This is a [port](#which-dependencies-need-a-port) (M7).

### Build the platform without the application

The application consists of features. The **platform** in `platform/` is reusable code beneath those features. It need not run agents or host jobs. Remove the application from the platform build and run the platform tests against a fixture application. Both must pass. Platform code may learn about features only through values the generated root supplies at startup. Keep every feature name out of platform code.

*Reference A* — M14. Execution zones in top-level folders · M5. Boundary map with direction and cycle check · M6. Platform never references the application

## How do I add a feature?

A customer gets conflicting delivery offers at exactly 100 points. Both teams have passing tests. Trace both paths at 99, 100 and 101 points before changing anything. Confirm the intended threshold with the owner and verify both paths after the fix.

**One folder per feature in each zone where it runs.** For each entry in the [repository inventory](01%20How%20agents%20work%20with%20software.md#how-do-you-assess-the-whole-repository), follow every distinct decision to its owning folder, public interface and local test. Several commands can reach one decision. A single command can also dispatch to several independent features. A shared root alone establishes no ownership.

![Checkout and email disagree at 100 points. Both can ask one delivery package to decide eligibility.](figures/delivery.svg)

<sub>Source · [Engineering 2, free delivery](#how-do-i-add-a-feature) · Proposed ownership for two callers in the same execution zone.</sub>

| Part of the feature | Separate decisions at 100 points | With one owner in `packages/delivery/` |
| --- | --- | --- |
| Checkout | Offers free delivery. | Asks the public interface for eligibility and displays the result. |
| Weekly email | Asks the customer to earn one more point. | Asks the same interface for eligibility and writes the message. |
| Delivery rule | Each caller applies its own threshold. | The package owns the confirmed rule and tests it at 99, 100 and 101 points. |

If `packages/delivery/` already owns the rule, keep it and route only the bypassing caller through its entry point (M13). Across zones, have the authoritative owner return the decision through a contract. Keep each zone’s part of the feature in its own folder.

Scattered ownership is a layout gap even when the outputs agree. Move one decision at a time and prove each old entry point still works. Apply the specific scaffold and file names below only where adopted.

### Create the whole folder with one command

Use [Feature folder layout](13%20Reference%20C%20-%20Procedures%20and%20checklists.md#feature-folder-layout) in Reference C as the scaffold template. The command must produce a folder that passes every check before anyone edits it. Include a manifest, entry point, surface lock, interface test and reserved files for any contributions.

Reject a missing required file or an unknown child. Also reject loose source files in the features folder, nested features and ownerless folders such as `utils`, `helpers`, `common`, `misc` or `lib`.

A second caller does not change who owns the rule. Approve cross-feature dependencies through the boundary map (M13). Keep each vendor library in its registered module (M21). A shared infrastructure module can live in the platform if its dependencies meet the layer rules. Keep incidental helpers local until they share a reason to change.

### Register contributions by file name

Give each kind of contribution (command, screen, scheduled job, settings section or event) one reserved file name and one typed platform contract. The generator discovers every contribution by name and builds the root. Put any global order key, such as menu position, in the reserved file.

Trace a new command through discovery to the built product. Give two contributions the same command name in an isolated fixture. The build should reject the collision and report both sources. Under M12, never edit the generated root by hand or maintain a separate list of features. Only human owners edit shared roots such as global settings. Leave them untouched during feature work.

In a project with an explicit registry, check that simultaneous additions survive integration and that missing or duplicate entries fail. Retain a reliable registry if generation would solve no observed problem.

**Stop if no reserved file fits under M12.** A new kind of contribution requires a platform change and its own design record.

### Can one feature call another?

Deny cross-feature references by default. Allow one only if the boundary map names the pair and gives a reason. The caller may use only the other feature’s entry point. For reactions to another feature, declare an event in a reserved file and let the platform deliver it.

### Which files need a suffix?

Register a suffix for constraints the code alone cannot show, such as “must not block,” “must be deterministic” or “runs before startup completes.” Code that requires the constraint may reference only files with that suffix. Follow each marked file’s references and fail the check if any path reaches a banned operation.

*Reference A* — M11. One folder per feature with fixed layout · M12. Reserved-file discovery, no shared inventories · M13. Cross-feature imports, default deny · M15. Constraint suffix in file names

## What belongs in a module’s public interface?

A **module** can be a function, class, package or slice across tiers. Each has one **interface** covering everything callers must know, including names, types, invariants, ordering, errors, configuration and performance. **Depth** measures how much behavior callers and tests get for each thing they must learn. A deep module concentrates changes, faults and verification in one place.

### Expose one entry point

Other modules may reference only the **entry point**, a single file. Hide implementation files under `core/` or `internal/`. If callers need more, extend the entry point. Commit a **surface lock** beside it listing every export so changes appear in the diff.

- Give each module an export budget. Suggested limits are 7 for a feature and 12 for a platform module. Only a human owner may raise a budget.
- As initial lint settings, flag functions with more than 4 parameters or any on/off flag parameter.
- Before adding an export, try reusing or replacing one. Simplify parameters and move complexity inside the module.
- Review invariants, ordering and error modes too (M30). A ratio of implementation lines to interface lines rewards padding and cannot measure depth.

### How can tests call the module directly?

Pass the payment client into the module. Have the discount function return a discount and let its caller update the cart total. Fewer methods reduce the number of tests, and fewer parameters simplify setup.

Keep decisions in pure functions under `core/`. They cannot read the clock, draw random values, perform I/O or hold mutable module-level state. A thin caller fetches inputs, calls the core and performs the effect it returns. Chapter 4 covers interface tests (M23 through M26).

### Delete wrappers that only forward

Imagine deleting a wrapper. Keep it if callers would repeat its logic, and delete the pass-through if they can call the target directly (M3). Check one-caller wrappers, single-implementation adapters and forwarding methods.

Keep a wrapper that supplies a safe default callers would otherwise have to choose. A different spelling of the same call rarely helps. A new module awaiting more callers in a stack of related changes needs an expiring exception (M38, chapter 5).

Can a new reader trace a value to its source and identify what can change it without opening every caller? If they cannot, cut forwarding calls and narrow the scope of state.

Prefer a return value over mutation, then a local over a field, a field over module state and module state over a global. Derive values from their source and state each invariant once at the boundary.

### Run the deepening pass before review

Once tests pass, examine every module the change touched. “No change needed” is valid.

1. Before merging modules, classify each shared dependency using the table below. Never merge modules with different state owners.
2. Send any non-trivial reshape to the design-it-twice practice (M28, chapter 3).
3. Keep each reshape in its own commit and run the interface tests. Name the repeated code or caller obligation it removes, such as a required call order. Fewer lines alone cannot justify it. Start with at most three reshapes per change.

*Reference A* — M1. One entry point per module · M2. Surface snapshot with growth budget · M8. Pure core cannot reach I/O · M3. Pass-through and wrapper lint · M4. Deepening pass on every change

## Which dependencies need a port?

A **boundary** governs folders or imports. A **seam** is where a module’s interface lets you swap behavior without editing the code at that point. A **port** declares an abstract interface at a seam. An **adapter** is a concrete implementation of a port.

Classify the dependency before merging modules or choosing how to test them. Pass in-process dependencies and local stand-ins as parameters.

| Shared dependency | When can the modules merge? | Seam and test |
|---|---|---|
| In-process computation or in-memory state without I/O | Always, subject to state ownership | No seam or adapter. Test through the interface. |
| Local stand-in, such as an embedded database or in-memory file system | Only when the substitute exists | Keep the seam internal. Run the stand-in in the test suite. |
| Remote but owned service | Behind a port | Keep logic in one deep module across the network. Inject an in-memory adapter in tests and a network adapter in production. |
| True external service controlled by a third party | Behind a port | Inject the dependency through a port. Tests supply a mock adapter. |

### Does the port have two adapters?

Register each port, its category and its adapters, and delete adapters wired into neither the root nor a test. A production adapter and a test adapter count as two. For a required remote port with only a production adapter, add a test adapter and run the same contract suite against both. Remove unnecessary local ports.

A human may approve a marked extension point for outside plug-ins with one built-in adapter.

Chapter 4 covers keeping adapters in agreement and limiting test doubles to declared ports (M24, M25).

### When should an agent audit seams?

Inspect seams before a large feature or when a boundary baseline stops shrinking. Schedule another pass only if changes warrant it. Have the agent rank fake, missing, leaky or misplaced seams and support each finding with a path, graph edge or command output. The agent changes nothing. A human chooses which findings to act on.

*Reference A* — M7. Two-adapter rule for ports · M10. Seam and boundary audit

## State ownership

### Who can write this value?

Give every value that outlives a call one owning module. This includes records, files, caches, settings and long-lived in-memory state. Register each value’s handle, kind, owner and permitted direct readers. List a separate write path for migrations and admin scripts that cross owners.

Only the owner holds the write handle, in `internal/`. Keep literal table names, key prefixes, file paths and topic names inside the owner. Other modules use its named reads and commands. Add a command to the owner if none fits.

### Can each worker use its own copy of the data?

What happens if another actor changes this object at the same time? If anything changes for the first actor, isolate the state. Apply the same test to parallel agents (chapter 7).

- **Independent facts.** Give each actor its own file, key, branch or state folder by default. Merge the pieces when reading. Two workers updating different fields in one file still share a write target.
- **One required target.** Identify the invariant that requires sharing before adding a lock. Enforce serialization with a lock file, single writer, sequential phases or compare-and-swap. Instructions to take turns cannot enforce it.

### Make operations safe to repeat

Retry the same request after a crash at each step. Check that it takes effect once. Then submit a distinct request with identical inputs. Two deliberate purchases should produce two charges, even when a retry of the first produces none.

1. Read the actual state, compare it with the goal and apply only the difference.
2. Make stale locks, temporary files, partial records and abandoned job claims recognizable on the next run.
3. For a single file on a system that supports atomic replacement, write to a temporary path on the same filesystem and replace the old file. This protects readers from partial data. Two writers can still lose an update.
4. If leftovers affect the result, add a step that reconciles them with the goal.

An order attempt needs an identity that survives the first send. Save it before charging. If the response disappears, use the provider’s existing duplicate protection for that identity or reconcile with its records. If neither can establish the outcome, stop for a person. A lock on the local file cannot tell you whether the provider charged the customer. A fresh purchase gets a fresh identity even when the amount and customer match.

### Where should repeated facts and code live?

**Repeated facts (M18).** Generate every file that repeats a fact from its single source. Name the source in a header line. Edit only the source, regenerate and fail the build on drift. Fix timestamps or unstable ordering in the generator. Never exempt the file.

**Repeated code (M19).** Ask whether a change to one copy requires the same change to the other. Similar text in unrelated policies can diverge legitimately. For the same rule, move the block into its owner and call it from both modules. If it has no owner, choose a feature for business logic or a named platform module for infrastructure. Migrate all copies in the same change through approved dependencies. For boilerplate, test setup and data tables, share the structure where individual lines naturally repeat.

*Reference A* — M16. One writer per durable value · M18. Generated artifacts with drift check · M19. Duplicate-block ratchet

## Restricted APIs and the platform

### Which APIs can feature code call directly?

Confine APIs that require judgment to approved platform folders. Provide a platform replacement with an interface test and an example. If the replacement lacks a capability, extend it in a separate platform change.

1. Record the allowed folders, replacement, one-sentence reason and two past misuses in the restricted API registry. Mark entries with no past misuse as preventive and obtain human approval.
2. Register every way to disable type checking, including unchecked conversions, untyped values and checker-suppression directives.
3. Name the replacement and link its example in the failure message.
4. Baseline existing uses. Once uses outside allowed folders reach zero, make the API unreachable from application code.

### Can we add another package?

Give each external system one adapter and each capability one provider. Register every new declared dependency with its capability, adapter folder and approver. Only that folder may reference the package. M21 calls this folder an adapter folder. For an in-process library it simply contains the vendor dependency. Only a remote service or true external system requires a port with adapters under M7.

- If a provider already exists, reject the second package and extend the adapter. During migration, allow two providers only with a legacy marker and expiry (M32).
- With human approval, mark the standard library or a third-party framework the whole application depends on as usable everywhere.
- Register a new provider in a human-owned guard change before installing it. Remove the old package and adapter together. After verifying no references remain, have the owner retire its registry row (M21).

### Where do retries belong?

Keep fixed waits, timed polling, blanket retries, swallowed errors and suppressed checks inside platform primitives. Even a legitimate network retry with backoff belongs in one platform primitive. Chapter 5 covers the ban on comments that justify workarounds.

*Reference A* — M20. Restricted API registry · M21. One adapter and one provider per external capability · M22. No workarounds or justifying comments

## How should the code represent outside data?

### Parse once at the boundary

Treat files, network payloads, arguments, configuration and database rows as untyped. Only an adapter’s parse function may construct a domain type. Validate at creation and return the typed model. Extract pure checks into functions where possible.

Inside the boundary, trust the model and skip repeat validation. Never assert a type without checking it. Keep transport, storage and vendor types out of the core and every module interface.

### Use types to rule out invalid states

At L2, give user IDs and order IDs distinct types even if both use the same primitive. The compiler should reject a user ID passed as an order ID. Leave collections without domain meaning unwrapped. Hot paths and tiny scripts may qualify for exceptions.

Represent alternatives as explicit variants, giving each only the fields valid for that case. Handle every variant and ban catch-all branches over state types so a missing case fails the build.

Without static types, use a table test that fails on any unhandled state and event pair. See **Domain type rules** in Reference C for design and review.

### Model the domain in one data structure

Two flags allow four combinations. If some are impossible, model the valid states explicitly (M17). Revisit the data shape when each change adds another branch or several files repeat the same assumptions (M27, chapter 3).

| When you see | Use |
|---|---|
| Scattered phase checks or flags that must agree | A state machine with a closed set of variants |
| Loose parameters | A typed model |
| Branches spread across files | A map, registry or explicit variants |
| Ad hoc mutations | A reducer that takes state and event and returns the next state |
| Repeated scans or lookups | An index, queue or normalized collection suited to the access pattern |

Keep clear, local code simple when the data shape is unlikely to grow. Skip abstractions that add indirection without removing branches or invalid states. For independent flags, show that all combinations are valid and correct a lint rule that rejects them.

*Reference A* — M9. Parse at the boundary into domain types · M17. Closed state variants

[Contents](00%20Start%20here.md) · Continue reading [3. Making an existing codebase agent-ready](03%20Making%20an%20existing%20codebase%20agent-ready.md) →

**Capability.** Agents can change features in parallel through tested public interfaces, with one owning folder per feature in each execution zone and a clear owner for every write.

## Audit

**Scope.** Assess each feature in each execution zone and the shared modules or contracts it depends on. Include noninteractive and administrative entry points, generated code, state and external dependencies at the target revision.

**Inventory.** Build the feature list from routes, screens, commands, jobs, exports and subscriptions. Reconcile with package and build graphs, registrations, schema changes, storage clients and actual tests. Work back from unexplained writers, packages and shipped commands to missing features.

**Gaps.** Separate a reachable violation from an unresolved dynamic reference or inaccessible consumer. Apply adopted restrictions where they govern. On a new project inspect the scaffold and first declared paths. Mark unobserved discovery and runtime behavior unverified.

**Coverage.** For each feature and zone give the entry points, owning folder or confirmed absence, callers, test and affected dependencies or state. Attach shared evidence once to all covered paths. Keep exceptions and unknown edges visible. Use [M1–M22](11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) for individual proofs.

### CH-02.A Find every owner and caller

**Trace.** Follow each user decision to its public entry point, the folder that implements it and a test that exercises that decision (M11). Compare all callers, including scheduled and secondary paths, with the approved dependencies (M13).

**Flag.** A feature has no owning folder, a caller bypasses the entry point or two callers disagree at a boundary. Naming a shared root that contains several independent features does not establish which folder owns each one.

**Keep.** A dedicated package qualifies when it owns the decision. For example, checkout and email can both call the same delivery package whose tests exercise the eligibility rule. Report missing layout separately from observed wrong behavior.

**Fix.** Put one decision behind its owner. For a threshold of 100, compare all callers at 99, 100 and 101 against the agreed outcome and retain the working package.

### CH-02.B Check execution boundaries

**Trace.** Resolve imports, aliases, re-exports, types and generated references by build target. Follow cycles and restricted operations transitively. Compare with allowed edges, execution constraints and a platform-only build (M5, M6, M14, M15).

**Flag.** A feature name is required to build shared infrastructure, a restricted path reaches blocking I/O or a direct cross-zone dependency bypasses the contract.

**Keep.** Independent targets and shared declarations can enforce L1 separation. A forbidden type dependency alone establishes no runtime slowdown.

**Fix.** Move the shared declaration or reverse the offending edge. For a missed import, propose [the paired private and public calls](05%20Engineering%20constraints.md#does-the-check-reach-the-new-path) on the affected build. Require the contract and platform fixture to keep working.

### CH-02.C Check what the product registers

**Trace.** Compare source contributions with generated or explicit registrations and the built command, job or screen list. Inspect collisions, additions from parallel changes and owners of shared files (M12).

**Flag.** A valid addition disappears, overwrites another or requires unauthorized changes to a shared root.

**Keep.** Retain discovery by convention or an equivalent registry that detects omissions and conflicts. Distinguish a stricter adopted M12 convention.

**Fix.** Check the registration boundary. Propose two distinct additions that must both appear and a duplicate name that must fail with both origins.

### CH-02.D Test the public interface from a caller’s view

**Trace.** Compare exports, parameters, setup, ordering, error handling and test imports with the previous interface. Follow forwarding layers and any path from pure logic to state or I/O (M1–M4, M8).

**Flag.** Callers depend on internals, repeat the same hidden sequence or need a live service to evaluate a local calculation.

**Keep.** Retain a wrapper that owns defaults, validation or a public contract. Size and caller counts alone cannot settle whether it helps.

**Fix.** Hide one private dependency or move a repeated obligation inside. Verify the public example and behavior still work and a new private import fails.

### CH-02.E Locate external dependencies and workarounds

**Trace.** Resolve package and API references to actual providers, adapters and callers. Inspect production and test wiring, shared contract results and the failure behind each restricted retry or wait (M7, M10, M20–M22).

**Flag.** Callers bypass an approved provider, an unused adapter creates a fictitious choice or a timing workaround masks an unobserved failure.

**Keep.** A local computation needs no port. A contract-tested substitute can count as a second adapter. Keep a bounded retry that handles a known transient error.

**Fix.** Route the offending use through the working owner or remove a redundant layer. Verify success, a delayed response and visible final failure at the caller.

### CH-02.F Follow state across overlapping attempts

**Trace.** Work back from each table, key, file, cache and long-lived object to all writers, including repair scripts. Inspect ownership, concurrent writes, crash recovery and destination receipts (M16).

**Flag.** A second writer bypasses the decision, one worker loses another’s update or a retry can repeat a settled effect.

**Keep.** Retain disjoint state or enforced serialization for a shared invariant. Two deliberate orders with identical contents can require two effects.

**Fix.** Isolate independent writes or persist the identity of one attempt. Check interruption after dispatch, retry of that attempt and a distinct equal request against the resulting records.

### CH-02.G Check inputs and legal transitions

**Trace.** Follow external fields from files, arguments, rows and messages through validation, typed construction and every transition. Inspect unchecked casts and fallback branches (M9, M17).

**Flag.** An unchecked input can create a forbidden state or a new variant silently takes a default action.

**Keep.** Retain independent flags when every combination is meaningful. An exhaustive state and event table can test transitions where L2 types cannot.

**Fix.** Validate at the first boundary or make the invalid combination unrepresentable. Verify rejection of malformed data and correct handling of each valid variant.

### CH-02.H Identify facts that must change together

**Trace.** Compare repeated constants, templates, generated outputs and similar blocks with their sources and change histories. Inspect regeneration inputs and drift checks (M18, M19).

**Flag.** A policy fix must be copied by hand, a stale generated value ships or the same workaround spreads between modules.

**Keep.** Retain independent rules with coincidentally equal values and stable boilerplate that carries no common decision.

**Fix.** Move the shared fact to its owner. Vary it once and confirm every dependent result changes, unrelated behavior stays stable and manual divergence is detected.
