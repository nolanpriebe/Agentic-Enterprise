# 5. Authority and trust

<a id="plt-01"></a>

[Contents](00%20Start%20here.md) · [PLT-01](#audit) · [6. State, continuity and recovery](06%20State,%20continuity%20and%20recovery.md) →

The team lets QA file issues. Only the release job has permission to merge. The code host blocks QA's merge attempt on a laptop, yet the same attempt succeeds on a hosted worker. A shared profile grants every hosted job merge rights.

## Check the account that actually acts

Follow a request from the person who assigned the task through any delegate to the account the service sees. A fresh checkout can still use a previous worker's browser session. A tool can also submit a request under its own more powerful account.

To test for inherited access, sign in as the release worker on each host in a test project. Switch to QA. File an issue and try a merge that would otherwise pass. Confirm the issue exists, permissions blocked the merge and the branch stayed unchanged. A failed build proves nothing about access.

If a model decides whether to allow an action, repeat each request through the usual review path with the same grants and starting state. Investigate any disagreement with current policy or between trials. Skip repeats when fixed permissions decide the outcome.

If QA inherits merge rights, restrict them to the release job. Retest both QA actions and verify that the release worker can still merge.

If QA can edit its settings, try selecting a more permissive profile from the QA job and check whether the runner rejects the override. If it accepts the change, reload and repeat both QA checks.

Keep the shared profile if QA can file issues and cannot merge even with settings it controls.

A wildcard can protect every matching file present at startup and miss files created later. If the rule covers both, have the same test worker try to edit one of each.

## Scope each run and end access when work ends

In the migration, a draft-only worker needs branch and pull-request permission on its single assigned repository and no merge rights. Granting one service account write access across all 100 repositories lets a single misdirected run alter unrelated services.

End that access as soon as the run finishes, fails or is canceled. One option is to issue short-lived tokens tied to the run and revoke them on exit. To verify expiry, end a test run and have the same sandbox attempt a write with its prior grant to confirm the code host rejects it.

## Audit

**Decision.** Does each environment enforce the worker's assigned permissions?

**Inspect.** Trace each host's requests through inherited sessions and delegates to the account the service saw. Compare permissions with the owner's grant. Check each denial reason and the result at the destination. For wildcards covering new files, compare the same worker's attempts on matching files created before and after launch. Confirm that each run's repository grant ends when the work ends.

**Gap.** A restricted worker inherits merge rights from a shared profile, or the platform blocks an action the task requires. An expired assignment still permits writes.

**Accept.** In each environment, permissions allow the intended action and block the forbidden one. The destination shows the intended result and no forbidden change. A local sandbox and a hosted service can enforce the same limits in different ways. The grant ends with the assignment.
