# 3. Decide what runs can share

<a id="plt-03"></a>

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

## Audit

**Decision.** Can these runs share a resource without corrupting results or blocking required work?

**Inspect.** Identify overlapping jobs and shared resources. Match outputs to inputs. Did one job's cleanup delete another's data? For a shared quota, check total use against the limit, which actions waited and which revision each reader saw.

**Gap.** A worker consumes or deletes another worker's message, or routine reads exhaust the calls needed for an agreed deadline.

**Accept.** Each task gets the right result in time. Passing data directly or running jobs in sequence can suffice.
