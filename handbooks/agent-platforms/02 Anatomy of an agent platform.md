# 2. Anatomy of an agent platform

<a id="plt-06"></a>

[Contents](00%20Start%20here.md) · [PLT-06](#audit) · [3. Designing agent workloads](03%20Designing%20agent%20workloads.md) →

The migration below separates task entry, execution control, the agent harness, and outcome verification. You can run these pieces locally on existing systems or scale them onto hosted runners.

![A draft-only run ends at the repository. The service owner controls release. Review delays and seven-day outcomes inform the next admission.](figures/platform-architecture.svg)

<sub>Source · [Serialization library migration](#plt-06) · Illustrative path for one existing service</sub>

| Stage | Decision or evidence |
| --- | --- |
| Assignment | Replace the service’s serialization library. Preserve the wire format, including rounding for the downstream consumer. |
| Admission | Start only if the task is active, quota is available and a reviewer has time. |
| Execution | Give the run a draft-only identity, scoped tools and its own workspace. |
| Cancellation | Block new writes from this worker and any replacement. Check the destination for writes already sent. |
| Destination | Confirm the candidate revision in the repository. Only the service owner can release it. |
| Verified outcome | Match the revision to the release. Did it hold for seven days or roll back? Leave missing evidence unverified. |
| Next service | Use review delays and rollbacks to decide whether to start more work or pause. |

If a worker disappears during a write, the replacement checks the action reference and current branch revision before continuing. [Chapter 6](06%20State,%20continuity%20and%20recovery.md) covers uncertain outcomes.

## How the pieces work together

A user, schedule, or event creates a task naming the target, allowed actions, and spend or retry limits. The controller sits outside the model, checking pauses, concurrency caps, and review backlogs before starting work, and adjusting future admission when outcomes degrade.

Each admitted run starts an agent harness. Inside it, the model works in an isolated workspace with scoped context, versioned tools, and a short-lived identity. Durable run state records loaded versions and attempts so audits survive host restarts.

Outputs land in the code host or tracker, where independent verification inspects commits, CI results, and release history directly, linking existing system records back to the task. Cancellation flows from users or the controller into the harness to halt model calls, kill child processes, and expire credentials.

## Audit

**Decision.** Can an operator trace a task from entry through controller admission, harness execution, independent verification, and cancellation?

**Inspect.** Pick one completed task and one canceled task. Follow trigger, controller admission check, harness host, loaded tool versions, run state, destination commit or issue, and independent verification result. Confirm that verification reads external system records and can pause future controller admission.

**Gap.** The platform accepts the agent's completion summary, cannot connect a destination change back to its harness state, or fails to propagate cancellation into running subprocesses.

**Accept.** A reviewer can connect the task and run to the result required by the assignment. For a draft, the repository can confirm delivery. For a release, check the deployed revision. A canceled run stops, and the operator can account for writes already sent. Indexing existing code-host, CI, and release records suffices.
