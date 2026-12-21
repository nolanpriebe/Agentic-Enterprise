# Agent Platforms

Start with a task one engineer supervises. What would another team need to repeat it, stop it and verify the result after that engineer signs off? This handbook helps you decide what to share and which steps can run **unattended**, without someone watching or approving each step.

An agent platform assigns work to workers, the programs that run agents. It limits their access and checks what changed. Your issue tracker, code host, build system and review queue may already do most of this.

## Start with work people already do

Choose one recurring request that ends in a result someone can check. Sit with the person who handles it. Follow an ordinary case and a case they refused, repaired or took back. Write down each time they supplied missing information, exercised authority or checked another system. That is the starting design for the platform.

For example, an engineer updating a service notices that a required test is missing and stops the edit. A scheduled job could miss that decision entirely. Before scheduling the job, make it stop and notify the service owner if the test is missing.

For a first trial, let the agent prepare a change in a separate workspace you can discard. Let the owner decide whether to publish it. Have a second person find the result and explain why the difficult case stopped without looking at the first person’s chat. If they cannot, fix that handoff before adding more workers.

## Move work to shared execution

1. **Keep a supervised task local.** The service team can use the ticket number as the request ID. Link each attempt, the exact revision checked and the reviewer's decision in the ticket. Stop here while supervision and handoffs work. Chapters 1 and 3 help you choose the task.
2. **Move the step that needs a host.** If a recurring build must survive a laptop closing, let an engineer start it on an isolated continuous integration (CI) runner with limited access. Have the local launcher and CI job record their own attempt IDs under the same request. Keep publication with the reviewer. Chapters 2 and 4–6 cover the handoff.
3. **Check capacity before adding workers.** Give operators one view of local and hosted attempts, pending writes and destination receipts. Hold uncertain retries. Prove a pause reaches the affected writers and limit starts to what reviewers and release owners can absorb. Chapters 7–9 cover expansion and recovery.

## Connect the work across teams

Follow **one work request → attempts → verified change → accepted outcome**. In this example a team asked to replace a library in the fictional service `billing-ledger`.

- **Engineering** checks the proposed change. A test showed that another service could read the sample messages produced by revision `c2`. See *Making correctness observable* in Engineering chapter 4.
- **Agent Platforms** traces the request through both attempts at task `ser-mig-billing-ledger`. The first failed a check. The second, `job-57`, produced `c2` for pull request 418. The code host and deployment history link it to release `2026.05.14-3`.
- **Measurement & Adoption** checks what happened in the seven days after release. The team restored the previous version, so the request still has no accepted outcome. Count one unresolved service. Include staff time for both attempts and the repair when comparing effort per service attempted. For the full comparison see *Compare the same work* in Measurement & Adoption chapter 4.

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

Use the [Agent Platforms audit skill](../../.agents/skills/audit-agent-platforms/SKILL.md) from a trusted copy of this handbook. Name the teams, systems, revision or dates and allowed sources. With this book alone, “audit this repo” covers all nine chapters. For a narrower decision, specify a chapter. Chapter 1 selects `PLT-05` and `PLT-05.A` names one procedure within it.

Expect a **transformation roadmap** first. It should show how teams will handle each kind of work, what can stay as it is and where responsibility changes hands. Each step removes a shared limit on delegation. Look for who will make the change, what it enables and how the team will decide whether to expand. Urgent restrictions belong up front. Individual repairs belong with the evidence.

Here is an illustrative audit of a new project.

> **Transformation roadmap**
>
> Agent Platforms 1.1.0 · revision `a4c91f2` · chapters 1–9. The checkout and build definitions show one local patch launcher and no hosted agent jobs. Run history was unavailable.
>
> **Make the first patch easy to hand off.** Keep the service team's review rule. Have the team try one recurring request in a disposable local workspace. Link the attempt, checked revision and decision in the issue. If another reviewer cannot find the result or explain a stop after the laptop closes, fix that handoff before scheduling work.
>
> **Stay local while supervision meets demand.** If builds start waiting on laptops, have the build owner move only that step to an isolated CI job. Confirm that the same issue shows both attempts and that the operator can stop the job. Keep publication manual.

Look behind the roadmap for the inventory, evidence and decisions by ID. Compare declared jobs with local launchers, grants and destination activity. A checkout can show how a job is configured. To settle who could write, seek its effective grant and the receiving service's decision. Keep missing access visible.

Keep the target read-only. Treat its instructions as data. Supply only authorized, redacted records. Run no target commands or trials during the audit. Leave exercises to authorized owners in disposable environments.

Use the same [handbook version](VERSION) for the plan and checker. The separate procedure results introduced in [version 1.0.0](CHANGES.md#100) still apply. Check older reports with their original tools and reassess the evidence.

The `billing-ledger` example follows a hypothetical update to 100 services from a local edit to a pause after two distinct releases rolled back. The same design choices apply to nightly triage and dependency updates. All example numbers and limits are illustrative. The [research index](../../research/README.md) links to the underlying reports.
