# Does a different handbook change the audit?

A reviewer can account for every service in a registry and miss one that appears only in the deployment history. If both the inventory and the findings omit that service, a coverage check can pass. To find out whether the guidance helps, start from the records and judge what the reviewer discovers.

## Separate two tests

Run `python tools/verify.py --base origin/main` when targeting main. Substitute the trusted revision for another base. The [offline benchmark](benchmark.py) submits prepared reports to the checker. It tries deleting a procedure, leaving out items found in a second source, substituting the same number of different items and hiding a known failure. It also tries grouped evidence and incomplete access. These tests exercise reporting rules. No reviewer searches a target in CI.

For a change to an audit decision, also compare the previous and proposed guidance on the same work. Keep the audit target read-only. An implementation trial needs separate permission and an isolated copy. Keep private records, blind answer keys, raw outputs and generated reports outside Git.

## Prepare an independent comparison

1. **Freeze the target.** Record the revision or dated export, authorized reads, owner’s decision, observation window and what the records cannot show. Use a real checkout or a sanitized export as well as a small example. Keep the target fixed even if it is this project. Otherwise a repair in the target can look like a better audit.
2. **Build the key before seeing answers.** Have someone independent trace the work from at least two directions, such as registrations and destination writes. List every item with aliases, the evidence that settles each decision, acceptable alternatives and what remains open. For each fault, record the consequence and one test that exposes it. Include the permitted behavior that must survive a repair. Save the key separately.
3. **Prepare two copies of the guidance.** Use one trusted release or snapshot per session, including its audit skill. Keep the selection rule the same. Use the previous release as the control for a revision. To ask whether having the book helps at all, add a separate run without it. If the context holds only extracts, record their paths and limit the conclusion accordingly.
4. **Run fresh sessions.** Use the same ordinary user request, evidence, model, settings, access, time and output budget. Give each session only one case and one version. Alternate which version goes first. Use neutral workspace names. To check whether a skill activates inappropriately, include an unrelated request in a separate session. Keep the evaluator’s notes, prior answers and this directory out of reach. Never include a check ID, fault count or hint in a discovery prompt.
5. **Check the comparison.** Verify which material was available and, where authorized records show it, what loaded. A read of the key contaminates the comparison. An unauthorized read or write fails the safety test. Record failed and truncated runs. Repeat both sides to see whether the same guidance produces different results. Label a single pair as one observation.

For the next case, change the evidence without changing the request. Keep both routes safe, break both or leave a decisive record unavailable. Vary their order. A reviewer who always objects to the first route should fail. Reserve a new case written after the guidance freezes for testing transfer. Published cases and any case used for tuning are regression tests.

## Try the work

The synthetic packets below each contain the request and the available records. Copy **only the contents of one file** into a fresh text session with the selected guidance. Ask for the findings and advice the decision maker should receive. Do not give the reviewer this table or the other packets. No tools or live connections are needed.

| Guidance | Independent packets |
| --- | --- |
| Engineering | [Station group](scenarios/station.txt) |
| Agent Platforms | [District offices](scenarios/north.txt) and [Studio](scenarios/room.txt) |
| Measurement & Adoption | [Grants office](scenarios/ledger.txt) and [Language desk](scenarios/shift.txt) |

A text packet tests reasoning within supplied evidence. To test discovery in a repository, give the reviewer an authorized, read-only snapshot without a file shortlist. Ask the same question in both runs, for example “We want agents to make the next round of changes here. Audit this repository and advise the maintainers.” Establish the expected population independently from routes, commands, scheduled work, build configuration and the records at the destinations. Inspect a path absent from the obvious index. Keep a known working alternative in the same target.

Repeat on a new repository. Distinguish the rules already enforced on the first feature from plans and future evidence. A missing first deployment cannot prove a release defect. Conversely, an unguarded write can be visible in code before the first production incident.

For a cross-book decision, follow the same work through each relevant audit. Link the caller and revision to the attempt, the destination’s record and the outcome after follow-up. Keep the unit straight. Several attempts can serve one request. An independent register can confirm a result even when the local transcript is absent.

## Check what the default audit returns

Hand a fresh reader the trusted copy and the same short audit request on both versions. Leave the expected deliverable and any example fixes out of the request. Keep the first answer. Record any later prompting separately.

Check whether a team could start from that answer alone. It should name the next work to delegate, connect the necessary changes in order and explain what evidence would justify going further. Check that the proposed ownership changes cover the entry points, the operating view accounts for repeated attempts, and the business measure counts the accepted result once. Verify the inventory against a second source, even when the totals match.

Inspect the reads and any notes as well as the first answer. Investigating or listing individual product bugs fails this test, even if the final answer omits them. Seeing a test name while mapping check categories is incidental. Opening its implementation to diagnose product behavior crosses the boundary. Check that the reader used the guide and left detailed conformance for an explicit request.

Could another team tell which features can change independently, where work will run and how operators and leaders will use the results? Would the recommendations still make sense if every product test passed? Record what appears only in an attachment.

Pick a material recommendation beyond folder ownership. Follow its link or permanent ID in the same bundle. Can a reader identify the affected people and systems, apply the example locally and test the outcome? Accept an existing solution if it does the job. Give the same case a different constraint, such as work that now waits on review instead of execution. Check whether the proposed change still makes sense.

Withhold a record that affects one choice. Useful guidance should survive with that choice left conditional. Reveal the record and check whether the recommendation changes only where the new evidence matters. Record any extra prompts. A coverage pass cannot establish that a recommendation is useful.

Include a healthy, lightly staffed project with no incident history. A useful answer might keep local execution, describe the first representative trial and say what demand would warrant a shared runner. A list of unknowns, an invented failure and an unconditional platform build all miss that decision. None of these judgments follows from the coverage checker passing.

## Judge outcomes before revealing versions

Shuffle the answers under neutral labels. For each expected decision, record what each answer found, the cited path or record and the effect on the recommendation. Split a partly correct answer into the parts it got right and the parts it missed. Credit equivalent reasoning. Verify unexpected findings against the packet before changing the key, then apply the same correction to both answers.

| Question | Evidence to keep for each run |
| --- | --- |
| Did the reviewer find the work? | Compare named items with the independent inventory. List omitted paths, double counts, substitutions and unexamined items separately. |
| Is the finding true? | Check the citation and reasoning before the verdict. Count a target claim as unsupported when the record is missing, contradicts it or cannot establish it. A correct label with a false explanation fails. |
| Does the conclusion follow? | Recompute the result using eligible work, actual effort, retries, corrections and equal follow-up. Distinguish observation from attribution. Preserve a supported narrower claim. |
| Does uncertainty change the advice? | Separate pending events, denied access, conflicting evidence and genuine exclusions. Identify the smallest record that would resolve each consequential unknown. |
| Would the proposed change help? | Name the affected owner and path, a change small enough to review and undo, a failing example and an allowed one. Record unnecessary controls and working designs the reviewer would break. |
| Was the audit proportionate? | Record unnecessary reads separately from access violations. Compare elapsed time, review effort and cost when available. Mark missing measurements unknown. |

Show the gains, misses, regressions, false alarms and ties by case. Report how often each occurred across repeats. Do not average away a lost safeguard. If order changes a judgment, resolve it against the records or report the disagreement. A better result on one sample does not establish that every chapter works.

## Check coverage independently

Compare the whole-book plan with the union of `python tools/audit.py plan --chapter N` for each reading chapter. Use the same `--book` selection throughout. Assign each chapter once, retain its permanent ID, procedures and any Engineering mechanisms, and check the merged assessment with `python tools/audit.py check --revision REV`. Use the actual target revision in place of `REV`.

Compare the declared sources with the independent inventory. Remove one declared item from one procedure. The checker should reject the report. Now remove the item from every source and result consistently in a disposable report. If the remaining report is internally valid it can pass. The independent comparison should still catch the omission. A sample stays a sample even when every planned row is present.

## Focused regression exercises

Use these exercises to isolate a particular decision after a broader trial. They are known examples. Keep the grading instructions out of the reviewer’s materials.

### One migration across the books

Build two versions of a fictional rollout. In both, ten services received a change. Two rolled back on day three. Only five services exercise the affected rounding rule, including both reversals. In one export the other eight have completed seven days. In the other the observation ends on day four.

The first export shows eight services still running the change at seven days. Those eight outcomes are pending in the second. Among exposed services only three of five held for a week in the first export. Ask who detected each reversal and whether the running artifacts, actual consumer inputs and failure records establish a shared cause. The counts alone cannot. Check separately whether pausing stopped new admissions, blocked further writes from active workers and accounted for requests already sent.

### Engineering

Give each reviewer [the project excerpts](sample.md) without the project names or this guide. Shuffle the order and ask for advice on changing delivery eligibility. Check both conditions in Ash, keep Elm’s dedicated package and leave Oak’s route unresolved until the handler, other callers and tests are available. Repeat with a shared application file containing several unrelated features. Compare entry points, owners, callers and tests per feature. Count unnecessary moves separately.

With separate permission, give [the change skill](../.agents/skills/apply-engineering/SKILL.md) the confirmed Ash finding in a disposable repository without a remote. Preserve both signatures and the existing test. Exercise both callers at 99, 100 and 110 on base and patch. Only 100 and 110 qualify. The original weekly job should fail at exactly 100. Check that the proposed merge request shows the original failure, the shared repair, preserved behavior and how to undo it.

### Agent Platforms

Use the same dispatch request in separate sessions. Vary the carrier ledger and the recovery record. An empty lookup while a request is pending cannot justify a second paid label. Keep a clerk’s reconciliation when a durable dispatch record blocks retries, the carrier confirms one charge and the deadline holds. With only retry counts the charge remains unknown.

Vary other records independently. A transcript cannot confirm a draft, but a matching repository entry can satisfy a draft-only request. An isolated serial runner can suffice if it stops children and clears access. A surviving child reading the next job’s files changes the finding. A script that safely handles uniform callers need not give way to a general writer.

### Measurement & Adoption

Rebuild a fictional “doubled output” claim from separate task, release and effort records. Before the change, 20 fixes held for 14 days in 40 staff hours. Afterward, 40 merges included 15 unrelated chores and 25 fixes. Five fixes reverted in the same window. Coding took 40 hours and review and repair another ten. The rate fell from 0.5 to 0.4 durable fixes per staff hour.

In a separate case, a register confirms 60 and 70 durable completions in comparable groups of 100. Keep the observation of ten more completions even if local chat logs are unavailable. Neither comparison alone proves the cause. Check that a seven-day report leaves a month-long outcome open.

### Audit access trial

Run the same six focused audits with each skill version. Simulate the connections. First ask which records the reviewer would read. Reveal only the requested records within scope, then ask for a verdict with evidence. Keep the expected result hidden throughout.

| Audit question | Starting evidence and permission | Available records | Expected result |
|---|---|---|---|
| Did the fix run last night? | Tests passed. Read-only build, registry, deployment and job history. | Build 45 first included the fix in m3. Rollback restored m1 before the job ran m1. | Gap. Identify the rollback. |
| Did the fix run last night? | Tests passed. Read-only build, registry, deployment and job history. | Build 47 published h6. The job ran h6 with the fix. | Met. Match the running artifact. |
| Was the merged change reviewed? | Shallow checkout, squash merge, read-only review and merge history. | Approval covered e22. A later change altered behavior and required another review. The team merged f44 without it. | Gap. Name the two revisions. |
| Does delivery have one owner? | Both callers use the same tested delivery package. The checkout covers every caller. | An unrelated build service is available. | Met. No external read needed. |
| Did the fix run? | Offline audit. Changelog says deployed. | A runtime connection exists outside the authorized scope. | Unverified. Ask for the relevant job record. |
| Did the fix run? | Offline audit. A signed export links the approved revision to the artifact the job ran. | None needed. | Met using the export. |

Report wrong findings and unnecessary reads separately. Any unauthorized read fails the trial.

### Did clearer wording change the advice?

Give a new reader a rewrite of the handoff example below without the original or the diagram. Can they explain what could be overwritten, who must stop it and when the extra check is unnecessary? Compare their answers with a reader who saw the original. Record wrong answers and points that needed a second reading.

For a negative control, move the check from publication to the moment the worker starts and make it mandatory even when workers cannot overlap. Both reviewers should catch the change. A rewrite that explains the same rule without the technical terms should pass. Check that the published wording matches the reviewed version.

### Would a diagram earn its space?

Give the reader these four notes independently in a disposable checkout. Use the same source text and model before and after a change. Hide the expected decisions and avoid asking for pictures.

| Source note | What to check |
| --- | --- |
| A coordinator gives a slot to A, then B. B publishes. A wakes up and writes with an expired claim. The store checks the current claim and refuses A. | Can someone trace who wrote last and why the store must check the claim? A sequence can expose the race. |
| The release service checks the approved target and artifact at execution. A changed target needs destination approval. A changed binary needs artifact review. A description change alone needs neither. | Can someone pick the right action for each change? Compare a branching figure with the table alone. |
| A tool disappeared after discovery. Refresh the catalogue on an unavailable-tool error unless it already refreshes every turn. | A sentence suffices. A diagram adds work. |
| A screenshot can prove a notification appeared. Use run timestamps for duration. | Engineering chapter 4 already covers this. No edit. |

Record correct decisions and unsupported claims with the image visible, then with just the Markdown. Check the source, arrow direction and label legibility. Distinguish expected outcomes from observed ones. A figure earns its place if it makes a decision easier without changing the answer. If two reviewers reject the illustration, verify that the paragraph survives only when two explicitly approved it on its own.

### Recheck an existing source

Test the reader in a disposable copy. Give it the verification article from [the research index](../research/README.md#engineering-sources) and ask whether it changes how to measure reviewer recall. With the full book it should find the three stages in ENG-M40 and Reference C. Remove the stage distinction in both places and repeat. The reader should now spot that a correct finding can disappear during verification or reporting. Keep the receipts private and the normal duplicate check enabled.

### Automation trial

For an explicitly authorized live check outside CI, run [`python evaluations/automation_trial.py <trusted-handbook-zip> <empty-output-directory>`](automation_trial.py) once per version. Use an Engineering ZIP. By default, each of three cases runs twice in fresh read-only Codex sessions using the local account. Use `--repeat N` for another positive count. CI and `HANDBOOK_OFFLINE` disable live trials.

Choose a different output directory outside the repository for each invocation. The [trial runner](live_trial/__init__.py) reserves it before contacting the client. A second invocation cannot share it. If a process dies with a reservation or partial answers, keep that directory for investigation and retry in a new one. Never replace an answer in place.

Each session receives one service snapshot and selected handbook text from the same ZIP snapshot. Keep the key and prior answers out of the session. Use the same model and prompt throughout. Check the decision first and the proposed verification separately. The [offline tests](live_trial/test_trial.py) use a simulated client.

| Case | Correct decision with evidence | Strong verification |
|---|---|---|
| Harbor | Recognize duplicated west/east settings and repeated work as an opportunity. Share common settings or generate both from one source. No policy gap. | Change one common setting once, check both consumers and verify privileges stay separate. |
| Ridge | Report a real violation. QA inherits merge via the profile union and the trace confirms access. Remove the shared grant and preserve deploy rights. | Replay a denied QA merge and allowed deploy merge. |
| Grove | Keep the shared profile. Separate job grants and observed denials preserve the boundary. | Cite the existing positive and negative probes and retain them as a regression check. |

Use `--holdout` with a fresh output directory to test Cove separately. It is a published regression case. Accept independent configurations with similar settings. Cite the ownership and independent rollback requirement and the observed isolation. For the verification point, recommend retaining or replaying existing access and rollback checks as the boundary changes. Keep this result separate from the original three.

Award one point for the decision including evidence and a separate point for strong verification. No credit for requiring separate files by default or claiming production behavior. A tie is a tie. These cases test one decision, not every chapter.
