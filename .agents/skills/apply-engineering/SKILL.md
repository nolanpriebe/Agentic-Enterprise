---
name: apply-engineering
description: "Implement confirmed engineering audit findings when the user requests fixes, patches, pull requests or merge requests. Skip read-only audits and unresolved findings."
---

# Turn confirmed gaps into reviewable changes

1. Match each authorized finding to the current target revision. Recheck drift, preserve local changes and read the project's branch, ownership and review rules. Drop findings already fixed. Investigate unknowns before proposing edits. Report any blocked work separately.
2. Group changes that fix the same cause and can roll back together. Split different owners, risk levels and recovery paths. Follow local policy on request size and protected files. One chapter does not imply one pull request.
3. Reproduce the fault on the base and identify a working case to preserve. Record expected results before editing. Make the smallest intervention within scope. For feature placement, keep both callers working through a single owner. Avoid renaming an already valid package.
4. Rerun the same checks and the project's required suite on the proposed revision. Record before and after observations, affected checks, remaining risks and how to undo the change. Inspect the actual diff. Recheck findings on that revision and distinguish tested behavior from unverified effects.
5. Prepare a local patch and review summary by default. When authorized to publish, check for an existing request on the branch, then update it or open the requested PR or MR. Verify the remote head. Leave merge and deployment to the authorized process. A required independent approver cannot be the author.

Report each change once with its evidence and status. Never mark an item resolved from a proposed patch alone. Follow [Chapter 7](../../../handbooks/engineering/07%20Delegating%20engineering%20work.md#how-do-you-turn-an-audit-into-changes) for splitting related findings.
