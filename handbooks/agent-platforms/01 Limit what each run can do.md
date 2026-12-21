# 1. Limit what each run can do

<a id="plt-01"></a>

A team lets its QA agent file issues and reserves merging for its release job. When QA tries to merge from a laptop, the code host refuses. The same job on a hosted worker succeeds. The worker combines the job's permissions with a shared profile that grants every job permission to merge.

## Check the account that actually acts

Follow a request from the person who assigned the task through any delegate to the account the service sees. A fresh checkout can still use a previous worker's browser session. A tool can also submit a request under its own more powerful account.

In a test project, let the release worker sign in first. Wherever QA runs, have it file a valid issue and try to merge a change ready to land. Confirm the issue exists, locate the permission denial and check that the branch stayed unchanged. A failed build could also block the merge. If a model decides whether an action may proceed, check the expected decisions against current policy and repeat both cases through the normal review path with the same request, grant and starting state. Investigate inconsistent decisions before relying on the reviewer. Skip repeated model checks where fixed access controls settle the case.

If QA inherits merge rights, move them to the release job. Repeat the test and confirm the release worker can still merge. If QA can edit its own settings, try selecting a more permissive profile from the test job. Check that the runner rejects the override or that QA still cannot merge after the settings reload. Confirm QA can still file issues. Keep the shared profile if the service enforces both grants independently of settings the worker can change.

## Audit

**Decision.** Does each environment enforce the worker's assigned permissions?

**Inspect.** Compare the owner's grant with the acting account, allowed action, reason for denial and destination state on each host in scope. Include inherited sessions and delegated calls. If a wildcard must protect files that can appear during a run, compare attempts by the same worker to change matching files present at launch and files created afterward. A denial on an existing file leaves protection of later matches unverified.

**Gap.** A restricted worker inherits merge rights from a shared profile, or the platform blocks an action the task requires.

**Accept.** Each environment permits the intended action and blocks the forbidden one. A local sandbox and a hosted service can enforce the same limits in different ways.
