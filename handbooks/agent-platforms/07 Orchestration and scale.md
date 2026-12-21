# 7. Orchestration and scale

<a id="plt-03"></a>

[Contents](00%20Start%20here.md) · [PLT-03](#audit) · [8. Observability and operational control](08%20Observability%20and%20operational%20control.md) →

Two teams use the same skill to prepare pull requests in different repositories. Each team's tests pass. When the jobs overlap on one host, both save the commit message in the same temporary file. Both commands succeed. The first change now carries the second team's message.

## Force the overlap

Give test runs A and B distinct messages. Pause A after it writes its message, let B write its own, then let A read the file. Compare both saved messages with the intended changes.

Repeat with B cleaning up before A reads. A missing file and a swapped message point to the same mistake.

The same path can point to different files in two containers. Even if the jobs share a file, a single queue can run them in sequence. Check whether the jobs can overlap and reach the same file.

Leave either setup alone if it keeps the messages separate and finishes on time.

If the jobs collide, try passing the message directly. If the tool needs a file, give each invocation its own and let it remove only that file.

## What if the limit belongs to the account?

Separate files cannot help when agents spend the same allowance of API calls. Each agent can stay under its own limit while their combined reads leave no calls for an urgent update.

Match the service's refusal to requests from all jobs on that account. Replay the same workload with fewer simultaneous readers or reserve calls for writes.

Check both the update time and which revision each reader saw. A cached copy that saves calls can leave an agent reviewing yesterday's change.

## Gate admission on reviewer capacity

Suppose each service takes 1.8 hours to review and the owners have 18 hours a week. They can review ten changes a week. If workers draft 30, the queue grows by 20 and older drafts need fresh checks as the code changes.

Start with a limit on outstanding drafts. Count running jobs against the same limit. Release a slot when review ends. After a failure or cancellation, check the repository for a pending write or outstanding draft before freeing its slot. Reserve enough capacity for urgent fixes and lower the limit if the oldest drafts keep waiting longer. A team that clears its queue on time can keep its current scheduler.

## Audit

**Decision.** Can these runs share a resource without corrupting results or blocking required work?

**Inspect.** Identify overlapping jobs and shared resources. Match outputs to inputs. Did one job's cleanup delete another's data? For a shared quota, check total use against the limit, which actions waited and which revision each reader saw. Compare unreviewed changes in flight against what service owners clear in the same period.

**Gap.** A worker consumes or deletes another worker's message, or routine reads exhaust the calls needed for an agreed deadline. The same applies if routine drafts consume review capacity required for an urgent fix.

**Accept.** Each task gets the right result in time. Passing data directly or running jobs in sequence can suffice. A growing queue alone warrants investigation, not a failed audit.
