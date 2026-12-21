# 6. State, continuity and recovery

<a id="plt-02"></a>

[Contents](00%20Start%20here.md) · [PLT-02](#audit) · [7. Orchestration and scale](07%20Orchestration%20and%20scale.md) →

When a worker disappears in the middle of a write, its replacement needs to answer two questions. What has already changed, and who still has permission to change it? Restarting from the last saved conversation can repeat a successful action. If the old worker still has access, it can overwrite the replacement's work.

## Keep the facts needed to continue

A checkpoint saves a place in the workflow. A resumed step may run from its beginning. For example, [LangGraph's interrupt documentation](https://docs.langchain.com/oss/python/langgraph/interrupts) explains that the node containing the pause starts again. Code that ran before a request for human input may run twice. Put the pause before the write when possible. Otherwise make recovery safe even if the worker repeats the whole step.

Keep the following facts outside the workspace. A protected issue history and the records of a build job may already hold them.

| Record | What must survive a handoff |
| --- | --- |
| Task | The requested result, responsible owner, current stop decision, time and spending limits, and work already charged against them. |
| Attempt | Which run took the task, the starting revision, loaded instructions and tools, checks completed, last known step and reason for stopping. Each new attempt gets a new run ID. |
| Intended action | One stable reference across retries, the destination and the exact operation and inputs it represents. A follow-up action has a separate reference. |
| Dispatch and result | Which attempt sent or might have sent the request, the service request ID if available and the destination's evidence of success or rejection. |

Reserve the task attempt at admission. Before sending a write, the connector checks the current grant, stop state and required proof. It reserves any per-call allowance and saves the pending action outside the worker. The final send still depends on current authority, as in [chapter 2](02%20Anatomy%20of%20an%20agent%20platform.md). The connector adds the reply when one arrives. Where two workers compete, save the reservation and intent together only if the worker still owns the action and no other caller already reserved that send. Record retries inside the tool too. Otherwise a single visible attempt can make several chargeable calls. If the record cannot be saved, hold the write.

A crash after saving intent and before sending looks like a crash just after sending. Mark the effect uncertain until the destination settles it. Keep that distinction even if the runner reports a failure.

After a controller restart, recover stops and rebuild each [admission limit](07%20Orchestration%20and%20scale.md) from durable records. Match claims and running jobs to pending actions, open drafts, release approvals, deployments and observation windows. Count a reservation once as it moves through those states. In the ten-service pilot, a restart on day five could find no open drafts and all ten releases still under observation. Keep service eleven waiting. The controller can store nothing locally if it can reconstruct those decisions elsewhere. Hold affected starts if it cannot.

A later worker can use the summary to find the last step, then reload current policy, inputs, remaining limits and destination evidence. Recheck any result that depended on a changed revision. A remembered instruction to continue cannot lift a stop.

## Recover a lost reply

The [inbox reader in chapter 3](03%20Designing%20agent%20workloads.md) keeps the scan position and report assignments in protected history. An overlapping schedule can find the existing assignment. This prevents two starts but still leaves a problem if the worker loses its reply.

An agent on a laptop files an issue for report 81. The tracker creates issue 542, but the connection drops before the agent sees the number. A hosted worker files issue 543. Both workers were trying to finish the same action, `report-81/create-issue`. This example assumes a unique report number. Include the inbox when numbers repeat. Replying to the reporter would be a different action.

![The tracker creates issue 542 but its reply is lost. Filing again creates duplicate 543. Matching the reference lets the hosted worker reuse 542.](figures/issue-recovery.svg)

<sub>Source · [Report 81 handoff](#plt-02) · Hypothetical outcomes after a lost reply</sub>

| What the replacement finds | What to do |
| --- | --- |
| The laptop timed out while filing an issue for report 81 | Look up the reference in the tracker. Filing again without checking can create duplicate 543. |
| The tracker links `report-81/create-issue` to issue 542 in the intended project and the request matches | Reuse 542. Continue only with work still authorized. |
| Every earlier send definitively failed or was canceled without effect and none can still arrive | Resolve the cause before reserving another authorized try. |
| The search is empty and the first request could still finish | Hold the write unless the destination guarantees a single effect for another submission of this request. |
| The task stopped or used its last attempt | Reconcile the result through authorized reads. Neither worker starts another try. |

An empty search cannot prove a failed or canceled delivery. To retry while the outcome is unknown, the tracker itself must turn competing requests with the same key into one effect. Check the scope and lifetime of that guarantee. If the tracker compares keys per account, a replacement using another account may create a second issue. If it forgets the key overnight, a morning retry can do the same. A changed project or payload needs the owner's decision about the original request before treating it as new work.

Even after confirmed failure, two replacements might both decide to retry. Let only one reserve the next send against the same action, provided the previous sender can no longer act. Check that the destination and inputs still match, the assignment remains active and the budget permits the call. Record the new send before dispatch. A competing caller reads the updated record and reconciles it.

Apply the same reasoning to document delivery. A mail service may accept the report before the connection drops. Match its request history to the approved document and recipients before deciding whether another send is safe. A missing recipient acknowledgment does not mean the service lost the message. When only some recipients are confirmed, resolve the rest individually.

For an occasional timeout, a person who checks tracker history and releases the hold can be enough. If history never settles the request, leave it with that owner as unresolved. A longer wait alone proves nothing.

## Transfer the right to publish

In the migration, a stalled worker A can wake after B takes over the service branch. Even a destination that requires the expected branch revision may accept A's write. A could still know the current revision or read it again.

One design gives each successive owner a higher number. The destination checks the current number bound to the authenticated worker and the expected revision together when it updates the branch. The worker cannot choose its own number. Here is the sequence an owner can test on a disposable branch.

| Event in order | Current owner and revision | Destination decision |
| --- | --- | --- |
| A stalls while preparing a change | A, grant 7, revision `r1` | No write yet. |
| Ownership transfers to B | B, grant 8, revision `r1` | Invalidate grant 7. |
| A tries to replace `r1` | B, grant 8, revision `r1` | Refuse A even though `r1` still matches. |
| B replaces `r1` with `r2` | B, grant 8, revision `r2` | Accept B. |
| A reads `r2` and tries again | B, grant 8, revision `r2` | Refuse A again. |

If the host lacks that check, revoke A's access, settle outstanding writes and reread the branch before admitting B. A serial queue suffices if the first worker and its pending requests really are finished. A missed heartbeat alone cannot establish that.

An owner can rehearse both failures without the original workspace. Drop a tracker reply and omit the last attempt from the summary. Check the recovered counts and the actual issues. Repeat with cancellation during the handoff and after the last permitted attempt. A late success belongs in the history even when neither worker may start another action.

[Continue to chapter 7](07%20Orchestration%20and%20scale.md) →

**Capability.** A replacement can recover the task, limits and stops, reconcile uncertain writes at the destination and continue without duplicating an effect or allowing a displaced worker to write.

## Audit

**Scope.** Cover each recoverable operation by workload, destination and handoff method in the review window. Include automatic retries, interrupted approvals, manual restarts, host changes and concurrent replacements where possible.

**Inventory.** Find restart points and writes in workflow definitions, tool retry settings and queues. Match run histories, owner transfers and action references to destination events in both directions. Retain unresolved dispatches and effects with no known attempt.

**Gaps.** A missing reply, empty search, silent worker or absent local file cannot settle remote state. Identify which dispatch history, destination guarantee or ownership decision is missing. Inspect existing evidence only.

**Coverage.** For each operation cite the retry path, authority, limit, reference and observed effects or missing records. Group only identical recovery guarantees. Bound any sample, explain inapplicable transfer cases and leave unexercised designs open with a proposed owner trial. A gap takes priority over unresolved cases. With no gap, unresolved cases keep the chapter unverified.

### PLT-02.A Restore the right work

**Trace.** Compare saved task state with the replacement's starting state after a restart, repeated trigger or approval. Locate the first step executed again, inputs, revision, previous checks and writes before the pause.

**Flag.** A replay duplicates an effect, skips required remaining work or carries proof across a changed input. A summary alone leaves recovery unverified.

**Keep.** Rebuilding from protected task and service histories works even when no workspace or conversation survives.

**Fix.** Move the pause ahead of the write or recover the missing action and input references. Verify continuation with a missing summary and a changed candidate.

### PLT-02.B Settle uncertain effects

**Trace.** Follow each intended action through possible sends, tool retries and independent destination results. Check who could reserve a retry, whether prior sends could still arrive and whether the destination's guarantee covered the caller, inputs and elapsed time.

**Flag.** The system loses pending writes by recording only replies. Also flag an unprotected retry while delivery is uncertain or a different action inheriting the original result. Missing service semantics leave an apparent retry unresolved.

**Keep.** A manual hold until confirmation or a proven single effect for overlapping submissions can both prevent duplicates.

**Fix.** Record the attempt and reference before dispatch and block uncertain retries outside the guarantee. Have the owner lose a reply in a test project and confirm one matching result and a distinct follow-up.

### PLT-02.C Carry limits and stops across workers

**Trace.** Reconstruct reservations and stops across controller restart, including releases under observation. Compare the remaining allowance with admissions, delayed dispatches and tool retries.

**Flag.** A restart loses a stop or resets a limit, or a worker starts a write after cancellation or exhaustion. A late completion with unknown dispatch time needs its request history.

**Keep.** Authorized reconciliation of an earlier request can continue after new writes have stopped.

**Fix.** Check current task state and charge each reservation once at the step it limits. Verify cancellation during transfer and a last-attempt timeout leave neither worker able to retry.

### PLT-02.D Refuse displaced writers

**Trace.** Match ownership changes to destination authorization and object history. Find the service's response to the old writer before the replacement updates the target and after the old writer learns the new revision.

**Flag.** A former owner can still publish against a matching revision. A lease timeout without evidence of effective exclusion leaves the transfer unverified.

**Keep.** Serial completion or confirmed revocation with pending writes settled can exclude stale writers without numbered grants.

**Fix.** Close the previous writer's route before takeover or enforce ownership on update. Verify both stale writes fail while the replacement's write succeeds.
