# 1. Limit what each run can do

<a id="plt-01"></a>

A team lets its QA agent file issues and reserves merging for its release job. When QA tries to merge from a laptop, the code host refuses. The same job on a hosted worker succeeds. The worker combines the job's permissions with a shared profile that grants every job permission to merge.

## Check the account that actually acts

Follow a request from the person who assigned the task through any delegate to the account the service sees. A fresh checkout can still use a previous worker's browser session. A tool can also submit a request under its own more powerful account.

In a test project, let the release worker sign in first. Then give QA a valid issue to file and a change ready to merge. Check both actions wherever QA runs. The tracker should show the new issue. Find where the platform denied the merge and check that the branch stayed unchanged. A failed build could block even an authorized merge.

If QA inherits the grant, move it to the release job. Repeat the test and check that the release worker can still merge. Keep the shared profile if the service already separates the two jobs. Different local and hosted setups can enforce the same limits.

## Audit

**Decision.** Does each environment enforce the worker's assigned permissions?

**Inspect.** Compare the owner's grant with the acting account, allowed action, reason for denial and destination state on each host in scope. Include inherited sessions and delegated calls.

**Gap.** A restricted worker inherits merge rights from a shared profile, or the platform blocks an action the task requires.

**Accept.** Each environment permits the intended action and blocks the forbidden one. A local sandbox and a hosted service can enforce the same limits in different ways.
