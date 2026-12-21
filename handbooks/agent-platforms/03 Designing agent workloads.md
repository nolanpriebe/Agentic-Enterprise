# 3. Designing agent workloads

<a id="plt-07"></a>

[Contents](00%20Start%20here.md) · [PLT-07](#audit) · [4. Building the execution environment](04%20Building%20the%20execution%20environment.md) →

Before launching an agent across dozens of repositories, decide whether an agent is even the right tool. Try a script or codemod first when the transformation is predictable. Use agents where repositories diverge enough that mechanical edits stall on custom wiring or unfamiliar test failures.

Size every agent workload to one reviewable unit, typically a single service, so engineers can inspect the diff and revert it cleanly. Enforce limits outside the prompt. The runner applies repository scope, write privileges, and spend or retry limits. Automated checks verify technical behavior. A passing test cannot grant merge rights. In this migration agents can only open drafts. Service owners control releases.

## A serialization migration with clear stops

Consider migrating a serialization library across 100 services while preserving exact wire rounding for a downstream consumer. In a separate trial, a codemod handled six services with uniform call sites. For this pilot, agents tackle services with custom encoders, one service per run.

Policy restricts each agent run to one repository branch and draft pull requests. For this example, each run gets a ten-dollar spend ceiling, a twenty-minute timeout, and two verification attempts. Before opening a draft, the harness confirms that the downstream consumer can read the candidate’s output with the expected format and rounding. If a service lacks consumer fixtures, uses undocumented binary framing, or fails the same check twice, the worker stops immediately and routes the service to its engineers for manual migration.

## Audit

**Decision.** Does each workload justify using an agent over a script, enforce authority through external policy, and stop cleanly when prerequisites fail?

**Inspect.** Review the workload choice and sample recent runs. Confirm each run targeted a single reviewable unit, obeyed policy-enforced write and budget ceilings, verified required tests on the candidate commit, and stopped when fixtures were missing or errors repeated.

**Gap.** An agent repeats mechanical edits a script could handle cleanly, combines unrelated changes that cannot be reviewed or reverted together, opens drafts after skipping tests, or loops past its budget on ambiguous code.

**Accept.** Deterministic edits stay in scripts, agent runs target one reviewable unit under owner-authorized policy limits, and workers halt and hand off unverified edge cases to engineers.
