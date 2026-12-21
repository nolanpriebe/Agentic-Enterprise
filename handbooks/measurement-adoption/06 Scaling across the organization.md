# 6. Scaling across the organization

<a id="mea-07"></a>

[Contents](00%20Start%20here.md) · [MEA-07](#audit) · [7. Reporting impact and directing investment](07%20Reporting%20impact%20and%20directing%20investment.md) →

A team halves drafting time. Its neighbor adopts the same workflow, waits for the same release slot and delivers nothing sooner. The first team may have used earlier drafts to catch a release cutoff that its neighbor already meets.

A team might benefit from a shared compatibility test while keeping its own build, reviewers and release process. Moving execution to a shared service and giving an agent more authority each need their own justification.

## Find the work that could benefit

Start with the work teams own, including queues that never used an agent. Compare the service catalog with actual deployments, dependencies and open migration tickets. A repository may contain several services. A single release can affect several owners. Group services by the change they need, what can go wrong and who can verify it.

The fictional migration team froze its list of 100 services and verified eligibility for each of the first ten before admission. All ten had custom encoders, consumer tests and available reviewers. The other 90 can remain unclassified during the pilot. Classify them before a wider rollout or forecast.

| What the next owner finds | What could transfer | Evidence needed before widening |
| --- | --- | --- |
| Uniform calls that a script can rewrite | The rewrite and consumer checks | The script preserves messages on this kind of service. |
| A custom encoder with the same contract | A tested drafting procedure and shared checks | Local owners can review the drafts and their consumers accept the result. |
| Different rounding rules or an undocumented format | The method of comparing old and new output | The owner first supplies the expected behavior and a way to observe it. |
| A contractor in another region maintains the service | Checks the local team can run within its agreement | Confirm who may process the data, approve release and verify the outcome. If raw records must stay local, use counts the accountable owner can substantiate. |

The six easier services used to try the script sit outside the 100. Count actual matches in the inventory before forecasting demand. If several teams need the same checks, share the tested version through their existing builds first. If local sessions routinely stop before scheduled work finishes, compare a hosted run with the local process on missed work, setup and support time. A second team reusing a procedure tells you little about what hosting would save.

## Run a practical second-team test

In this pilot the controller immediately blocks new starts when a second distinct release rolls back. Count each pair of service and release ID once. A second alert for the same rollback adds nothing. A replacement release that rolls back counts again, even at the same service. The operator stops active jobs and can pause earlier for serious harm, even if owners correct the error without a rollback.

Here two services rolled back. Trace each failure to the revision that shipped. In [the billing-ledger records](00%20Start%20here.md#connect-the-records-as-work-spreads), two worker attempts produced one release. Count the labor and fees of both attempts against one service.

One consumer read the wrong rounded value and another could no longer parse a message. Tests passed on both released candidates. Engineers must reproduce each error on the faulty revision, then verify the actual repaired candidates on the missed inputs and unaffected cases. If a required test never ran, the execution owner needs to find how the change reached release without it.

Before a limited restart, confirm the stop prevented further writes and verify restoration of both services. Close all ten seven-day windows and confirm the consumer reads for the eight releases that held. The operator reconciles earlier writes and verifies that the next workers load the tested repair, model, tools and instructions under the tested policy. Recheck any changed combination before it can write. Only the campaign owner can authorize resumption.

For the next trial, choose a constraint that could defeat the proposed gain. Suppose an invoicing team releases every other week, checks rounding by hand and has a consumer that runs only at month end.

1. **Agree what would change the decision.** Suppose the invoicing team needs earlier releases within its usual review hours and spending. Its service owners retain release approval. The operator pauses the trial if either known error returns.
2. **Compare within the receiving team.** Pair comparable services by encoder and consumer. Where practical, randomly assign one of each pair to agent drafting and one to the usual process. Include all assignments even if staff take over. Give both the repaired checks, the same release opportunity and the same required approvals. Count missed release slots. If everyone gets the checks and only one group gets help, the difference tests drafting on top of the checks.
3. **Follow both groups through use.** Include the wait for release. A quiet first week says little about a month-end reader. The billing team checks which versions its consumer read at the next billing run and what needed correction. Service owners confirm which upgrades held. Keep this longer window separate from the first team's seven-day count.

Suppose the team compares ten pairs over several release windows. All twenty services ship and hold through their next billing run. Both groups take a median of 11 days from assignment to release. Per service attempted, including all retries, the usual route takes five staff hours and no fees. Assisted work takes 1.2 hours drafting, 1.1 reviewing and 0.5 releasing, with no repairs and $30 in fees. At $100 per hour that is $310 versus $500. Across ten services the team used 22 fewer staff hours and paid $300 more in fees. Delivery time stayed flat.

Hold expansion for faster delivery. The campaign owner can now weigh lower effort against the unchanged release time. If the point was to free a specialist for another queue, check which work that specialist actually completed.

**Can the team deliver more?** Assigning ten services to each route capped both at ten. To test volume, give each route comparable waiting work, equal review hours, spending limits and release opportunities. Keep enough eligible work waiting that neither runs out. Count upgrades per window that survive the next billing run, including any burden on subsequent windows. If demand runs out first, report what shipped and leave spare capacity unknown.

At a returns desk, expanding to international orders may introduce customs checks. Compare those orders with the desk's usual international work and allow time for customs errors to surface.

## Check whether both teams can run at once

A trial can borrow an expert for every hard case. Several teams cannot each borrow the same hour. Count time the receiving team spends seeking help and the time the lending team gives up. Check whether urgent fixes, other reviews or support requests waited longer.

In a separate planning exercise, suppose the [18 weekly review hours](05%20The%20economics%20of%20agent%20work.md#price-the-real-alternative) belong to two groups that cannot approve each other's changes. At 1.8 review hours per service attempted, a proposed batch of ten services fits on paper.

![The two teams have time for ten reviews in total. Only seven can proceed because three need the ledger team.](figures/review-capacity-by-owner.svg)

<sub>Source · [Weekly review capacity](#check-whether-both-teams-can-run-at-once) · Fictional estimate at 1.8 hours per review. Each team approves its own changes.</sub>

| Review team | Ready | Hours available | Review slots | Can review this week |
| --- | --- | --- | --- | --- |
| Ledger | 6 | 5.4 | 3 | 3 of 6 |
| Other services | 4 | 12.6 | 7 | 4 of 4 |
| Total | 10 | 18 | 10 | 7 of 10 |

Three ledger services would wait despite 5.4 unused hours elsewhere. These estimates describe a week's review capacity. They tell us neither how many agents can run at once nor how many drafts can safely wait.

Before promising another batch, check the oldest wait and count outstanding work by owner. If jobs for two more ledger services are running but have yet to open drafts, plan for eight services. Link each new draft to its service so the handoff does not count twice. An idle worker can leave a full review queue behind. Slow new starts if drafts will miss their deadlines. Finishing a review frees reviewer time. It cannot close a release's observation window.

## Decide what to change

Repeat the comparison on fresh work under normal staffing. Keep results by team, release period and workflow version. Check which version teams actually used and when expert help ended. If gains disappear then, inspect the affected cases before expanding. One more service failing in a group of ten changes the observed failure rate by ten percentage points. Zero failures in a small follow-up batch provides little assurance against rare harm.

Build trust in a specific decision. If a reviewer keeps catching rounding changes, keep that review. Count the cases where the check had a chance to catch the error. A hundred changes that never touched rounding provide little evidence. If the test catches every rounding error in the sample, ask what else the reviewer catches. Compare the test with independent review on fresh cases, including legitimate variations and inputs it should decline. Include drafts reviewers rejected. Production records cannot show errors those reviewers prevented.

Where policy allows, the owner can then try dropping only a duplicate manual comparison on a small batch. Retain release approval. Compare errors reaching users, review time, support work and repairs against similar batches that kept the comparison. Include defects fixed in later releases without a rollback. Restore the comparison if the missed failure returns.

If the shared procedure itself adds work, try the same cases without it. [Uber's skill evaluations](../../research/README.md#shared-execution) compare answers with and without a skill against variation between unchanged runs. Use this to screen changes, then verify what reached consumers. Retire a helper when the simpler route preserves the outcome and costs less to maintain.

[Continue to chapter 7](07%20Reporting%20impact%20and%20directing%20investment.md) →

**Capability.** Teams can test which gains transfer under local release schedules and shared review limits, and show when to expand, pause, resume or simplify.

## Audit

**Scope.** Read only. Use one item for each receiving team and kind of work covered by a rollout, including a proposed move to shared execution or reduced review. Bound the originating pilot, receiving population, versions and comparison periods.

**Inventory.** Compare rollout lists and access grants with service ownership, supplier responsibilities, deployment records, queues, review assignments and support requests. Separate regions where authority or visible records differ. Match aliases and separate teams that tried, declined, stopped or inherited the workflow without appearing on the pilot list.

**Gaps.** Missing recipient records, little comparable work or a consumer that has yet to run leave transfer unverified. Distinguish an unsupported claim of success from a proposal to investigate. A justified pause can stand before the next trial.

**Coverage.** Cite eligible volume, operating constraints, comparison records and outcome limits per team and workload. Group only items with the same evidence. Identify inaccessible or unsampled teams. For a new team with no history, assess readiness for a trial and leave repeated gains open.

### MEA-07.A Bound the proposed rollout

**Trace.** Match the pilot's selection criteria, task mix, staff experience, permissions and available checks to the work each recipient owns. Compare proposed coverage with actual eligible volume.

**Flag.** The proposal extends a volunteer pilot to unsupported consumers or counts every team with access as ready. Non-use alone cannot establish that the work is ineligible. An unidentified owner leaves that subset uncertain.

**Keep.** Share a proven check while keeping execution local. Teams can decline, script uniform work or retain manual exceptions.

**Fix.** Separate supported and unmatched work. Recount the target population against ownership and deployment records and check a case just outside the proposed boundary.

### MEA-07.B Test the gain under local conditions

**Trace.** Find the receiving team's usual route, decision criteria and comparative batches. Follow assigned tasks through candidate revisions, review, release opportunities and actual use. Compare lasting results, effort and cost over equal windows.

**Flag.** The report equates earlier drafts with earlier delivery, infers maximum volume from a fixed batch or generalizes a small trial to all teams. Missing consumer activity leaves survival unknown.

**Keep.** A limited finding about local effort can stand. Small samples or a different constraint can justify holding expansion.

**Fix.** Narrow the claim to the measured stage. Propose matched work through the next release and consumer cycle. To test volume, compare with equal resources and enough demand on both routes.

### MEA-07.C Account for shared capacity

**Trace.** Overlay review and release calendars for overlapping teams. Reconcile running jobs and open drafts by task. Match outstanding reviews to qualified owners, borrowed specialists and waits in other queues.

**Flag.** A plan allocates the same reviewer twice or moves work into an uncounted support queue. A backlog snapshot alone cannot establish displacement.

**Keep.** Staggered batches or a shared pool of genuinely interchangeable reviewers can fit without a new service.

**Fix.** Recalculate the batch by owner. Check the proposed smaller or staggered load against clearance times and deadlines for both the pilot and displaced work.

### MEA-07.D Explain failures before resuming

**Trace.** For each rollback or correction follow the affected service, released revision and checks back to the task. Count distinct affected releases under the agreed rule. Check when new starts stopped, which observation windows closed, what the operator paused and who authorized any restart.

**Flag.** The team continues past its stop rule or treats a passing check that missed the input as proof of safety. A missing check record leaves execution unknown.

**Keep.** A bounded pause can protect exposed services while unrelated work continues. Retain working checks and required approvals.

**Fix.** Recommend that the execution owner investigate skipped checks and engineers cover missing cases. Verify each reproduction fails on the original, passes on the actual repair and preserves unaffected cases. Match tested versions to those loaded for restart.

### MEA-07.E Reassess trust and recurring work

**Trace.** Compare fresh batches across staffing and version changes. For a proposed removal, count cases where the step could act and what only it caught. Compare errors reaching users and effort with and without the step.

**Flag.** A team removes review because released work looked clean while reviewers were intercepting defects, or claims repeatability from one coached batch. Missing rejected work leaves the step's value uncertain.

**Keep.** Preserve a required or uniquely useful check. Drop an optional duplicate when the simpler path holds up under normal conditions.

**Fix.** Propose a comparison on prior failures, valid exceptions and fresh cases. If authorized owners later narrow the step, verify downstream results and name the failure that would restore it.
