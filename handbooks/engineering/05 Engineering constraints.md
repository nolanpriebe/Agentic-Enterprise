# 5. Engineering constraints

<a id="ch-03"></a>

[Contents](00%20Start%20here.md) · [CH-03](#audit) · [6. Giving agents organizational knowledge](06%20Giving%20agents%20organizational%20knowledge.md) →

When an agent copies an old import, a reminder in one conversation changes little. A **guard** is a check or restriction that protects a decision across changes. Find where a new caller can still choose the wrong path. Teach the build to reject new imports of the legacy serializer. Record the existing callers and let that list shrink as the migration progresses (M31, M32). Read the check from the base branch so a change cannot weaken its own test (M35).

An agent reads an environment variable outside the settings module. You ask it to use the module. A week later, another change makes the same mistake. A second occurrence is a reason to investigate the design. Repair a serious first fault immediately. Can you restrict environment access to the settings module? If the language still allows direct reads elsewhere, try a lint check that points to the settings module.

## Which mistakes deserve a rule?

After addressing serious faults, group changes by the constraint they broke. Rank recurring problems by the total harm and effort you can prevent. A frequent nuisance may cost less than two failed releases. Look for review comments that people keep making, recent commits and reverts, workaround comments, instructions agents skip, repeated exception reasons, growing baselines and violations logged in observe mode.

Use **Pattern extraction and replay** in Reference C to answer two questions.

- **Is there an unwritten rule?** Keep a candidate only if the mistake occurred in two separate changes, a reviewer can spot it in a diff and the proposed check rejects the original mistake while accepting a valid near miss.
- **Why did review miss an incident?** Replay the change with independent bug finders. If they catch the fault, fix the review process. The miss alone gives you no reason to add a rule.

A human may mark a rule **preventive** for a brand-new boundary with no history of mistakes. In that case, one constructed violation can stand in for the two real occurrences.

The agent skill **M39 Correct architecture at the highest level** finds recurring mistakes, chooses a correction and proves it works.

## How can you prevent the next occurrence?

Use [the levels in chapter 1](01%20How%20agents%20work%20with%20software.md#where-does-a-rule-actually-hold) on each path. Stop adding controls where an existing safeguard covers the fault. Retain required reviews and check paths that still escape.

| Level | Action |
|---|---|
| L1 Structure | Give each piece of state one owner and each task one supported path. Hide internals so invalid references fail. Generate synchronized lists from one source. Delete obsolete examples agents might copy. See **2. Designing for change**. |
| L2 Types | Define types that make the invalid state impossible to express. |
| L3 Static checks | Use a required lint, dependency or metadata check to reject the forbidden pattern. Trace the routes that require it. A runtime test remains L4 even in continuous integration (CI). |
| L4 Tests and verification | Test observable behavior. Fix or delete tests that pass when behavior breaks or fail when only internals change. |
| L5 Skills and written rules | Prefer a skill or automated reviewer that looks for the fault. Skills guide agents but cannot guarantee compliance. Reserve written instructions for judgment calls. Make them prominent and show an example of the failure. |
| L6 Human review | Require an owner to decide where judgment matters. They can block a protected merge. Check what evidence reaches them and which routes can bypass review. |

If an L3 check must run before any commit exists, use a **blocking hook**. The program running the agent calls the hook at a fixed point, such as when the agent reports completion. Failure stops that route. Check whether another client can commit without the hook and whether CI independently protects the merge.

If structure alone solves the problem, stop there. Remove duplicate instructions once a stronger mechanism enforces them. Reference C shows how to choose a level in the worked example on settings read from the environment and **Corrections lifted to the right level**.

### How does a local workaround spread?

An agent adds a timing call to hide a visible glitch, leaves a comment deferring the fix and says the fix is too large. Treat that claim as a request for a decision.

| Where the workaround appears | What blocks it |
|---|---|
| At the original site | M22 flags both the timing call and the deferral comment. |
| In shared or platform code, where it looks supported | Inspect the shared implementation and approved locations. M20 and M22 can reject restricted calls outside them. A permitted location can still hide a defect. |
| Across the codebase | M19 and M31 block new copies while you remove existing ones. |

In this example, one component issued step-by-step commands while the other declared the state it wanted. Timing calls slowed the product and gave agents more bad examples to copy. Fix how the two components coordinate.

### What belongs in the agent instruction file?

Before the first rule in a new codebase, create the rule-to-enforcer table and list the protected guard files described below. Keep one row per rule. Remove the row when the mistake becomes impossible.

| Rule | Level | Enforced by |
|---|---|---|
| Only the settings module reads environment variables. | L3 | Lint rule on environment access |
| Code in one runtime cannot import code from the other. | L1 (M14), L3 backstop | Separate build targets that forbid the edge and a required CI dependency check |
| Decide whether a new feature deserves its own folder. | L5 | No automatic check. The decision requires judgment about the feature’s scope. |

**M37 Rule-to-enforcer table check** reconciles the named enforcers with the rule registry. A file can exist without ever running. Follow its invocation into each required build, then compare a recorded refusal with an accepted change. A deterministic check that a decision was recorded cannot assess the decision itself. Every new L5 row must explain why stronger levels cannot work. Record the initial L5 row count when you adopt the table. Any increase requires a separate guard change approved by the human owner (M31).

Only a person may raise the line budget for prose outside the table. M37 also rejects new prose files outside allowed folders. Agents put design notes in the change description and add prose documents only on request. See **6. Giving agents organizational knowledge**.

## What must a new check prove?

The area owner writes the check and refines it until it flags the same cases they would flag in review.

Give the reader enough information to fix the problem from the message alone. For example, if the project exposes `settings.timeout`, a lint error could read as follows.

> Environment access rule failed at `src/client.py:42`. Replace the direct environment read with `settings.timeout`. The settings module validates timeouts before clients use them.

Name the rule and give the path to the offending file or symbol. Point to an existing file, type or function the agent can use instead. Explain the reason in one sentence. Avoid hedges like “consider,” “may want to” and “as appropriate.”

For an unsafe shortcut, name the module that owns the supported path so the agent knows where to extend it. If the check requires human review, tell the reviewer why.

**M36 Rule admission test** requires evidence for every rule.

1. Copy a real violation from a past change and record its commit. Only a human-marked preventive rule may use a constructed violation.
2. Run the check against that example. It must fail with the expected message and name an existing fix.
3. Run a valid case as close as possible to the violation. It must pass.
4. Store both examples beside the rule and rerun them whenever the rule changes.

### Does the check reach the new path?

Suppose the import rule covers the web app but skips a scheduled job. Adding the job’s directory to a filter proves little if the checker cannot resolve the imports in that build. In an authorized, isolated trial, use the job’s actual package layout, aliases and build settings. Hold the file and call `qualifies(points)` fixed. Change only how the name is bound.

| Import in the scheduled job | What to establish before the repair | What to require afterward |
| --- | --- | --- |
| `from delivery.internal import eligible as qualifies` | Show whether the old job skipped the file or accepted the private import. | The checker names this file and forbidden module, points to the public entry and blocks the affected merge route in enforce mode. |
| `from delivery import eligible as qualifies` | Confirm the supported call works. | The same required job inspects the file and accepts the public call, even if the entry point re-exports the same function. |

Follow both cases through the same change filters, build target and required host check. Retain the before and after output, including the files examined and the reason for rejection. A missing dependency, a syntax error or a failure in another job proves nothing about this rule. If the path is already blocked for the intended reason, keep that safeguard. If the checker cannot resolve the import, use the build’s dependency information or enforce visibility in the package itself.

For a read-only audit, inspect existing records. Where proof is missing, propose the two cases and expected results without editing the target or starting jobs.

## When should a check block a change?

Give every rule an owner. Record its mode and the date it entered that mode. [M31](11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m31) defines three modes.

| Mode | Effect |
|---|---|
| Off | Ship the check’s code without running it. |
| Observe | Log every case that would fail. Block nothing. |
| Enforce | Reject any violation outside the baseline. |

**New codebase.** Start adopted checks with empty baselines as their boundaries appear. A project with no prior violations needs no allowance for old ones.

**Existing codebase.** Run each new check in observe mode first while keeping existing protections active. The owner reviews the log, fixes false positives and switches to enforce when false positives are rare.

At enforcement, record existing violations in a baseline. Match each violation by rule and content across verified file moves, and count duplicate occurrences separately so copying a file cannot hide a new violation.

After each merge, have the check’s own tool remove resolved entries and lower counts. This **ratchet** blocks new violations while old ones disappear, and at zero every violation fails. Adding an entry or raising a count requires a separate guard change by a human owner.

### Can a smaller baseline hide a new violation?

Suppose the trusted baseline contains one direct environment read in the importer and two in a retired command. The change moves the importer, removes the command and copies the read into a new worker. The total falls from three to two. Only the moved read has a match. Fail the new worker. Even if both copies sit in the importer, the same original occurrence cannot cover both.

Match by rule, verified file identity and normalized content. Use each match once. A line number changes when someone reformats code. A content match alone cannot distinguish a move from a copy. Check the diff and the surviving source. Leave an ambiguous move for review. A tool-generated reduction qualifies for normal merge only if each remaining occurrence is accounted for.

### Did this session verify the commit?

Under this convention, each commit needs a **commit stamp** recording how it was verified. An explicit `none` makes unverified commits easy to query. A missing stamp leaves the question unanswered.

If missing local verification makes failures hard to trace, adopt the commit gate in the same modes as other checks. Reuse existing session records where they provide the same evidence. The gate asks only whether this session ran the review or verification step before committing. The example gate allows two exceptions to local verification.

- **Explained bypass.** State why verification was skipped in the commit message. Record `none` and the reason in the stamp.
- **Anti-stall.** For example, after two blocked commit attempts in one session, allow the next local commit if policy permits and record the bypass.

Both leave a queryable trace. This gate provides local feedback. Its bypasses allow unverified commits, so it cannot count as an L3 block on unverified work. Neither may bypass merge checks, protected paths or required human approval. A verdict applies to one commit. For reuse after a patch, see **Decide whether an old verdict survives a new patch** in **8. Review, integration and release**.

## Who can change a guard?

Under **M35 Checks read from the base branch**, CI runs guards from the base commit. Put guard edits in a separate change. A human owner must approve and merge it. **An agent never merges a guard change.**

A base workflow can still run a candidate’s helper. For example, CI loads an unchanged job but that job imports a filter from the proposed revision. The filter drops the worker directory, so the new read escapes. Follow the job through includes, selectors, scripts, plugins, dependencies, fixtures and the identity allowed to post the required status. Run trusted checks against the proposed source. Keep that status authority out of the proposed code’s reach.

When changing the check itself, run both versions separately against the same candidate. Show which failures each would catch. For the first commit, have the owner establish the trusted checks and host protections before accepting agent changes. An existing independently protected runner can supply the same boundary.

Protect checks and their rule data, the CI configuration that runs them, baselines, exceptions, review guidance, the agent instruction file and skills. Include control tool helpers that select the build or determine whether evidence counts. Before shipping a review skill change, score it against past faults with **M40 Reviewer eval set**. See **8. Review, integration and release** for reviewer evaluation and normal merge conditions.

Apply these rules to changes that touch protected files or an inline exception.

- **Automatic baseline reductions.** Compare entries individually after verified moves. Normal merge rules apply when the check’s tool only removes entries or lowers counts. Removing three old violations cannot authorize a new one.
- **A new rule with mechanical fixes.** One correction may introduce a rule and mechanically reduce its violations to zero. It cannot weaken or remove existing checks. All other checks still run from the base branch. A human owner still approves and merges.
- **Generated files.** For files designed to change with code, such as a generated exception ledger, M18 compares the output with trusted regeneration. Only a pure mirror with unchanged protected inputs can follow ordinary rules. Changing an exception or other protected source still needs the owner.
- **Inline exceptions.** When the exception must share the offending line, submit just that statement and its annotation for independent owner review (M38). Keep unrelated work separate.

### When can a line bypass a rule?

**M38 Exceptions as architecture changes** limits each exception to one rule on the offending line. Include the rule name, reason, expiry date and approving person. Reject missing fields, unknown rules, expired exceptions and exceptions covering a file, folder or all rules.

Require a short design record explaining why the supported path fails and check whether the rule itself should change. The human rule owner must approve and merge the exception and cannot be the change author.

For a hotfix, create the blocking follow-up and set the expiry before merge. Only ordinary review can wait. Required owner approval and countersignatures still apply.

Treat renewal as a new exception. Ratchet the exception count per rule. When a reason repeats, apply the correction ladder to the underlying mistake.

## Which comments can stay?

In application source, M22 permits only legal and generated headers plus approved exception lines. Express public contracts in types, tests and examples, and preserve any legally required notice.

In files outside M22, keep only legal headers, explanations of externally imposed behavior, tool directives, public interface contracts and links to issues or standards.

During authorized cleanup, keep deletion separate from independent review. One option uses two roles.

1. An independent reviewer proposes comment deletions and reports the symbols that need work without changing the application.
2. The main agent audits the report, keeps any permitted comments flagged in error and fixes trivial issues directly. For the rest, address what made the comment necessary.

If a comment explains surprising code, improve the names, types or design. For a constraint, propose the cheapest check that enforces it. Implement it only with approval, obtained in advance for unattended runs. Report constraints left unenforced.

See **Comment kinds that may stay** and **Comment pass with two roles** in Reference C.

## How do you retire an old pattern?

Schedule the migration. Every surviving example, including a compatibility layer, gives agents another place to copy from.

1. **Block new copies.** Once the check has passed observation, enforce it with a baseline of current violations.
2. **Pin current behavior.** Capture it with a characterization test, a snapshot or an old-versus-new comparison. A type check alone cannot prove behavior stayed the same.
3. **Remove unnecessary code.** Check for dynamic and outside callers. Remove dead code, redundant validation and wrappers that add no behavior.
4. **Migrate every caller and delete the old implementation together.** Script bulk edits, then search files for uses the rename missed.
5. **Reduce the baseline to zero.** Verify that the reference check also counts zero uses of the old path.

### What if callers cannot move together?

- **Large internal migration.** Use **M32 Legacy marker with expiry and close-out**. Mark the old path as legacy and name its replacement, owner and expiry date. Reject new references. Remove the old path by expiry. After that date, builds of the main branch fail if it remains.
- **Outside contract.** If outside users depend on the interface or the project cannot absorb a coordinated breaking change, a person may approve marking it as an outside contract. Retire it on the outside users’ timeline.

Before closing the migration, remove the old implementation, its dependency, the forked path, tests specific to the old path, its feature flag and rule text naming it. See [Migration close-out checklist](13%20Reference%20C%20-%20Procedures%20and%20checklists.md#migration-close-out-checklist) in Reference C.

### Which refactors are worth keeping?

Leave clear, local code alone. Keep a refactor only if readers have fewer layers to trace or less hidden state to remember. Revert cleanups that fail to improve readability.

For anything larger than a local tidy-up, follow **Refactoring steps against a behavior pin** in Reference C. Pin behavior, remove unnecessary code and reshape the rest in small steps. Keep the behavior checks passing at every step. Run the actual artifact to confirm its behavior stayed the same.

If you uncover a bug or missing feature, ship the refactor with behavior unchanged first. Fix the bug or add the feature separately. For a redesign, follow the feature procedure in **3. Making an existing codebase agent-ready**.

### Which unused code can you delete in this change?

Make the smallest change that meets observed needs. Keep the interface the same size or smaller as you add capability.

- Cut unnecessary code before polishing it. Keep validation at each trust boundary. Avoid repeating it inside the same trusted domain.
- Make each decision once. Pass the result as a value that represents all valid outcomes.
- Delete unused exports and orphan files. **M33 Unused export and orphan detector** rejects changes that add unused interfaces or leave exports with no callers.
- Remove redundant instructions and excess templates. Delete reference documents that contain no unique information, including any leftover stubs.

### When can cleanup run unattended?

Use [chapter 9’s supervised trials](09%20Progressing%20toward%20autonomous%20engineering.md#audit) before automating cleanup. Keep manual changes if they meet demand. When recurring work justifies a schedule and M26 and M40 are enforced, use **M34 Nightly deepening automation** to pick a few overdue baseline entries each night and open one small draft change per item, each with behavior pinned. By default, unattended automation cannot merge its own changes. See **9. Progressing toward autonomous engineering** for setup and **8. Review, integration and release** for merge conditions.

## Which checks and rules can you retire?

Schedule a recurring review of observe logs, baseline trends, bypass and exception traces, and the L5 row count. Investigate growth. Frequent bypasses can mean the gate is wrong or agents routinely skip verification. Repeated exceptions and growing lists of instructions can reveal corrections that still need checks.

| Remove | When |
|---|---|
| A test | It misses broken behavior or duplicates an interface test. |
| A verification step | It has caught nothing **and** a faster check covers the same cases. |
| A checklist item or written instruction | A stronger mechanism enforces it or the code it protected is gone. |

Before removing anything, compare the old and simpler paths on the same past violation and a valid neighbor. Include a failure only the old control could catch. If coverage falls, restore it. Silence may mean the rule never ran. Preserve mandatory checks and owner approval for guard changes. See [chapter 10](10%20Improving%20the%20engineering%20system.md) for removal trials and Reference A for M31 through M40.

[Contents](00%20Start%20here.md) · Continue reading [6. Giving agents organizational knowledge](06%20Giving%20agents%20organizational%20knowledge.md) →

**Capability.** Trusted checks catch recurring mistakes across callers, accept legitimate changes and keep exceptions within their approved scope.

## Audit

**Scope.** Cover serious faults, repeated mistakes and each adopted or claimed rule across the changes and delivery routes in scope. Include local hooks, CI, host policy, baselines, exceptions, guard changes and cleanup jobs.

**Inventory.** Derive rules from reviewer corrections, reverts, incidents, comments and suppressions as well as instructions and registries. Reconcile with build scripts, job selection, protected paths, merge records and observed bypasses. Follow unmatched entries in both directions.

**Gaps.** Stay read-only. Distinguish deliberate observation from ineffective enforcement and missing access from a proven bypass. For new projects inspect the initial trusted checks and preventive examples. Leave unobserved refusals and future cleanup runs open.

**Coverage.** Identify each rule or repeated decision, owner, effective level, mode, covered routes, trusted source, observed result and remaining exposure. Group only controls with the same proof. Preserve individual exceptions, inapplicable cases and unknowns.

### CH-03.A Distinguish a move from a copy

**Trace.** Compare each baseline entry with actual violations before and after a change. Check rule identity, file moves, normalized content, duplicate counts, mode changes and the tool that produced any reduction (M31).

**Flag.** An enforced rule admits an unmatched copy because totals fell, a move masks a surviving original or resolved entries can be reused for new work.

**Keep.** Retain verified moves and tool-only reductions that introduce no new occurrence. A warning in observe mode is expected.

**Fix.** Require one match per occurrence. Show a move alone succeeds and the same move plus a copy fails even when another file is deleted.

### CH-03.B Find the cause of repeated corrections

**Trace.** Check the response to serious first faults. Group repeated corrections across features by the decision involved and compare the avoidable harm and effort. Follow the supported alternative, named enforcer and effective [L1–L6 level](01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most) on each route (M22, M37, M39).

**Flag.** A serious fault waits for a second incident, a rule points to a missing check or repeated advice leaves the same preventable mistake reachable.

**Keep.** Retain explicit judgment where automation would reject legitimate work. Preserve required notices and valid scheduling with a tested purpose.

**Fix.** Remove the cause at its owner or extend the existing control. Compare the repeated fault with the closest legitimate use and check that the remedy is discoverable without the old conversation.

### CH-03.C Verify what each rule catches

**Trace.** Compare the original fault and a valid near miss (M36) through each affected build and merge route. Match the selected files, resolved references, diagnostic and required status to both changes. Check the owner’s preventive examples and the move from observation to enforcement.

**Flag.** The required job skips the affected file, misses the fault, rejects the supported call or fails for an unrelated reason that the report credits to the rule.

**Keep.** An owner-approved constructed fault can test a new boundary. A language restriction with equivalent evidence can replace a lint rule.

**Fix.** Propose [a paired check on the affected path](#does-the-check-reach-the-new-path). Compare old and corrected output for a realistic bypass and a sanctioned use. Require the intended diagnostic only for the bypass and confirm the host blocks it when enforcement begins.

### CH-03.D Trace the judge to its trusted source

**Trace.** Follow each required result from protected revision through selected jobs, plugins, imported scripts, fixtures and status publisher to host enforcement. Check alternate merge routes and guard edits against M35 and chapter 8.

**Flag.** Candidate code can omit its own check, publish the trusted pass or change a guard without the required human approval and merge.

**Keep.** Retain independently protected checks that cover the same source. Accept a new rule with only its permitted mechanical fixes under human control.

**Fix.** Protect the first mutable input or missing route. Compare a change that weakens its own check with a clean product change. Only the latter should pass on ordinary authority.

### CH-03.E Check exceptions and bypasses

**Trace.** Match inline suppressions, configuration exclusions and generated ledgers to rule, scope, decision, independent approver and expiry (M38). Compare local commit stamps and bypasses with actual merge requirements.

**Flag.** A waiver covers unrelated lines, an expired exception still applies, a guard author approves their own exception or an unverified local commit bypasses required review.

**Keep.** Retain a narrow current exception whose neighbor remains checked. An explained local bypass can coexist with enforced merge checks.

**Fix.** Narrow the exception and restore the missing owner or expiry check. Confirm the approved line alone passes while its neighbor and the expired case fail.

### CH-03.F Verify retirement and unattended cleanup

**Trace.** Follow legacy references through dynamic consumers, public contracts, dependencies, flags and expiry. Inspect maintenance drafts, behavior pins, independent review and evidence used to retire checks (M32–M34).

**Flag.** Cleanup deletes an active contract, a retired path remains copyable beyond expiry, automation changes guards or a required fault goes undetected after removing a check.

**Keep.** Retain supported external contracts, useful wrappers and manual cleanup. An unused job need not be replaced if a simpler check catches the same failures.

**Fix.** Block new uses before migration. Confirm live callers still work, remaining references reconcile and the previous failure is caught. Limit automated cleanup to proven, reversible drafts.
