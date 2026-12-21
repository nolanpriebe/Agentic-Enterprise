# Contributing

## Work on this repository

Run `git config --local core.hooksPath .githooks` once per clone if it has no custom hooks. Run `python tools/verify.py --base origin/main` to check work in progress. The pre-push hook tests the outgoing commit in a temporary directory, so an uncommitted repair cannot hide a broken push. CI runs the same checks on pull requests and pushes to main. The prior revision supplies the ID, layout, coverage and portable CLI checks. The proposed revision also runs its own suite. Live model and video calls are disabled during verification. GitHub branch protection is a separate repository setting.

Use [review-handbook](.agents/skills/review-handbook/SKILL.md) for the judgment calls a script cannot make. Before adding a handbook, show a decision the existing books cannot answer. Give it a directory under `handbooks/`, its own VERSION, change notes, entry point and audit skill. Register the book and its ID prefix in `tools/publication/`. Check its routing, permanent IDs and standalone ZIP with an example that should pass and one that should fail.

## Benchmark the change

Every verification runs the [offline coverage benchmark](evaluations/benchmark.py). A missed fault or rejected valid example fails the build. Keep the cases independent of model access. For a change to any handbook decision, also compare the old and new guidance on the affected task using the [evaluation instructions](evaluations/README.md). Include a failure and a valid alternative. Report any tie, regression or untested claim with the change.

## Bring in a source

Submit a public link with `python tools/intake.py "URL"` or run `python tools/intake.py --watch` for folder drops. To revisit the indexed sources, preview them with `python tools/intake.py --replay --plan`, then omit `--plan` to run. [Intake](research/README.md#local-inbox) applies approved edits to this checkout. Commits and pushes stay separate.

## Change a handbook

Each handbook owns its own `VERSION` and `CHANGES.md`. The Markdown is authoritative. The JSON and ZIP are generated on demand. Run `python tools/handbook.py check` for all books. To test a single book, run `python tools/handbook.py pack --book agent-platforms` and then `python tools/audit.py plan --book agent-platforms` in the unpacked ZIP.

Choose one home for each decision. Engineering owns the change and its verification. Agent Platforms owns the conditions under which runs can act. Measurement & Adoption owns the claim someone can make from the results. Record each source once in [research](research/README.md), with all the decisions it informs. Keep each handbook usable without its siblings.

- **Patch** for a clarification that leaves the assessment unchanged. **Minor** for a new audit capability. Group edits into releases. **Major** when an existing assessment would need a different interpretation.
- Use an independent tag such as `engineering/v0.1.0` for a published release. Cite the version and revision in each assessment. A new commit to research alone does not release a handbook.
- Keep a permanent ID when the intended result stays the same. For a different result, issue a new ID, preserve the old anchor and record the replacement. Never recycle retired numbers.
- Before adopting a change, [check the source and counterexamples](research/README.md#review-a-link). If a simpler procedure performs as well, remove the unnecessary steps.

## When does a diagram help?

Use a figure when a reader needs to follow a handoff or compare paths that lead to different actions. If a sentence or table answers the question as quickly, keep it. A source that includes a diagram may still need only a sentence.

Intake can illustrate a short sequence or a branching decision. The paragraph should point out what changes the result. For example, a late write from the original worker can overwrite a newer release after a handoff. Check that the figure shows who sent each write, in what order and which one the service refused.

Follow the [enforcement example](handbooks/engineering/01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most). Separate these blocks with blank lines.

1. A self-contained SVG from `figures/` with short alt text stating the main point.
2. `<sub>Source · linked source name · scope</sub>` linking the exact section or original evidence.
3. A Markdown table conveying the same values, relationships and stop conditions.

Before publishing, check each rendered figure for readability at reading width on light and dark backgrounds. Verify labels and arrows against the table.
