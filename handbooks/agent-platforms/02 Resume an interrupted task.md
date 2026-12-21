# 2. Resume an interrupted task

<a id="plt-02"></a>

An agent on a laptop files an issue for report 81. The tracker creates issue 542, but the connection drops before the agent sees the number. A hosted worker sees a timeout and files issue 543.

## What can the next worker prove?

Give the intended action a reference both hosts can use, such as `report-81/create-issue`. Record each attempt under that reference with the worker and the tracker's reply, if any. A later reply to the reporter has its own reference.

Check whether the task has stopped and how many attempts remain. If the laptop used the last allowed attempt, the hosted worker can still look up the result within its permissions but cannot try again.

| What the replacement finds | What to do |
| --- | --- |
| The tracker links the reference to issue 542 in the intended project | Reuse 542. Continue with any remaining authorized work. |
| The tracker rejected the request before saving it | Retry within the remaining allowance if the cause is fixed. |
| The search is empty and the first request could still finish | Retry only if the tracker guarantees one issue for that reference. Otherwise hold the write until the outcome is known. |

Drop the tracker reply in a test project and hand the task to another host. If the platform summarizes conversations or replaces failed sandboxes, try resuming without the last attempt in the summary or access to the old workspace. Check how the replacement determines whether another attempt is allowed. Count issues at the destination. Repeat with cancellation during handoff. Account for the first request and verify that neither host starts a new write. Use the tracker history if it already ties each attempt to its result.

## Audit

**Decision.** Can another worker resume without repeating an effect or overriding a stop?

**Inspect.** Match the task reference, workers and attempt count across the handoff to the destination's record of the result. Check pending work after cancellation or the last allowed attempt.

**Gap.** A retry creates a second issue, or a replacement starts a new write after the task stopped.

**Accept.** Recovery finds the original effect, safely completes the missing action once or holds an uncertain write. The stop still applies across workers.
