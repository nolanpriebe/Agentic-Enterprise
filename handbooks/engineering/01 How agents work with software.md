# 1. How agents work with software

<a id="ch-01"></a>

[Contents](00%20Start%20here.md) · [CH-01](#audit) · [2. Designing for change](02%20Designing%20for%20change.md) →

When you delegate a change, you give an agent a goal, a view of the system and some power to act. A maintainer may remember that an old worker reads every invoice produced by the new service. An agent that sees only the new service can write a test that reads back its own output. The test passes even when the worker rejects the message.

## How does an agent decide what to do next?

A model proposes a step from the instructions, files and results available to it. The software around the model, often called the **harness**, assembles that context, exposes tools, checks permissions and returns results. A tool can read a file, run a test or change a system. Its effects can outlive both the conversation and the process.

Follow the loop once with an engineer watching. Use the request a teammate would actually receive. Avoid supplying the answer in the prompt. Find the first point where the teammate has to intervene.

| Step | What the agent needs to do | What the engineer can inspect |
| --- | --- | --- |
| Interpret the goal | Replace the writer while preserving the amount read by every supported consumer. Stop at a draft. | Compare the request with the proposed completion test and the actions actually granted. |
| Find the code | Search for the message, follow its schema and subscriptions, then open the reader and a working example. | Check what a fresh checkout exposes. A link in a private conversation will be missing. |
| Take an action | Change the owning module in an isolated copy and send a sample to a test reader. | Follow the tool call through its identity and target to the files, queue or records it can change. |
| Observe the result | Read the amount at the receiver and match it to this writer build and input. | Inspect the receipt. A successful send can still leave a message unread. |
| Correct, finish or stop | On a mismatch, narrow the fault and try a permitted correction. If the reader is unavailable, report which claim is open. | Match the final diff and verdict to the evidence. If a write timed out, check its destination before any retry. |

The next decision depends on the result returned to the model. A failure naming the reader, expected and observed amount and build tells the agent where to look. A bare “failed” invites another guess. If the session ends here, the next worker needs the revision, last confirmed effect and unresolved question. Existing change and test records may already provide all three.

## How do you assess the whole repository?

Pin the revision, local changes, supported builds and review period. Follow one change to learn the route. Build a list another engineer can reproduce even if the feature map and incident history are empty.

1. **Find the work.** List applications, packages, tools and generated outputs from workspace manifests, build targets and release jobs. Compare that list with tracked source roots. Look for scripts and separately deployed jobs outside the main build.
2. **Find the behavior.** Cite the registrations or dispatch tables that enumerate each build’s commands, screens, routes, exports, events and jobs. Keep the entry names or a reference to the exact list. Work back from subscriptions, storage writes and shipped artifacts to find additional callers. Reconcile both sets with the feature map. Follow aliases, admin actions and recovery paths to their actual decisions, owners and tests. Retain unmatched entries and unresolved branches.
3. **Find the ways code changes.** Compare pull requests with direct pushes, generated updates, dependency bots, manual releases and emergency fixes. Check how continuous integration (CI) selects files and jobs on each route. A path filter can leave a package out even when its check is required elsewhere.
4. **Find the corrections.** Compare diffs, review requests, failed jobs, reverts, workarounds and customer reports with written rules. Where did two reviewers explain the same restriction? Where did a passing build precede a failure?

For a new project, distinguish planned operations from implemented paths. Inspect what the scaffold, build and grants already permit. If only the request exists, propose who will own the first decision and what a second engineer should observe before repeating the work. With no agents deployed, inspect the paths people use.

## Which repeated mistake costs you the most?

Address a serious fault immediately, even on its first occurrence. Then group repeated corrections by cause and prioritize the total harm and effort you could prevent. Several handlers with the same error may share one missing boundary. Investigate that boundary before adding a rule. If agents keep writing directly to stored data, for example, let only one module write it. Give callers named operations such as `renameProject` instead of direct access.

For each rule, name a concrete violation and the closest valid case. The six levels describe **how the system responds**. [Lauren Tan’s five layers](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=143s) start with the codebase. This handbook splits that layer into structure and types. You can then tell whether the caller lacks an operation or the compiler rejects its input. Look first for controls that work when someone forgets the rule. A retrofit can make a structural change expensive. Judge effort locally and decide separately who supervises the work. In the figure, only the settings module may read environment variables. The timeout can be correct even when its source violates that rule.

![Only settings may read the environment. L1 can remove access. L2 and L4 can check a timeout without proving its source. L3 checks can miss aliases. L5 guides the agent. L6 approval can block a merge but miss the read.](figures/enforcement.png)

<sub>Source · [Engineering 1, enforcement levels](#which-repeated-mistake-costs-you-the-most) · Handbook adaptation of the five layers above. Check coverage and blocking behavior on each path.</sub>

| Level | How it works | Limit of the guarantee |
|---|---|---|
| L1 Structure | Design the API, set module boundaries and give each piece of state one owner. | The feature receives the timeout without access to the environment. Check for other handles. |
| L2 Types | Have the compiler require a duration. | A checked duration can still come from a direct read. Casts can evade the check. |
| L3 Static checks | Check code, dependencies or change metadata against a fixed rule. | A required lint check can block a merge but miss an alias or excluded script. |
| L4 Tests and verification | Run tests, formal checks or the product itself. | A required test can block a merge. A correct timeout can conceal a direct read. |
| L5 Skills and written rules | Put instructions in a skill or the agent instruction file. | Instructions to use settings cannot block a direct read. |
| L6 Human review | Have a person inspect the evidence and design. | The host can block a merge until approval. The reviewer can still miss a direct read. |

### Where does a rule actually hold?

List the affected features and every way to introduce or execute a read. The table illustrates how to classify evidence. For a read-only audit, find actual records of what ran, what it could reach and what it refused. Leave new trials to separately authorized work.

| Route | Evidence | Decision |
| --- | --- | --- |
| Web feature | The feature runs without access to the environment. It receives a validated timeout from settings. | L1 removes the read. L2 can distinguish a duration from an integer. It cannot prevent a raw read in another process. |
| Server | A required check from the trusted base rejected a direct read and accepted a call to `settings.timeout`. | Credit L3 for the checked forms and paths. Verify imports through aliases too. |
| Scheduled import | The same rule exists but CI excludes the job’s directory. An integration test shows a valid timeout. | L4 checks that example. A direct read returning the same value would still pass. The import lacks the server’s protection. |
| Emergency script | The runbook says to use settings. The duty engineer must approve the script. | L5 guides the author. L6 depends on what the engineer examines. Required approval alone cannot establish that they checked this rule. |

If the lint check understands the import, extend its coverage. Verify rejection of a direct read there and acceptance of the settings call. If the import can run without environment access, take away the handle instead. Leave the protected web feature alone.

Classify the check by what it examines. A required static rule that rejects a forbidden import is an L3 block. A required integration test in the same CI job is L4. A required judgment by a model is still L5. A deterministic gate can require that a review exists without ensuring its conclusion is correct. Check the rule’s mode and the host’s actual decision. A skippable local hook gives feedback to its users. An observation log blocks nothing. Retain mandatory human decisions even when a stronger control covers part of the rule.

### Where will you use the levels again?

| Question | Where to follow it |
| --- | --- |
| Can the unwanted call or state exist? | [Chapter 2](02%20Designing%20for%20change.md) uses L1 structure for ownership and entry points (M16, M1) and L2 types for inputs and states (M9, M17). |
| Can a change escape review? | [Chapter 3](03%20Making%20an%20existing%20codebase%20agent-ready.md) separates the L3 check for a design record (M27) from L5 design judgment (M28). |
| Which behavior did the build demonstrate? | [Chapter 4](04%20Making%20correctness%20observable.md) compares adapter outcomes at L4 (M24). M26 protects the choice of tests at L3. |
| Does the rule run everywhere it should? | [Chapter 5](05%20Engineering%20constraints.md) checks mode and inherited violations (M31), trusted checks (M35), proof (M36), instructions (M37) and exceptions (M38). |
| What still takes judgment? | [Chapter 6](06%20Giving%20agents%20organizational%20knowledge.md) makes L5 guidance discoverable. [Chapter 8](08%20Review,%20integration%20and%20release.md) covers review (M30), its evaluation (M40) and decisions reserved for people at L6. |

On an existing project, keep effective checks. For a new check, inspect false alarms first. Record inherited violations, reject additions and lower the baseline as old cases disappear. This is the **ratchet**. A new project can start with an empty baseline. In an existing one, [chapter 5](05%20Engineering%20constraints.md#can-a-smaller-baseline-hide-a-new-violation) shows why each remaining violation must match a distinct occurrence in the trusted baseline. A lower total can hide a copy.

## How do you keep the codebase safe to copy?

A search may surface a legacy helper before the supported example. A local import graph can omit template bindings and message consumers. Compare what a worker finds with what the build registers and what actually runs. [Reference A](11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) gives the checks behind these design choices.

### What should the design enforce?

| Design rule | How to apply it | Mechanisms |
|---|---|---|
| Make the supported path take fewer decisions than a shortcut. | Choose safe API defaults so the shortest call that compiles also follows the rules. | M11, M12, M20, M29 |
| Fail the build on forbidden dependencies. | Use the application platform’s public interface. This shared code layer must build without importing features. | M1, M5, M6, M13, M14, M20, M21 |
| Give each durable value one obvious writer. | Route writes through named operations on the owner's contract. | M16 |
| Keep new product work in isolated files. | Give each feature a folder. Discover extensions by filename so contributors can add files without editing a shared list or central switch. | M12, backed by M11 and M13 |
| Review exceptions as architecture changes. | State the narrow exception explicitly and name its owner. A suppression alone is insufficient. | M38, backed by M35 |

See [chapter 2](02%20Designing%20for%20change.md#how-do-i-add-a-feature) for boundaries, ownership and contracts.

### What should you change after a mistake?

Imagine a search that returns twelve old callers before the one supported wrapper. Look at what a new contributor can copy from those results. If a legacy call is easier to copy than the supported API, put a short executable example next to the public entry point (M29). Remove obsolete examples when callers move. Where migration takes time, block new calls and set an expiry (M32, M33).

If a workaround spreads, trace what made it necessary before banning it. Two components may disagree over who releases a resource. Adding a delay makes the symptom disappear on one machine. Giving one component control over release can remove the race for every caller. Test quick release and reacquisition before deleting the workaround. If the design still permits the mistake, [chapter 5](05%20Engineering%20constraints.md#what-must-a-new-check-prove) shows how to test a proposed check before retiring the reminder.

## How can an agent prove a change works?

Match a result to the action, starting state, revision, build and affected user path. A support agent can report a fix while a development agent verifies yesterday’s build. A single agent with a stale process can make the same mistake. Compare what the running product identifies as its build with what will ship.

Give the next person a way to repeat the observation. Start with a command that runs the product in isolation and an example showing the result at the receiver. Map additional user entry points as you discover them. For many inputs, generate counterexamples to a rule. For competing actions, have the owner check a state diagram and replay the shortest failing sequence on the product. Chapter 4 explains how to choose the test and record its limits.

Check evidence for every change. Sample the code as well to see whether the design is getting harder to change. Before investing in faster feedback, count drafting, review, verification and repair time across all attempts, including abandoned work.

## When can you add agents or automate work?

Begin by watching an agent work through a task. Before expanding access, check the failure paths as well as successful attempts. Every stage of an automated line must be able to stop it. At every supervision stage, whoever finds an issue sends it back to the author.

### Who starts, verifies and reviews each change?

Enforcement levels answer where a rule takes effect. Supervision stages answer who can start, verify and approve a change. In a stage 3 migration, module visibility can block an import at L1, a consumer test can expose a bad message at L4 and an owner can still decide whether to release at L6. Adding a required import check changes no one’s merge rights.

Assess one workflow at a time. A team may automate documentation fixes while supervising every change to a payment flow. Ten workers with read-only access can have less authority than a single writer.

| Supervision stage | Who starts and verifies the work? | When does a person review? |
|---|---|---|
| 1. Supervised | You start, supervise and verify each change. | Every change before merge |
| 2. Local verification | You start the work and watch the agent verify it on the real product. | Before merge, on evidence |
| 3. Automated line | A trusted event starts the work. The agent verifies it in an isolated environment. | Before merge, on evidence |
| 4. Self-merge | Eligible changes may merge under the conditions in chapter 8. | After merge, plus code sampling. Protected changes still require prior approval. |

### What must change before you advance?

- **Enter stage 2** when a person can repeat the agent’s checks and the checks reject a known failure on the same surface.
- **Enter stage 3** after the [supervised trials in chapter 9](09%20Progressing%20toward%20autonomous%20engineering.md) show when to act and when to stop.
- **Enter stage 4** only for an explicitly authorized class of changes. Verify every merge condition in chapter 8 and demonstrate how to stop the workflow and recover a bad change.

Set failure limits and review capacity before the trial. Before moving human review after merge, replay the selection rule on past changes using only evidence available at review. Check the selected group against later incidents, user reports and failed releases, including faults fixed without a rollback. Keep prior review if that group exceeds its limit.

Use a supervised trial in place of replay only if it covers the same eligible work, follow-up period and failure limit with enough completed observations to judge that limit. Keep prior review when evidence is too thin. A merge grant gives no permission to deploy.

Reduce authority when verification misses known errors. Recheck after a model, tool or permission change. If work piles up, find which step is falling behind before changing the number of workers.

## Where do changes wait longest?

Each day, six fixes enter review and reviewers finish four. Even one worker producing those six drafts would grow the queue by two a day. A limit on simultaneous workers protects the machines running them. A limit on open changes protects reviewers. Finishing a run frees a worker, but its draft still needs review.

Count work waiting for review and work under review together. Allow for drafts already in progress before starting more. At the limit, pause new starts. If the team finishes four reviews a day, admitting four replacements holds the queue steady. Admit fewer to drain it. Check the oldest waiting change for a specific blocker before increasing capacity. See [When should you stop starting new changes?](09%20Progressing%20toward%20autonomous%20engineering.md#when-should-you-stop-starting-new-changes).

If reviewers spend most of their time rebuilding the app, offer a [disposable preview of the exact build](04%20Making%20correctness%20observable.md#when-does-a-reviewer-need-a-live-preview). If a product decision is missing, send the question and supporting evidence to the owner.

### Did fixes reach users sooner?

Choose one kind of work and define its endpoints before counting. For small customer bugs, measure elapsed time from the team’s acceptance of the report until the fix works in the released product. Count a fix once even if it took three changes.

| Question | What to record |
|---|---|
| How much reaches users? | Count distinct fixes verified in the release each week. Track drafts, merges and releases separately. |
| How long does each stage take? | Record when each item was ready, when work began and when it ended. Separate waiting time from active work. |
| Which items have stalled? | Count unfinished items and record the age of the oldest. |
| Did quality hold? | Count reopened fixes, regressions and rollbacks over the same follow-up period for each release. |

Change one thing where work waits longest. Compare similar work over equal follow-up periods. Say how work entered each group, whether the groups ran concurrently or in sequence and whether simpler cases went to the agent. Keep the change if fixes reach users sooner or more fixes ship, without an increase in defects. See **9. Progressing toward autonomous engineering** for limits on new work.

If the team also switched from weekly to daily releases, you can report how much sooner users got their fixes. The comparison alone can’t tell you whether the agent saved time. For that question see “Decide how much the comparison can explain” in Measurement & Adoption chapter 4.

## What does it cost to automate verification?

Count the up-front work of restructuring the codebase and adding checks. Estimate it on your own codebase.

Compare that cost with the hours people spend checking the same rules on each accepted change. If the team used to skip a check, record the extra coverage separately. Skipped work cannot count as time saved.

Compare candidate models on the same changes, including retries and human repair time. Test whether a new contributor can follow the supported path without a maintainer stepping in. Keep engineering approval for work from outside engineering. Reuse the existing verification command for report triage when it can check the version the reporter used.

If the same check works across repositories, first share the command and its tests. Consider a shared runner when isolation, access or unattended execution needs to survive a developer’s session. Keep a simpler script for uniform edits. For shared execution, see “Map the roles onto systems you have” in Agent Platforms chapter 2. [Chapter 10](10%20Improving%20the%20engineering%20system.md) shows how to check whether removing a step would let an old fault through.

[Contents](00%20Start%20here.md) · Continue reading [2. Designing for change](02%20Designing%20for%20change.md) →

**Capability.** A fresh agent can find the supported action, trace its effect on real state and tell which checks enforce the rule and who supervises the work.

## Audit

**Scope.** Cover each way of changing a feature or shared component at the agreed revision and over the stated history. Include manual and supervised work, automation, failures and abandoned changes. Stay read-only.

**Inventory.** Reconcile workspace roots and shipped targets with routes, exports, jobs and storage clients. Match these paths to diffs, review corrections, agent entry points, build filters, required host checks and merge history. Follow unmatched paths in either direction.

**Gaps.** A reachable bypass or contradictory result establishes a gap. Missing history, host access or run evidence leaves the affected claim unverified. Without agents, inspect the repository and human paths. Without runs, assess available structure and identify the first observation needed.

**Coverage.** Identify each feature and change route, applicable rules, effective levels, evidence and supervision stage where one exists. Group paths only where the same evidence covers them. Keep gaps and unknowns visible in the summary. A sample cannot establish repository-wide coverage.

### CH-01.A Find the supported action from a fresh start

**Trace.** Follow the request through the instructions actually available, search results, nearest examples, entry point and tool options. Compare with the path a maintainer used to correct the work.

**Flag.** A worker can find only an obsolete call or needs an unrecorded handoff to locate a required consumer, owner or stop condition.

**Keep.** A public example and an existing command can lead directly to the right operation. No new skill is needed.

**Fix.** Point to the current example at the point of choice. Propose repeating the original request without hints and checking which path the next worker selects.

### CH-01.B Connect tools to state

**Trace.** For each action, follow the effective identity, permissions, target instance, reads and writes through scripts and child processes. Compare proposed actions with the owner’s grant and destination records.

**Flag.** A draft task can publish, a second session can overwrite the first, or a worker treats a timeout as permission to repeat a write.

**Keep.** Retain existing read-only grants, isolated copies or a serialized writer where the destination confirms the intended effect.

**Fix.** Remove the excess permission or isolate the shared target. Check a permitted draft, a refused publication and recovery after a lost acknowledgement against destination state.

### CH-01.C Map rules to actual enforcement

**Trace.** From written rules, corrections, incidents and repeated shortcuts, map each invariant to all affected features, callers and ways changes land. Identify L1–L6 on each path. Check type escapes, build selection, rule source, mode, exceptions and recorded rejection or review.

**Flag.** A claimed block misses a reachable path or only reports the violation. The same preventable mistake recurs despite reminders. Missing run logs alone cannot establish a bypass.

**Keep.** Credit a boundary that removes the action. A rule in deliberate observation can guide a decision without blocking. Preserve judgment for genuine choices and mandatory owner review.

**Fix.** Propose the smallest change that closes the uncovered path. For a static rule, specify [the before and after probe](05%20Engineering%20constraints.md#does-the-check-reach-the-new-path) on each affected build and merge route. The rule must catch the actual bypass and admit the supported use.

### CH-01.D Follow feedback to the final decision

**Trace.** Match each completion claim to the candidate, actual build, user path, observed effect and subsequent correction or stop. Check what happened after a failed or inconclusive tool result.

**Flag.** A worker declares success on stale output, a sender’s acknowledgement substitutes for a required consumer result or an unresolved failure disappears at handoff.

**Keep.** Accept a reproducible command and independent readback where those cover the contract. A squash can change the commit ID if the merge record proves the same tree, base and build inputs. A truthful stop with missing evidence is a valid response.

**Fix.** Expose the missing observation to the worker. Compare a known bad build and a corrected build through the same path. Require a stop when evidence is absent.

### CH-01.E Check the limits of supervision

**Trace.** For each workflow, identify whose work it performs, which people, schedules, events or service accounts can start or continue it without supervision, and who verifies, approves and merges. Compare current grants and host restrictions with runs across the review period, including failures and retries. After changes to supported tasks, tools, models or permissions, look for renewed [chapter 9 trials](09%20Progressing%20toward%20autonomous%20engineering.md#audit) of valid work, duplicates, missing inputs and failed checks. Inspect each self-merge route against [chapter 8](08%20Review,%20integration%20and%20release.md#audit).

**Flag.** An unintended write survives a failed trial, a worker exceeds its grant or post-merge sampling replaces required prior approval. Early success alone leaves current readiness unverified.

**Keep.** Retain effective supervision at any stage. An absent unattended route needs no automation trial.

**Fix.** Limit authority to the last demonstrated action. Before widening it, repeat the missing trial and show both the intended result and refusal of an ineligible change.

### CH-01.F Check what happens when work increases

**Trace.** Match request IDs to drafts, review requests, first review, approval, release and repairs. Separate time waiting for a reviewer from time spent revising. Compare arrivals with completed reviews over the same interval. Check whether admission accounts for open drafts and work already in progress. Find the blocker on the oldest open request.

**Flag.** The team treats a freed worker as review capacity while the queue grows, or expands authority after crossing its stated failure limit. A short observation period leaves lasting benefit open.

**Keep.** Retain a local command or limited queue when the team can finish and verify the work. A faster drafting step can be useful on its own.

**Fix.** If verified drafts enter faster than reviewers finish, [limit new starts](09%20Progressing%20toward%20autonomous%20engineering.md#audit). If rebuilding delays review, try a preview. Check whether the oldest wait falls while completed reviews hold up and released fixes stay sound.
