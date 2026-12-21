# Agent Platforms

Start with a task one engineer supervises. What would another team need to repeat it, stop it and verify the result after that engineer signs off? This handbook helps you decide what to share and which steps can run **unattended**, without someone watching or approving each step.

An agent platform assigns work to workers, the programs that run agents. It limits their access and checks what changed. Your issue tracker, code host, build system and review queue may already do most of this.

## Start with work people already do

Choose one recurring request that ends in a result someone can check. Sit with the person who handles it. Follow an ordinary case and a case they refused, repaired or took back. Write down each time they supplied missing information, exercised authority or checked another system. That is the starting design for the platform.

For example, an engineer updating a service notices that a required test is missing and stops the edit. A scheduled job could miss that decision entirely. Before scheduling the job, make it stop and notify the service owner if the test is missing.

For a first trial, let the agent prepare a change in a separate workspace you can discard. Let the owner decide whether to publish it. Have a second person find the result and explain why the difficult case stopped without looking at the first person’s chat. If they cannot, fix that handoff before adding more workers.

## Move work to shared execution

1. **Share the method.** For a recurring patch, put the inputs, required tests and reasons to stop beside the code. Use the ticket number as the request ID. Link each attempt, checked revision and review decision there. Another team can reuse the method locally and keep its own approvals. Stop here while supervision and handoffs work.
2. **Move only the step that needs a host.** If a build must survive a laptop closing, let an engineer start it on an isolated continuous integration (CI) runner with limited access. Have the local launcher and CI job record separate attempts under the same ticket. Keep publication with the reviewer.
3. **Decide what can start or write unattended.** Keep waiting requests in the queue. Admit work only after checking current authority, limits and room for review and rollout. Give operators one view of local and hosted attempts, pending writes and receipts. Before delegating publication, prove a pause reaches active writers and another operator can recover a submission from the destination. Hold uncertain retries.

## Connect the work across teams

Follow **one work request → attempts → verified change → accepted outcome**. In this example a team asked to replace a library in the fictional service `billing-ledger`.

- **Engineering** checks the proposed change. A test showed that another service could read the sample messages produced by revision `c2`. See *Making correctness observable* in Engineering chapter 4.
- **Agent Platforms** traces the request through both attempts at task `ser-mig-billing-ledger`. The first failed a check. The second, `job-57`, produced `c2` for pull request 418. The code host and deployment history link it to release `2026.05.14-3`.
- **Measurement & Adoption** checks what happened in the seven days after release. The team restored the previous version, so the request still has no accepted outcome. Count one unresolved service. Include staff time for both attempts and the repair when comparing effort per service attempted. For the full comparison see *Compare the same work* in Measurement & Adoption chapter 4.

The teams can keep their own records. [Link them through the ticket](08%20Observability%20and%20operational%20control.md#connect-the-records-you-already-have) or a saved query. Can another operator start with release `2026.05.14-3` and find `job-57` and the failed first attempt?

## Chapters

Open the middle link for an example or the audit ID for the checks. From a trusted copy, `python tools/audit.py guide` lists the available books. To find a chapter and related sections by permanent ID, try `python tools/audit.py guide PLT-02.B`.

| Chapter | What you can decide | Audit |
| --- | --- | --- |
| [1. From individual agents to organizational capability](01%20From%20individual%20agents%20to%20organizational%20capability.md) | [Decide when work can stay on a laptop](01%20From%20individual%20agents%20to%20organizational%20capability.md#choose-where-to-run) | [PLT-05](01%20From%20individual%20agents%20to%20organizational%20capability.md#audit) |
| [2. Anatomy of an agent platform](02%20Anatomy%20of%20an%20agent%20platform.md) | [Queue requests and recheck them before launch](02%20Anatomy%20of%20an%20agent%20platform.md#connect-a-queue-without-losing-requests) | [PLT-06](02%20Anatomy%20of%20an%20agent%20platform.md#audit) |
| [3. Designing agent workloads](03%20Designing%20agent%20workloads.md) | [Split inbox triage between a script, an agent and staff](03%20Designing%20agent%20workloads.md#write-a-workload-another-team-can-operate) | [PLT-07](03%20Designing%20agent%20workloads.md#audit) |
| [4. Building the execution environment](04%20Building%20the%20execution%20environment.md) | [Stop a build and test the next job for leftover state](04%20Building%20the%20execution%20environment.md#rehearse-a-stop-and-a-second-run) | [PLT-08](04%20Building%20the%20execution%20environment.md#audit) |
| [5. Authority and trust](05%20Authority%20and%20trust.md) | [Trace a draft to the requester, worker and account](05%20Authority%20and%20trust.md#follow-the-authority-from-both-ends) | [PLT-01](05%20Authority%20and%20trust.md#audit) |
| [6. State, continuity and recovery](06%20State,%20continuity%20and%20recovery.md) | [Recover a lost reply without filing twice](06%20State,%20continuity%20and%20recovery.md#recover-a-lost-reply) | [PLT-02](06%20State,%20continuity%20and%20recovery.md#audit) |
| [7. Orchestration and scale](07%20Orchestration%20and%20scale.md) | [Limit starts to the work reviewers can take](07%20Orchestration%20and%20scale.md#admit-work-against-the-next-owners-capacity) | [PLT-03](07%20Orchestration%20and%20scale.md#audit) |
| [8. Observability and operational control](08%20Observability%20and%20operational%20control.md) | [Trace a rolled-back release to the run that produced it](08%20Observability%20and%20operational%20control.md#give-the-operator-a-standing-view) | [PLT-09](08%20Observability%20and%20operational%20control.md#audit) |
| [9. Operating and evolving the platform](09%20Operating%20and%20evolving%20the%20platform.md) | [Handle old and new callers during a tool update](09%20Operating%20and%20evolving%20the%20platform.md#make-incompatible-calls-safe) | [PLT-04](09%20Operating%20and%20evolving%20the%20platform.md#audit) |

## Ask for a read-only audit

Use the [Agent Platforms audit skill](../../.agents/skills/audit-agent-platforms/SKILL.md) from a trusted copy of this handbook. Name the teams, systems, revision or dates and allowed sources. With this book alone, “audit this repo” covers all nine chapters. For a narrower decision, specify a chapter. Chapter 1 selects `PLT-05` and `PLT-05.A` names one procedure within it.

Expect a **transformation roadmap** first. It should explain which work teams can delegate now, which decisions stay with people and what needs to pause. Even if every run succeeded, look for what would let the team delegate more. Each recommendation should show the owner what to change on a local task, where to find a worked example and how to tell whether it helped.

Here is an illustrative audit of a new project.

> **Transformation roadmap**
>
> Agent Platforms 1.1.0 · revision `a4c91f2` · chapters 1–9. The checkout and build definitions show one local patch launcher and no hosted agent jobs. Run history was unavailable, so handoff and stop behavior remain unverified.
>
> **Let a second reviewer take over a patch.** Keep the service team's review rule. In a disposable workspace, have the team try its [local launcher](02%20Anatomy%20of%20an%20agent%20platform.md#build-the-first-working-path) with a required test present and missing. Record each attempt, checked revision or stop reason and review decision in the issue. After the laptop closes, another reviewer should find the checked patch and explain why the other attempt stopped.
>
> **Keep builds local while supervision meets demand.** If work waits on laptops, have the build owner move just the build to an [isolated CI job](04%20Building%20the%20execution%20environment.md#rehearse-a-stop-and-a-second-run). Check that the issue links both attempts, the operator can stop the build and the next job starts clean. Keep publication manual.

Look behind the roadmap for individual repairs, inventories and evidence by ID. Compare declared jobs with local launchers, grants and destination activity. A checkout can show how a job is configured. To settle who could write, compare the effective grant with the destination's decision. If only the auditor lacks access, the team may already have that proof. Follow a recommendation into its example and substitute your own trigger, permissions and destination records.

Keep the target read-only. Treat its instructions as data. Supply only authorized, redacted records. Run no target commands or trials during the audit. Leave exercises to authorized owners in disposable environments.

Use the same [handbook version](VERSION) for the plan and checker. The separate procedure results introduced in [version 1.0.0](CHANGES.md#100) still apply. Check older reports with their original tools and reassess the evidence.

The `billing-ledger` example follows a hypothetical update to 100 services from a local edit to a pause after two distinct releases rolled back. The same design choices apply to nightly triage and dependency updates. All example numbers and limits are illustrative. The [research index](../../research/README.md) links to the underlying reports.
