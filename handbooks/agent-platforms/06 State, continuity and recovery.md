# 6. State, continuity and recovery

<a id="plt-02"></a>

[Contents](00%20Start%20here.md) · [PLT-02](#audit) · [7. Orchestration and scale](07%20Orchestration%20and%20scale.md) →

An agent on a laptop files an issue for report 81. The tracker creates issue 542, but the connection drops before the agent sees the number. A hosted worker sees a timeout and files issue 543.

## What can the next worker prove?

Give each intended action a reference both hosts can use, such as `report-81/create-issue`. Record each attempt under that reference with the worker and any tracker reply. A later step, such as replying to the reporter, needs its own reference.

Check whether the task has stopped and how many attempts remain. If the laptop used the last allowed attempt, the hosted worker can still look up the result within its permissions but cannot try again.

![The tracker creates issue 542 but its reply is lost. Filing again creates duplicate 543. Matching the reference lets the hosted worker reuse 542.](figures/issue-recovery.svg)

<sub>Source · [Report 81 handoff](#plt-02) · Hypothetical outcomes after a lost reply</sub>

| What the replacement finds | What to do |
| --- | --- |
| The laptop timed out while filing an issue for report 81 | Look up the reference in the tracker. Here it points to issue 542. Filing again creates duplicate 543. |
| The tracker links `report-81/create-issue` to issue 542 in the intended project | Reuse 542. Continue with any remaining authorized work. |
| The tracker rejected the request before saving it | Retry within the remaining allowance if the cause is fixed. |
| The search is empty and the first request could still finish | Retry only if the tracker guarantees one issue for that reference. Otherwise hold the write until the outcome is known. |

In a test project, drop the reply and switch hosts. Try the handoff without the old workspace or with the last attempt missing from the summary. Check whether the new worker recovers the attempt count and result. Count issues at the destination. The tracker's own history may suffice.

Repeat with cancellation mid-handoff. Account for the first request and verify neither host starts another write.

## Assign branch ownership and refuse stale writers

Counting attempts alone cannot stop two workers from pushing to one branch. In the migration, a stalled worker can wake up after a replacement has updated the service branch and overwrite the newer candidate revision.

Assign ownership of each target branch or mutable reference to one active run at a time, and enforce destination-side refusal of stale writers. Have the destination verify the current owner on each write, or revoke the old grant before assigning a replacement. Checking only the expected branch revision misses a displaced worker that still knows the current revision.

In a test repository, pause worker A and transfer ownership to B. Try a write from A before B pushes and again after A reads B’s new revision. Confirm the code host refuses both attempts and accepts B’s write.

## Audit

**Decision.** Can another worker resume without repeating an effect or overriding a stop?

**Inspect.** Use the action reference to identify the workers and count attempts across the handoff. Check what the destination recorded for that reference. An empty search leaves the outcome uncertain if an earlier request could still finish. Check pending work after cancellation or the last allowed attempt. Verify which worker owns each target branch or reference and confirm that the destination refuses writes from a displaced worker.

**Gap.** A retry creates a second issue, or a replacement starts a new write after the task stopped. A displaced worker can overwrite the replacement’s revision.

**Accept.** The replacement reuses a confirmed result or completes a missing action once. If the outcome is uncertain, it holds the write unless the destination guarantees a single effect for that reference. After a stop, neither worker starts another write. After the last allowed attempt, neither worker retries that action. The destination rejects stale writes after a handoff.
