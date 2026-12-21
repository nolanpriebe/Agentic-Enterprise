# 1. Finding work worth delegating

<a id="mea-05"></a>

[Contents](00%20Start%20here.md) · [MEA-05](#audit) · [2. Establishing a baseline](02%20Establishing%20a%20baseline.md) →

Before tuning prompts or buying tools, pick one recurring task with a result the team can verify. Decide who can release the work and how long a mistake might take to surface.

## Screen the work

For the migration, try one service first. Can a downstream consumer still read its messages with the same rounding? Follow the agent’s draft through review, the service owner’s release and seven days of rollback records. Exclude new services that already use the library.

At the returns desk, staff can check a single destination against the order. Split orders can require several warehouses. Track the two groups separately so success on simple orders can’t hide a routing mistake.

## Choose simpler tools when they fit

Check deterministic rules, scripts, or codemods before using agents. A rule or codemod handles uniform work reproducibly with lighter review load, reserving agents for varied cases such as custom encoders. Keep one-off design work, ambiguous exceptions, and unobservable queues manual, then retest small batches as models improve.

## Audit

**Decision.** Which work should enter an agent pilot, and which tasks should stay manual or deterministic?

**Inspect.** Check candidate queues for recurring volume, a defined durable outcome with a fixed follow-up window, who may release work and existing IDs linking task or service to candidate revision, release and outcome. Verify whether a script or codemod already covers part or all of the queue.

**Gap.** The team picks one-off ambiguous work with no checkable outcome, skips an obvious deterministic codemod, or launches a pilot whose runs cannot link back to releases and later defects.

**Accept.** The team selects a verifiable slice with an existing evidence trail and explicit exclusions, or declines agent delegation and keeps the work manual or deterministic.
