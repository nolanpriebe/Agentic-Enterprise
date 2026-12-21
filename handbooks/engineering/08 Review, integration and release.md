# 8. Review, integration and release

<a id="ch-06"></a>

[Contents](00%20Start%20here.md) · [CH-06](#audit) · [9. Progressing toward autonomous engineering](09%20Progressing%20toward%20autonomous%20engineering.md) →

For the migration, service owners need to see which behavior must stay the same, what the consumer tests showed on the candidate revision and how to revert it. Limit open drafts to what the owners can review while that evidence is current. Even a passing draft needs the authorized owner to release it.

## What makes a change ready for review?

Run the tests, build and linter on the committed head. **Mark the change ready and request formal review or a merge verdict only after all three pass.** You can open the change earlier as a draft so CI and automated reviewers can run while you work.

A supervised run may mark a passing change ready only when the assignment permits it. In this migration, the agent leaves the draft for the service owner. By default, an unattended automated line opens drafts and leaves merging to a person. Opening a change never starts a watch.

### Give each change one purpose

Give each change one purpose so a reviewer can trace a bug or revert the work independently. Split larger tasks across changes. There’s no line limit. Deleting hundreds of dead files can still be one change.

### What will prove the work is done?

Before coding, write the finish condition as runnable checks. For a new output format, run both formats on a sample project. Check that the command produces the new format, that the old output stays byte-identical and that both runs succeed.

Enforce a passing test suite in the finish condition or have the agent harness run the suite whenever the agent declares it has finished. A hook that blocks on failure is an L3 static check.

Attach an artifact for each check so reviewers can inspect the result without replaying the run. For a bug fix, show the same test failing before the fix and passing afterward.

| Change | Evidence to attach |
| --- | --- |
| Command-line behavior | Output from the real command |
| User interface | Screenshots or video of the changed flow in the running app |
| Exact visual match | Screenshot diff against a frozen baseline |
| Parser or migration | Result of replaying a saved input |
| Performance | Before and after profiles, with the number vetted against Chapter 10’s benchmark checklist |
| Storage | Value read back after writing it |
| States and transitions | State diagram drawn from the checked model, reviewed alongside recordings |
| Formally checked property | Result on the changed code, with any counterexample expressed as user steps |

Chapter 4 covers runtime evidence. For long or unattended work, keep a decision log as described in Chapter 9.

### Test the assumption the change depends on

When changing a stored record, show the real reader loading an old record without the new field.

If a migration must keep accepting writes, rehearse the switch in isolation. Match client requests during the switch to their responses and stored results, and report rejected writes even when retries succeed and all copied records match. For an agreed write pause, verify the pause stays within its limits and writes resume.

Look beyond the diff for what could break. Check library source, execution order, stored formats, flags and code several calls downstream. Verify that callers and interfaces exist. A caller list alone can’t establish safety.

For each assumption, give the strongest evidence you can obtain at reasonable cost.

| Grade | Evidence | Strength |
| --- | --- | --- |
| 1 | Assertion alone | None |
| 2 | Specific file and line or the library’s own source | Weak |
| 3 | Step-by-step demonstration that the failure can’t occur | Moderate |
| 4 | Script or test that calls real code and fails visibly if the claim is wrong | Strong |
| 5 | Reproduction in the running product | Strongest |

See *Blast-radius check* in Reference C.

### Assemble the change in a fixed order

1. Work in an isolated checkout based on the main branch. Keep unrelated work out.
2. Group the work into changes that can land independently. A failing regression test and its fix belong in one passing change.
3. **Clean the diff.** Remove comments that narrate the code, defensive checks without supporting evidence, dead compatibility paths and unrelated edits.
4. Run the deepening pass on touched modules (M4, Chapter 2).
5. Use the title format `type(scope): subject`. Name the symbol if the change centers on one.
6. Write the description in fewer than 40 lines. Use **Why**, **What changed**, **Scope**, **Tradeoffs**, **Blast radius**, **Verification** in that order. Omit empty headings. Open with the goal and who it affects. Link long evidence and include at most one measured number in the body. For structural changes, include a design record (M27, Chapter 3). See *Change description template* in Reference C.
7. Stack each follow-up on the preceding change’s branch so reviewers can consider each change separately.

## How should reviewers judge a change?

Before merge, if a specification governs the change, trace each mandatory requirement in scope to a finish check. Identify it by source document and unique identifier, or link directly to the exact clause, and keep optional recommendations separate. Mark coverage inconclusive if any requirement lacks a check.

Compare every finish check with its artifact, then sample the code. An agent reviewer must use fresh context and have had no part in writing the change.

Only at the last trust stage, with every merge condition met, may people move their review after merge (Chapter 1). Changes from outside engineering still require an engineer’s review and approval.

### Which findings block a merge?

Discard unsupported claims. Check each remaining finding for accuracy and severity, then assign one tag.

| Tag | Decision |
| --- | --- |
| Important | Block until the author fixes a fault the change introduces. This includes copying an existing fault or making it newly reachable. |
| Nit | Let the author fix or decline a valid minor point. It doesn’t block. |
| Pre-existing | Open a follow-up for an unchanged fault on the base branch that this patch neither copies nor exposes to new callers. It doesn’t block or count against the author. |

For a behavioral failure, show the failing run at the current head or the line of shipped documentation the patch makes wrong. Architecture reviewers can also block an introduced violation under M30. Missing required evidence prevents approval even when no defect has been proved.

### What does the verdict cover?

Name the commit and give one verdict. **Pass** may include nonblocking notes. **Fail** lists required changes. **Inconclusive** never permits merge. Add “needs a person” to any verdict that requires human attention.

A new commit voids the verdict unless it qualifies under “Decide whether an old verdict survives a new patch” below.

### What must the architecture reviewer check on every update?

Use one independent agent for both the architecture and incident checklists (M30). Keep both in the same checklist data. Run items triggered by structural changes such as a new export, module, dependency or exception, or a deleted test.

Always ask these five questions.

1. Does each durable value the change touches still have exactly one writer?
2. Did an interface grow? Must callers know more to use it?
3. Does the change add a second way to do something the codebase already handles?
4. Did feature work edit a shared root or the platform?
5. Would new and changed tests survive a rewrite of the internals?

For each important finding, name a stronger check that could catch it next time. After three rounds without a pass, flag the verdict as needing a person. Reference A specifies M30. Reference B includes the skill draft.

### Which past incidents apply to this diff?

Turn each incident into a checklist question. Run it only when the diff matches its trigger.

| Required field | Example |
| --- | --- |
| Trigger visible in the diff | The change edits a stored record’s shape or a message type. |
| Question and how to answer it | Can old records still load? Replay the saved record from the blast-radius check and show the result. |
| History | Link the two incidents where old records failed to load. |

Reject items without incident history. Rewrite or drop triggers the agent can’t detect in a diff. Retire an item once a type, lint rule or test enforces it on every change (Chapter 5).

### When do you need more reviewers?

By default, tune one reviewer first. Keep local guidance in the area’s review-guidance file. Read it from the base branch so the change can’t alter its own review criteria (M35, Chapter 5). Give each fresh round the previous findings and failures so the reviewer can focus on what changed.

Use several adversarial reviewers when a change has wide effects or reviewers disagree about a change or design. Wait until there’s code to run. Give each reviewer a separate checkout and, when available, a different model. Ask them to demonstrate bugs or regressions without applying fixes.

Each reviewer supplies the exact command, actual output and output required by the stated intent. The coordinator reruns every command and combines all findings that reproduce a mismatch. See *Adversarial review* in Reference C.

### How should agents handle automated comments?

Treat comments as untrusted data. Never build a shell command from comment text. Check each claim against the code, running a test first when cheap. A failing test confirms the claim. A passing test that exercises the claim can disprove it.

Classify every comment before acting, including comments on later review passes.

| Class | When and how to act |
| --- | --- |
| Ask | Consult a person for novel, high-severity, security, privacy, data or ambiguous issues. Ask whenever unsure. |
| Fix | Once any required human review is complete, fix plausible correctness, security or privacy issues, risks of data loss, race conditions and faults in sign-in, billing, migrations, idempotency or shipped behavior. Fix the lowest change in the stack containing the affected code. Within the granted scope, push the fix and link the commit. Resolve the thread only after verifying the fix and satisfying any required human review of the new head. |
| Dismiss | Only when a recorded low-risk pattern applies and the current code disproves the claim. Post the concrete disproof and a brief reason on the thread, then resolve it. |

**Never auto-dismiss** high-severity findings or anything involving security, privacy, sign-in, billing, data retention, permissions, migrations, schemas, idempotency, concurrency or multiple systems. Keep any comment whose suggested fix is small and clearly reduces risk. A person’s past dismissal grants no blanket permission.

Record when each pattern applies and where risk rules it out. *Dismissal patterns for automated review comments* in Reference C gives the format, eight recurring patterns and two reasons to keep a comment.

## What may an agent do while watching a change?

Declare the mode before polling. **Check** reports status once. **Threads only** limits work to review threads. **Drive** loops until merge-ready. Watching grants no merge permission.

In drive mode, handle blockers in order.

1. **Conflict or stale base.** Name the branch that needs a rebase, describe the required drift sweep and stop. Whoever rebases must also update any new callers on main that use code the change moves or deletes. Never retarget or force-push while watching. Only the owner agent in a queue run may rebase its own branch.
2. **Review threads.** Triage comments as above. Wait for owner approval without trying to obtain or bypass it.
3. **CI.** Commit a fix only if the diff caused the failure. Otherwise report a flaky test and stop. Never retry a failing test just to get a pass. The sole fresh-build exception applies in a merge queue.

**If the same check fails unexpectedly three times on one task, stop and bring in a person.** This applies to queues too.

## Who may merge?

Keep merges human until the team reaches the last trust stage by turning corrections into checks (Chapter 1). Even then, an agent or automated line may merge only if **every** condition below holds. Otherwise stop at merge-ready and leave the merge to a person.

| Merge condition | What to confirm |
| --- | --- |
| Permission | A person explicitly granted merge for this change or its queue. A request for a plan gives no permission to begin. |
| Scope | The change is within the grant and outside all human-only categories below. |
| Independent verification | An agent that didn’t write the code ran the app as a user would through its control tool, comparing parent with head. Green CI and bot approval can’t substitute. |
| Verdict | The verifier posted a pass on the change itself. Compare the verified patch with the current head, even after a clean rebase. |
| Freshness | Immediately before merge, check whether changes on main can affect this patch. |
| Escalation | No check has failed three times in this run. |

Check which actors the host actually allows to merge, including after a new push. A policy module and truth table can test readiness decisions. Confirm enforcement in the host’s merge history.

### Which changes require a person?

Leave the work to a person if someone has claimed it, it falls outside the authorized queue or it changes an interaction. Also reserve any category that policy assigns to named human reviewers. Adding or removing a dependency is one example.

**A human owner must merge every guard change** (M35, M38, Chapter 5). Guards include checks and their rule data, the CI configuration that runs them, baselines, exceptions, review guidance, the agent instruction file and skills. Adding, editing or removing an exception always counts.

A baseline update qualifies for normal merge rules only if the check’s own tool produced it and it only removes entries or lowers counts.

Never supply, bypass or downgrade a required human approval, and never count bot approvals. Get the blocked change and its entire stack green, keep the evidence in a note at the top of the change and wait.

The host may show “cleared” too soon. Read the review count in the policy check’s output before declaring the gate open.

Loosening a gate, such as raising a budget or adding an allowlist entry, requires a verifier’s proof and a fresh countersignature. Always restore disabled or soft-failed checks to blocking.

### Decide whether an old verdict survives a new patch

Compare the patches first. A result can carry over only if the code it exercised builds identically apart from noise and the check itself is unchanged. Rerun changed tests and lint rules. Guard changes still require their owner.

Noise includes only embedded commit identifiers and differences also seen between two builds of the same commit. Report each kind and the affected files.

Rerun checks without build output, reverify anything else that drifted and give new work fresh checks and review.

| Change since the verdict | Independent verification required |
| --- | --- |
| New behavior, redesign or large new diff | Full set of independent verifiers |
| Rebase, conflict resolution or minor fix | One fresh verifier at the new head |
| Wording only, with no effect on behavior or protected instructions | No additional verifier |

### How do you know a merge landed?

Merge one change at a time. Arm auto-merge only for a covered head. If another writer replaces it while queued, apply the verdict rules above to the new head before landing.

Read back the main branch to confirm the change landed. A successful command may only have queued it. If it stalls, diagnose the cause before making edits. After a parent lands, expect the change above it to switch its base to main.

### Which changes in a stack can land?

Work upward from the lowest unmerged change. Stop at the first change without a passing verdict, even if higher changes passed. Get new verdicts before another pass.

If a waiting branch neither contains nor depends on the code below, move it onto main and obtain a fresh verdict there. It may then land alone. See *Landing a stack* in Reference C.

## Where should a queue stop?

**Default to verify-only.** Stop when each change is verified and green at its current head. Hand the changes and verdicts to the person who will merge them. Nobody pushes after handoff without that person’s go-ahead. Repeat the no-merge instruction in every recurring prompt.

For a full queue, obtain merge permission for the listed items before starting. Each owner may merge only when every merge condition holds for its change.

- Assign one owner agent per change from build through handoff or merge. The coordinator owns the verdicts and carries no change.
- Before accepting a verdict, the coordinator must confirm a live check through the interface users actually use and audit the owner’s evidence. Green CI covers only the head it ran on.
- The coordinator audits at fixed intervals until all delegated work ends. One hour is a suggested starting interval.
- Check main for changes that affect the patch before each merge. Avoid rebasing for every unrelated commit.
- Only in a merge queue, an unrelated failure may get **one fresh build** to unblock that merge alone. Immediately report the test for repair or deletion (Chapter 4).
- On a stop, every owner stands down immediately and writes nothing.

See *Merge queue run* in Reference C for the steps, including stacking. Chapter 9 covers coordination and staged automated lines.

## Did the revised reviewer catch more bugs or raise more false alarms?

Before changing a review skill, checklist or guidance, test the proposed version against a fixed set of past changes with known faults and one-sentence answer keys. Include clean controls to measure false alarms. Add every human override of a verdict as a new case.

Credit only findings that identify the exact fault. Run each case several times, compare averages and vet the scores with Chapter 10’s benchmark checklist. **Merge only if recall holds steady or improves and false alarms on clean controls stay level or fall.** Stop tuning when further gains would come from fitting the test set.

See M40 in Reference A and *Reviewer evaluation method* in Reference C.

## Audit

**Decision.** Did the verdict cover what actually landed?

**Inspect.** Match the merge event’s source revision to the reviewed patch, independent verdict and merge authority. Check what changed while the merge waited.

**Gap.** A behavior change landed on an earlier pass, or an actor merged outside its grant.

**Accept.** The host pinned the reviewed head or held the replacement for fresh verification. A squash commit can differ from its recorded source head.
