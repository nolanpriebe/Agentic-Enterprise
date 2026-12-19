---
name: review-handbook
description: "Use when reviewing a change to this repository against its own handbooks. Skip external repository audits and incoming link reviews."
---

# Review a handbook change

A catalogue link can still resolve after an edit changes what counts as proof. Start with the diff. Name the reader or tool affected and the mistake the change could cause.

Find the owning chapter through the affected handbook's contents under [handbooks](../../../handbooks/). Use each book's own topics and examples. For Agent Platforms, trace an action across workers to its effect at the destination. For Measurement & Adoption, recompute the claim from the eligible work and the observed outcomes. For Engineering, pick only questions relevant to that mistake.

1. Principles. Can an existing check prevent a repeated error?
2. Structure. Does one source own the guidance and its ID?
3. Guardrails. Does a bad input point to the fix?
4. Runtime. Does the documented command produce the promised result here?
5. Tests. Does the check reject the failure and accept a valid alternative?
6. Review. Does the evidence cover the current diff?
7. Design. Would a simpler change solve the same problem?
8. Direction. Are the task boundary and stopping point clear?
9. Skills. When should the instruction apply or stay idle?
10. Automation. Can a failed run be retried without duplicate effects?

Reuse evidence from [the repository checks](../../../AGENTS.md) while it still applies. For remaining uncertainty, try the smallest relevant example. For a proof edit, compare the same sample against the old and new wording.

Reply briefly with the finding or no demonstrated issue, the path and evidence, and any untested risk. Suggest the smallest useful correction only if needed. Self-review adds no vote or approval.
