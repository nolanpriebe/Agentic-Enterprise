# 1. How agents work with software

<a id="ch-01"></a>

[Contents](00%20Start%20here.md) · [CH-01](#audit) · [2. Designing for change](02%20Designing%20for%20change.md) →

An agent chooses its next action from the instructions, code and tool results it can see. A test that reads the new serializer’s own output can pass while a downstream service can no longer read the message. Give the agent the same evidence a maintainer would need to catch that error.

Suppose a support agent reports a fix and a development agent runs the tests. If the tests ran on yesterday’s build, the report tells you nothing about today’s fix. The same mistake is possible when one agent does both jobs. Record which build produced the evidence and check it against the build that will ship.

## Which repeated mistake costs you the most?

List the three mistakes you spend the most time correcting. For each, ask whether you can prevent it before the agent writes code. If agents keep writing directly to stored data, for example, let only one module write it. Give callers named operations such as `renameProject` instead of direct access.

**1. Enforce each rule at the strongest level available.** Start at L1. Check every known path to the mistake. If the first control covers only some paths, close the remaining ones at the next effective level.

![L1 structure, L2 types and L3 static checks can block violations automatically. L4 tests cover only the cases they run. L5 instructions and L6 human review rely on judgment.](figures/enforcement.png)

<sub>Source · [Engineering 1, enforcement levels](#which-repeated-mistake-costs-you-the-most) · Original handbook synthesis. L1–L3 block violations only on paths they cover.</sub>

| Level, cheapest to costliest | How it works | What it blocks |
|---|---|---|
| L1 Structure | Design the API, set module boundaries and give each piece of state one owner. | A forbidden operation is impossible or fails the build. |
| L2 Types | Express the rule in types. | The compiler rejects every violation of the encoded rule. |
| L3 Static checks | Run lint rules, CI checks and blocking hooks. | An enforced check rejects every violation it detects. |
| L4 Tests and verification | Run tests, formal checks or the product itself. | A run can catch failures only within the cases and bounds it covers. |
| L5 Skills and written rules | Put instructions in a skill or the agent instruction file. | No automatic block. The agent can skip the instruction. |
| L6 Human review | Have a person inspect the evidence and design. | No automatic block. A reviewer can miss the issue. |

A module boundary (L1) can make a forbidden call impossible. A type (L2) can make it fail to compile. A blocking check (L3) can reject it in CI. All three work even when everyone forgets the rule.

Use the compiler wherever possible and prevent agents from bypassing it. Tests (L4) catch only the cases they run, so verify what the product actually does even after a clean build.

At L5, prefer a skill or automated reviewer that looks for a specific fault over a written reminder. Reserve human review (L6) for questions the other levels leave open, especially design. Reference A lists each mechanism and its level.

**2. Build guardrails before adding agents.** In a new codebase, set strict boundaries and checks before the first feature. If existing code already violates the rules, use the ratchet. Record current violations, block new ones and reduce the count over time.

**3. Make the supported path the easiest one.** If an API requires judgment on every call, confine it to the platform. Give feature authors a safer API and add a check that bans direct calls elsewhere.

**4. Budget most agent time and money for verification.** A subtle bug in a change that took minutes to write can take days to remove.

## How do you keep the codebase safe to copy?

An agent sees only the files it opens. Reference A lists the mechanisms that address each behavior.

| What agents do | Mechanisms |
|---|---|
| Copy the nearest working pattern | M19, M22, M29, M32, M33 |
| Edit the file already open | M11, M12 |
| Take the shortest path that compiles | M1, M5, M6, M9, M17, M20 |
| Keep code when they cannot see its callers | M2, M32, M33 |
| Follow a requested implementation even when it breaks an invariant | M5, M14, M16, M17, M27 |

### What should the design enforce?

| Design rule | How to apply it | Mechanisms |
|---|---|---|
| Make the supported path take fewer decisions than a shortcut. | Choose safe API defaults so the shortest call that compiles also follows the rules. | M11, M12, M20, M29 |
| Fail the build on forbidden dependencies. | Route platform access through one contract. The platform must never reference features. | M1, M5, M6, M13, M14, M20, M21 |
| Give each durable value one obvious writer. | Route writes through named operations on the owner's contract. | M16, backed by M18 |
| Keep new product work in isolated files. | Give each feature a folder. Discover extensions by filename so contributors can add files without editing a shared list or central switch. | M12, backed by M11 and M13 |
| Review exceptions as architecture changes. | State the narrow exception explicitly and name its owner. A suppression alone is insufficient. | M38, backed by M35 |

See **2. Designing for change** for folder boundaries, ownership and contracts.

### What should you change after a mistake?

**5. Remove examples you no longer want copied.** Delete obsolete code when its replacement is ready. If callers need time to migrate, schedule the removal (M32, M33).

**6. Give each feature a home.** Keep its decisions in one folder per execution zone. A dedicated package counts. Check that every caller uses it before recommending a move.

**7. Act on the second occurrence.** If two reviews flag the same mistake, change the design or add a check that catches it (chapter 5).

**8. Fix the design mismatch behind a workaround.** Once you fix the cause, add a check that rejects the workaround wherever it appears.

**9. Name the fix in the error message.** For example, “Only the settings module can read environment variables. Call `settings.get` here.”

**10. Treat comments and unrequested prose as unenforced rules.** Allow a short list of comment types. Express the rest in code or checks. Reject documents, rules and skills outside the request so a one-off remark never becomes policy by accident.

## How can an agent prove a change works?

**11. Review evidence for every change and sample the code.** Match the artifacts to the revision being shipped. Ask the agent to show what happened in the product. Sample merged code to judge design.

**12. Give agents one reusable tool to run the real product.** Build a small command-line tool that launches the product, drives it and captures results. Keep one verification skill in the repository so teammates and automations can repeat the same steps. See **4. Making correctness observable**.

**13. Map features from the user's point of view.** Keep one file per feature. Give it a name people and agents can share, describe how users reach it and specify the observable result that proves it works.

**14. Test cases you might miss by hand.** Combine several kinds of tests. State properties and let tools search for counterexamples, including unusual input sizes and sequences of actions. Model-check key flows and prove core algorithms.

**15. Check intent with a state diagram.** Ask the owner to state the rules. Draw the diagram in their words so they can spot misunderstandings. For each rule the model can violate, have the model checker show the shortest sequence of user actions that breaks it.

## When can you add agents or automate work?

**16. Verify the work before automating it.** Watch an agent complete the task once. Fix the mistakes it repeats and add checks that catch them. Every stage of an automated line must be able to stop it. At every trust stage, whoever finds an issue sends it back to the author.

### Who starts, verifies and reviews each change?

Assess one workflow at a time. A team may automate documentation fixes while supervising every change to a payment flow. Ten workers with read-only access can have less authority than a single writer.

| Trust stage | Who starts and verifies the work? | When does a person review? |
|---|---|---|
| 1. Supervised | You start, supervise and verify each change. | Every change before merge |
| 2. Local verification | You start the work and watch the agent verify it on the real product. | Before merge, on evidence |
| 3. Automated line | A trusted event starts the work. The agent verifies it in an isolated environment. | Before merge, on evidence |
| 4. Self-merge | Eligible changes may merge under the conditions in chapter 8. | After merge, plus code sampling. Protected changes still require prior approval. |

### What must change before you advance?

- **Enter stage 2** when a person can repeat the agent’s checks and the checks reject a known failure on the same surface.
- **Enter stage 3** after a supervised run handles a duplicate trigger, a missing prerequisite and a failed verification without an unintended write.
- **Enter stage 4** only for an explicitly authorized class of changes. Verify every merge condition in chapter 8 and demonstrate how to stop the workflow and recover a bad change.

Set failure limits and review capacity before the trial. Before moving human review after merge, replay the selection rule on past changes using only evidence available at review. Check the selected group against later incidents, user reports and failed releases, including faults fixed without a rollback. Keep prior review if that group exceeds its limit.

Skip the replay if a supervised trial already covers those outcomes for the same group.

Reduce authority when verification misses known errors and reduce concurrency when unfinished work piles up. Recheck after a model, tool or permission change.

## Where do changes wait longest?

Each day, six fixes enter review and reviewers finish four. The queue grows by two fixes a day. Before assigning more fixes, check why the oldest fixes are still waiting.

If reviewers spend most of their time rebuilding the app, try the preview in **4. Making correctness observable**. If a product decision is missing, send the question and supporting evidence to the owner.

### Did fixes reach users sooner?

Choose one kind of work and define its endpoints before counting. For small customer bugs, measure elapsed time from the team's acceptance of the report until the fix works in the released product. Count a fix once even if it took three changes.

| Question | What to record |
|---|---|
| How much reaches users? | Count distinct fixes verified in the release each week. Track drafts, merges and releases separately. |
| How long does each stage take? | Record when each item was ready, when work began and when it ended. Separate waiting time from active work. |
| Which items have stalled? | Count unfinished items and record the age of the oldest. |
| Did quality hold? | Count reopened fixes, regressions and rollbacks over the same follow-up period for each release. |

Change one thing where work waits longest. Compare similar batches before and after. Keep the change if fixes reach users sooner or more fixes ship, without an increase in defects. See **9. Progressing toward autonomous engineering** for limits on new work.

If the team also switched from weekly to daily releases, you can report how much sooner users got their fixes. The comparison alone can’t tell you whether the agent saved time.

## What does it cost to automate verification?

Count the up-front work of restructuring the codebase and adding checks. Estimate it on your own codebase.

Compare that cost with the hours people would spend checking the same rules on every change. Include checks the team previously had to skip for lack of time.

- **Model costs.** Choose a model after the constraints are in place. Compare capability and cost on your own changes. Include retries and human repair time in the comparison.
- **Contributor time.** Strict checks can frustrate people writing code by hand. Agents can handle the corrections. New engineers, designers and product staff can ship fixes and features through the same checks. An engineer still reviews and approves contributions from non-engineers. Track how often these changes pass without rework.
- **Shared automation.** Reuse the team's verification skill for first-pass report triage. An “already fixed” result saves a manual investigation. Give stakeholders a summary agent that reports what merged overnight. See **9. Progressing toward autonomous engineering**.

## Audit

**Decision.** Can this task start without supervision?

**Inspect.** Find the first unattended run. Compare its permissions and writes with earlier supervised trials of duplicate delivery, a missing prerequisite and failed verification.

**Gap.** The run can write after a failed check, or a trial produced a second unintended effect.

**Accept.** The trials show each failure stopped safely. A team can also keep the task supervised.
