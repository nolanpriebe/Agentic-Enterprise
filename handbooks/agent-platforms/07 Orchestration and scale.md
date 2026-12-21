# 7. Orchestration and scale

<a id="plt-03"></a>

[Contents](00%20Start%20here.md) · [PLT-03](#audit) · [8. Observability and operational control](08%20Observability%20and%20operational%20control.md) →

A platform can finish every assigned run and still leave the organization worse off. Two workers may overwrite each other's results. Ten careful workers may use all the calls an urgent release needs. A hundred correct drafts may wait so long for review that the underlying work changes and each draft needs fresh checks.

Start with one worker. Find out which part of the work waits, what another worker could do independently and who could accept the extra output. If a person has to review every result and that queue already misses its deadline, a faster drafting step buys little. If independent services are waiting for turns on an idle review team, parallel work may help.

## Decide what workers can share

Splitting a migration across services gives each service its own result. Assigning several workers to the same difficult service gives the owner several attempts at one result. Choose how those attempts interact before setting the limit on simultaneous work.

[Dan Robinson's diagram](https://x.com/danrobinson/status/2134060291562561814) distinguishes four ways of working. The controls below are choices to test against your own task.

| Arrangement | What workers exchange | What the platform must account for |
| --- | --- | --- |
| Solo | One worker retains context throughout. | Use as a comparison for time and effort to one verified result. |
| Fleet | Workers try the same problem independently. A reviewer selects a candidate after submission. | Isolate intermediate work if independence matters. Include the discarded attempts and the cost of choosing. Give one path permission to publish. |
| Swarm | Workers exchange partial results as they go. | Assign each shared change an owner, identify dependencies and verify the combined candidate. Include coordination time and messages. |
| Relay | A fresh context and workspace start from the best candidate so far. This can follow solo or collaborative work. | Carry the candidate revision, outstanding failures, stops and remaining allowance outside the reset. This continues the same task. |

Suppose one worker updates an encoder while another updates its callers. Both report success. If the caller tests used yesterday's encoder, the two reports say little about the combined change. The integrator needs the actual revisions and a check on the assembled candidate. Hold publication on a missing dependency and retire superseded candidates. A simple list of named assignments may be enough. If workers repeatedly duplicate effort, check whether clearer assignments solve it before adding a shared queue.

For independent attempts, compare messages, shared file reads and submission times. Collaboration after submission can be the intended selection step. Collaboration during an attempt changes what an independent comparison can tell you. Compare alternatives on the same inputs, authority and total allowance. Record time to the same accepted result, or the verified result reached by a fixed deadline. Use one worker again if coordination loses the benefit.

## Find where runs actually collide

[Uber reported a collision over a shared commit message](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/). Here is a way to investigate one. Two teams use the same skill in different repositories. Both test suites pass. The skill writes the commit message to a shared temporary file. When two jobs overlap, both commands succeed but the first change carries the second team's message.

An owner can reproduce the race on a disposable host. Give A and B distinct messages. Pause A after it writes, let B write, then let A read. Compare both saved messages with their intended changes. Repeat with B cleaning up before A reads. A missing file and a swapped message point to the same error.

Try passing the message directly. If the tool requires a file, give each invocation its own and let it delete only that file. Two containers may already give identical paths different storage. A queue may already prevent overlap. Keep either arrangement if both teams get the correct result in time. Use the same test for a shared preview or log stream by giving each build a distinct observable result.

## Budget calls where the service counts them

[Anthropic reported that shared API use blocked merges](https://www.anthropic.com/research/multi-agent-governance). Its separate experiment with a sometimes stale copy was a simulation. To investigate locally, trace an urgent update that waited. Which account and time window did the service charge? Include other teams, read tools, child workers, retries and non-agent callers on that account. Match refusals to the combined use. Per-worker limits can all hold while routine reads prevent a merge.

Reduce simultaneous readers if short bursts cause the problem. If total calls exhaust an hourly allowance, spacing the same calls within that hour may still leave nothing for urgent work. Reserve calls by limiting routine use across callers or defer low-priority work until the allowance resets. Check the urgent operation actually finishes on time.

A read-only copy can spare calls. Compare the revision each reviewer saw with the revision the review was meant to cover. A cached immutable revision can be ideal for a pinned check. A request to review the current branch needs a way to detect a newer revision and refresh or hold the result. An owner can compare a current and a stale copy on disposable data before relying on the saving.

The same question applies to shared CI. A draft may trigger a build for every revision and another when the base branch moves. Compare build queue history by draft with urgent build starts. If superseded runs cause the delay, cancel obsolete builds while keeping required checks on the current candidate. Try that before adding runners.

## Admit work against the next owner's capacity

The service team knows who can review a draft and when. The platform team cannot infer review capacity from the number of idle workers. Track work separately for owners who cannot substitute for one another. Include manual and scripted requests drawing on the same reviewers.

For example, two regional offices might prepare customer reports. If reviewers can approve only their own region's deliveries, spare time in one office cannot absorb the other's queue. If one approved team serves both regions and can meet both deadlines, a single limit may suffice.

The pilot used 18 staff hours of review across ten services attempted. Sum the time reviewers spent on each service across all its worker attempts and revisions. Drafting time per service fell 60%, but review time rose 20%, from 1.5 to 1.8 hours. With 18 review hours a week, owners who can cover each other's work could review ten comparable assisted services instead of twelve manual ones. Thirty new assisted services a week would add twenty to the backlog even with one worker drafting in sequence.

Reserving time for urgent fixes lowers routine capacity further. Agree how long review may wait and watch the oldest item against that commitment. If reviewers repeat a comparison already performed by the protected check before publication, test whether showing them the exact candidate and result saves time. Keep the check.

Distinguish requests waiting to start, workers running now and work already promised to reviewers. When the review limit is full, stop admitting new drafts even if a worker is free. Keep the waiting requests in the existing queue. Where several launchers compete, they must honor the same decision.

1. Check the campaign stop, task eligibility, required dependencies and available worker, account, rollout and reviewer capacity. Defer with the reason and the condition for reconsideration.
2. Claim the task and reserve the worker, expected review work and any required rollout place together. One dispatcher can take requests in order. With concurrent dispatchers, make a competing claim fail if another start took the last place.
3. Free the worker when the run ends. Carry the review reservation from the running task to its draft. Count it once through requested revisions and release it when review closes.
4. After cancellation or failure, look for pending writes and open drafts before returning review capacity. Reconcile the queue with the repository so a lost notification leaves neither an invisible draft nor a permanently blocked slot.

If different teams share the pool, check whether urgent exceptions repeatedly displace one team. Admit waiting work as reviews clear, subject to any campaign hold. Remove an extra dispatcher if the existing queue can enforce the same decisions and deadlines.

## Bound the number of releases still under observation

Review ends before some defects appear. If a rollout depends on live outcomes, decide how much work may start before those outcomes are known. A task that ends with an accepted draft can release its place at review without a production watch.

In the migration pilot, freeze the list of 100 services and verify eligibility for each of the first ten before admission. The other 90 may remain unclassified until the team needs to forecast reuse or extend the rollout.

Reserve one of ten places for each service **before accepting it into the wave**. Eight services under observation leave room for at most two more. If two other services are already drafting, none can start.

![Worker capacity returns on exit, review capacity when review closes. The service still occupies a rollout place through seven days of observation.](figures/migration-reservations.svg)

<sub>Source · [Migration pilot](#bound-the-number-of-releases-still-under-observation) · One successful service in the first wave, shown by stage.</sub>

| Resource or decision | What happens in this pilot |
| --- | --- |
| Admission | Reserve the worker, review capacity and rollout place together. |
| Worker | The run occupies a worker until it exits. |
| Review | Count the promised draft once through requested revisions. Free review capacity when review closes. |
| Rollout place | Keep one of ten places through drafting, review, release and seven days of observation. A replacement worker uses the same service’s place. |
| Next group | The remaining 90 services wait until all ten outcomes are known and the campaign owner agrees to proceed. |

Missing evidence keeps the decision open. The controller automatically holds new admissions when a second distinct release in this wave rolls back. Any operator can pause earlier. Only the campaign owner can authorize a restart. See [Run the pause from the evidence](08%20Observability%20and%20operational%20control.md#run-the-pause-from-the-evidence) for the work that can still be in flight.

[Continue to chapter 8](08%20Observability%20and%20operational%20control.md) →

**Capability.** Teams can verify the combined result of concurrent work, keep urgent jobs moving and limit new starts to available review and rollout capacity.

## Audit

**Scope.** Use one item per workload and shared resource or coordination path. Cover worker groups, storage, destinations, accounts and review pools in the period, including competing traffic outside the main scheduler.

**Inventory.** Reconcile launchers, child runs, queue claims and assignment records with actual storage boundaries, provider usage by account, submission histories and reviewer queues. Match peers on the same resource and time window, retaining unmatched use and serial paths.

**Gaps.** A common pathname, growing queue or high call count alone cannot establish interference. Locate actual overlap or a reachable conflict, the required outcome and any deadline. Leave unknown owners, limits or timing unverified. Read existing records only.

**Coverage.** Cite each path's consumers, overlap, constraint, decision and observed result. Group paths only where the same evidence covers them. Explain irrelevant tests, bound samples, retain unseen traffic as a limit and specify the first contention trial for new designs. Report any gap even if the inventory is incomplete. Otherwise missing evidence leaves the chapter unverified.

### PLT-03.A Verify the combined result

**Trace.** Match parent and child assignments to exchanged messages, candidate revisions, submission times, selected output and combined checks. Follow allowances through resets and rejected attempts.

**Flag.** A required contribution is missing, a relay resets the budget, or attempts advertised as independent share solutions before submission. Separate workspaces alone leave independence unverified.

**Keep.** Intentional collaboration, selection after submission or a single worker can all satisfy the assignment when the final candidate has the required proof.

**Fix.** Assign one integrator, separate attempts only where required and carry the task limits forward. Recheck with a missing contribution and a sound combined candidate.

### PLT-03.B Detect cross-run interference

**Trace.** Match writes, reads and cleanup in overlapping invocations to the actual file, preview or log stream behind each name. Compare both outputs to distinct inputs.

**Flag.** A job mistakenly consumes, overwrites or removes another's data or evidence. A matching path with unknown storage or timing remains unresolved.

**Keep.** Direct arguments, isolated storage and timely serial execution each suffice when the results remain distinct.

**Fix.** Remove the shared intermediate or scope it to the invocation. Verify both results after interleaved writes. Repeat with the second job cleaning up before the first reads.

### PLT-03.C Preserve urgent work and current evidence

**Trace.** Join service refusals and charged calls across all consumers of the allowance. Compare urgent completion times and reviewed revisions with commitments and authoritative history.

**Flag.** Routine traffic blocks a required operation or a cheaper read silently checks the wrong revision. Missing account totals leave the cause open.

**Keep.** An existing limit or a cached copy that supplies the required revision and meets deadlines needs no new scheduler.

**Fix.** Defer competing reads or reserve calls at the shared boundary. Verify an urgent update completes under load and a changed revision triggers refresh or a hold.

### PLT-03.D Account for work awaiting review

**Trace.** Match reservations to work IDs by reviewer pool across competing starts, active jobs, uncertain writes, open drafts and review decisions. Include time spent reviewing retries. Equal totals can hide a lost reservation and a duplicate. Match deferrals, releases and oldest waits to the owners' actual commitments.

**Flag.** Two starts take the last reserved slot, cancellation hides a draft, or routine admissions repeatedly crowd out agreed work. Missing review history leaves capacity unverified.

**Keep.** A temporary backlog that clears on time with urgent capacity intact can stay on the current queue.

**Fix.** Reserve once at admission and reconcile against open reviews before releasing the slot. Check concurrent starts and a lost draft reply, then verify timely review and eventual slot recovery.

### PLT-03.E Respect rollout limits after review

**Trace.** Rebuild the owner's rollout population at each admission from distinct assignments, pending work, releases and outcomes available then. Include concurrent teams and a controller restart.

**Flag.** The controller widens a rollout before the agreed evidence arrives or overlooks a stop. Unknown delivery history leaves the decision unverified.

**Keep.** A manual wave decision can work. No production hold is needed for an assignment that ends at review with no runtime effect.

**Fix.** Reserve rollout capacity when the owner commits work. Recheck competing starts for the final place and a restart during observation. Verify unrelated work can use freed review capacity.
