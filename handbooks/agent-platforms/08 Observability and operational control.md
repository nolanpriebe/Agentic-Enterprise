# 8. Observability and operational control

<a id="plt-09"></a>

[Contents](00%20Start%20here.md) · [PLT-09](#audit) · [9. Operating and evolving the platform](09%20Operating%20and%20evolving%20the%20platform.md) →

When a team moves agent work from laptops to shared runners, it gains a queue of jobs. That queue tells you what ran on those machines. It misses local work, requests still waiting to start and what another team actually accepted.

## A shared view of agent work

Start with a question an operator needs to answer across teams. **What is waiting for review, and who can take it next?** Connect each request to its owner, every run and the receiving team's decision. People can keep working locally while the organization gains a shared view.

Suppose the assignment is to prepare a patch for review. An engineer drafts it locally and a hosted worker checks it. A reviewer accepts the patch. Counting completed jobs would double the reported output. Counting only the hosted job would miss part of the cost.

![A tracker, local and hosted workers, and code review supply one read-only history. Operators see waiting work. Leads count one accepted change and the cost of both runs.](figures/shared-work-view.svg)

<sub>Source · [Connecting work records](#connect-the-records-you-already-have) · Handbook example. The agreed outcome is an accepted patch.</sub>

| Where to look | What it contributes |
| --- | --- |
| Work tracker | One ticket per request, its owning team and current status. Include requests with no runs yet. |
| Laptop and hosted runner | Two runs under the same request. Keep the time and cost of each. |
| Code review | The reviewer’s decision on the exact revision. A passing build alone leaves review open. |
| Shared history | Match the records by ticket number within the project. Preserve pending decisions and missing data. |
| Operators | Group by status to find requests waiting for review and identify their owners. |
| Team leads | Group by team. Count one accepted change and include both runs in its cost. |

**Start with links on the ticket.** Once several teams share a queue, use a saved query over those links. If people spend time reconciling systems, collect the same fields automatically. Centralizing visibility does not require moving every job or copying every log.

The view is read-only. Approval stays in the review system. The ability to stop a write stays with whoever controls the worker or destination. If the team promised a working release, follow the change through deployment and use before counting it as delivered.

## Connect the records you already have

Start with the owner's list of requests and targets, including work that never started. For one patch, use the ticket number as the request ID. Keep each system's own references with the project and source so two jobs numbered 17 stay distinct. A second operator should be able to follow the ticket to the checked change and accepted outcome, then work back from a destination receipt without the first engineer's laptop.

| Source | What it records and how to join it |
| --- | --- |
| Issue tracker or intake queue | Assign a stable request ID. Link each task ID to that request, input revision, target, owning team and agreed result. One issue can serve as both request and task. |
| Local launcher or hosted job | Save a new attempt ID under the task before each start. Link a retry to its previous attempt and delegated work to its parent. Record deferrals and stops with reasons in shared issue or job history. |
| Runner | Link its job ID to the attempt. Report start and exit as they happen, with the local or hosted route, recipe version actually loaded, usage against limits and last step. |
| Publisher | Before sending a write, save its action ID, target and candidate against the attempt. Keep the action ID across retries of the same effect. Record each send and reply separately. |
| Destination and verifier | Match the destination's receipt to the service request ID or recorded action ID, acting account, target and revision. After a lost reply, the verifier looks up the pending action at the destination before anyone considers a retry. |
| Build and review systems | Attach the check result to the exact candidate. Follow the destination's draft and revision history through any merge to the artifact that shipped. Retain the review decision even when the assignment ends at review. |
| Receiving team | Record acceptance, rejection or a pending decision against the delivered revision and request. For a release, include the observation period, later failures and repairs. A draft receipt alone settles only a promise to deliver that draft. |

Suppose an engineer prepares a patch locally and asks CI to finish the build. The local launcher links its attempt and candidate revision to the issue. The hosted job links its own attempt, job number and checked revision to the same issue. Before sending the draft, the publisher links the action to the attempt in protected history. It saves the code host's receipt there and links the draft and revision back to the issue. A reviewer matches the receipt to the repository, draft and checked head. Preserve the original links if someone can edit the draft description. A runner exit alone cannot confirm delivery.

**Keep the ticket while another operator can do both lookups in time.** If handoffs lose links, have the launcher or job add them at the source. If operators still fall behind, use job hooks or read-only exports to populate a saved view. Start from all targets, keep those without attempts and work back from destination activity to find unlisted callers. Keep unmatched effects visible. Deduplicate notifications by source and event ID. Use source sequence or request history to resolve order.

**Check freshness before acting.** Show each source's last successful read and the period covered. Compare expected triggers with event and collection times. A check before each batch may suffice. For continuous starts, refresh within the time the owner can tolerate an unseen write.

If a laptop stops reporting before a scheduled start, the operator checks local history and the destination directly. Show the result as unknown and hold decisions that depend on the missing interval, including retries and expansion on that route. If only the auditor lacks access, seek an authorized extract of the existing records. That alone gives no reason to add a feed.

Leave sensitive details in their original systems and collect only permitted references. Limit access by team and retain enough history for the agreed investigation and observation windows. Exclude credentials, prompt text, customer documents and unrelated messages. [OpenAI's harness account](https://openai.com/index/harness-engineering/) describes temporary logs and metrics for individual worktrees. A temporary trace helps diagnose a run. Save the few durable references needed after that workspace disappears.

### When the shared view is out of date

Suppose the build passed and the publisher sent a draft to the repository. The connection dropped before the repository replied.

1. **Check the time covered.** The shared view last read the repository before the draft was sent. An empty result tells you nothing about delivery.
2. **Hold the retry at the publisher.** Look up the original submission directly in the repository. If the draft exists, link it to the request. Keep the hold while delivery is uncertain.
3. **Keep review open.** A saved draft proves delivery to the repository. The reviewer still decides whether to accept the patch.

## Give the operator a standing view

Give service owners access to their assignments and reviewers a link to the checked candidate and decision. Operators need to see all routes they cover, including local starts. Show the owner, target, route, last confirmed step, evidence age and next action. For the migration, group by campaign and service and keep every attempt, action and release available beneath that row.

Link to the stop control and name who may use it. A dashboard can show a laptop job it cannot stop. Where only a reviewer can publish, withholding approval can hold publication. Where workers can write directly, identify who can revoke existing access or block the operation at the destination. Track process shutdown separately from blocked writes and earlier sends. Show “visible, stop unconfirmed” wherever the required stop lacks proof.

| What the operator sees | Where the answer comes from | Operator response |
| --- | --- | --- |
| Waiting, deferred or active | Target list, issue history, local starts and hosted jobs | Check a silent run with its owner. Stop an unauthorized start and check for pending writes. |
| Write pending or draft open | Publisher records and destination history | Reconcile a lost reply before resending. Trace an unmatched draft back to its publisher. Route overdue review to the owning team. |
| Merged or deployed | Merge history, artifact and deployment events | Hold expansion if the running artifact differs from the verified change. Ask the release owner to establish what shipped. |
| Under observation, verified or reversed | Release time, version history and consumer results | Keep an incomplete window open. Reopen a reversed result and apply the agreed pause rule. |

### Work back from a release to its runs

For the library migration, the billing team wants to know which version it shipped. The operator needs to know whether the service still needs work. Both answers come from the same history.

| Record for the billing service | What it establishes |
| --- | --- |
| First attempt | The first patch failed a compatibility check. Its run still counts toward total effort. |
| Second attempt | The revised patch passed. The publisher linked this run to the draft the reviewer accepted. |
| Release | The build used the merged code. The team later rolled back the release. |

Keep the task key unique across campaigns. For every attempt, save the job reference, skill and model versions, candidate revision and check result. Link the publisher's action to the attempt and the draft in its repository. Follow the draft's final revision through merge, build and deployment. A squash merge can change the revision ID while preserving the checked content. If someone edits the code, verify the new content.

The following queries use sample names from the billing migration. They answer different questions.

Keep two answers for each service in `current_status`. The comparison uses `first_release_outcome`. For `billing-ledger` that stays `rolled back` even if a repair succeeds. Operators use `state` to decide which migrations still need work. Set it to `verified` when the migration is in place, the qualifying release has stayed deployed for seven days and the consumer has read the messages with the agreed rounding. A repaired migration earns that status through its own full window. Restoring the old library alone leaves the migration open.

Query the owner's frozen `targets` list against that current view. A stale or incomplete feed sets `evidence_complete` to zero.

```sql
SELECT t.service, t.owner, s.first_release_outcome, s.state, s.last_seen
FROM targets AS t
LEFT JOIN current_status AS s
  ON s.campaign = t.campaign AND s.service = t.service
WHERE t.campaign = 'ser-mig'
  AND (s.state IS NULL OR s.state <> 'verified'
       OR COALESCE(s.evidence_complete, 0) = 0)
ORDER BY t.owner, t.service
```

A later reversal reopens the service. A missing status stays on the list. Check the controller and destination before labeling it unstarted. A lost feed can hide completed work.

To work backward, start at the release named in an alert. The `deliveries` view joins deployments to draft actions through the service, draft and revision history. It keeps releases even when no action matches. Since several attempts may edit the same draft, join on both the task and attempt.

```sql
SELECT d.service, d.draft, d.head_at_merge, d.merged_revision,
       d.task_id, d.attempt, a.run_id, a.skill, a.model, a.candidate
FROM deliveries AS d
LEFT JOIN attempts AS a
  ON a.task_id = d.task_id AND a.attempt = d.attempt
WHERE d.service = 'billing-ledger'
  AND d.release_id = '2026.05.14-3'
```

In the example, the query should return the second attempt and the revision the reviewer accepted. No row means the release itself needs reconciliation. Check the source records if a run is missing, several unexpected matches appear or the revision differs. Compare the target list with repository changes, deployed dependencies and consumer reports to find services omitted from both queries, including work done by scripts or by hand.

## Run the pause from the evidence

A hold on new admissions leaves earlier jobs and requests alive. Keep the affected writes blocked until the owners can account for that work, demonstrate the stop and verify the repair. Unrelated operations should continue.

1. **Block new and active writes.** Record who paused what, when and why. Have the dispatcher hold new starts, delayed work and retries. Have the host operator [stop workers and delegates](04%20Building%20the%20execution%20environment.md#rehearse-a-stop-and-a-second-run) and the access owner [withdraw grants and close sessions](05%20Authority%20and%20trust.md#end-the-grant). Check schedules, direct tools, service credentials and downstream publication jobs for routes around the controller. Block the affected operation at the destination if necessary. Preserve access for authorized investigation and recovery.
2. **Account for earlier work.** Go back to the first possible exposure, including jobs admitted before the hold. Match each assignment, pending action and possible send to the actual destination. Work back from destination activity to find missing callers. A cancellation receipt cannot recall a document already sent. Keep uncertain actions held and use [Recover a lost reply](06%20State,%20continuity%20and%20recovery.md#recover-a-lost-reply) before considering any retry.
3. **Prove the stop before reopening.** If the incident lacks evidence, have the owner rehearse on disposable data under equivalent controls. Try a write from an active worker and a new start through each affected route. Restart the controller during the hold. Verify refusals, settle a request already sent and confirm unrelated work succeeds. A quiet activity log proves none of these outcomes.
4. **Restore and verify.** Give each owner the affected references and unresolved actions. Verify the restored result at the destination. Load the repair in an isolated run using the versions and policy intended for the next group. Reproduce each failure on the faulty version. Require the actual repaired candidates to pass the new cases and unaffected cases. Compare actual loads, including resumed workers, with the tested combination. If they differ, [evaluate the change](09%20Operating%20and%20evolving%20the%20platform.md#evaluate-a-change-before-widening-it) and repeat the stop rehearsal under the new conditions.
5. **Restart only the cleared work.** In this campaign only the campaign owner can authorize a limited restart. Keep writes with unsettled effects and any paths that could repeat them blocked. At admission recheck the decision, capacity and grants. Before any live write, confirm the worker actually loaded the tested repair. Check the first results at the destination before widening again. Restore the hold on a failed check or missing proof.

## What happened in the migration

Choose a stop condition from the harm the owner will tolerate and an observation window from when failures tend to surface. In this pilot the controller automatically holds new admissions when a second distinct release in the ten-service pilot rolls back. Count each service and release ID pair once, even when several alerts report the same rollback. A replacement that also rolls back is a second affected release, even at the same service. Any operator may pause earlier, including for a severe failure repaired in place. Track those repairs separately.

Here the two rollbacks affected different services. The operator confirmed the hold and stopped active work in scope. Service owners checked the restored versions directly. A redeployment of an older artifact may leave no revert commit. One consumer saw a rounding change and another could no longer read the wire format. Both shipped candidates passed their checks. The fixtures omitted both inputs. Compare the eight other services and search for the same encoder behavior outside the pilot. A shared skill version helps locate candidates but cannot establish cause.

Eight first releases held through their seven-day windows with confirmed consumer use and correct rounding. Two rolled back and 90 services were never attempted, leaving 92 unresolved at that point. Two rollbacks alone cannot establish a change in underlying risk.

Before any limited restart, finish assessing the first wave's observation windows. Run both missed inputs against the actual repaired candidates with the intended model, skill, tools and checks. Require correct rounding, readable messages and unchanged behavior on ordinary inputs. Follow [Run the pause from the evidence](#run-the-pause-from-the-evidence) before reopening.

[Continue to chapter 9](09%20Operating%20and%20evolving%20the%20platform.md) →

**Capability.** Operators can trace local and hosted attempts from request to outcome and back, spot stale evidence, pause affected writes and resume after verified recovery.

## Audit

**Scope.** Use one item per campaign target or independently controlled workload, split by destination in the review period. Include waiting, excluded, canceled, failed and unresolved work as well as delivered results and unrelated work sharing a stop control.

**Inventory.** Compare owner lists and trigger schedules with queue and runner records, effective stop policy, connector activity, destination histories, outcome feeds and incident decisions. Match stable references both ways. Retain orphan effects, unstarted targets and alternate paths.

**Gaps.** Inspect existing records only. Missing permissions, incomplete feeds, quiet periods and absent pause events leave the relevant behavior unverified. Separate a missing observation from a confirmed absence of activity.

**Coverage.** Cite each target's owner, state, source freshness, effects, control decisions and remaining unknowns. Group targets only when the same evidence settles the same question. Identify sampling limits and planned paths needing a rehearsal. Preserve gaps even with missing coverage and otherwise keep unresolved claims open.

### PLT-09.A Reconcile the operating view

**Trace.** Match work IDs, status and age in the operator's view to source records, last successful reads, job history, outstanding actions and destination changes. Equal totals may hide different items. Check late or repeated notifications and who can read collected data.

**Flag.** A failed feed appears as no work, a pending action disappears, duplicate events inflate results or collection exposes restricted data. Missing access to a source leaves completeness open.

**Keep.** An access-controlled ticket list or saved query suffices if it stays current enough for the decision and exposes missing evidence.

**Fix.** Restore the missing reference, freshness signal or access boundary. Check an empty result, an unavailable feed and a repeated event against the source.

### PLT-09.B Trace affected outputs in both directions

**Trace.** Start with a delivered object or release and match its exact contents through edits and approvals to checks, attempt and loaded versions. Work outward from the failure condition to other targets, including scripted and manual paths.

**Flag.** The view attributes a later edit to the wrong attempt, loses an affected destination or assumes common cause from a version label. A missing mapping leaves attribution unknown.

**Keep.** Native history can establish equivalent content across a renamed document or a squash merge without identical identifiers.

**Fix.** Capture the missing handoff at its source. Repeat the lookup for a changed output, an unaffected neighbor and an alternate delivery route.

### PLT-09.C Verify the outcome window

**Trace.** Compare acceptance and observation periods with delivery times, consumer signals and subsequent reversals or repairs. Distinguish the first outcome from current completion.

**Flag.** A submission counts as verified without required observation, a repair erases an earlier reversal or a verified repair never closes the work. An incomplete observation window leaves durability open.

**Keep.** Destination acceptance alone can close an assignment whose agreed result ends there.

**Fix.** Track each release window separately. Check a missing delivery and a reversal followed by a verified repair. Confirm only the current status changes when the repair qualifies.

### PLT-09.D Follow a scoped pause

**Trace.** Compare the trigger and cutoff with the stop decision. Reconcile all work admitted before the hold, pending actions and sends with destination history. Trace active, queued, delegated and alternate routes through a restart. Check unrelated work too.

**Flag.** A required stop misses an active worker or scheduled publication, blocks unrelated work outside its scope or loses an outstanding effect. No observed activity leaves an untested control open.

**Keep.** A documented manual hold can suffice when an authorized operator can meet the required cutoff and records account for every affected action.

**Fix.** Keep affected writes held. Close the missed route and settle earlier sends. Before reopening, have the owner prove active writes and new starts stop while unrelated work succeeds.

### PLT-09.E Confirm recovery and resumption

**Trace.** Establish the order of reconciliation, stop proof, confirmed restoration, repair tests and restart authorization. Match the failed cases to results on the actual repair and compare tested versions with actual loads before the first live writes. Check who remained blocked and what the destination recorded.

**Flag.** Work resumes without the required decision, before the agreed proof or outside the authorized subset. Missing recovery records leave the outcome unverified.

**Keep.** Owners may repair individual results while a wider campaign remains paused. A justified continuing hold needs no restart.

**Fix.** Require the missing proof before reopening. Verify an early restart and a stale worker stay blocked while only the authorized group running the verified repair can proceed.
