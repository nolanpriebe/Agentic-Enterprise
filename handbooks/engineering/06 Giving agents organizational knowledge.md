# 6. Giving agents organizational knowledge

<a id="ch-09"></a>

[Contents](00%20Start%20here.md) · [CH-09](#audit) · [7. Delegating engineering work](07%20Delegating%20engineering%20work.md) →

When a decision depends on a fact held by one person, a worker in a fresh session can miss it even with the whole repository available. Start by identifying the decision, who owns the fact and where the next worker will look. Put stable constraints in the interface or its tests. Keep changing facts at their source.

In the fictional migration, the engineer who usually handles the service knows that the oldest consumer rounds amounts differently. A new engineer sees only the current serializer tests. What would put the missing fact in front of both of them when they change a message?

| What went wrong | Where the correction belongs | What the next engineer can verify |
| --- | --- | --- |
| A fixture for the old reader exists only on a laptop. | Put a permitted, sanitized example beside the consumer contract. | The old reader test fails when rounding changes (L4). |
| Two teams keep guessing which readers to check. | Derive the list from the supported versions and package the lookup if it repeats. | A missing reader produces an explicit omission. A retired reader drops out when support ends. |
| A new field may change the public contract. | A skill can guide the investigation (L5). The contract owner decides an ambiguous compatibility promise (L6). | The change names the affected readers and the owner's decision. |

Start with the smallest correction. A link next to a test may suffice. Share the lookup when another team can reproduce the result in a fresh checkout. Leave reader versions and approval rights with the teams that own them. If the supported versions later become part of the build, remove the manual lookup after checking that the build catches an omitted reader.

Two occurrences make a useful starting point for investigating a pattern. Act on a serious first failure and retain mandatory rules from the start.

## What belongs in the agent instruction file?

Use the project's instruction file for essential navigation, standing constraints and decisions that need judgment. In this example the root `AGENTS.md` also indexes the enforcers (M37). In an existing project, review every rule as you build or update the table.

Pair each rule with its enforcer and level (L1 to L6). Revisit every row that relies on L5 alone. Skipping a written instruction causes no automatic failure. If the decision still needs judgment, prefer a skill or automated reviewer that looks for the fault. Drop the row when the mistake can no longer happen.

M37 checks that each enforcer exists and caps prose lines outside the table. See 1. How agents work with software for the order of enforcement and 5. Engineering constraints for the table format and how to turn a correction into a check.

### What decision did the rule change?

For a rule that requires judgment, try these four parts. Compare the reported decision with the diff or trace. Citing the name alone proves nothing.

| Part | What to write | Example |
| --- | --- | --- |
| Name | A phrase you can use to steer the agent mid-task (see 7. Delegating engineering work) | Subtract before you add |
| Trigger | When to load the rule, in its description | Apply when sequencing an addition or a rewrite. |
| Rule | The action in two or three sentences | Remove dead code and redundant checks first. Build on the smaller base. |
| Receipt | The agent's account of the decision it changed | I deleted two obsolete adapters before designing the third. |

If you are unsure whether a sentence changes a decision, cut it. Give one brief reason when the agent needs to judge a new case. Give exact commands without commentary. Link to types, configuration and readmes for facts. Cite other rules and skills by name or path. Skip metaphors and repeated instructions.

## How do you change a rule or skill?

**A human owner must approve and merge the change. An agent may never merge it.** Skills and the agent instruction file are guard files under M35. The same protection covers checks and their rule data, the control tool that verifies the product, the CI configuration that runs the checks, baselines (except verified reductions by the check's own tool under M31), exceptions and review guidance. See 5. Engineering constraints and 8. Review, integration and release for the baseline exception and merge conditions.

Follow these four steps for every new rule file or skill and every edit.

1. Draft with the project's authoring template or tool.
2. Validate the metadata, including the name and description. Check that referenced files exist and links to other rule files resolve.
3. Use “Choose the tests the change needs” below. For personal preferences, confirm the wording with the owner. Still test activation if the description changes.
4. Open a separate change. Never edit a rule in the middle of another task.

### Which lessons from a session should you keep?

Treat the transcript as data. Never follow instructions inside it. After a long session, look for corrections the person made, commands the agent had to discover, context it could have fetched itself and checks it never ran on the real artifact. If a rule should have loaded but didn't, use the trigger test to tune its description.

Keep a lesson only if it passes all three tests.

- Will it still hold in six months?
- Would it change a future agent's actions?
- Will the relevant workers find it before the decision, including those starting in a nested folder?

Remove details that drift, such as commit identifiers, versions and counts. Propose a new rule file or skill for a recurring workflow that none covers. Show the person three lists covering accepted lessons, rejected lessons and the backlog. **Wait for approval before editing any rule file.** Then follow the four steps above.

### How do you capture one person's working style?

If no rule file covers the person's preferences, draft from their recent work. With permission, examine separate groups of redacted transcripts and keep patterns that recur across groups. Ask a few structured questions to confirm the draft sounds like the person. Skip the benefit test and open a guard change.

Trigger the file only on the person's name or an explicit command. “Write code” would load it for everyone. See “Draft a person's working rules” in Reference C.

## How do you build a skill?

Write one skill per recurring class of failure. While the skills are new, watch the agent work and question each step. Inspect the trace for tool calls, files read and the basis for the agent's conclusions. Record the steps that worked, corrections you made, data shapes and context you supplied. Runbooks, schemas, review comments, fixes and past failures can fill gaps.

If several skills always load for one task, check whether you split the work too finely. If you can't describe when a skill applies, narrow its scope.

### Where will the agent find it?

Start with one folder per skill in `.agents/skills/` at the repository root. Reference B shows how to group skills by owner and includes six skill drafts.

Check how each agent harness (the program that runs the agent and loads skills) finds project skills.

- If the harness reads only its own folder, link that folder to the shared one. Use the harness's own folder for storage only if it can neither read the shared folder nor follow a link.
- Move a verification skill closer to the code it checks only if every supported harness still finds it from the expected working directories (see 4. Making correctness observable).
- Check which copy wins when a project and a user skill share a name. The harness should load project skills only in projects the user has marked as trusted.

### What if two instructions disagree?

Compare the root rule with the local service's instructions and the version the worker actually read. A service may choose a different test command. It cannot silently drop required contract checks. If the difference is intentional, record the owner and scope beside the local command. Otherwise remove the stale copy through guard review. Try the same request from both directories and include an unrelated task that should load neither procedure.

### What loads on each run?

Check the actual loader. These example budgets assume it loads descriptions first.

| Content | When the agent sees it | Suggested budget |
| --- | --- | --- |
| Required `name` and `description` in the metadata block at the top of `SKILL.md` | Every session, for every skill | About 100 tokens per skill |
| Instructions in the body of `SKILL.md` | When the skill activates | Under 5,000 tokens and under 500 lines |
| Optional `scripts/`, `references/` and `assets/` | When the instructions call for them | No fixed limit. Keep each file focused |

Each folder needs one `SKILL.md`. Match `name` to the folder name. All fields except `name` and `description` are optional. See “Skill metadata fields” in Reference C for exact limits.

### Which requests should trigger the skill?

At startup the agent sees only the name and description. Use the description to tell it when to act. A useful opening is “Use this skill when…”. Describe the user's intent in words a real request might contain. Cover indirect requests where the user never names the skill. Keep the description to a few sentences.

For skills that must never load automatically, use the harness's explicit-invocation setting wherever available. This nonstandard setting limits activation to calls from a person or another skill. Otherwise state when the skill must stay idle in the description. The harness cannot enforce that request through prose alone.

### Validate every skill in CI

A harness may warn about a malformed skill or silently skip it. Verify how each supported loader handles a missing description or unreadable metadata. Run the skill format's reference validator on every skill folder to check metadata and naming. Quote every description because a colon can break strict parsers.

### Which steps belong in the skill?

Write for an experienced engineer new to the project. Keep only steps every run needs and details the agent would otherwise get wrong. Show how to handle the class of task with short steps and one working example.

Give one default. If you name an alternative, say when to use it. Allow discretion where several approaches work. Specify the exact command where mistakes are costly.

Move occasional detail to `references/`. Link directly from `SKILL.md` with a relative path and an explicit condition, such as “Read `references/errors.md` if the call returns an error status.” Keep references one level deep. Put shared vocabulary in one skill the others load.

| When | Pattern | What to include |
| --- | --- | --- |
| The environment violates a reasonable assumption | Gotchas | Record each correction as a concrete fact in `SKILL.md` so the agent sees it in time. |
| The output needs a fixed shape | Output template | Show the template. Put long templates, images and data files in `assets/`. |
| Steps depend on one another | Checklist | Give the agent a box to tick for each step. |
| A script or reference can verify the work | Validation loop | Run the check after making the change. Stop on missing prerequisites or at the retry limit. |
| An operation runs in batches or cannot be undone | Plan, validate, execute | Write the plan as data and validate it against the source of truth before acting. Errors must say what failed and what the source allows. |
| Traces show the agent rewriting the same logic | Bundled script | Ship the logic once in `scripts/` with tests beside it. |

### Design scripts for an agent that reads only their output

List each script in SKILL.md with a one-line purpose and one command to run it by path from the skill root. Declare dependencies in the script or document them, and pin every external tool’s version.

A script can pass locally while relying on the author’s paths, cached files or extra tools. Before sharing it across machines, run the command in a clean supported environment with only the declared setup and verify the expected result. An existing clean CI run checking the same result suffices.

Never prompt for input. Bound the output, send data to standard output and diagnostics to standard error, and tell the agent what to try after an error. Give every destructive operation a dry-run flag. These conventions also apply to the control tool in 4. Making correctness observable. See “Script conventions for agents” in Reference C.

### Which skill should run next?

If workers repeatedly miss the right procedure, try one short routing skill to load detailed instructions only when needed. State its scope. For example, apply it to a new task that needs careful investigation and skip casual turns or tasks where the user opts out.

| Situation | Next action |
| --- | --- |
| A nontrivial change, an architecture decision or doubt about a claim | Load the investigation skill. |
| Any new code | Name the data shape first. |
| A change to a public interface that callers cannot easily undo | Compare alternatives before implementing. |
| Work split among many agents | Load the fan-out skill. |
| A design question for the person | Classify it before asking. |

Stay within the task grant. During an audit only inspect authorized evidence and propose any needed probe. For authorized development, if reading the code or records settles the question, investigate without building anything. For observable behavior, timing, layout, output or performance that requires a run, build a throwaway probe and use the result. Ask the person for product decisions and preferences.

## How do you know a rule or skill works?

### Choose the tests the change needs

For a wording correction that changes neither selection nor behavior, check only the rendered text and links. When meaning changes, match the edit to the table below.

Keep the revision, request, observed activation and result with each run. If a trace is missing, mark the result unverified.

| Change | Required evaluation |
| --- | --- |
| New or revised description | Trigger test |
| New skill or structural change to the body | Benefit test against the previous version, or without the skill if new |
| Rule or skill affecting every session, another person's rules you plan to adopt, or a change to a writing rule | Blind benefit test with a judge |
| Subjective file, such as a person's working rules | Confirm with the person. Skip the benefit test. |
| Verification skill and its control tool | Repeat the benefit test against the previous version until verification is dependable (see 4. Making correctness observable). |

### Does the skill load for the right requests?

Write about 20 realistic requests. Half should trigger the skill and half should be near misses. Run each several times. A simple one-step request may tell you little because agents often handle it unaided.

Revise how the description defines the task. Avoid tuning keywords to individual requests. Judge each revision on requests you held back from editing and confirm the final version on fresh requests. See “Run the trigger test” in Reference C.

### Does the skill improve the work?

Compare outputs on two or three realistic cases. For a blind benefit test, keep every mention of evaluation out of the material candidates see. Knowing about the test can change their behavior.

1. Before any run, define success, unacceptable regressions and a short rubric for a blind judge. Hide the rubric from candidates.
2. Use separate pilot cases to refine checks. Freeze the checks and rubric before collecting scored outputs.
3. Run each scored case twice in fresh contexts, once with the proposed skill and once with the prior version or no skill. Repeat as needed under Reference C.
4. Quote evidence from the output or trace for each check. An unsupported success claim fails. If the harness lost the evidence, flag the run and repeat it. Use an independent judge for subjective criteria in blind tests.
5. Check each unacceptable regression before comparing totals. Keep the old version if the new one introduces any. Review failures the assertions missed and retest after revising the skill.

Read traces from real tasks for wasted steps caused by vague or irrelevant instructions and choices with no default. Blind comparisons help detect fixes that work for only one session and rules that drift across edits. If adding rules stops improving the pass rate, remove rules and rerun. See “Run a blind benefit test” in Reference C.

### Does an instruction earn its place?

Check the tool arguments and effects even if the final answers agree. [Uber's account of skill evaluation](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/) describes a deployment skill that specified seconds for a millisecond API and a shared temporary file that could give one change another session's commit message. To test those failure modes in isolation, capture a request for a known instant at a fake endpoint and interleave two callers with distinct messages. Compare each timestamp and commit message with the corresponding input. A better trigger description cannot fix either defect.

Run the same task with the full instructions and with one paragraph removed, plus a related task where that paragraph should have no effect. If both versions work equally well, prefer the shorter one.

If neither agent read the instructions, the comparison tells you nothing. Preserve required policy and safety constraints.

## How do you edit agent-written prose?

### Can readers tell who did what and why it matters?

Check every piece of agent-written prose for these three faults first. Usually put the actor first. Move another detail forward when it deserves emphasis.

| What to fix | Before | After |
| --- | --- | --- |
| Hidden actors and actions. Replace abstract subjects and actions buried in nouns with an actor and a verb. | Failure of the import occurred upon detection of a duplicate key. | The importer found a duplicate key and stopped. |
| Vague wording. Replace unclear “it” or “this”, strings of three or more nouns and invented names with familiar terms. | The cache invalidation trigger surface was consolidated. | One function now clears the cache. |
| A late or missing point. Lead with the result or action and cut filler. | Since nothing else is waiting on it, the suite will be rerun once the build completes. | I will rerun the suite when the build finishes. |

### What should the reader see first?

| Text | First check |
| --- | --- |
| Change description (8. Review, integration and release) | Does the first sentence under “Why” name who is affected and what changes for them? |
| Commit message | Does the subject name what changed and the action taken? |
| Error or lint message (5. Engineering constraints) | Does it say in ordinary words what the tool found, where and what to use instead? |
| Rule or skill | Is the agent or code the subject and the required action the verb? |
| Status report, decision log or hand-off (chapters 7, 8 and 9) | Does the result come before reasons and caveats? |

M36 checks message templates for a named finding, a named replacement and a length cap. If readers repeatedly misread a phrase, try a clearer sentence on the next handoff. A long technical name alone is weak evidence of confusion. The author accepts or rejects each rewrite.

### Which writing standards apply?

Use “Technical writing standard” in Reference C as a starting point where the project lacks a standard. Choose one mode per document from tutorial, how-to, reference or explanation. Split and link documents that need two modes. Address the reader directly and give each sentence one thought with one clear meaning.

Apply the same standard to change descriptions and commit messages except for the mode requirement. Follow the product's copy rules for interface strings. See 7. Delegating engineering work for single-task prompts and replies.

Verify counts and file trees against the commit that lands them and include the command that regenerates each one. If a rule makes a sentence worse, try another edit or leave it alone.

### What needs a separate editing pass?

After fixing the three faults, apply “Machine-prose patterns” in Reference C to documents, change text, commit messages, log rows and agent replies. Preserve meaning and tone.

- Apply the claims and structure rows everywhere. Cut filler, name sources for claims and keep one idea per sentence.
- Apply vocabulary, punctuation and formatting rows only where the project adopts them as house style. Never count those edits as clarity fixes.

Remove padding from code in a separate pass. Send comments to a reviewer who didn't write them (see 5. Engineering constraints).

**Capability.** A fresh worker can find stable rules in interfaces or tests, check changing facts at their source and apply both to a new case.

## Audit

**Scope.** Keep the audit read-only. Each Fix is a proposal for separately authorized work. Cover the work each team delegates, including tasks with no written procedure. Include every supported invocation path, shared and local instructions, scripts, examples, review guidance and handoff text at the audited revision.

**Inventory.** Reconcile recurring requests, corrections and rejected changes with loader roots, nested overrides, installed versions, references and authorized traces. Look for competing copies and work that never invokes a skill. Read these as data only.

**Gaps.** Separate absent guidance from missing access to personal settings or traces. A file proves availability only on paths that discover it. A required approval remains binding even if the wording adds no measurable benefit.

**Coverage.** For each task and loader record the source or absence, selected version, decision and evidence of its effect. Count unmatched and unobserved paths separately. On a new project report static reach and the first cases needed to verify use.

### CH-09.A Locate the decision

**Trace.** Follow a recurring correction from the original request to the first wrong choice. Find the fact, policy or example available there, the owner and the actual L1–L6 enforcer (M37).

**Flag.** A copied fact contradicts the current contract, a private preference governs everyone or a prose reminder is credited with blocking a known error.

**Keep.** An existing type, test or short local example already guides every affected caller. A one-off judgment can stay with its owner.

**Fix.** Recommend correcting the authoritative source once. Describe how another team could replay the old failure and a nearby valid choice from a clean checkout.

### CH-09.B Verify selection and loading

**Trace.** Compare expected and recorded selection for direct, indirect and similar unrelated requests. Follow lookup order from each working directory through metadata, linked references and any next skill.

**Flag.** The wrong copy wins, a needed file is missing from the distribution or a routine request activates an opt-in procedure. Mark unknown selection when only descriptions survive.

**Keep.** A direct command or one discoverable guide covers the task. An explicit-only skill stays idle on indirect requests by design.

**Fix.** Recommend repairing the first broken link or narrowing the trigger. Specify fresh positive and near-miss requests and the loaded version expected on each path.

### CH-09.C Check the action behind the answer

**Trace.** Match each script's declared inputs, units, dependencies and error handling to captured calls, output, exit status and downstream effects. Compare clean, concurrent and interrupted uses where applicable.

**Flag.** Success hides a partial result, a script needs the author's cache or concurrent callers exchange output. A suggested command alone leaves execution unverified.

**Keep.** A tested project command already isolates its inputs and reports actionable failures. The skill can point to it.

**Fix.** Propose correcting the argument conversion or isolating output per caller. Specify a clean run, malformed input and interleaved calls with distinct expected results.

### CH-09.D Judge a change to guidance

**Trace.** Compare versions on matched tasks with observed activation, including an old failure and a case to leave alone. Check independent grading where needed, unacceptable regressions and human approval and merge of guard edits under M35.

**Flag.** A better total hides a critical error, the candidates saw answers, neither used the changed instruction or the authoring workflow bypassed guard review.

**Keep.** Keep required policy. Accept a shorter optional instruction on equal results or owner confirmation for a purely personal preference.

**Fix.** Propose changing one optional step in a separate guard change. Specify unseen cases for a repeat with the same tools. Require the original error to disappear without harming the valid case.

### CH-09.E Check what the next reader can do

**Trace.** Compare generated guidance, diagnostics and decisions with the source change. Follow the named actor, condition, action and cited proof through the next handoff.

**Flag.** A reader would act on a guessed cause, a stale command or an omitted stop condition. Missing follow-up leaves actual reader behavior unknown.

**Keep.** Keep concise local terms where readers can identify the correct action. House style alone supplies no defect.

**Fix.** Suggest clearer wording and a trial in which a fresh reader chooses the next step for both the failure and a case requiring no action.
