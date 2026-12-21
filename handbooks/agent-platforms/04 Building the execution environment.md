# 4. Building the execution environment

<a id="plt-08"></a>

[Contents](00%20Start%20here.md) · [PLT-08](#audit) · [5. Authority and trust](05%20Authority%20and%20trust.md) →

An agent harness wraps the model in a repeatable runtime that handles checkouts, tool execution, limits, and cancellation. Isolation keeps one run's files, environment variables, spawned processes, and network calls separate from your workstation and neighboring jobs. Try a local container or disposable virtual machine to expose broken dependencies and faulty stops early. Add hosted runners when unattended schedules, stricter network separation, or parallel fleet runs justify remote infrastructure.

## Match limits and records across hosts

Local containers and hosted runners isolate work through different mechanisms, yet they must enforce equivalent limits. Both environments should guarantee clean checkouts, external spend and time ceilings, network egress rules, and process-tree cancellation. Both should leave comparable records linking task, candidate commit, loaded tool versions, and destination references. Pin toolchains closely enough that engineers can reproduce a hosted failure locally on the same commit. A build that needs more access must follow the organization’s approval policy.

## Try the harness before live work

Test your setup on a disposable clone of one repository before touching live services. Start a local containerized run with network egress limited to your package mirror, a fifteen-minute timeout, and a long-running test suite. Trigger a stop mid-run and inspect the host. Confirm that the agent and every child process exited, no stray workspace files survived into the next job, and the emitted run record is complete. Repeat the same cancellation drill on a hosted runner before scheduling unattended runs.

## Audit

**Decision.** Do local and hosted harnesses isolate runs cleanly, enforce equivalent runtime limits, honor stops, and emit matching run records?

**Inspect.** Inspect records of a disposable workload on each host in use. Compare workspace cleanup, network egress rules, spend and time ceilings, toolchain versions, and emitted record fields. For a recorded mid-run stop, verify that child processes exit and no files leak into the next job.

**Gap.** Hosted runners drop local spend caps or stop paths, leave orphaned build processes or stale files behind, drift in toolchain versions, or write incompatible run records.

**Accept.** Each host enforces the assigned limits, stops child processes and resets transient state. Equivalent records can have different formats. Staying local suffices while interactive single-team work meets your operational needs.
