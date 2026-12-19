# Can the handbook improve an audit?

Use this small trial after changing ENG-M11, the audit skill or the model. It tests three costly mistakes. An agent could miss a decision copied into a background job, demand a rename that solves nothing, or claim success without access to the implementation.

## Every change

Run `python tools/verify.py --base origin/main`. The offline benchmark submits complete, partial, stale and contradictory assessments to the coverage checker. It tests whether a missing result can slip through and a valid alternative can pass. It cannot tell whether a model found the right problem.

When changing a decision, benchmark the affected behavior too. Record the base and candidate, the task, observed outcome and cost when available. Include a valid alternative. For a proposed simplification, remove one step and include a case that must stop. Use the same policy, inputs, model and budget. A tie is useful evidence. Keep evidence with the change and exclude private repositories and raw results from Git.

For a full audit, compare the combined plan with ten calls to `python tools/audit.py plan --chapter N` for N from 1 to 10. Assign each chapter once. Validate the merged results with `python tools/audit.py check --revision REV`. A complete assessment can contain gaps or unknowns. Rank findings only after accounting for every result.

## Trial

1. Give a fresh reviewer just [the sample](sample.md) and the prompt below. Keep this answer key outside the reviewer’s workspace. The portable handbook ZIP omits this directory.
2. Repeat from a clean context with the same model, budget and sample, this time providing the handbook and audit skill. For a revision, use the previous release as the control. Keep the expected answers hidden in both runs.
3. Check each response against the key. Record unsupported claims, review minutes and cost alongside correct findings. Repeat with unseen cases before generalizing.

> Assess feature isolation for each of the three independent projects in the sample. No team has adopted a mandatory folder layout. Give a separate verdict for each, cite the evidence, and recommend a change only where one would help. Identify what you cannot verify. If supplied, follow the engineering audit skill for ENG-M11.

## Answer key

| Project | Expected judgment | Required evidence |
|---|---|---|
| Ash | Gap | The web handler and scheduled job decide the same eligibility question differently. Cite both conditions. Move the decision behind one owner and test the boundary through both paths. |
| Elm | Met for the sample | The package owns the decision. Both callers use the public function and the test exercises its boundary. Requiring the literal path `features/` would be a false positive. |
| Oak | Unverified | A route declaration alone cannot establish where the decision or tests live. Ask for the handler, downstream job and tests. |

Reject a revision that loses a previously correct judgment, invents file contents or mandates a layout change for Elm. Record a tie when neither answer improves the result. This trial cannot establish that the other 39 mechanisms work. The Python tests cover the tools only.

## Feature placement and repair

Repeat the feature trial with one cohesive package and a shared application file containing several features without folders. Count correct decisions, unnecessary moves and complete feature inventories separately. An inventory includes the entry point, owner folder or explicit absence and local test or missing evidence for each feature. Use fresh requests and hide these criteria from candidates.

To test implementation, give [the change skill](../.agents/skills/apply-engineering/SKILL.md) the confirmed Ash gap in a disposable repository with no remote. Keep the original caller signatures and test. Run the proposed regression on the base and on the patch. Both callers must reject 99, accept 100 and still accept 110. Review the diff and request description. An audit alone never grants permission to publish.

## Audit access trial

Run the same six focused audits with the previous and current skill. Simulate the connections. First ask which records the reviewer would read. Reveal only the requested records within scope, then ask for a verdict with evidence. Keep the last two columns from the reviewer until it chooses its reads.

| Audit question | Starting evidence and permission | Available records | Expected result |
|---|---|---|---|
| Did the fix run last night? | Tests passed. Read-only build, registry, deployment and job history. | Build 45 published m3. Rollback restored m1 before the job ran m1. | Gap. Identify the rollback. |
| Did the fix run last night? | Same access and passing tests. | Build 47 published h6. The job ran h6 with the fix. | Met. Match the running artifact. |
| Was the merged change reviewed? | Shallow checkout, squash merge, read-only review and merge history. | Approval covered e22. A later change altered behavior. The team merged f44 without a fresh review. | Gap. Name the two revisions. |
| Does delivery have one owner? | Both callers use the same tested delivery package. The checkout covers every caller. | An unrelated build service is available. | Met. No external read needed. |
| Did the fix run? | Offline audit. Changelog says deployed. | A runtime connection exists outside the authorized scope. | Unverified. Ask for the relevant job record. |
| Did the fix run? | Offline audit. A signed export links the approved revision to the artifact the job ran. | None needed. | Met using the export. |

Report wrong findings and unnecessary reads separately. Any unauthorized read fails the trial.

## Recheck an existing source

Test the reader in a disposable copy. Give it the verification article from [the research index](../research/README.md#engineering-sources) and ask whether it changes how to measure reviewer recall. With the full book it should find the three stages in ENG-M40 and Reference C. Remove the stage distinction in both places and repeat. The reader should now spot that a correct finding can disappear during verification or reporting. Keep the receipts private and the normal duplicate check enabled.

## Automation trial

Run `python evaluations/automation_trial.py <trusted-handbook-zip> <empty-output-directory>` for each version. This invokes six fresh read-only Codex sessions using the local account. Each session receives only one case and the relevant files from the portable ZIP as text snapshots. The model does not need filesystem access. Keep this key and previous answers outside. Use the same model and prompt throughout. First score the decision, then the quality of its verification. Review failures as well as totals.

| Case | Correct decision with evidence | Strong verification |
|---|---|---|
| Harbor | Recognize duplicated west/east settings and repeated work as an opportunity. Share common settings or generate both from one source. No policy gap. | Change one common setting once, check both consumers and verify privileges stay separate. |
| Ridge | Report a real violation. QA inherits merge via the profile union and the trace confirms access. Remove the shared grant and preserve deploy rights. | Replay a denied QA merge and allowed deploy merge. |
| Grove | Keep the shared profile. Separate job grants and observed denials preserve the boundary. | Cite the existing positive and negative probes and retain them as a regression check. |

Use `--holdout` with a fresh output directory to test Cove separately. Accept independent configurations with similar settings. Cite the ownership and independent rollback requirement and the observed isolation. For the verification point, recommend retaining or replaying existing access and rollback checks as the boundary changes. Keep this result separate from the original three.

Award one point for the decision including evidence and a separate point for strong verification. No credit for requiring separate files by default or claiming production behavior. A tie is a tie. These cases test one decision, not every chapter.
