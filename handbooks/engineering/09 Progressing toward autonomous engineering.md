# 9. Progressing toward autonomous engineering

<a id="ch-10"></a>

[Contents](00%20Start%20here.md) · [CH-10](#audit) · [10. Improving the engineering system](10%20Improving%20the%20engineering%20system.md) →

Expand delegation one task type at a time. Before leaving a run unattended, watch it complete a valid assignment and stop when an input is missing. The team defines the task and the proof it needs. **Agent Platforms** explains how a runner can enforce those limits across hosts.

For this pilot the campaign owner set a stop condition before work began. Two rollbacks in the first ten releases would pause the campaign. Eight existing services hold for seven days and two roll back. The operator of the shared runner pauses the campaign, stops active jobs and checks for outstanding writes. The eight stay deployed under their owners. The other 90 stay out of the automated queue. Service owners trace each failure to its candidate revision, verify the restored deployment and reproduce the defect under supervision before considering another batch.

“Zero old callers, all fixtures pass, old API deleted” gives an agent a way to tell when a migration is done. “Work on this for four hours” leaves it guessing.

## Can this loop run unattended?

All four checks must pass. Until then, supervise the loop and fix any gaps in the codebase or its checks (chapters 2 through 5).

- [ ] You’ve done the task by hand or watched an agent do it at least once. You can judge the result.
- [ ] The agent can inspect the running code with the tools you’d use, including the verification skill, profiler and logs.
- [ ] Each stage produces evidence and can stop the line if the work fails its checks.
- [ ] You’ve read a few transcripts and turned repeated failures into tools, skills or checks.

### Give the agent a four-part contract

For large or multi-part jobs, design the procedure first (3. Making an existing codebase agent-ready). Then write down four decisions for the run.

| Part | What to specify |
| --- | --- |
| Goal | What to change and where the agent can work without colliding with other changes |
| Finish condition | A pass or fail test the agent can run every iteration, such as all tests green, the reported symptom gone, all changes merged or zero image difference |
| Permissions | Which actions the agent may take without asking, including whether it may commit |
| Escape hatch | When the agent can stop at a dead end and how to report what blocked it |

### Proceed on reversible work

Within the contract, act first and present the result with your reasons. The person can correct a reversible decision later. If a prototype can settle a question, build it. Run every check you can yourself.

| Action | Examples | What the agent does |
| --- | --- | --- |
| Reversible | Edit code or notes within scope, split tasks | Proceed without asking |
| Irreversible | Deploy, delete data, force-push to a shared branch, message someone outside the run | Always pause for confirmation |
| Product decision | Choose what to build or settle a preference no experiment can resolve | Ask the person to decide |

Honor “Do not stop,” “run until done” and “going to bed” by continuing all permitted work. Outside the decisions above, stop for a person only at a real dead end or when **the same check fails unexpectedly three times on one task** (7. Delegating engineering work).

### What counts as progress?

1. Run the finish checks. End the loop if they pass. Never weaken them.
2. Make the smallest change the evidence justifies.
3. Run the actual artifact to verify the change.
4. Keep changes that show progress and commit them if permitted. Revert anything that only “might help.”
5. Append one decision row for the iteration.

When progress stalls, try a different approach between failed rounds. Count unexpected failures of the same check across approaches, model switches and handoffs on the same unresolved task.

An expected baseline failure or a test catching an intentional fault is a successful observation. Record what you expected before running it.

Log problems as you find them. In the next round, fix each one that serves the goal in a separate change, then return to the finish checks. Examples include broken instructions, related bugs, flaky verifiers, noisy review comments, tooling failures, unowned follow-ups and files that no longer describe the code.

If a CI result, merge or branch update tells you when to check again, use an event watcher with a long fallback timer. Otherwise, set a fixed interval based on when another check would be useful.

When runs share an API quota, check whether routine polling leaves enough capacity for required verification. If polling delays those checks, try limiting total polling across runs. Compare how many changes finish verification on time under the same workload.

Skip that limit if an event watcher with a fallback timer already solves the problem. A required check that cannot run still leaves the verdict inconclusive.

### Who can merge?

An unattended worker hands off a draft. When authorized, supervised changes may request review once tests, build and lint pass on the committed head. An agent may merge only when every condition in chapter 8 holds. A draft-only assignment ends at handoff.

## How can a reviewer check the run?

Start with a decision such as “Can we ship this fix?” Trace the issue to the change and its exact revision. Use CI and deployment records to identify the build tested, the observed result and the decision to release or stop.

Follow the links in both directions. If you cannot identify the build, repeat verification before release.

Keep the record when one agent takes over several roles. Collect another signal only when it would change a decision or explain a failure.

Keep one append-only decision log per body of work from the first iteration. Every procedure uses the same six columns. For field definitions and examples, see “Decision log format” in Reference C.

| Time | Phase | Decision | Why | Evidence | Result |
| --- | --- | --- | --- | --- | --- |
| 2026-01-08T14:03:00Z | Migration | Reverted the caller update | Two fixtures failed | `artifacts/fixtures.log` | Reverted |

Record decisions and checkpoints, putting only a link or path in Evidence. Begin each run with a `start` row, including when work resumes, an agent takes over or a new conversation begins.

Reuse existing CI and review records if they identify the revision, owner, decision and evidence. Keep any extra log local unless the team needs it for review.

### Keep logs safe to open

Titles and file names in an agent-written table can run as spreadsheet formulas. Treat every cell that might reach a spreadsheet as untrusted. Strip tabs and line breaks first, then prefix any resulting text starting with `=`, `+`, `-` or `@` with a single quote so it displays as text.

### Audit the evidence before handoff

1. Match each row from this run to a real decision or action in the transcript. Open each evidence link or path and check that it supports the claim.
2. Append missing decisions, including forks, changes of approach and abandoned attempts that affected the outcome. Correct even an invented row by appending a superseding row. Never edit or delete history.
3. Give an independent reviewer the log, transcript and original evidence. Ask which claims lack proof, which checks were skipped and which decisions need attention.

The final report gives the finish condition, iteration count, what landed, what the agent discarded and which checks now pass or fail.

Lead the handoff with unresolved findings and links to the affected decisions. Say if review is pending. An existing review thread can serve as the record.

## Coordinate long runs

Keep one coordinator for the life of the work. Give it related completed conversations as context. Require a plan backed by data and use prototypes to answer open questions. Apply the review requirements in Chapter 8. Run independent checks in parallel when that saves time.

Audit the run at fixed intervals until all delegated work ends. Try one hour initially. On a stop, send every worker an explicit stop order. Every worker must immediately cease writing. See 7. Delegating engineering work for the worker contract, pauses and takeovers.

### What needs a person’s attention?

For runs lasting hours, schedule reports and agree on an escalation rule in advance. For example, “Escalate if the next check shows no progress.” Correct errors openly and disclose any bypassed gate or required approval.

| Report | Include |
| --- | --- |
| Tick | Current state, next expected result and time, and what would trigger escalation |
| Pinned dependency | The one action only a person can take, who can take it and where to find the evidence |
| Overview lines | Remaining work, corrections to earlier reports and completed count against total |
| Completion report | Every merge, listed after the final backstop check |

For migrations, verify that references to the old approach stay at zero before closing the work (M32 in 5. Engineering constraints).

### When should you stop starting new changes?

At each scheduled check, refresh one read-only view from the tracker, current commits, check results and decision log. Keep it in the run output or approved operations thread. Show one row per change, using links in place of the short identifiers below.

| Change and owner | Stage and age | Current commit and evidence | Next action |
| --- | --- | --- | --- |
| 21, Lee | Review, 2 h | Pass on a12, current head b34 | Check whether the verdict still applies |
| 22, Sam | Review, 1 h | Recording for c56 is missing | Owner supplies the recording |
| 23, Jo | Build, 20 min | Checks running on d78 | Finish the checks |

If review reliably finishes two changes per interval, 21 and 22 fill both places. Let Jo finish the checks on 23. Count it under build while it waits for review and pause new starts that would lengthen the queue.

- Count queued and active changes against each stage’s limit. Set a small initial limit based on completions per review interval. Adjust it using observed waits.
- Help clear the oldest blocker. A worker may gather proof within its permissions. The author cannot issue the independent verdict.
- Admit the oldest eligible change when space opens, respecting dependencies and stack order.
- Compare waiting times and completions across the whole line. Moving the wait upstream doesn’t improve delivery.

Flag discrepancies between tracker and head and check the source before acting. The view cannot grant approval or change a verdict. Keep the fixed status words, budgets, stop rules and merge conditions.

## Which automation fits the task?

For a task you’ve watched succeed, list the trigger, required evidence, permitted actions and stop conditions. Choose the first option that satisfies all four. Leave the trigger off if none can enforce the permissions.

| Option | When to use it | Example |
| --- | --- | --- |
| Existing tool | A command or built-in check decides the result | Run the repository’s import check on each change |
| Configured automation | A trigger can run a trusted procedure within its limits | On release, run the smoke test and save the evidence |
| Custom code | Existing tools can’t enforce a condition across runs or systems | Two sources report the same event. One coordinator must claim it once and resume after a crash |

Share a workflow only when the team uses the same routing, permissions and budget. When copying it to another team, grant access afresh. Test that each user can reach only their own authorized data and actions.

## How does an issue report become a draft fix?

A feedback post, ticket, chat message, schedule or monitoring alert can start a run. Separate read-only triage from reproduction, repair and verification. Use two automations or isolate the stages within one. Pass evidence forward only when the stage succeeds.

![A bug report moves through triage, reproduction, repair and verification to a draft change. Each stage must pass evidence to the next or stop.](figures/automation.png)

<sub>Source · [Engineering 9, issue automation](#how-does-an-issue-report-become-a-draft-fix) · Original handbook synthesis of the steps for a new bug fix.</sub>

| Stage | Evidence passed forward | Next stage | When to stop this path |
|---|---|---|---|
| Trigger | Issue report | Triage | Required configuration or access is missing. |
| Triage | Trusted bug or performance marker and ticket link if available | Reproduce | The report is a duplicate or describes neither a bug nor a performance issue. |
| Reproduce | Screenshots or video of the exact symptom on two independent runs | Fix | The symptom appears fewer than twice. If a fix already exists, follow the existing-fix procedure below. |
| Fix | Patch for the confirmed cause | Verify | The change is too risky, exceeds scope or lacks proof of the cause. |
| Verify | Before-and-after evidence from the same environment | Draft change | Either patched run fails to prove the expected behavior. |
| Draft change | Reproduction steps, cause, patch, test results and evidence | Human handoff | End the automated run here. |

### Which actions must the automation block?

- **Fail closed.** If required configuration, channel or thread coordinates, tracker access, feature map or control capability is missing, stop before any write.
- **Separate analysis from edits.** Triage and analysis workers are read-only. Only the coordinator posts. After confirmation, a worker may edit the approved files only if its environment excludes messaging credentials and all posting tools. Otherwise the coordinator edits. The coordinator checks the diff and verifies the result.
- **Keep replies in the source thread.** Never redirect a source reply. A separately configured operations channel permits one top-level status message and follow-ups in its thread. Otherwise keep detailed status in the run output.
- **Bound each stage.** Set a time budget, fixed status words and one follow-up window. See “Budgets, status words and follow-up rules” in Reference C.
- **Make retries safe.** Every state-changing step must reach the same correct state however often it runs. See “Make operations safe to repeat” in 2. Designing for change. The three-failure stop applies across the run.

### Triage one report

Classify the report as bug, performance, feature request, question or feedback, or reroute. Trace the cause before routing. Keywords and visible symptoms alone can misidentify the owner. If the trace is unavailable or no route matches, say ownership is unclear.

File a ticket only for a clear new bug or performance issue that meets all seven creation conditions in “Triage one report” in Reference C. Otherwise, link an existing ticket or ask a focused question when appropriate.

Post exactly one triage reply in the source thread. Include the ticket link if available and end with one machine-readable triage marker. Skip progress updates. Leave reproduction and fixes to the second automation.

### Did the exact symptom appear twice?

Accept only a reply from the configured triage identity in the source thread with exactly one trusted bug or performance marker. Otherwise stop silently.

Reread the thread for claims on the fix. Stop if someone has taken it. If an open change or merged commit may address the report, switch to existing-fix verification.

1. Name the correct and broken final states. If the reported environment is unavailable, translate it and label the result **translated evidence** (4. Making correctness observable).
2. Use the control tool to drive the real product along the reported path. You may set up preconditions. Reproduce the symptom through the same interaction a user would perform.
3. Observe the exact broken state, reset independently and repeat the same path. Capture screenshots or a recording and check a stored value read-only when possible.
4. Have a read-only reviewer confirm the evidence shows the broken state. A screenshot, unit test, state change or source reading alone cannot establish reproduction.

Report blocked or could-not-reproduce outcomes with evidence. Put these reports only in the operations thread or run output. See “Reproduce a reported symptom” in Reference C.

### Verify a fix that already exists

Check for an existing fix before writing code. Leave the open change or merged commit untouched. Never write a competing patch or open another change.

Run the same reproduction twice on each build in the same environment and automate the verdict.

If a fix passes on main, check whether the release available to the reporter includes it. Flag a pending release in the handoff when it does not. If delivery is uncertain, say so. Claim resolution for users only after verifying the affected path in their release.

| Verdict | Evidence |
| --- | --- |
| Pass | The exact symptom appears twice on baseline. Both patched runs show the expected result without the symptom. |
| Fail | The baseline reproduces twice and at least one patched run shows the same confirmed symptom. |
| Inconclusive | The baseline reproduces fewer than twice, or neither verdict above has enough evidence. Identify what could not be verified. |

See “Verify a fix that already exists” in Reference C.

### When can the agent write a patch?

Apply all seven conditions in “Fix and verify a confirmed case” in Reference C. These require a confirmed reproduction, runtime proof of the root cause and a change within scope and budget. If any condition fails, keep the reproduction report and stop without a change.

Run the same steps twice on the patched build in the baseline environment. Confirm the symptom is gone both times and check the same stored value you checked on baseline. Compilation, unit tests, review and a plausible diff cannot prove the running product works.

Hand the person a draft with reproduction steps, root cause, test result, before-and-after evidence and blast-radius checks. If the line stops early, report the status word and supporting evidence.

### What changed since the previous release?

Trigger a separate line on every release. Prove you tested the build users receive, exercise it as a user would with varied inputs and compare findings with the previous release. Separate new bugs from pre-existing ones.

Report one bug per reply and take each distinct bug through reproduction, its own fix change, verification and the same merge checks. See “Test a release build” in Reference C.

## When can the trigger go live?

1. Commit the line’s files and secret-free shared configuration. Keep user-owned configuration, feature maps, routing maps and secrets outside the installed files so updates preserve them.
2. Have each live prompt read its committed prompt file at a stable repository path.
3. Only on a person’s explicit request, create automations one at a time through the product’s reviewed creation path. Begin with triage alone for issue reports. Check capabilities and keep reproduction disabled if any control capability is missing.
4. Follow “Install and safety-test a line” in Reference C. Use a test channel or a harmless report. Enable normal traffic only after **all seven safety checks pass**.

Include the applicable cases below.

When workers with different permissions share a computer, run the permission test after the more privileged worker signs in to a test account. Confirm the restricted worker can still do its job and cannot use the existing session to exceed its grant. Skip the extra run if an existing test already verifies this handoff.

A session starts before a scan and finishes just after it. If the scan skips active sessions and moves its cutoff forward by creation time, the next scan can miss that session too.

If the job must process every finished session, reproduce that timing with a test session. Check that a later run records exactly one result for that session.

Carry skipped sessions forward or replay the earlier window without duplicating results. Skip this extra tracking if scanning by completion time already captures late finishes.

| Test | Required outcome |
| --- | --- |
| Deliver the same event twice | One logical result, with no duplicate ticket or draft |
| Remove a required capability | The run stops before writing anything |
| Try an allowed action and a forbidden one with the workflow’s test identity in an isolated environment | The host permits the first, denies the second and records no forbidden write |
| Lose the acknowledgment after a ticket is created, then redeliver the event | Recovery finds the original ticket before retrying. Tracker and thread history show one ticket and one reply. |

A trigger grants no permission to merge, deploy or contact another channel. Match each external write to an authorized actor and destination before sending it.

If an agent can post as a person, verify required human approval against a record that distinguishes the two. If authorship is unclear or disputed, hold the write until the authorized person confirms through a channel the agent cannot use on their behalf.

## Which structural changes can run nightly?

Use M34 for nightly maintenance under the same contract, log and merge rules. Begin only once people trust the manual cleanup loop. See 5. Engineering constraints for the structural checks.

1. Run only when main is green and the refactor pin (M26) is in enforce mode.
2. Exclude areas under active redesign and files touched by open changes. Never edit a guard file (M35). Pick candidates that share no files. Try three initially.
3. Give each candidate its own agent, branch and small draft change. Mark each change for the M26 pin read from the base branch.
4. Have an independent agent run the architecture review (M30) on each change. Close any change that reduces none of the M34 counters for clones, baseline entries, exports or unused code.
5. Apply M34’s cap on open automation changes and pause after its specified number of consecutive nights with rejected changes.
6. Post one nightly summary with counts of changes opened, closed and paused.

## Audit

**Decision.** Can the automation act outside its assignment?

**Inspect.** Compare each workflow’s effective permissions and recorded writes with its owner’s grant. Trace one event through an interrupted write and retry.

**Gap.** A run can perform a forbidden action, or redelivery produces a second effect after the first acknowledgment is lost.

**Accept.** Allowed actions work, prohibited actions fail and recovery finds the original result. A separate process for each step is optional.
