# Agent Platforms

An engineer can point a coding agent at one repository, inspect the diff and ship a fix. How do you delegate a migration across a hundred services without asking someone to supervise a hundred sessions?

An agent platform gives teams a reliable way to assign work, limit what each run can do, verify the result and stop work in progress. Start with a local workspace, your code host, CI and deployment records. Share the parts that need to work across teams or keep working after the engineer signs off.

**Engineering** explains how to verify the change. Here you’ll follow the work from assignment through release and see how to pause a rollout when reviewers fall behind or a release fails. Use **Measurement & Adoption** to decide whether expanding the rollout is worth it.

## Chapters

Use the chapter number to read or run a focused audit. The audit ID stays with its decision when chapters move.

| Chapter | Question | Audit |
| --- | --- | --- |
| [1. From individual agents to organizational capability](01%20From%20individual%20agents%20to%20organizational%20capability.md) | Which controls must teams share? | [PLT-05](01%20From%20individual%20agents%20to%20organizational%20capability.md#audit) |
| [2. Anatomy of an agent platform](02%20Anatomy%20of%20an%20agent%20platform.md) | What connects a request to a verified result? | [PLT-06](02%20Anatomy%20of%20an%20agent%20platform.md#audit) |
| [3. Designing agent workloads](03%20Designing%20agent%20workloads.md) | Where does a script suffice, and what needs judgment? | [PLT-07](03%20Designing%20agent%20workloads.md#audit) |
| [4. Building the execution environment](04%20Building%20the%20execution%20environment.md) | Can a run interfere with the next one? | [PLT-08](04%20Building%20the%20execution%20environment.md#audit) |
| [5. Authority and trust](05%20Authority%20and%20trust.md) | Which account actually acts? | [PLT-01](05%20Authority%20and%20trust.md#audit) |
| [6. State, continuity and recovery](06%20State,%20continuity%20and%20recovery.md) | Did the last attempt already change something? | [PLT-02](06%20State,%20continuity%20and%20recovery.md#audit) |
| [7. Orchestration and scale](07%20Orchestration%20and%20scale.md) | How much work can reviewers and services absorb? | [PLT-03](07%20Orchestration%20and%20scale.md#audit) |
| [8. Observability and operational control](08%20Observability%20and%20operational%20control.md) | Can we pause one rollout and identify affected releases? | [PLT-09](08%20Observability%20and%20operational%20control.md#audit) |
| [9. Operating and evolving the platform](09%20Operating%20and%20evolving%20the%20platform.md) | Will an update break an existing caller? | [PLT-04](09%20Operating%20and%20evolving%20the%20platform.md#audit) |

## Ask for a read-only audit

Give the reviewer the task, the owner's limits and access to the relevant records or a trimmed export. Keep credentials and unrelated conversations private.

> Use the [Agent Platforms audit skill](../../.agents/skills/audit-agent-platforms/SKILL.md) to follow this task from request to result. Cover all nine chapters. Show where the platform let a worker do the wrong thing, what already works and which claims you cannot verify. Name the smallest check that would settle each open question.

The trials in the chapters are for platform owners using disposable test data. During an audit, inspect existing evidence. If you have only the agent's account of a write, leave its outcome unverified and name the destination record you need.

The migration and its numbers are fictional. The [research index](../../research/README.md) covers the observations behind these checks.
