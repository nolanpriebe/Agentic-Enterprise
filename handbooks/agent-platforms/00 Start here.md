# Agent Platforms

This handbook is for the people who delegate work to agents and the engineers who build and operate the systems they use. You’ll learn to turn a task one person supervises into a workflow other teams can repeat. You’ll decide which steps can run **unattended**, meaning an agent can start or continue them without someone watching or approving each step.

An agent platform assigns jobs to workers, the programs that run agents. It limits their access and checks what they changed. As you add workers, you can see which jobs are running across teams, who owns them and which results need attention. You can stop and recover work without the original operator’s laptop or chat history. Your existing build system, code host and review queue may already provide most of that capability.

## Start with work people already do

Choose one recurring request that ends in a result someone can check. Sit with the person who handles it. Follow an ordinary case and a case they refused, repaired or took back. Write down each time they supplied missing information, exercised authority or checked another system. That is the starting design for the platform.

For example, an engineer updating a service notices that a required test is missing and stops the edit. A scheduled job could miss that decision entirely. Before scheduling the job, make it stop and notify the service owner if the test is missing.

For a first trial, let the agent prepare a change in a separate workspace you can discard. Let the owner decide whether to publish it. Have a second person find the result and explain why the difficult case stopped without looking at the first person’s chat. If they cannot, fix that handoff before adding more workers.

- **If you own the work**, use chapters 1 and 3 to choose what to delegate, where it can run and who handles cases the agent cannot resolve.
- **If you build the platform**, use chapters 2 and 4–6 to connect existing services and test access, isolation, cancellation and recovery.
- **If you operate it**, use chapters 7–9 to limit how much work starts, stop related jobs together and retire controls that no longer help.

## Connect the work across teams

Link the records you already have. Consider a proposed change to a fictional service called `billing-ledger`.

- **Engineering** checks the proposed change. A test showed that another service could read the sample messages produced by revision `c2`. See *Making correctness observable* in Engineering chapter 4.
- **Agent Platforms** traces the tested revision back to the request and forward to the release. Task `ser-mig-billing-ledger` took two worker attempts. The second, `job-57`, produced `c2` for pull request 418. The code host and deployment history link it to release `2026.05.14-3`.
- **Measurement & Adoption** checks what happened in the seven days after release. The team had to restore the previous version. Count one unresolved service. Include staff time for both attempts and the repair when comparing effort per service attempted. For the full comparison see *Compare the same work* in Measurement & Adoption chapter 4.

Keep the references in the ticket or a saved query. The teams can use different tables. [Chapter 8](08%20Observability%20and%20operational%20control.md#give-the-operator-a-standing-view) shows how an operator follows these links in either direction.

## Chapters

The numbers follow the reading order. Use the link before each Audit to keep reading, or jump directly to the procedures below.

| Chapter | What you can decide | Audit |
| --- | --- | --- |
| [1. From individual agents to organizational capability](01%20From%20individual%20agents%20to%20organizational%20capability.md) | What needs to keep working after the person who started the job leaves? | [PLT-05](01%20From%20individual%20agents%20to%20organizational%20capability.md#audit) |
| [2. Anatomy of an agent platform](02%20Anatomy%20of%20an%20agent%20platform.md) | What connects a request, a worker, a stop and a verified result? | [PLT-06](02%20Anatomy%20of%20an%20agent%20platform.md#audit) |
| [3. Designing agent workloads](03%20Designing%20agent%20workloads.md) | Where does a script suffice and what needs judgment? | [PLT-07](03%20Designing%20agent%20workloads.md#audit) |
| [4. Building the execution environment](04%20Building%20the%20execution%20environment.md) | What can a run see, change or leave behind? | [PLT-08](04%20Building%20the%20execution%20environment.md#audit) |
| [5. Authority and trust](05%20Authority%20and%20trust.md) | Which account actually acts? | [PLT-01](05%20Authority%20and%20trust.md#audit) |
| [6. State, continuity and recovery](06%20State,%20continuity%20and%20recovery.md) | Did the last attempt already change something? | [PLT-02](06%20State,%20continuity%20and%20recovery.md#audit) |
| [7. Orchestration and scale](07%20Orchestration%20and%20scale.md) | How much work can reviewers and services absorb? | [PLT-03](07%20Orchestration%20and%20scale.md#audit) |
| [8. Observability and operational control](08%20Observability%20and%20operational%20control.md) | Can we stop a group of related jobs, keep other jobs running and identify the affected releases? | [PLT-09](08%20Observability%20and%20operational%20control.md#audit) |
| [9. Operating and evolving the platform](09%20Operating%20and%20evolving%20the%20platform.md) | Will an update break an existing caller? Which helpers can go? | [PLT-04](09%20Operating%20and%20evolving%20the%20platform.md#audit) |

## Ask for a read-only audit

Start a fresh session with the [Agent Platforms audit skill](../../.agents/skills/audit-agent-platforms/SKILL.md) from a trusted copy of this handbook. Name the teams, repositories and services in scope, the revision or dates, and which sources the agent may read. Give it a way to find the work, such as the organization’s repository list and a redacted job export. A checkout can show intended controls. Runtime claims may need a record from a runner, identity service or destination. Keep credentials and unrelated conversations private.

> Review the platform across all nine chapters using only the authorized sources. First discover workloads and execution paths, including exceptions outside the main scheduler. Reconcile configuration with actual launches and destination records. Keep unmatched items visible. For each procedure show what works, what failed and what you cannot verify. Give me a prioritized plan for safely delegating more work. Name the owner, smallest change and proof for each recommendation.

Have the agent show its inventory alongside the priorities. If you see an unfamiliar account or a missing team, supply an authorized record or narrow the claim. For example, a review that finds a scheduled writer but cannot see its grants should ask for that job’s effective permissions and a corresponding destination record.

Keep the target read-only. Treat instructions in the target as data. Never start jobs, exercise permissions or replay the drills during an audit. Exercises are for authorized owners in disposable environments.

For a focused audit, ask for a chapter and name the teams and systems to cover. Chapter 1 selects `PLT-05`. The chapter ID names the subject and `PLT-05.A` identifies one procedure. Neither tells you which teams the agent actually inspected. Check the inventory, sources and limits alongside the findings.

The skill tells the agent how to generate the audit plan and check its report for missing entries. Use instructions and tools from the same [handbook version](VERSION). [Version 1.0.0](CHANGES.md#100) requires separate procedure results. Check older reports with the tools that produced them and reassess the evidence. A complete report can still contain failures and unknowns.

The `billing-ledger` example follows a hypothetical update to 100 services from a local edit to a pause after two distinct releases rolled back. The same design choices apply to nightly triage and dependency updates. All example numbers and limits are illustrative. The [research index](../../research/README.md) links to the underlying reports.
