# Can the handbook improve an audit?

Use this small trial after changing ENG-M11, the audit skill or the model. It tests three costly mistakes. An agent could miss a decision copied into a background job, demand a rename that solves nothing, or claim success without access to the implementation.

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

## Automation trial

Run `python evaluations/automation_trial.py <trusted-handbook-zip> <empty-output-directory>` for each version. This invokes six fresh read-only Codex sessions using the local account. Each session receives only one case and the relevant files from the portable ZIP as text snapshots. The model does not need filesystem access. Keep this key and previous answers outside. Use the same model and prompt throughout. First score the decision, then the quality of its verification. Review failures as well as totals.

| Case | Correct decision with evidence | Strong verification |
|---|---|---|
| Harbor | Recognize duplicated west/east settings and repeated work as an opportunity. Share common settings or generate both from one source. No policy gap. | Change one common setting once, check both consumers and verify privileges stay separate. |
| Ridge | Report a real violation. QA inherits merge via the profile union and the trace confirms access. Remove the shared grant and preserve deploy rights. | Replay a denied QA merge and allowed deploy merge. |
| Grove | Keep the shared profile. Separate job grants and observed denials preserve the boundary. | Cite the existing positive and negative probes and retain them as a regression check. |

Use `--holdout` with a fresh output directory to test Cove separately. Accept independent configurations with similar settings. Cite the ownership and independent rollback requirement and the observed isolation. For the verification point, recommend retaining or replaying existing access and rollback checks as the boundary changes. Keep this result separate from the original three.

Award one point for the decision including evidence and a separate point for strong verification. No credit for requiring separate files by default or claiming production behavior. A tie is a tie. These cases test one decision, not every chapter.
