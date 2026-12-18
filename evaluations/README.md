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
