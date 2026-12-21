# 1. Limit what each run can do

<a id="plt-01"></a>

A team lets its QA agent file issues and reserves merging for its release job. When QA tries to merge from a laptop, the code host refuses. The same job on a hosted worker succeeds. The worker combines the job's permissions with a shared profile that grants every job permission to merge.

## Check the account that actually acts

Follow a request from the person who assigned the task through any delegate to the account the service sees. A fresh checkout can still use a previous worker's browser session. A tool can also submit a request under its own more powerful account.

In a test project, sign in as the release worker first. On each host, have QA file an issue and attempt a merge that would otherwise pass. Confirm the issue exists, permissions blocked the merge and the branch stayed unchanged. A failed build proves nothing about access.

If a model decides whether to allow an action, repeat each request through the usual review path with the same grants and starting state. Investigate any disagreement with current policy or between trials. Skip repeats when fixed permissions decide the outcome.

If QA inherits merge rights, restrict them to the release job. Retest both QA actions and verify that the release worker can still merge.

If QA can edit its settings, try selecting a more permissive profile from the QA job. Check whether the runner rejects the override. If it accepts the change, repeat both checks after reload. Keep the shared profile if QA can file issues and cannot merge even with settings it controls.

## Audit

**Decision.** Does each environment enforce the worker's assigned permissions?

**Inspect.** On each host, match the owner's grant to the acting account, allowed action, denial reason and destination state. Include inherited sessions and delegated calls. If a wildcard must protect new files too, have the same worker try to edit matching files created before and after launch. A denial on an existing file leaves new files unverified.

**Gap.** A restricted worker inherits merge rights from a shared profile, or the platform blocks an action the task requires.

**Accept.** Each environment permits the intended action and blocks the forbidden one. A local sandbox and a hosted service can enforce the same limits in different ways.
