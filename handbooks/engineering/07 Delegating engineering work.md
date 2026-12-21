# 7. Delegating engineering work

<a id="ch-08"></a>

[Contents](00%20Start%20here.md) · [CH-08](#audit) · [8. Review, integration and release](08%20Review,%20integration%20and%20release.md) →

Delegation works when another engineer can tell what the worker may change, how to judge the result and where to take over. Give the worker the smallest assignment that produces an independently verifiable result.

In the fictional migration, freeze the list of 100 targets. Verify eligibility for the ten pilot services before admitting them. Check each encoder, supported readers, saved examples and release owner. Start with one service. For example, wrap the legacy serializer, switch libraries against the agreed fixtures, then remove the old provider when rollback and support commitments permit. Make each step reversible. Keep changes to protected rules separate and follow the owner approval process in chapter 5.

Stop and save the reproduction commands if rounding changes unexpectedly or the consumer contract is missing. Here the first service passes its checks and consumers read its messages correctly for seven days. That result covers one encoder and the inputs it saw. Isolate concurrent work on the other nine. The remaining 90 can stay unclassified during the pilot. Classify them before forecasting reuse or extending the rollout.

## What can another team take over?

The first service may pass because its maintainer silently chose the oldest supported reader. Before handing the next service to a worker, give it the same goal and let it find the reader from the service's own support record. Compare its selection and results with the maintainer's. A mismatch identifies the knowledge still trapped in the conversation.

| Assignment | Work to delegate | Boundary of the assignment |
| --- | --- | --- |
| Investigate compatibility | Identify writers, readers and missing fixtures in each service. | Return evidence and unresolved owners. Leave the checkout alone. |
| Prepare a change | Run a repeatable rewrite in one authorized workspace and compare consumer output at rounding boundaries. | Return a diff and failed as well as passing cases. Stop on an unexplained difference. |
| Repeat across services | Reuse the rewrite and comparison command with each service's declared inputs. | Each owner decides exceptions and release timing. Route a shared schema change to its owner before continuing dependent work. |

Advance one responsibility at a time. A successful rewrite proves little about choosing compatible versions or approving a release. If only one service needs a change, finish there. Add coordination only when several owners need the same result.

## What should the prompt say?

> A command emits two records after a retry. Reproduce it first. Fix the duplicate so the same retry emits exactly one record. Paste the command and its output before and after the fix.

Give every task a **goal**, a **finish condition** that can pass or fail, and **proof** the reviewer can inspect. A time limit tells the agent when to stop. It cannot tell you whether the work succeeded.

| Task | What the agent needs |
| --- | --- |
| Bug | A symptom, reproduction step, log line or link. Require reproduction before a fix. |
| New feature | “Add an output flag. Show that the default text output stays byte for byte identical.” |
| Refactor | Require zero behavior change. Specify which recording, stored value or command output to compare. |
| Performance | “Startup takes 1.8 seconds on fixture X.” Name the target and ask for both measurements on X. |

State constraints such as “change no code yet” or “let me review before proceeding.” Let the agent choose the implementation and use the relevant procedure for the steps. Name a practice only to override or redirect a choice. See *Prompt by kind of task* in Reference C.

### Does the agent understand the problem?

For a vague report, ask the agent to restate the problem before sharing your theory. Find one observation that separates likely causes. If a form lost an edit, inspect the saved value. If it persisted, check what the screen reloads. Otherwise trace the save request.

Before sending an important prompt, ask four questions.

1. What would an expert check even if nobody asked?
2. What original data would they inspect?
3. Which methods and tools would they use?
4. What independent evidence could settle whether the result is right?

Use the answers to sharpen the request without expanding its scope. When an experiment can settle a choice, ask for a prototype and a recommendation based on observations. Leave product and preference decisions to the person (chapter 3).

### Steer by naming a practice

On resumption, restate any change in scope. A request to continue does not reset limits or authorize the next stage.

To change course, restate the goal (“Reproduce it. Wait for review before fixing it.”) or name a section below. Ask which decision changed and what evidence supports it.

| If the agent... | Ask it to... |
| --- | --- |
| Reports success after compiling | “Run the real product and capture the result” (chapter 4). Ask for the output a user would see. |
| Claims a speedup after one run | Use “The benchmark checklist” in Reference C. Ask for the run count and range. |
| Tries a third variation of the same failed fix | “Test the assumption behind both failed fixes” (below). Ask which observation would disprove it. |

### What should the agent show you?

In the first message, state the goal and the smallest change that meets it, then proceed. Lead each report with what changes for the person.

- Label each claim **measured**, **inferred** or **guess**. Show the evidence. Paste the failing output followed by the passing output. Compilation alone cannot prove the feature works (chapter 4).
- Run relevant checks within the grant (chapter 9). Name each practice that affected a decision and explain the choice. Cite only text you read this session.
- Give your judgment and reasons, even when the answer is “no.” Challenge a faulty premise or a request to expand scope when the extra work would add little value.

If the answer remains unclear, ask for plain language. If the run goes wrong, check your own instructions against *Pitfalls in directing agents* in Reference C. Address serious harm immediately. Then rank recurring errors by total preventable harm and effort. A repeat calls for investigation. Try an existing safeguard or a simpler repair before proposing a rule, and test any new rule under M36 (chapter 5).

## What do you need to know before editing?

Investigate unfamiliar code read-only. Hand back findings and begin any change as a separate task.

| Question | What to request |
| --- | --- |
| How does this work? Where should new code go? | Ask one agent for a walkthrough a senior engineer new to the area could use. |
| Why did we build it this way? | Cite commits and review discussions. Mark inferences and gaps. “Nobody wrote down why” is a valid finding. |
| Why does this choice make sense? | Define the idea plainly, apply it to this case and explain the reasoning. See *Teach an explanation* in Reference C. |
| What caused this symptom? | Request a cited diagnosis. See Debug below. |

Ask “What data did you use?” Organize the report into five parts covering the overview, key concepts, how it works, where things live and traps.

### What changed since you last worked on this?

For an old topic, state the scope back to the person. If asked for all incidents, include older ones too. Use only authorized history, source control, issues, team channels and error records. Give any authorized delegates only the excerpts needed for their assignment. Check findings against live state. List reverted fixes in a short brief. Keep raw transcripts and private context out of the main thread and public output.

See *Rebuild working context* in Reference C. For one unfinished conversation, see Hand work over below.

### What decisions are waiting on the person?

When asked for an update, change nothing. Assume the person remembers only their last message. Open with what awaits them, give one line per request, then explain each decision in order of risk, highest first. Include enough detail to decide, even if the report runs long.

List only product choices, approvals, irreversible actions or access only the person can provide. Leave out work the agent can still do. If nothing needs a decision, say so. Keep items awaiting a decision open. See *Catch-up report* in Reference C.

Keep a brief for a single decision as a dated snapshot, and reuse the template with fresh data when only the format recurs.

If people return to a brief each day to decide what needs attention, try a maintained view. Name who updates it and show the last successful refresh time so readers can spot a missed update.

## Delegate

### Give every delegate the standing contract

The delegating agent owns the result, reviews the diff and writes its own summary. Begin every kickoff with a pointer to the standing contract. Follow it with the goal and task, including any explicit overrides. Open change descriptions and final reports with the goal too.

Every delegate reads the contract first. A kickoff can override defaults within the operator’s authority. Repository checks, permissions and required reviews still apply.

- **Who directs the work?** The person is the operator even when an agent writes the kickoff. Begin every kickoff you write with the same contract pointer.
- **What must pass?** Meet the stated criteria and all applicable checks. With no task-specific criteria, preserve existing behavior and pass the change’s own tests. Do not invent extra approvals.
- **Who can block?** Apply the criteria for your role in chapter 8. A required check with missing evidence prevents approval. Report unrelated faults on the base separately.
- **When can you proceed?** Make reversible decisions without asking. Report what you chose and why.
- **When must you stop for a person?** Stop for a product or preference decision, a genuine dead end, the same check failing unexpectedly three times on one task, or an irreversible action. Examples include deploying, deleting data, force-pushing to a shared branch and messaging someone outside the run (chapter 9).
- **When can you request review?** Only when the assignment permits it and tests, build and lint pass on the committed head. Otherwise hand off the evidence and leave any authorized change in draft (chapters 8 and 9).

### Which tasks can run in parallel?

Give interdependent code to one owner. That owner finishes the part everyone needs first, then delegates internally. Trace the effect on every consumer. Change only those in scope and agree who verifies the rest.

Split work at the top level only when outputs are independent, as in audits, subsystem investigations and competing experiments.

| Goal | How to divide the work | How to use the results |
| --- | --- | --- |
| Coverage | Assign distinct slices, such as one feature-map entry per worker. | Combine findings across all slices. |
| Race | Declare independent checks and the selection rule before launch. | Take the first to pass, rank all or pick the best of the set. |
| Competing solutions | Give each worker the same brief. | Choose one attempt as the base and incorporate useful ideas from the others. This gives no extra coverage. |

For coverage or a race, define the finish condition and report format first. Give each worker a self-contained brief with the goal, scope, assigned slice or race entry, verification steps and expected report. Require **pass**, **fail** or **inconclusive** with evidence. Mark gaps inconclusive. Consolidate results in one table.

Other useful parallel checks include collecting enough samples to confirm a performance gain and fuzzing before release. See *Parallel fan-out* in Reference C.

### Isolate each parallel agent

Read-only reviewers can share an immutable snapshot. Give each writer its own checkout from a named base. Isolate any mutable test data, caches and running services a second worker could disturb.

Branch independent changes directly from main so each can land separately. Separate shared writable state, ports and build outputs first (chapter 2).

### Send the coordinator findings and file paths

For long files or repeated reads, give an authorized delegate the smallest relevant slice. Check permissions and redact private data before sharing traces. Limit files and turns per phase. Keep only findings in the main thread. Supervise the edits and review the diff. Delegate implementation only where the procedure allows it. Chapter 9 limits edits in issue automation.

Pass file paths in each brief. Start fresh if the worker should judge evidence independently or old context would bias a diagnosis. Supply the original brief, later instructions, prior report and branch. Resume when it helps preserve its checkout, uncommitted changes or running process.

### Script work that others need to repeat or verify

For bulk edits, migrations and repeated checks, use the simplest command that lets another person reproduce the result.

1. Do the first unit by hand. Run the tool on that unit to verify it. Make reruns safe for reviewers.
2. Script deterministic steps. Reserve agents for judgment. If you split the work, give delegates one read-only brief file with the procedure, verification requirements and limits.
3. Give reviewers a repeatable command and its expected result. Reuse an existing tool where possible. Commit a new tool if the work outlives the session. A script in the diff alone proves nothing about safe reruns.

### Does the extra worker or tool still help?

Write down the failure an extra step prevents. Suppose five workers prepare, implement, test, review and release a fix, and a new tool handles the first three steps in one session. Test whether it catches the same bad change, lets a good change through and stops when it lacks permission.

Changing roles inside one session does not create independence. A team requiring independent approval still needs a different approver.

**Benchmark every change to how work is delegated.** Run the current process, the proposed one and the simplest viable alternative on the same task and starting revision. Include a past failure, a valid alternative and a case that must stop.

Define unacceptable failures first. Count missed defects, unnecessary interventions and accepted results. Record elapsed time, cost per accepted result and human review minutes when available, marking missing measurements unknown.

Recheck after a model, tool or permission change. Remove an extra step when the simpler process preserves required outcomes across representative cases and costs less to run or maintain, keeping the regression check.

If agents use automatically generated notes between sessions, test the same task sequence with and without them while giving both runs read-only search of the same authorized workspace history. Check separately whether agents recover a past fact and apply it to a new task after conditions change, and include the cost of preparing the notes.

### What if new evidence contradicts a rule?

First check whether both teams faced the same risk and had the same authority. A small team that can release its own documentation and a team that needs independent approval for customer data can use different procedures under the same principle.

| What the evidence shows | What to change |
| --- | --- |
| The current advice already leads to the right decision | Leave it alone. |
| A counterexample disproves an absolute claim | Narrow the rule to the conditions that justify it. |
| A simpler procedure passes the same checks at lower cost | Replace the old default and its dependent instructions together. |
| Removing the instruction changes no outcome across representative trials | Retire it. Keep its regression case and history. |
| A demonstration leaves material questions open | Keep it in research. Name the smallest comparison that could settle it. |

Apply this to the handbook itself. Compare the same task with local instructions alone, with the relevant audit checks and with detailed guidance. State which decision changed and what evidence supports it. A tie on one project is a reason to test a second project. It cannot establish that a rule is useless everywhere.

### How do you turn an audit into changes?

Separate **coverage** from **priority**. Complete the requested checks before selecting the most important findings to show. Ten readers can divide chapters, or one can follow the same list. Reuse observations across chapters. Resolve conflicting verdicts by checking the disputed behavior against the same revision.

Keep the audit within the read access the owner authorized, and leave unverified findings as questions until the missing evidence arrives.

When implementation is authorized, group findings with the same cause and split changes needing different owners or rollback plans. Follow local branch and review policy. Give each change a failing example, a valid case to preserve and a test of the result, and rerun the affected checks on the proposed revision.

For the delivery example, one change can move eligibility into its own folder, update both callers and test the 100-point boundary. An unrelated change to deployment permissions belongs with its owner. Use the [change instructions](../../.agents/skills/apply-engineering/SKILL.md) to prepare a patch or review request.

### Choose a model for a recurring task

Keep defaults until a comparison justifies a change. Compare model and reasoning settings for one role at a time. Give planners the same goal and worker configuration, but let each divide the work. Compare total cost per accepted request, including all delegated work. If the deliverable is just a plan, score it without executing it.

1. Include representative cases and at least one that requires stopping. For bug fixes, include a confirmed defect, an already fixed bug and a report nobody can reproduce.
2. Fix the brief, starting commit, tools, fixtures, time and cost limits, and checks. Tune each candidate for actual use. Give every attempt a clean working copy.
3. Alternate candidates across repeated trials. Five per side is a starting example. Increase the sample when the decision changes across repeats. Hide the answer key from workers. Run mechanical checks first. Have an independent reviewer score judgment calls under neutral labels.
4. Reject any configuration that misses quality, time or permission requirements. Compare cost per accepted task among those that qualify (chapter 10). Report the median and range across trials.
5. Choose the lowest-cost qualifying option. If costs are indistinguishable, retain the current default if it qualifies. If none qualify, keep a person supervising the work.

For a comparison across tasks, the owning repository can use these folders. Reference existing skill cases and the M40 reviewer eval set directly.

| Under `tests/benchmarks/` | Contents |
| --- | --- |
| `cases/` | Brief and starting revision per case, grouped by task type |
| `fixtures/` | Reproducible inputs and reset steps |
| `checks/` | Runnable assertions and a scoring rubric withheld from workers |
| `baselines/` | Approved settings, thresholds and a pointer to comparison runs |

Keep the evaluation tree on the grader's side. Give workers a clean export of the starting revision without private cases, checks, answer keys or history that reveals the repair. Include the task inputs and ordinary project tests they would have had. Check traces for access through caches and shared mounts too. If answers were reachable, isolate the materials and repeat the affected comparison. Apply the same separation to M40.

For independent diagnosis or repair, replay the bug with only the evidence available at the time. For online trials, specify allowed lookups and verify that original API documentation passes review while a later fix from the same site is flagged.

If a trial retrieves a later answer via Git history, a package release or another route, exclude the result, log why and rerun with the answer withheld. An explicit backport may use the fix.

If essential telemetry expired, use a capture from the original run or mark the diagnosis inconclusive. If the task is to handle missing evidence, score that response.

Log decisions and interrupted trials. Repeat the comparison when models, tools or the task mix change.

Gains on harder tasks must never offset a failed requirement. Score harder tasks you hope to delegate separately from tasks the agent must keep passing.

Between comparisons, move a hard task into the regression set once it passes reliably across independent trials and you plan to rely on it. Keep its inputs and checks fixed, and add a new harder task that matters to the team. One case list with two labels is enough. Skip the split if every case must pass.

## Hand work over

### How do you pause a run?

Keep working within the agreed scope until asked to pause or a stop condition applies. “Keep going” never overrides those limits.

To pause, stop at a safe boundary. Preserve the diff and a resume note in an approved location. Make a work-in-progress commit only when authorized. Take no irreversible action. Tell the person what's on disk, what remains only in the conversation and what to do first on return. See *Pause for a resume* in Reference C.

Suppose two attempts to fix a duplicate charge failed the same check. The next worker needs the command, the shared assumption both attempts relied on, the remaining attempt budget and the last confirmed state of the ledger. Without that history, changing the worker can repeat the same failed edit or issue another charge. Check the ledger before any retry and stop if the earlier effect is unclear.

### Resume from the last verified step

Reconstruct where the previous run stopped using only the current workspace. Never search other projects' transcripts. Verify each inherited claim on the actual artifact, including any reported pass. Resume at the first unfinished step without repeating completed work. See *Take over prior work* in Reference C.

### Which checkouts can you delete?

Apply *Checkout and cache cleanup* in Reference C after parallel work. Check for user pins yourself, even if the audit script reports a checkout safe. Remove only clean, merged, unused and unpinned checkouts created for the task and covered by explicit cleanup authority. Pause cleanup for a decision if a checkout is in use or contains uncommitted work.

## Debug

### What evidence identifies the cause?

When the cause is unknown, return a cited diagnosis. Leave the fix for a separate bug or performance task. For a large artifact, first try a filtered query that returns only the relevant findings.

- **Live symptom.** Capture the behavior, isolate the deciding facts, test the mechanism cheaply and trace it to a source line.
- **Existing artifact.** Preserve the original data, load it into a queryable form and narrow the search. Use the artifact's symbols to map the cause to code. An unmapped stack frame leaves the diagnosis incomplete.

See *Diagnosis of a live symptom or an artifact* in Reference C.

### Which values should the diagnostic log record?

Make each request or unit of work traceable by identifier. Include the level, identifier, operation and relevant state in each record. Add temporary instrumentation as needed during diagnosis. Before merge, remove it or turn it into a structured, always-on diagnostic. If a fact was hard to find, leave a cheap diagnostic that exposes it immediately. Never ship ad hoc prints.

### Fix a bug from reproduction to proof

1. Reproduce the bug yourself through the control tool on the reported surface. Save the failing output (chapter 4).
2. Use runtime evidence to eliminate explanations until one mechanism remains. Confirm the root cause. Revert changes based on disproved hypotheses.
3. If a test is cheap, write it and confirm it fails. Apply the smallest fix the evidence supports.
4. Repeat the reproduction on the same surface. A different surface or an inconclusive result cannot establish a pass.
5. Report the relevant failing and passing output with sensitive values redacted. Submit the regression test and fix in one passing change.

See *Bug fix from reproduction to proof* in Reference C.

### Trace the first incorrect value or decision

Trace the reproduction back to the first wrong decision or missed state in the code. If you cannot explain a step, instrument it and inspect the actual values.

**Can the triggering state legitimately occur?** If so, handle it where the code failed. If the state should be impossible, find and fix the code that produced it.

Check whether a guard, retry, swallowed error, clamped value or discarded state hides the fault. Find other occurrences, correct those covered by the task and report the rest. Leave a structured diagnostic behind.

### Test the assumption behind both failed fixes

If **two fixes based on the same assumption fail the same check**, test that assumption before trying a third fix.

1. Write the shared assumption in one sentence.
2. Choose a check that would give a different result if the assumption were false. Run it.
3. Find what the failures have in common. If only retries fail, trace what changes on retry and correct that difference.

Count unexpected failures across the entire task, including handoffs. Apply the stop in “When must you stop for a person?” and show the assumption and evidence.

## Performance

### Which operation takes the most time?

Capture a baseline trace with the control tool. Apply *The benchmark checklist* in Reference C before planning a fix and to each later measurement. Identify the slowest operation and confirm its cause in a live run.

Try these changes in order, cheapest first. Verify each attempt before the next and stop when you meet the target.

1. Eliminate work whose result nobody uses.
2. Reuse a previous result.
3. Reduce the amount of work.
4. Defer work until the user can proceed.
5. Use idle time.
6. Run independent work concurrently.
7. Reduce the cost of each operation.

Capture a post-fix trace on the same surface. Load both traces into a queryable store and compare them. Treat an inconclusive comparison or a check on another surface as unverified. Report one headline measurement in the change description. Link the trace comparison with the baseline, final value and difference.

### Improve one metric over many attempts

Choose one metric, state which direction is better and set a target, attempt budget and any minimum needed to check repeatability (see *Metric improvement loop* in Reference C).

Before freezing the benchmark, confirm it separates the target workload from easier ones. If the metric stands in for a user outcome, replay a known improvement on that workload and replace the metric if it misses or reverses a gain above measurement noise.

If full runs limit exploration, try a cheaper test to rank candidates. Periodically run the full benchmark on the target hardware for a sample that includes low scorers. Drop the cheaper test if ranking differences beyond measurement noise change which candidates advance.

For each attempt, name the mechanism you expect to affect and change one thing. Use the frozen full benchmark and regression checks to decide whether to keep or revert it before the next attempt. Log every attempt in the decision log (chapter 9). Revert gains that break behavior. Keep simplifications that preserve behavior and leave the metric unchanged or better.

A stop for safety, authority or exhausted budget takes precedence over the minimum. If progress stalls, try a different category of change, combine near misses or reread the source. Stop when you meet both the original target and the minimum attempt count or when the remaining ideas cost more than they're worth.

**Capability.** Teams can split work into bounded assignments, verify each result independently and reconcile parallel changes and retries without repeating a write.

## Audit

**Scope.** Keep the audit read-only. Each Fix is a proposal for separately authorized work. Cover each delegated task class and team in the review window, from read-only investigation through changes and performance experiments. Include abandoned work, retries, handoffs, competing solutions and downstream consumers.

**Inventory.** Reconcile requests, role instructions and job definitions with workspaces, commits, issue history, verification records and review outcomes. Look for work without a brief and briefs without results. Inspect authorized records only.

**Gaps.** Distinguish a missing required decision from a private brief you cannot inspect. A single worker can meet the contract. Missing logs cannot establish that work stopped or a benchmark improved.

**Coverage.** Map each assignment to its grant, owner, starting revision, result and unresolved steps. Count distinct requests separately from attempts and identify sampled or inaccessible histories. For new work specify the first supervised trial and evidence still needed.

### CH-08.A Check the assignment and the result

**Trace.** Match the original request and later corrections to each worker's goal, finish condition, proof and permitted actions. Follow claims in the final handoff to the actual artifact.

**Flag.** A diagnosis request leads to edits, a delegate drops a restriction, a product decision is guessed or a build substitutes for the requested behavior.

**Keep.** A short issue and existing acceptance test can define the assignment. Reversible implementation choices can remain with the worker.

**Fix.** Recommend restoring the missing bound or observable result. Specify a successful delivery and a similar request that must stop at a finding.

### CH-08.B Reconcile parallel work

**Trace.** Compare assigned slices with the actual write sets, fixtures, services and outputs. Follow shared dependencies through the coordinator's integrated diff, tests and handoff to affected owners.

**Flag.** Two workers overwrite evidence, a consumer disappears from the combined result or competing answers to one question count as coverage of several.

**Keep.** Readers share an immutable snapshot. One writer can own interdependent changes. Separate directories suffice when all mutable resources are independent.

**Fix.** Propose serializing the conflicting step or isolating its writable resource. Specify two distinct inputs in both orders and the expected combined result for each consumer.

### CH-08.C Check pauses, retries and cleanup

**Trace.** Reconstruct attempt counts and remaining authority from the whole request. Compare the last confirmed effect, current revision, pending approvals and any workspace disposal with the next worker's first action.

**Flag.** A handoff resets the failure limit, repeats an uncertain write, trusts an old pass after a change or removes work that was pinned or outside the cleanup grant.

**Keep.** A single issue history can preserve the stop and the resume point. A documented new grant can permit another attempt.

**Fix.** Recommend carrying forward the count and last verified result. Specify a handoff just before the limit and a changed checkout where the next worker must stop or recheck.

### CH-08.D Test the diagnosis

**Trace.** Trace the reported symptom through the failing input, first wrong value, competing explanation, patch and same-surface observation. Compare repeated failed fixes for a shared assumption.

**Flag.** The claimed cause predicts the same observations as an alternative, the patch hides the symptom or the only pass uses a different build or path without explanation.

**Keep.** A preserved capture can settle the cause. An unreproducible report may correctly end as inconclusive without a patch.

**Fix.** Identify the smallest observation that separates the causes. Propose a regression case on the reported path and a valid adjacent case that must stay unchanged.

### CH-08.E Compare workers and procedures

**Trace.** Inspect matched trials for each claimed advantage from adding or removing a model, tool, role or memory step. Compare old failures, valid alternatives and stops with the same starting information and independent checks.

**Flag.** The worker retrieved a later fix, the winning setup loses a required approval or the comparison omits failed attempts or delegated effort.

**Keep.** Keep one worker or an existing script when it achieves the same result. Preserve an independent approver wherever required.

**Fix.** Propose withholding later answers and varying one role or step. Specify costs and accepted outcomes including stops. Recommend the simpler qualifying setup on a tie.

### CH-08.F Verify performance work

**Trace.** Match each target to the original workload, baseline trace, slow operation, attempt history and final full comparison. Check cheap screening results against full runs including rejected candidates.

**Flag.** The faster version skips work, breaks a contract, shifts delay past the measured interval or wins only on a substitute workload.

**Keep.** A repeatable end-to-end check can settle the decision without a separate screening tool. Treat noise as inconclusive.

**Fix.** Recommend restoring the missing workload or behavior check and specify matched repeated measurements on the same surface, including a known regression.
