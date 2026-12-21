# 8. Observability and operational control

<a id="plt-09"></a>

[Contents](00%20Start%20here.md) · [PLT-09](#audit) · [9. Operating and evolving the platform](09%20Operating%20and%20evolving%20the%20platform.md) →

A run can finish successfully while the customer gets the wrong document or a live service rejects messages days later. To prevent further harm, operators need to know what is running, which destinations changed and what remains uncertain. Agree who can pause work, what the pause covers and what evidence would justify restarting before increasing the volume.

## Connect the records you already have

Start with a list of the work the business owner intended to delegate. Include the responsible team and every target, even those never started. Follow each task into the runner, then check independent records from the system that received the work. A delivery service's acceptance can prove submission. A receipt can confirm delivery. A later bounce can reveal failure even when the sending job succeeded.

Use links in a ticket or a saved query over existing log and reporting systems. Follow the source request to the worker's job ID. Link that job's output revision to the check and the release that used it. Record any correction against the same request. Engineering can inspect the checked revision, operators can find every attempt and a program lead can count the request once. Each team can keep its existing records. When IDs repeat, include the owning system and project.

As more teams join, give their jobs a common way to report a few events.

- The controller records admissions, deferrals, stops and reasons.
- The harness reports the versions loaded, usage against limits and last step reached.
- The connector records the action reference, requests and replies.
- The verifier attaches destination evidence and subsequent observations.

Collect those records through existing job hooks, service notifications or periodic read-only exports. Restrict who may supply each kind of evidence. Use the source and native event ID to recognize repeated notifications. Keep event time and collection time separately. Use source sequence numbers or request history to settle disputed order. Track when each feed last read successfully and which period it covered. Have the operator compare that time with the next admission decision. Hold expansion when the evidence it requires is out of date. A failed read, an empty queue and a schedule suspended for lack of budget can look identical.

For example, a connector can emit this record after the repository confirms a draft. The action ID survives retries. The source and event ID identify this particular observation. The collector adds its own receipt time. Keep the pending action recorded before dispatch even if this event never arrives.

```json
{
  "source": "repo-connector",
  "event_id": "evt-811",
  "occurred_at": "2026-05-13T15:32:08Z",
  "campaign": "ser-mig",
  "task_id": "ser-mig-billing-ledger",
  "attempt": 2,
  "run_id": "job-57",
  "action": "ser-mig-billing-ledger/open-draft",
  "event": "draft_confirmed",
  "destination": "billing-ledger",
  "draft": 418,
  "candidate": "c2"
}
```

Leave sensitive details in their original systems and collect only permitted references. Limit access by team and retain enough history for the agreed investigation and observation windows. Exclude credentials, prompt text, customer documents and unrelated messages. [OpenAI's harness account](https://openai.com/index/harness-engineering/) describes temporary logs and metrics for individual worktrees. A temporary trace helps diagnose a run. Save the few durable references needed after that workspace disappears.

## Give the operator a standing view

For the migration, use one row per campaign and service to show the current decision. Keep the underlying attempts, actions and releases so a single row cannot hide a second write or an earlier failure.

| What the operator sees | Where the answer comes from | What needs attention |
| --- | --- | --- |
| Waiting, deferred or active | Target list, controller decisions, queue and runner jobs | Missing job, silent runner or start during a hold |
| Write pending or draft open | Connector request and repository history | Lost reply, unmatched draft or review past the owner's deadline |
| Merged or deployed | Merge history, artifact and deployment events | Edited candidate, missing deployment or different running artifact |
| Under observation, verified or reversed | Release time, version history and consumer results | Incomplete window, rollback, replacement deployment or missing feed |

Here are illustrative rows for campaign `ser-mig`. Each task ID is unique across campaigns. The short candidate, model and job IDs stand for full source references.

| task_id | attempt | run_id | skill | model | candidate | check_result |
| --- | --- | --- | --- | --- | --- | --- |
| ser-mig-billing-ledger | 1 | job-51 | v1.4 | m7 | c1 | fixture failed |
| ser-mig-billing-ledger | 2 | job-57 | v1.4 | m7 | c2 | passed |

| service | draft | head_at_merge | merged_revision | release_id | outcome |
| --- | --- | --- | --- | --- | --- |
| billing-ledger | 418 | c2 | a94c21e | 2026.05.14-3 | rolled back |

Both attempts belong to one service. Retain both run records and include the work of both in that service's labor total. The connector links `ser-mig-billing-ledger/open-draft` on attempt 2 to draft 418 in that repository. The code host links its final head to the merged revision. The build and deployment records map that revision to the released artifact. A squash merge can change the ID while preserving the tested content. A later human change to the encoder needs evidence for the changed candidate.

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

Now start at the release in an alert. The `deliveries` view combines each deployment row above with `task_id` and `attempt` from the matching draft action. Match the service, draft and candidate through the code host's revision history. An edited draft can involve several attempts. Keep releases whose task is missing. Match attempts by both keys.

```sql
SELECT d.service, d.draft, d.head_at_merge, d.merged_revision,
       d.task_id, d.attempt, a.run_id, a.skill, a.model, a.candidate
FROM deliveries AS d
LEFT JOIN attempts AS a
  ON a.task_id = d.task_id AND a.attempt = d.attempt
WHERE d.service = 'billing-ledger'
  AND d.release_id = '2026.05.14-3'
```

Expect `job-57`. No row means the release itself needs reconciliation. Check the native records if a run is missing, several unexpected matches appear or the head differs. Neither query alone can reveal all services omitted from the original list. Compare repository changes, deployed dependencies and consumer reports with that list, including work done by scripts or by hand.

## Run the pause from the evidence

A hold on new admissions leaves earlier jobs and requests alive. Keep the affected writes blocked until the owners can account for that work, demonstrate the stop and verify the repair. Unrelated operations should continue.

1. **Block new and active writes.** Record who paused what, when and why. Hold new starts, delayed work and retries. Stop active workers and delegates. Check schedules, direct tools, service credentials and downstream publication jobs for routes around the controller. Block the affected operation at the destination if necessary. Preserve access for authorized investigation and recovery.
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
