# 5. Engineering constraints

<a id="ch-03"></a>

[Contents](00%20Start%20here.md) · [CH-03](#audit) · [6. Giving agents organizational knowledge](06%20Giving%20agents%20organizational%20knowledge.md) →

When an agent copies an old import, a reminder in one conversation changes little. Teach the build to reject new imports of the legacy serializer. Record the existing callers and let that list shrink as the migration progresses (M31, M32). Read the check from the base branch so a change cannot weaken its own test (M35).

An agent reads an environment variable outside the settings module. You ask it to use the module. A week later, another change makes the same mistake. **On the second occurrence, change how the codebase handles settings.** Can you restrict environment access to the settings module? If the language still allows direct reads elsewhere, add a lint check that points to the settings module.

## Which mistakes deserve a rule?

In an existing codebase, tackle the most frequent repeated mistake first. Group changes by the constraint they broke. Look for review comments that people keep making, recent commits and reverts, workaround comments, instructions agents skip, repeated exception reasons, growing baselines and violations logged in observe mode.

Use **Pattern extraction and replay** in Reference C to answer two questions.

- **Is there an unwritten rule?** Keep a candidate only if the mistake occurred in two separate changes, a reviewer can spot it in a diff and the proposed check rejects the original mistake while accepting a valid near miss.
- **Why did review miss an incident?** Replay the change with independent bug finders. If they catch the fault, fix the review process. The miss alone gives you no reason to add a rule.

A human may mark a rule **preventive** for a brand-new boundary with no history of mistakes. In that case, one constructed violation can stand in for the two real occurrences.

The agent skill **M39 Correct architecture at the highest level** finds recurring mistakes, chooses a correction and proves it works.

## How can you prevent the next occurrence?

Follow the correction ladder from **1. How agents work with software**. Stop at the first level that prevents or catches the mistake.

| Level | Action |
|---|---|
| L1 Structure | Give each piece of state one owner and each task one supported path. Hide internals so invalid references fail. Generate synchronized lists from one source. Delete obsolete examples agents might copy. See **2. Designing for change**. |
| L2 Types | Define types that make the invalid state impossible to express. |
| L3 Static checks | If the code still builds, ban the pattern with a lint rule or another static check. By default, run it in continuous integration (CI) on every change. |
| L4 Tests and verification | Test observable behavior. Fix or delete tests that pass when behavior breaks or fail when only internals change. |
| L5 Skills and written rules | Prefer a skill or automated reviewer that looks for the fault. Skills guide agents but cannot guarantee compliance. Reserve written instructions for judgment calls. Make them prominent and show an example of the failure. |
| L6 Human review | Ask a person to catch the mistake temporarily while you look for a stronger safeguard. A missed review comment leaves no failure signal. |

If an L3 check must run before any commit exists, use a **blocking hook**. The program running the agent calls the hook at a fixed point, such as when the agent reports completion. Failure stops the agent from proceeding.

If structure alone solves the problem, stop there. Remove duplicate instructions once a stronger mechanism enforces them. Reference C shows how to choose a level in **Worked example: settings read from the environment** and **Corrections lifted to the right level**.

### How does a local workaround spread?

An agent adds a timing call to hide a visible glitch, leaves a comment deferring the fix and says the fix is too large. Treat that claim as a request for a decision.

| Where the workaround appears | What blocks it |
|---|---|
| At the original site | M22 flags both the timing call and the deferral comment. |
| In shared or platform code, where it looks supported | M20 and M22 reject changes that add a workaround call. |
| Across the codebase | M19 and M31 block new copies while you remove existing ones. |

In this example, one component issued step-by-step commands while the other declared the state it wanted. Timing calls slowed the product and gave agents more bad examples to copy. Fix how the two components coordinate.

### What belongs in the agent instruction file?

Before the first rule in a new codebase, create the rule-to-enforcer table and list the protected guard files described below. Keep one row per rule. Remove the row when the mistake becomes impossible.

| Rule | Level | Enforced by |
|---|---|---|
| Only the settings module reads environment variables. | L3 | Lint rule on environment access |
| Code in one runtime cannot import code from the other. | L1 (M14), L3 backstop | Separate top-level folders and a CI dependency check |
| Decide whether a new feature deserves its own folder. | L5 | No automatic check. The decision requires judgment about the feature’s scope. |

**M37 Rule-to-enforcer table check** verifies that each named enforcer exists. Every new L5 row must explain why stronger levels cannot work. Record the initial L5 row count when you adopt the table. Any increase requires a separate guard change approved by the human owner (M31).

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

## When should a check block a change?

Give every rule an owner. Record its mode and the date it entered that mode. **M31 Rule lifecycle: mode and baseline** defines three modes.

| Mode | Effect |
|---|---|
| Off | Ship the check’s code without running it. |
| Observe | Log every case that would fail. Block nothing. |
| Enforce | Reject any violation outside the baseline. |

**New codebase.** Enforce day-one rules immediately with empty baselines.

**Existing codebase.** Run every new rule or gate in observe mode first. The owner reviews the log, fixes false positives and switches to enforce when false positives are rare.

At enforcement, record existing violations in a baseline. Match each violation by rule and content across verified file moves, and count duplicate occurrences separately so copying a file cannot hide a new violation.

After each merge, have the check’s own tool remove resolved entries and lower counts. This **ratchet** blocks new violations while old ones disappear, and at zero every violation fails. Adding an entry or raising a count requires a separate guard change by a human owner.

### Did this session verify the commit?

Every commit needs a **commit stamp** recording how it was verified. An explicit `none` makes unverified commits easy to query. A missing stamp leaves the question unanswered.

Roll out the commit gate in the same modes as other checks. It asks only whether this session ran the review or verification step before committing. An enforced gate allows two ways through.

- **Explained bypass.** State why verification was skipped in the commit message. Record `none` and the reason in the stamp.
- **Anti-stall.** After two blocked commits in one session, allow the next commit.

Both leave a queryable trace. A verdict applies to one commit. For reuse after a patch, see **Decide whether an old verdict survives a new patch** in **8. Review, integration and release**.

## Who can change a guard?

Under **M35 Checks read from the base branch**, CI runs guards from the base commit. Put guard edits in a separate change. A human owner must approve and merge it. **An agent never merges a guard change.**

Protect checks and their rule data, the CI configuration that runs them, baselines, exceptions, review guidance, the agent instruction file and skills. Before shipping a review skill change, score it against past faults with **M40 Reviewer eval set**. See **8. Review, integration and release** for reviewer evaluation and normal merge conditions.

Apply these rules to changes that touch protected files or an inline exception.

- **Automatic baseline reductions.** Compare entries individually after verified moves. Normal merge rules apply when the check’s tool only removes entries or lowers counts. Removing three old violations cannot authorize a new one.
- **A new rule with mechanical fixes.** One correction may introduce a rule and mechanically reduce its violations to zero. It cannot weaken or remove existing checks. All other checks still run from the base branch. A human owner still approves and merges.
- **Generated files.** For files designed to change with code, such as a generated exception ledger, M18 makes CI fail if the file differs from what its source generates.
- **Inline exceptions.** When the exception must share the offending line, submit just that statement and its annotation for independent owner review (M38). Keep unrelated work separate.

### When can a line bypass a rule?

**M38 Exceptions as architecture changes** limits each exception to one rule on the offending line. Include the rule name, reason, expiry date and approving person. Reject missing fields, unknown rules, expired exceptions and exceptions covering a file, folder or all rules.

Require a short design record explaining why the supported path fails and check whether the rule itself should change. The human rule owner must approve and merge the exception and cannot be the change author.

For a hotfix, create the blocking follow-up and set the expiry before merge. Only ordinary review can wait. Required owner approval and countersignatures still apply.

Treat renewal as a new exception. Ratchet the exception count per rule. When a reason repeats, apply the correction ladder to the underlying mistake.

## Which comments can stay?

In application source, M22 permits only legal and generated headers plus approved exception lines. Express public contracts in types, tests and examples, and preserve any legally required notice.

In files outside M22, keep only legal headers, explanations of externally imposed behavior, tool directives, public interface contracts and links to issues or standards.

Separate deletion from independent review. One option is to split the work between two agents.

1. An independent reviewer deletes comments and reports the symbols that need work. The reviewer leaves application code untouched.
2. The main agent audits the report, restores any of the kinds permitted for that file deleted in error and fixes trivial issues directly. For the rest, address what made the comment necessary.

If a comment explains surprising code, improve the names, types or design. For a constraint, propose the cheapest check that enforces it. Implement it only with approval, obtained in advance for unattended runs. Report constraints left unenforced.

See **Comment kinds that may stay** and **Comment pass with two roles** in Reference C.

## How do you retire an old pattern?

Schedule the migration. Every surviving example, including a compatibility layer, gives agents another place to copy from.

1. **Block new copies.** Once the check has passed observation, enforce it with a baseline of current violations.
2. **Pin current behavior.** Capture it with a characterization test, a snapshot or an old-versus-new comparison. A type check alone cannot prove behavior stayed the same.
3. **Remove unnecessary code.** Delete dead code, wrappers with one caller and redundant validation before adding anything.
4. **Migrate every caller and delete the old implementation together.** Script bulk edits, then search files for uses the rename missed.
5. **Reduce the baseline to zero.** Verify that the reference check also counts zero uses of the old path.

### What if callers cannot move together?

- **Large internal migration.** Use **M32 Legacy marker with expiry and close-out**. Mark the old path as legacy and name its replacement, owner and expiry date. Reject new references. Remove the old path by expiry. After that date, builds of the main branch fail if it remains.
- **Outside contract.** If outside users depend on the interface or the project cannot absorb a coordinated breaking change, a person may approve marking it as an outside contract. Retire it on the outside users’ timeline.

Before closing the migration, remove the old implementation, its dependency, the forked path, tests specific to the old path, its feature flag and rule text naming it. See **Migration close-out checklist** in Reference C.

### Which refactors are worth keeping?

Leave clear, local code alone. Keep a refactor only if readers have fewer layers to trace or less hidden state to remember. Revert cleanups that fail to improve readability.

For anything larger than a local tidy-up, follow **Refactoring steps against a behavior pin** in Reference C. Pin behavior, remove unnecessary code and reshape the rest in small steps. Keep the behavior checks passing at every step. Run the actual artifact to confirm its behavior stayed the same.

If you uncover a bug or missing feature, ship the refactor with behavior unchanged first. Fix the bug or add the feature separately. For a redesign, follow the feature procedure in **3. Making an existing codebase agent-ready**.

### Which unused code can you delete in this change?

Make the smallest change that meets observed needs. Keep the interface the same size or smaller as you add capability.

- Cut unnecessary code before polishing it. Add validators, parsers and defensive checks only when the specification requires them.
- Make each decision once and pass the result along as a simple flag.
- Delete unused exports and orphan files. **M33 Unused export and orphan detector** rejects changes that add unused interfaces or leave exports with no callers.
- Remove redundant instructions and excess templates. Delete reference documents that contain no unique information, including any leftover stubs.

### When can cleanup run unattended?

Run the cleanup by hand until people trust it. Then use **M34 Nightly deepening automation** to pick a few overdue baseline entries each night and open one small draft change per item, each with behavior pinned. By default, unattended automation cannot merge its own changes. See **9. Progressing toward autonomous engineering** for setup and **8. Review, integration and release** for merge conditions.

## Which checks and rules can you retire?

Schedule a recurring review of observe logs, baseline trends, bypass and exception traces, and the L5 row count. Investigate growth. Frequent bypasses can mean the gate is wrong or agents routinely skip verification. Repeated exceptions and growing lists of instructions can reveal corrections that still need checks.

| Remove | When |
|---|---|
| A test | It misses broken behavior or duplicates an interface test. |
| A verification step | It has caught nothing **and** a faster check covers the same cases. |
| A checklist item or written instruction | A stronger mechanism enforces it or the code it protected is gone. |

Reference A gives the build specifications for M31 through M40.

## Audit

**Decision.** Does the guard catch a new violation disguised as a move?

**Inspect.** Compare the baseline, diff and CI result for a moved violation and a second copy. Match by rule and content, then count occurrences.

**Gap.** A copy passes an enforced rule without an approved exception, even though the total violation count fell.

**Accept.** A verified move preserves the count and an extra copy fails. Any matching method that distinguishes them works.
