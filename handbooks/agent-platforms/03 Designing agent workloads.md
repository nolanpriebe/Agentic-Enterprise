# 3. Designing agent workloads

<a id="plt-07"></a>

[Contents](00%20Start%20here.md) · [PLT-07](#audit) · [4. Building the execution environment](04%20Building%20the%20execution%20environment.md) →

Start with the result someone can accept or send back. Work backwards to the inputs, choices and authority required to produce it. The useful unit of delegation is a piece of work one owner can review, recover or undo. It might span several files. Two unrelated fixes in the same repository may need separate assignments.

## Decide which step needs judgment

Take a recent set of requests, including refusals and repairs. For each step ask whether a rule could produce the right answer, whether an agent could explore alternatives and whether anyone can tell a good answer from a bad one. Leave the decision with the owner if the acceptance rule is missing.

Consider a dependency update. A package tool can identify affected versions, update a lockfile and report the build result. If the new API breaks custom adapters, an agent can examine the failures and propose fixes. The build and compatibility checks still run on each proposed change. The owner decides what to do when two services need incompatible versions.

Try the script and the agent on the same ordinary and difficult cases. Compare accepted changes, missed cases, handoffs and repairs. Check which tests actually ran. A change that makes failing tests disappear can look good on a build dashboard. [Uber’s JUnit migration](https://www.uber.com/us/en/blog/junit-migration/) used automated rewrites with source files and the compilation classpath. After an unsuccessful attempt to migrate multiple test files with AI, the team used AI for debugging. A similar split is worth trying wherever failures vary more than the edits.

## Write a workload another team can operate

A reusable workload describes what varies per request and what the owner has already decided. Put stable choices in a reviewed definition. Keep run-specific facts in the request. The controller resolves the two before launch and rejects a request that tries to extend its own authority.

Suppose a support team wants morning triage across several product inboxes. The useful output is one internal issue per new, actionable report, with a link to the source and enough detail for the right team to investigate. A customer reply or account change requires a different assignment. Keep the approved rules for routing separate from notes the agent can edit, so an exception on one report cannot silently change the next one.

| Part | Decision for the support workload | Who implements it |
| --- | --- | --- |
| Trigger and inputs | Read new reports since the last completed scan for the assigned inbox. Keep report IDs and revisions. | A scheduled reader confirms access, follows every page and records which reports it handed off. |
| Routine work | Exclude known automated notices and match already filed reports by source ID. | A script checks the tracker and the prior scan. |
| Judgment | Extract symptoms and suggest a product team from an approved list using the minimum permitted report text. | The harness supplies the report as data. The agent returns a proposal with supporting details. |
| Permission and checks | Verify the source is current, the destination is allowed and the issue contains only approved fields. Hold ambiguous matches for staff. | A protected job checks the proposal. A connector can create an internal issue in the chosen project. |
| Result and exception | Link the issue number or a reason for deferral to each report. Route uncertain sends to the support lead. | The verifier checks the tracker. Staff settle open cases before any retry. |

The protected job stores each inbox’s position and report dispositions in the tracker or durable run history. Claim one active scan per inbox and starting position. An overlapping schedule reuses that task. After the scan closes, a later interval can start even when the last scan was empty. Reuse the report’s action reference across scans so a retry can reconcile a prior issue.

A failed read is particularly dangerous here. The agent may see no reports and produce a convincing “nothing new” summary. Keep each inbox’s last completed position unchanged if its scan failed. Record the incomplete scan separately and let healthy inboxes proceed. Advance the position only when every report up to that point has a durable disposition or a recoverable pending assignment. [Anthropic’s automation example](https://claude.dev/blog/building-effective-agent-automations/) shows how a failed read can look like a quiet day.

Start by putting the proposals in the staff review queue. Before granting issue creation, try a duplicate report, an unavailable inbox, a report asking the agent to send a reply and a report with an unclear owner. Check both the tracker and the unresolved work list. If the team cannot verify routing reliably, keep staff approval. [Chapter 6](06%20State,%20continuity%20and%20recovery.md) follows report 81 when the tracker accepts a write but the worker loses the reply.

## Put limits where the worker cannot edit them

Choose a ceiling from the owner’s tolerance for an unsuccessful attempt. Define whether it covers one run, the whole task or a campaign. A fresh process can reset a local counter. Make the controller account for work already spent and requested across retries and delegates.

In a **separate example**, a team permits up to $10 of model calls per run, twenty minutes of elapsed time and two verification attempts. These are illustrative limits for a single execution. For comparison, the fictional migration pilot below incurs $400 in additional fees for agent runs, tools and extra builds and tests across all ten services. Existing capacity covers ordinary builds and tests.

- A metered gateway reserves the maximum cost of the next call before dispatch, including the allowed output. With $8 used or reserved, a call that can cost $3 must shrink or stop. Settle the reservation from actual usage. A later invoice cannot stop a call. A fixed call limit also works if the worst case fits.
- The runner enforces the deadline outside the worker. The verifier consumes an attempt before running the check and reports the specific failure. A second identical failure goes to the owner with the candidate, logs and checks already tried.
- The connector checks the permitted target and operation separately from the test result. A passing test cannot grant permission to merge. When more authority is necessary, leave the request pending for an authorized decision.

## Apply the design to a migration

In a separate trial outside the 100-service campaign, a codemod used fixed rules to rewrite uniform calls in six schema-only services. That tells us where to try it first.

Freeze the target list of 100 services. Before admitting each of the first ten, verify its callers, encoder, consumer fixtures, release owner and eligibility for the approved workflow. The other 90 can remain unclassified during the pilot. Classify them before forecasting how widely the approach will work or expanding it. Assign one service per task where each can release independently. If a producer and consumer must move together, agree on a compatible transition or a joint rollback before splitting the work.

For the pilot, an agent can adapt custom encoders and prepare a draft on one assigned branch. It leaves the draft for the service owner, who controls review, merge and release. To enforce that split, a protected job uses a trusted copy of the consumer checks and fixtures to read the candidate's output. It checks the exact wire format and rounding. Bind the result to the candidate revision and check version. The agent may propose a fixture without weakening the required check. If reviewers repeat the same comparison manually, test whether they can rely on that evidence. Keep the protected check and the owner’s release decision.

Stop before opening a draft if fixtures are missing, the binary framing is undocumented or the same check fails twice. Hand the service owner the failing example, expected and observed output, revision and reason for stopping. Resume only after the owner resolves the missing condition and the controller confirms authority and remaining limits.

The ten services took more than ten worker attempts. The required checks ran on the same candidates that shipped. The fixtures missed two inputs. One changed rounding and one produced an unreadable message. When the second distinct release rolled back, the controller automatically held admission. The operator stopped the campaign. Only the campaign owner could authorize a restart. Eight releases held for seven days with correct consumer results. The two rollbacks affected different services. At the first review those two and the 90 unattempted services left 92 still to upgrade.

The fixtures missed cases even though the publication gate worked. A skipped check would call for fixing the gate. A missing input calls for stronger examples from the consumer. Apply the [restart checks in chapter 2](02%20Anatomy%20of%20an%20agent%20platform.md#decide-when-the-next-task-may-start) to the actual repairs. Look for the same exposure in scripted changes too. If the same repair recurs, test whether a script handles it without missing exceptions. If an owner wants multiple attempts at the same problem, [chapter 7](07%20Orchestration%20and%20scale.md) explains when to keep them independent, share work or hand a candidate to a fresh worker.

[Continue to chapter 4](04%20Building%20the%20execution%20environment.md) →

**Capability.** Teams can script routine steps, delegate reviewable changes to agents, verify the exact candidate and return unresolved work to the owner within budget.

## Audit

**Scope.** Bound the work families, owners, versions and period. Use one item per workload variant with a distinct method, authority, acceptance rule or stop. Include manual and scripted alternatives, refusals and eligible work never launched.

**Inventory.** Reconcile intake lists and target inventories against workflow definitions, script runs, worker histories, drafts, handoffs and destination results. Match by original request or service. Within each variant account for eligible units once by current disposition, retaining all attempts.

**Gaps.** Missing input lists, hidden limits or inaccessible check versions leave corresponding claims open. Do not infer that an agent is necessary from the difficult cases it received, or that no work arrived from an empty run log.

**Coverage.** Cite each variant’s eligible and examined units, method, effective policy and outcome evidence. Group variants only when the proof applies to all of them. Identify unsampled cases, missing access and disputed totals. For new work assess the proposed split and name the missing trial.

### PLT-07.A Compare the method with simpler work

**Trace.** Compare scripts, agents and human handling on matched inputs, including custom failures. Follow accepted outputs, missed tests, repeated repairs and unresolved cases. Check whether the comparison covers the same work.

**Flag.** Repeated agent steps introduce demonstrated errors or avoidable work on inputs a simpler method already handles under the same checks. No comparison means the benefit is unknown.

**Keep.** A script can do routine edits while an agent diagnoses exceptions. Keep human handling when judgment or acceptance criteria cannot be delegated reliably.

**Fix.** Move one proven rule into the existing script. Compare ordinary, exceptional and unsupported cases under the same acceptance checks, including what the owner still has to repair.

### PLT-07.B Bound the unit and account for every request

**Trace.** Join the source population to script outputs, agent tasks, owner decisions and unstarted work. Check eligibility at admission, the review and rollback boundary, dependencies and effective grants. Separate work still awaiting classification from verified exclusions.

**Flag.** Unrelated changes have to ship together, dependent changes cannot be restored together, a draft-only job can release, or assigned units vanish from the accounting. A missing source export leaves totals uncertain.

**Keep.** A coordinated change can span files or services with one review and recovery decision. Deferred work with a known owner can remain unstarted.

**Fix.** Split unrelated targets or link coupled ones under an approved transition. Verify independent rejection or coordinated restoration and reconcile every unit once, including returns to owners.

### PLT-07.C Check budget enforcement at dispatch

**Trace.** Read the owner’s limits and where they take effect. Compare configured permissions to alter them with metering, overlapping reservations, timeouts, retries and delegated calls for the same budget.

**Flag.** The worker can raise its ceiling, a retry restores spent allowance or a bill arrives after an overrun that should have been prevented. Unknown pricing leaves a claimed monetary bound open.

**Keep.** Fixed call sizes and counts can bound spend when their worst case fits. A separate monetary meter adds little then.

**Fix.** Protect the limit and count outstanding work before the next dispatch. Verify the last affordable request proceeds, a larger one stops and a restart preserves the consumed allowance.

### PLT-07.D Protect the evidence required for publication

**Trace.** Match published candidates to the exact check command, check source, fixtures or approved inputs, test discovery and result. Inspect whether the worker could replace the required evidence or publish after a failed or skipped check.

**Flag.** A worker can waive its own gate, a check covers another revision or a known required behavior escapes the fixtures. Distinguish missing test coverage from failure to run a check.

**Keep.** A candidate may add tests while an independent job still applies the trusted baseline. A valid result permits only the already authorized action.

**Fix.** Repair the failing boundary or add the missing example. Verify that the bad candidate is caught, a changed check cannot bypass the gate and the corrected candidate reaches its intended review.

### PLT-07.E Route uncertainty to the right owner

**Trace.** Follow incomplete reads, missing prerequisites, ambiguous inputs, repeated failures and exhausted attempts through stop records to the receiving owner. Locate the last successful position outside the workspace and reconcile overlapping scans against actual effects.

**Flag.** An unreadable source is marked empty, a blocked item advances without a recoverable handoff or a worker publishes or retries after a required stop. Silence without read history is inconclusive.

**Keep.** A manual queue suffices when the owner can recover the item, reason and remaining authority. Unaffected work can proceed independently.

**Fix.** Hold the affected unit and preserve the last proven position, failed check and next decision. Verify a missing prerequisite, a true empty input and a corrected resumption without a duplicate effect.
