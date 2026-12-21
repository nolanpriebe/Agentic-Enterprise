# 1. From individual agents to organizational capability

<a id="plt-05"></a>

[Contents](00%20Start%20here.md) · [PLT-05](#audit) · [2. Anatomy of an agent platform](02%20Anatomy%20of%20an%20agent%20platform.md) →

On a laptop, the engineer often acts as the platform. They choose the account and repository, notice a looping test suite, stop the process and inspect the diff before pushing. To delegate the same work across a company, find out which of those decisions must still happen when that person steps away.

Start by separating three choices.

- **Share the method.** A second team can reuse a tested recipe, tool or set of checks while running it locally.
- **Share the execution.** A managed runner can supply a clean environment or reach a protected service. A person can still direct every step.
- **Delegate an action.** The owner can authorize a worker to do something without asking each time. That could be as small as opening a draft in one repository. Access to merge it is a separate decision.

These choices can move independently. A nightly job on a laptop is unattended. A hosted editor can be supervised. A shared skill packages instructions for both. Permission to act comes from the owner and the systems enforcing that decision.

Supervision describes who starts, verifies and approves work. Enforcement describes how a rule takes effect. For example, a consumer test can reject a broken change whether an engineer or a schedule started it.

## Find the work that already runs

Begin with a request people make repeatedly. Ask the team to show its last accepted result and an exception. Trace back to the launcher. Then work forward from local scripts, agent settings, build jobs, schedules and installed apps. Match the lists by target and job identity. Check authorized records of token use and model calls for missing jobs. A bot account that posts drafts but appears in no known job may lead to a team’s private automation. A configured workflow with no recent activity may be dormant or seasonal. Ask its owner before counting it as active or removing it.

An inventory can live in an existing service catalogue or a short table. Use one row per way the work runs. Split a row when a different trigger, employer, region or owner changes the controls or available evidence. Here is what three interviews might reveal.

| Work and owner | Trigger, host and identity | Result and check | What depends on a person |
| --- | --- | --- | --- |
| Library update, service team | Engineer starts a local agent with a read grant on the upstream repository and a writable local copy | Engineer posts a reviewed patch as a draft. Continuous integration (CI) checks consumer compatibility. | Engineer notices missing consumer examples and stops. |
| Support report triage, support lead | Overnight schedule on a staff laptop uses the employee’s tracker session | Creates issues. Staff compare them with incoming reports in the morning. | Only that employee can stop the job. A failed read looks like an empty inbox. |
| Build repair, developer tools team | Engineer starts a hosted job with a grant for one branch | Code host records a draft and CI tests the exact change. | Engineer investigates new failures. A team operator can cancel the job. |

The second row deserves attention even if no other team files issues. If personal sessions are prohibited for unattended writes, suspend that schedule. Keep manual triage available. A smaller first step is to generate a proposed list for staff review under an approved read grant. Move issue creation later, once someone can stop the job and reconcile what it filed.

## Choose where to run

In the migration used throughout this book, a company wants to replace a serialization library across 100 services. Consumers must still read the messages and get the same rounding. A developer can check one patch locally. As more owners participate, they need a common way to see which services have a draft, which need help and which are safe to start.

![A person can supervise a local or hosted run. Unattended jobs need limits and a stop that work after sign-off. All three submit drafts for service review.](figures/local-to-shared.svg)

<sub>Source · [Serialization library migration](#plt-05) · Three hypothetical deployments for the same change</sub>

| Where the work runs | Who starts and stops it | What reaches the service team |
| --- | --- | --- |
| Developer laptop | The engineer can start or stop the local agent program (the harness) in a separate checkout. | The engineer inspects the patch and submits the draft. |
| Hosted on demand | The engineer starts a disposable runner and can cancel it from the host. | The runner can post a draft to the assigned repository. |
| Unattended hosted job | A schedule or event queues work. An authorized operator can pause it. A controller enforces limits and stops queued and active jobs. | Each isolated job can post a draft only to its assigned repository. |

In all three deployments the code host records each draft revision. CI checks it using scripts and rounding fixtures maintained by the service team. The service owner decides whether to release it.

In the terms of Engineering chapter 1, either interactive setup can support stage 1, where a person verifies the work, or stage 2, where the person watches the agent verify it. The scheduled job can reach stage 3 when a trusted event starts the work and the isolated job verifies it before human review. Moving to a host never grants stage 4 self-merge. The six enforcement levels describe safeguards that can operate at any of these stages.

Keep local execution while the operator can reliably finish or stop the work. Choose hosting when the inputs cannot leave an approved network, a build depends on private tools, or the work must survive the laptop closing. One team can use an existing CI job for that. Allow unattended starts only when the runner can enforce the owner's limits, report incomplete work and accept a stop while the requester is away. If nobody can act on an exception overnight, leave it pending for the next staffed period.

## Decide what can cross a boundary

Suppose a contractor maintains an import tool for two regions. One region permits raw failure reports only on its own hosts. The regional lead can share the parser and synthetic tests, run triage locally and give the contractor only approved diagnostics. The lead retains authority to retry an import. If the operator cannot confirm whether the first import completed, hold the retry. [Chapter 5](05%20Authority%20and%20trust.md#cross-an-organizational-boundary) follows the model, support and log paths across that boundary.

## Turn one successful workflow into a shared service

**Make the team's method portable.** Put the instructions, required inputs, example output, a known failure and the owner beside the code. Have another engineer run it on a clean checkout. If it needs an undocumented local helper, package that dependency or remove it. Publish a reviewed version when a second team needs the same method. [Uber’s account of distributing skills](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/) describes teams maintaining their own skills and a common source serving both laptop and hosted agents.

**Identify the part that should work the same everywhere.** Suppose each team has a script that obtains credentials, runs a different build and opens a draft. A change to token expiry leaves one script able to write after cancellation. Share the way jobs get and lose access. Keep the build command, consumer examples and exception rules with the service. If the code host already enforces the right grants and can stop them, use that facility directly.

**Give the next team a narrow way in.** Let a service owner select a reviewed workflow version, target repository, check command and review group through a repository change. The platform operator connects that registration to an approved runner and the repository’s existing access policy. The protected job reads the registration from the approved default branch and records its revision. A draft that edits the registration still faces the existing checks. Only an owner-approved update can change them for future work.

**Try the handoff before widening access.** Start with a supervised draft. Have the receiving team find it from the request, check the candidate and reject a deliberately incompatible change in a disposable project. Ask an operator who did not start the job to cancel it and account for any pending write. Let the team opt into repeated starts when those handoffs work. Keep the old manual route available, with only one route publishing each assignment.

A shared workflow may itself call another workflow. For example, a growth team borrows engineering’s build and review steps but still requires publication approval. If engineering later adds automatic merging, inspect what the growth job actually loads. A job that already had merge rights might now use them before approval. Test a passing build with and without approval at the receiving repository. Keep the shared definition if repository policy still enforces the receiving team’s choice. Otherwise pin the earlier version while the owners separate the optional step.

## Give the work back when appropriate

In this arrangement, the platform team operates the shared runner, interfaces, stop path and evidence collection. The service team owns the definition of a correct result, exceptions and release. An authorized operator can pause the campaign immediately. The campaign owner sets the pause conditions and alone authorizes resumption. These responsibilities can fit one team.

Address serious harm immediately. Then review recurring problems by how much harm and effort you can prevent. If service owners wait for a central release just to update their own fixtures, let them publish those inputs independently under the same checks. If a helper between the agent and a tool now only forwards arguments, compare direct calls on a normal case, a previous failure and a denied action. Remove it when results, limits and records still hold. Keep separate implementations when independent upgrade or rollback matters.

[Continue to chapter 2](02%20Anatomy%20of%20an%20agent%20platform.md) →

**Capability.** Teams can repeat a workflow locally or on a shared runner, identify steps that need supervision and verify that shared defaults preserve the receiving team's approvals.

## Audit

**Scope.** Bound the teams, systems and period. Use one item per workload and execution path, distinguishing owner, trigger, host, supervision and effective authority. Split regional and contractor paths when obligations differ. Include one-off local exceptions to shared policy.

**Inventory.** Match service lists, repository and user launch settings, schedules and shared workflow registrations to runner histories, approved token usage records, app grants and destination actors. Resolve aliases by target and job reference. Retain unmatched writes, unused definitions and manually started work.

**Gaps.** Missing laptop visibility, an unidentified bot or a silent schedule leaves reach uncertain. Seek an authorized owner export or destination history. Similar scripts alone establish neither waste nor a policy breach.

**Coverage.** Cite the owner, path, supporting records and result for each applicable procedure. Explain inapplicable tests. Group only paths with the same proof. Name exclusions, inaccessible sources and unsampled paths. For planned deployments assess the design and leave runtime claims open. Distinguish confirmed absence from missing access.

### PLT-05.A Find what depends on attendance

**Trace.** Compare the owner’s operating limits with the last attended and unattended uses of each path. Identify who supplies inputs, controls access, sees failures, stops work and takes back an exception after sign-off. Match regional or contractor terms to the actual account, model location, data transfers and readable receipts.

**Flag.** A job relies on a prohibited personal session, loses its only stop after disconnect, sends data outside its approved region or silently drops exceptions that require action. An unknown operator alone calls for evidence.

**Keep.** A person can supervise a local or remote job through completion. A regional team can run unattended work under enforceable limits and return an authorized confirmation while retaining sensitive details locally.

**Fix.** Restore supervision or move the step to an approved environment. Have the owner verify a normal result, an incomplete case after disconnect and any required limits on data leaving the region.

### PLT-05.B Locate controls that diverge across paths

**Trace.** Compare the same required grant, spend limit, stop and record on each applicable path. Follow a policy change through installed versions, local overrides and the observed destination effect.

**Flag.** A launch route still uses withdrawn access, ignores a required ceiling or leaves operators unable to locate an affected result. A different implementation is insufficient evidence.

**Keep.** Separate runners or native destination controls enforce the same obligation. A single sensitive workload can warrant managed execution.

**Fix.** Correct the missed route. If the failure recurs, check whether sharing the control would prevent it. Verify the intended action and a blocked action on each affected route after the change.

### PLT-05.C Check what a receiving team inherits

**Trace.** Identify the trusted registration revision and resolve shared and nested workflow versions through team overrides. Compare the receiving owner’s required approval with actual publication on otherwise eligible builds before and after an update.

**Flag.** A draft controls its own approval rule, or an inherited step bypasses the receiving team’s decision or blocks approved work. A shared file or unchanged credential cannot establish either result.

**Keep.** Independent destination policy, a pinned version or a local definition preserves the required approval and permits authorized publication.

**Fix.** Disable the inherited publishing step or restore the receiving gate. Verify an approved and an unapproved passing build while leaving the original caller working.

### PLT-05.D Justify central ownership and remove redundant steps

**Trace.** Match recent requests for changes, waiting time, duplicated repairs and failed upgrades to who controls the shared component. Look for direct-call comparisons and independent rollback needs.

**Flag.** Central review of team-only inputs demonstrably delays required work without protecting a shared decision, or teams repeatedly miss the same necessary repair. Treat an untested simplification as a proposal.

**Keep.** Retain a common helper that enforces a needed limit or handles a proven failure. Preserve team-specific releases when they keep changes independent.

**Fix.** Move only the disputed input or repeated repair to its appropriate owner. Compare old and simpler paths on a success, a prior failure and a forbidden action, including the ability to revert one team’s change.
