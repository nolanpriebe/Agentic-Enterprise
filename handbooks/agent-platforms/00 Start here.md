# Agent Platforms

The tracker shows two issues for one report. Both agents say they filed one. The first agent lost its connection after the tracker saved the issue. A hosted worker inherited the request and an empty conversation. What could it have checked before filing again?

Start with the record the next worker can see. An agent platform supplies the workspace, identity, tools and task history that shape what a worker can do. Follow what crosses from one run, host or team to another.

For software work, the Engineering chapters *Direct the work* and *Automation* cover the assignment and its limits. Here you check where the platform enforces those limits and what evidence survives a handoff.

## Find the decision

- [1. Limit what each run can do](01%20Limit%20what%20each%20run%20can%20do.md) when a job moves to a different machine or account.
- [2. Resume an interrupted task](02%20Resume%20an%20interrupted%20task.md) when the last worker may already have changed something.
- [3. Decide what runs can share](03%20Decide%20what%20runs%20can%20share.md) when jobs pass alone and fail together.
- [4. Change a shared tool or skill](04%20Change%20a%20shared%20tool%20or%20skill.md) when an update can change what an existing caller does.

## Ask for a read-only audit

Give the reviewer the task, the owner's limits and access to the relevant records or a trimmed export. Keep credentials and unrelated conversations private.

> Use the [Agent Platforms audit skill](../../.agents/skills/audit-agent-platforms/SKILL.md) to follow this task from request to result. Cover all four chapters. Show where the platform let a worker do the wrong thing, what already works and which claims you cannot verify. Name the smallest check that would settle each open question.

The trials in the chapters are for platform owners using disposable test data. During an audit, inspect existing evidence. If you have only the agent's account of a write, leave its outcome unverified and name the destination record you need.

See the [research index](../../research/README.md) for the observations behind these examples.
