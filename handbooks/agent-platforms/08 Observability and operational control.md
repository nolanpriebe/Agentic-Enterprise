# 8. Observability and operational control

<a id="plt-09"></a>

[Contents](00%20Start%20here.md) · [PLT-09](#audit) · [9. Operating and evolving the platform](09%20Operating%20and%20evolving%20the%20platform.md) →

A pull request can pass CI, merge cleanly, and fail under live traffic days later. Operators need visibility across active runs, open drafts, and post-release outcomes, plus a pause switch that halts one wave while unrelated teams keep working.

Keep incident roles distinct. Platform operators pause the campaign and list affected services, drafts, and releases. Service engineers diagnose defects and execute rollbacks. Program leaders evaluate rollback rates, and the person responsible for the campaign decides when to resume.

## Trace a rollback to the run

Of the first ten services, two roll back within seven days. Pause the remaining 90 and stop active work in this campaign. Check for writes already in flight. Leave unrelated jobs running.

One alert names release `2026.05.14-3` on `billing-ledger`. Deployment logs link it to revision `a94c21e` and pull request 418. In task `ser-mig-billing-ledger`, attempt 2 used skill `v1.4` to produce the candidate the service owner merged and released. Attempt 1 failed a fixture check.

Trace the other rollback the same way. One consumer saw a rounding change and another could no longer read the messages. Compare both runs with the eight releases that held. Find other services with the same encoder behavior, including those updated by scripts. A shared skill version helps narrow the search. It cannot establish the cause. Send service owners the affected revisions and drafts so they can verify their own fixes before the campaign resumes.

## Audit

**Decision.** Can an operator pause the campaign, trace a rollback to its task, revision and attempt, and identify all affected services?

**Inspect.** Use an actual rollback or records from a rehearsal. Trace from the deployment record to the merged commit, pull request, service task, attempt, and loaded skill version. Use the pause history to verify that no new jobs start, active runs in that wave cancel, and unrelated workloads continue.

**Gap.** Operators see only session transcripts with no path from a production release to its generating attempt, or pausing a campaign fails to halt queued and active runs.

**Accept.** Operators trace any release back to its service task, candidate revision, attempt, and tool versions, halt the affected wave reliably, and deliver exact affected references while service teams handle code reverts and the campaign owner authorizes resumption.
