# 2. Anatomy of an agent platform

<a id="plt-06"></a>

[Contents](00%20Start%20here.md) · [PLT-06](#audit) · [3. Designing agent workloads](03%20Designing%20agent%20workloads.md) →

Before building a service, find where your existing systems decide what can run, perform the work and verify what changed. A single protected build job and a reviewer can cover most of these responsibilities. Add a component when a missing decision or handoff warrants it.

## Build the first working path

1. **Start with a supervised patch.** The engineer checks the assigned issue, records each local attempt there and links the issue when submitting the change. The code host retains the checked revision and the reviewer's decision. If the reviewer controls publication, another engineer can recover the result and supervision meets demand, keep this arrangement.
2. **Share the handoff.** When the work recurs, put the inputs, checks and exception rules in a reviewed recipe. Have the local launcher record starts and results against the issue. Use a saved view of issues, attempts and destination records to find work still waiting for an owner. Keep manual entries when they stay current.
3. **Move just the step that needs a host.** If work must survive a laptop closing or reach a protected service, let an engineer start an isolated CI job. The job checks the request, requester and target against trusted configuration. Only that configuration can select the grant. Record the attempt in the same view and return the patch and test results for human review.
4. **Delegate a bounded write when repeated handoffs cost time.** A protected job can verify the exact candidate and submit a draft under a restricted grant. Keep release credentials outside the worker. Confirm that a reviewer can find the draft from the request and the producing attempt from the draft.
5. **Prove control before scheduling.** In a disposable project, deliver the same event twice, withdraw a queued assignment and stop a worker during submission. Expect one eligible attempt for duplicate delivery and no launch after withdrawal. Reconcile a lost reply at the destination. Hold uncertain writes and keep new work supervised until the operator can stop it and account for its effects.

[OpenAI’s Symphony project](https://openai.com/index/open-source-codex-orchestration-symphony/) illustrates how a project board can drive dispatch. Define the end of each stage separately. In an [AWS demonstration at 54:18](https://www.youtube.com/watch?v=4Qek_jhSWsI&t=3258s), items under Deploy still awaited approval. Verify a release against deployment history.

A worker can report success after posting to the wrong branch or lose its connection just after the repository accepted the right change. Check the destination before deciding whether to retry.

## A reference architecture

A **controller** is the code outside the agent that starts, limits and stops work. A **harness** is the program that runs the agent loop. It chooses context, calls the model, validates proposed tool calls, invokes tools and returns observations for the next turn. A **tool** performs a defined operation, such as reading a file or running tests. A **connector** translates an allowed operation into a request to an external service under the right identity.

Trace a pause to both the worker and the connector. A submission sent before the pause can still reach the code host. The verifier has its own read access to check the result.

![A pause stops the worker and withdraws the connector’s grant. The verifier can still check the code host for drafts.](figures/platform-architecture.svg)

<sub>Source · [Reference architecture](#a-reference-architecture) · Proposed controls for a hosted migration with draft access.</sub>

| Connection | What crosses the boundary |
| --- | --- |
| Requester or event to task queue | Register the target and requested work under the owner’s policy. Queue the task reference. |
| Operator and controller | An authorized operator can pause a campaign immediately. The controller holds queued tasks, stops active workers and withdraws their grants. Only the campaign owner authorizes resumption. |
| Controller, run history and isolated worker | Check current task state, remaining limits and review capacity before starting. Save attempt and version records outside the worker. Send blocked tasks and evidence to the service owner. |
| Harness and model API | Send selected context and tool results through a metered endpoint. The model proposes an action. The harness checks whether it can invoke that tool. |
| Tools and workspace | Tools edit and test the private checkout and return results to the harness. The worker gives the connector a candidate ID. A protected job checks that exact candidate and supplies proof independently. |
| Worker through repository connector | The connector checks the current grant, run, branch and proof. It sends the draft and action ID to the code host. On pause, the controller withdraws the grant and the connector blocks new writes. |
| Connector to run history | Before sending, save the pending action ID, task, attempt, target and candidate. Record the reply or uncertainty independently of the worker. Return the result or timeout to the worker if it is still there. |
| Code host, CI and release system | The host records the draft revision and action ID. Match the task and attempt to the candidate revision, pull request, merged revision and deployment. CI checks the posted revision. The service owner controls release. |
| Read-only verifier to controller | Match the action ID from run history to destination records, checks and deployments, even after a stop. Review delays and rollbacks can slow or pause admission. Missing proof leaves the result open. |

The worker box groups processes by assignment. The build runs with fewer privileges than the harness. [Chapter 4](04%20Building%20the%20execution%20environment.md#give-each-process-only-the-access-it-needs) shows which process can reach each service.

## Map the roles onto systems you have

| Responsibility | Supervised local work | Shared service |
| --- | --- | --- |
| Decide what may start | Engineer opens an assigned issue, checks its current state and launches a limited session. | A dispatcher claims an eligible task from the board or queue. |
| Execute and stop | A local harness and isolated workspace run under host limits. The engineer can stop the entire job. | A disposable runner accepts a job identity from the organization’s identity provider. The controller can stop it independently. |
| Publish | Engineer reviews the patch, then submits it through the code host under their own identity. | A protected job exchanges its identity for a short-lived grant. Only the connector can use it to publish. |
| Verify and recover | A reviewer checks the issue, draft and CI result after the laptop is closed. | A read-only service joins those records to the run and reports unresolved actions. |

The controller, policy and grant issuer form the **control plane**. Protect them from repository scripts and generated code. A worker can propose a longer timeout or another tool, but it cannot change these decisions itself. With an existing build service, this may be as simple as running the protected steps from a trusted workflow revision in a separate job.

## Decide what survives a worker

The workspace holds temporary files and scratch results. Durable run history records what the worker was asked to do and what it tried. The destination records what changed. Copy any artifact needed for review out of the workspace before teardown.

Give each request a durable identity before handing it to a worker. A **task** is the assignment that survives retries. An **attempt** is a numbered try at the task. In this example each attempt starts one worker **run**. An **action** is one intended external effect. Several calls can try to complete the same action.

Link the original request to its task IDs. Keep those links across attempts so the service owner can find the check and the person measuring results can count the original request once. These records can live in different systems.

| Record and owner | Example contents | Why it survives |
| --- | --- | --- |
| Campaign and task, service owner | Campaign `ser-mig`, first wave, task `ser-mig-billing-ledger`, source request and revision, allowed branch, draft only, required checks and reviewer | A new worker knows the exact assignment and where to return it. |
| Attempt, controller | Task plus attempt 2, runner job `job-57`, current grant reference, start and stop state, remaining allowance, loaded skill `v1.4`, tool and model versions | A restart can distinguish the current job from attempt 1, which failed a fixture check. |
| Action, connector | `ser-mig-billing-ledger/open-draft`, intended repository, branch and candidate, calls sent and replies received | A lost reply leaves a specific effect to look up. Creating a draft and updating it are distinct actions. |
| Result, verifier | Pull request 418, candidate `c2` and CI run, merged revision `a94c21e`, release `2026.05.14-3`, rollback record | An operator can start from the failed release and work back to the generating attempt. |

The trusted publishing job can put the task and action IDs in pull request metadata and retain the code host’s reply in CI. This often avoids a separate database. Check that an edited description cannot silently replace the original link.

A pull request can receive another commit. A squash merge can produce a different revision. Preserve the code host’s mapping, the exact candidate tested and the build or artifact actually deployed. If behavior changed after the check, get fresh proof before relying on the result. Do not store live tokens or whole transcripts just to link these records.

[Anthropic’s managed-agent design](https://www.anthropic.com/research/managed-agents) separates persistent session events from a replaceable harness. A replacement can recover what the harness tried. Only the destination or an equivalent authoritative receipt can establish whether the last write took effect.

## Connect a queue without losing requests

A queue lets a caller submit work and leave. When a worker becomes free, the request may have been withdrawn or the reviewer may already have more drafts than they can handle. Track three counts separately.

- **Waiting tasks** have been submitted and have yet to start.
- **Running workers** occupy execution capacity until they exit.
- **Outstanding reviews** include promised drafts and open ones. For a task that produces one draft, reserve one place at admission and keep it through requested revisions. When a worker exits, its draft may still need review.

Even a single worker can overwhelm reviewers. After cancellation, check for an open draft or pending write before returning its review place. [Chapter 7](07%20Orchestration%20and%20scale.md#admit-work-against-the-next-owners-capacity) shows how to count capacity by owner.

| Operation | Input and result | If something changed |
| --- | --- | --- |
| Submit | Authenticate the requester. Match the source request ID and revision to the approved work. Return the task ID once the task is durable. | Repeated delivery of the same request returns the existing task. A different target or input under the same request ID and revision needs resolution. |
| Claim | Recheck policy, source, pause and budget. Claim a pending task, create its attempt and reserve worker, review and any rollout capacity together. | Only one competing claim wins. A duplicate notification cannot start another worker. Hold the task if a required source is unreadable. |
| Run | Give the harness a fixed input revision, tool definitions, limits and a reference to a run grant. Record what it actually loaded. | A missing check or unavailable tool can return a blocked task and evidence to the owner. |
| Publish | Submit an action reference and exact candidate. The connector verifies the grant and proof, then records the pending action before sending the write. | On a timeout retain the pending action. A replacement reconciles it before any further send. |
| Observe | Read destination and review records by reference. Update the result and apply the campaign’s admission rule. | A completed draft can await review. A released change can still roll back. |
| Stop | Record the stop where dispatch and tools check it, invalidate the grant and signal the runner. | Redelivery or a host restart must preserve the stop. Resolve any earlier send even when the worker has exited. |

For a small installation, pending task rows can serve as the queue. Update a row only while it is still pending and the required capacity remains available. Save the claim and reservations together before launching. After a crash, look up the job by attempt ID. Exclude a live or delayed launch or revoke its ability to act before replacing it.

With a separate queue, a crash after saving a task can leave it without a notification. Periodically reoffer unclaimed tasks and make dispatch check current state on each delivery. Two notifications must still lead to one claim. [Chapter 6](06%20State,%20continuity%20and%20recovery.md) covers lost replies and workers that return after replacement.

## Make the tool boundary concrete

A protected job runs the trusted consumer checks on candidate `c2` and stores the result under that revision and check version. A later CI run on the posted draft cannot substitute for this precondition. The model can propose `open_draft(candidate="c2")`. It does not need to supply a repository, grant or approval flag.

![The connector gets independent proof and waits for run history to save the pending action ID before sending the draft.](figures/draft-submission.svg)

<sub>Source · [Draft submission](#make-the-tool-boundary-concrete) · One successful first send with the worker still running.</sub>

| Handoff in order | What permits the next step |
| --- | --- |
| Starting condition | The connector has read run history and confirmed no earlier send for this action ID. An unreadable history puts the write on hold. |
| Worker and protected job to repository connector | The worker supplies the candidate ID. The protected job independently supplies proof for that candidate. The connector checks the run, grant, branch and proof. |
| Connector to run history | Save the pending action ID with the attempt, target and candidate. Wait for confirmation. If the save fails, hold the write. |
| Connector to code host | Recheck current authority at dispatch. Send the draft and action ID only while authorized. |
| Code host to connector | The host returns the draft receipt. The connector records it in run history and returns it to the worker. |

Here is one possible implementation in the protected connector. The run identity comes from the authenticated connection. The model cannot choose it.

```python
def open_draft(run, candidate):
    task = current_assignment(run)
    action = task.id + "/open-draft"
    intent = (task.repository, task.branch, candidate)
    prior = history.read(action)
    if prior is UNKNOWN or (prior and prior.intent != intent):
        return HOLD
    if prior:
        result = reconcile(prior)
        if result.matched:
            return result.receipt
        if not result.final_no_effect and not single_effect_guaranteed(prior, run):
            return HOLD
    if not approved_candidate(task, candidate):
        return HOLD
    call = reserve_pending(run, action, intent, expected=prior)
    if not call:
        return HOLD
    return send_if_authorized(call)
```

Here `UNKNOWN` means the history could not be read. Only a reliable record showing no earlier call permits a first send. Three conditions control a retry.

- **Reconcile all earlier sends.** Reuse a confirmed matching draft. `final_no_effect` requires proof that every earlier send failed or was canceled without taking effect and none can still arrive. An empty search is insufficient. Otherwise retry only if the destination guarantees a single effect for this exact request, including the original key, account scope and time window.
- **Record before sending.** Check the approved candidate and required test version. The connector’s `reserve_pending` saves the action, intent, run and remaining allowance in protected history. Only the current owner can reserve the next call. Check remaining budget, exclude the previous sender and save the reservation only if the prior record is unchanged. If another caller won the reservation or the save fails, stop.
- **Check again at dispatch.** `send_if_authorized` checks the current assignment, stop, branch ownership and any required duplicate protection where the write is accepted. A withdrawn or narrowed grant blocks the old operation. Record the refusal, reply or uncertainty. A retry uses the same action ID and a new call record.

Suppose `job-57` dies after dispatch. The connector can still record pull request 418. Even if the connector dies too, the verifier can read `ser-mig-billing-ledger/open-draft` from pending history and look for the matching candidate in the repository. A crash just before dispatch looks the same until the earlier call is settled. [Chapter 6](06%20State,%20continuity%20and%20recovery.md#recover-a-lost-reply) follows both outcomes.

## Decide when the next task may start

Set the stop condition from the harm the owner is willing to risk. Choose an observation window long enough for affected consumers to discover a problem. For a small rollout that requires a decision only between batches, a reviewer can check the release list by hand.

In the migration pilot, check eligibility and reserve one of ten places **before admitting a service**. A replacement worker uses the same service’s place. Eight services under observation leave room for at most two new ones. Once all ten places are assigned, hold the next group until the first group’s outcomes are known and the campaign owner agrees. On restart, recover holds and count each commitment once across tasks, approvals, deployments and observation records. Missing records keep the hold in place. Ten releases on day five still occupy all ten places even with no drafts open.

The controller immediately blocks new starts when a second distinct release in the pilot rolls back. Count each service and release ID pair once. Duplicate alerts count once. A failed replacement release that also rolls back counts separately. Any authorized operator may pause earlier. When the rule fires, the operator confirms the hold and stops active work. Only the campaign owner can authorize a restart.

Require seven days of evidence for each lasting release, including correct results for the consumer. Preserve the first release’s outcome even if a later repair qualifies after its own observation period.

Before a limited restart, reproduce each missed failure on the faulty revision. Load the actual repaired candidates in isolation with the model, tools, checks and policy intended for the next group. Require each repair to pass its failed case and unaffected cases. Verify the first jobs load the tested combination before publication.

The pause limits exposure. Two rollbacks alone cannot establish whether automation changed the failure rate. [Run the pause from the evidence](08%20Observability%20and%20operational%20control.md#run-the-pause-from-the-evidence) in chapter 8 explains how to stop the work and verify a limited restart.

[Continue to chapter 3](03%20Designing%20agent%20workloads.md) →

**Capability.** Operators can match each request to authorized attempts, verify the resulting change at its destination and stop queued and active work across every route.

## Audit

**Scope.** Bound the services, deployment versions and time window. Use one item per distinct path from trigger through controller, worker and connector to destination and verifier. Include manual, scheduled, redelivered and delegated routes where their controls differ.

**Inventory.** Match entry points, event subscriptions, workflow definitions and queue consumers to task records, runner jobs and destination actors. Work backwards from writes and checks as well. Resolve aliases by task and job ID. Keep orphan jobs, stranded tasks and unexplained outputs.

**Gaps.** Missing queue history, a hidden connector or unresolved destination prevents a complete trace. A missing component name proves little when CI or a person supplies its function. Separate a demonstrated lost request from one outside retention.

**Coverage.** Account for each route’s completed, refused, failed, timed-out, canceled and lost jobs in the period. Cite task, attempt, policy and destination evidence. Leave a required cancellation path unverified if neither history nor a rehearsal covers it. Group only identical evidence. Identify sampled runs and unexamined routes. On a new design cite interface evidence and mark runtime behavior unverified until recorded.

### PLT-06.A Reconcile requests with assignments

**Trace.** Compare eligible source events and revisions with accepted, refused, deferred and completed tasks. Include duplicate notifications, changed targets and failed source reads. Follow acknowledgments to durable task records.

**Flag.** An acknowledged request disappears, a repeated event creates a second assignment or the platform treats a failed read as a successful empty scan. Missing source history leaves the comparison open.

**Keep.** A manually maintained board or a single CI submission can preserve identity and account for every request without a separate intake service.

**Fix.** Use the source ID and revision to recover pending work and distinguish changed requests. Verify duplicate, changed and unreadable inputs alongside a normal submission.

### PLT-06.B Establish who can start a worker

**Trace.** Match dispatch and retry code to claims, task state, worker capacity, outstanding reviews, observation commitments and actual job starts. Inspect simultaneous deliveries, delayed starts and dispatcher restarts where available.

**Flag.** Two workers take the same exclusive assignment, a stale notification bypasses a pause or an abandoned claim hides eligible work beyond the promised handoff. Queue depth alone proves none of these.

**Keep.** A serial dispatcher, native job lock or human release of the next task suffices if competing and withdrawn starts are controlled.

**Fix.** Tie the claim to current eligibility and reserve capacity once. Check competing claims and a restart with no drafts open but all rollout places occupied. Verify an eligible later start too.

### PLT-06.C Bind execution to the accepted task

**Trace.** Follow the task revision and approved target into the runner, model context, loaded tool versions and actual connector arguments. Match external writes to current grants, targets and any required independent checks. For writes that can be retried, find the reference recoverable after worker failure and the destination receipt.

**Flag.** A tool substitutes the target, accepts self-certified proof where independent checks are required or risks repeating an effect that nobody can trace after a crash. A catalogue entry alone leaves the loaded version unknown.

**Keep.** An existing protected job can publish for a read-only worker. A destination that enforces a single effect under a recoverable request key may already provide the needed record. A patch-only path needs no publishing connector.

**Fix.** Bind the target and required proof in the trusted job. Use an existing request key or record intent before sending. Verify a substituted target stops and an allowed write remains discoverable after a worker dies mid-send.

### PLT-06.D Verify results and act on them

**Trace.** Start from recorded completions and from destination changes. Join attempts to drafts, exact check inputs and, where promised, merged revisions, releases and outcomes. Match adverse results and review delays to subsequent admission decisions.

**Flag.** A worker summary substitutes for destination proof, a stale check clears a later change or work starts past an agreed pause condition. An unfinished observation window leaves the outcome pending.

**Keep.** A repository receipt can settle draft delivery. A person using existing CI and release histories can verify later outcomes and hold the next batch.

**Fix.** Repair the first missing reference or decision. Trace a success and a rollback in both directions. Verify a duplicate alert changes no count, the agreed trigger blocks admission immediately and the next authorized group loads the tested repairs.

### PLT-06.E Propagate cancellation across the whole path

**Trace.** Match an operator’s stop to dispatch state, the runner’s stop receipt, the connector’s last accepted action and destination records for in-flight sends. Use chapter 4 for process cleanup, chapter 5 for grant expiry and chapter 6 for replacement behavior.

**Flag.** A stop changes only the display, misses a scheduled launcher or loses track of a pending send. A late receipt may belong to an earlier request. Establish dispatch order before attributing a violation.

**Keep.** Native cancellation and destination reconciliation suffice when the stop reaches queued and active jobs and prior effects are known or held for resolution.

**Fix.** Connect the missed launcher or connector to the durable stop. Verify queued cancellation, mid-write cancellation and restart against the destination while an unrelated task continues.
