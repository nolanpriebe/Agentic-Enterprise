# Contributing

## Work on this repository

Run `git config --local core.hooksPath .githooks` once per clone if it has no custom hooks. Run `python tools/verify.py --base origin/main` to check work in progress against main. Substitute the trusted base revision when targeting another branch. The pre-push hook tests the outgoing commit in a temporary directory, so an uncommitted repair cannot hide a broken push. CI runs the same checks on pull requests and pushes to main. The prior revision supplies the ID, layout, coverage and portable CLI checks. The proposed revision also runs its own suite. Live model and video calls are disabled during verification. GitHub branch protection is a separate repository setting.

Use [review-handbook](.agents/skills/review-handbook/SKILL.md) once on the diff for the judgment calls a script cannot make. Before adding a handbook, show a decision the existing books cannot answer. Give it a directory under `handbooks/`, its own VERSION, change notes, entry point and audit skill. Register the book and its ID prefix in `tools/publication/`. Check its routing, permanent IDs and standalone ZIP with an example that should pass and one that should fail.

## Benchmark the change

The [offline benchmark](evaluations/benchmark.py) runs during verification. It feeds prepared assessments to the checker. Missing a seeded reporting fault or rejecting a valid report fails the build. A checker can reconcile every declared item while the reviewer misses an entire workload.

When a decision changes, [compare the old and new guidance](evaluations/README.md) on the same task. Include a failure and a working alternative. Hide the answer and look for missed paths, invented findings and unnecessary changes. Report ties, regressions and untested claims with the change. Keep private inputs, raw answers and generated reports out of Git. Keep live trials out of CI.

## Bring in a source

Submit a public link with `python tools/intake.py "URL"` or run `python tools/intake.py --watch` for folder drops. To revisit the indexed sources, preview them with `python tools/intake.py --replay --plan`, then omit `--plan` to run. [Intake](research/README.md#local-inbox) applies approved edits to this checkout. Commits and pushes stay separate.

## Change a handbook

Each row in the Start here chapter table links to the chapter, one useful implementation section and its audit. Pick a section that shows a real choice or a worked example. The offline `python tools/audit.py guide` reads these links. Use a permanent ID such as `CH-07` to follow a recommendation when the reading order changes.

Each handbook owns its own `VERSION` and `CHANGES.md`. The Markdown is authoritative. The JSON and ZIP are generated on demand. Run `python tools/handbook.py check` for all books. To test a single book, run `python tools/handbook.py pack --book agent-platforms` and then `python tools/audit.py plan --book agent-platforms` in the unpacked ZIP.

Choose one home for each decision. Engineering owns the change and its verification. Agent Platforms owns the conditions under which runs can act. Measurement & Adoption owns the claim someone can make from the results. Record each source once in [research](research/README.md), with all the decisions it informs. Keep each handbook usable without its siblings.

- **Patch** for a clarification that leaves the assessment unchanged. **Minor** for a new audit capability. Group edits into releases. **Major** when an existing assessment would need a different interpretation.
- Use an independent tag such as `engineering/v0.1.0` for a published release. Cite the version and revision in each assessment. A new commit to research alone does not release a handbook.
- Keep a permanent ID when the intended result stays the same. For a different result, issue a new ID, preserve the old anchor and record the replacement. Never recycle retired numbers.
- Before adopting a change, [check the source and counterexamples](research/README.md#review-a-link). If a simpler procedure performs as well, remove the unnecessary steps.

## Write a chapter audit

Teach the decision in the chapter. Give one observable result in a single `**Capability.**` paragraph immediately before `## Audit`, separated by blank lines. The plan reads that result from the chapter. A reader should be able to propose the next useful change even when no failure has occurred.

Preserve the chapter anchor. Give **Scope.**, **Inventory.**, **Gaps.** and **Coverage.** one paragraph each. Bound the work, explain how to reconcile independent records, identify what blocks a conclusion and specify the evidence needed for each item. Cover missing access and a project that has yet to run.

Write at least two independently testable procedures. Use the permanent chapter ID and a letter in each heading, for example `### CH-07.A Trace the callers` in Engineering reading chapter 3. Follow each heading with four paragraphs in this order.

| Field | What the auditor needs |
| --- | --- |
| **Trace.** | Where to look and which records to join |
| **Flag.** | What would demonstrate a fault and what remains uncertain |
| **Keep.** | A working alternative that meets the same need |
| **Fix.** | The smallest change and how to show it rejects the failure while preserving allowed behavior |

Keep each labeled paragraph on a single source line with a blank line between paragraphs. Place any additional teaching material before the audit. Append new letters in sequence. Preserve existing procedure identities across edits. Keep the Engineering catalogue mechanisms distinct from the chapter procedures.

## Check the published audit

Run `python tools/audit.py plan` in the unpacked Engineering ZIP. For another book, use its ZIP and supply its `--book` value on both audit commands. For a focused check use the same `--chapter` reading numbers on both. A whole-book assessment includes every parent, procedure and indexed mechanism in the plan, even when the reader requests a short summary.

Use the matching audit skill to prepare a report from a read-only target. Record the handbook version and the target revision or dated export. Compare the chapter's `sources` with an independent inventory. Resolve aliases and preserve items missing from the first list. Each procedure accounts for the union exactly once. Group items only when the same evidence supports the same result. Use `complete`, `sample` or `partial` to describe inventory coverage. Preserve known but unexamined items as `unverified`. A procedure with a confirmed fault and an open question reports a `gap` and retains both results. A sample cannot establish a whole chapter as `met`.

Run `python tools/audit.py check --revision REV` with the assessment on standard input. Replace `REV` with the target identifier. Verify that removing a procedure or a declared item from its results fails, and that a valid grouped result passes. Then inspect the actual records. The checker cannot discover a missing source, establish that a cited test ran or decide whether an exclusion is justified.

## When does a diagram help?

Use a figure when a reader needs to follow a handoff or compare paths that lead to different actions. If a sentence or table answers the question as quickly, keep it. A source that includes a diagram may still need only a sentence.

Intake can illustrate a short sequence or a branching decision. The paragraph should point out what changes the result. For example, a late write from the original worker can overwrite a newer release after a handoff. Check that the figure shows who sent each write, in what order and which one the service refused.

For the relationship between image and table, see the [enforcement example](handbooks/engineering/01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most). Separate these blocks with blank lines.

1. A self-contained SVG or PNG from `figures/` with short alt text stating the main point.
2. `<sub>Source · linked source name · scope</sub>` linking the exact section or original evidence.
3. A Markdown table conveying the same values, relationships and stop conditions.

Before publishing, check each rendered figure for readability at reading width on light and dark backgrounds. Verify labels and arrows against the table.
