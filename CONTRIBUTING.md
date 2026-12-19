# Contributing

## Work on this repository

Run `git config --local core.hooksPath .githooks` once per clone if it has no custom hooks. Run `python tools/verify.py --base origin/main` to check work in progress. The pre-push hook tests the outgoing commit in a temporary directory, so an uncommitted repair cannot hide a broken push. CI runs the same checks on pull requests and pushes to main. The prior revision supplies the ID, layout, coverage and portable CLI checks. The proposed revision also runs its own suite. Live model and video calls are disabled during verification. GitHub branch protection is a separate repository setting.

Use [review-handbook](.agents/skills/review-handbook/SKILL.md) for the judgment calls a script cannot make. When adding another handbook, give it a directory under `handbooks/`, its own VERSION, change notes and an entry point. Verification discovers its local links and version. Add a domain check only when a real failure warrants it.

## Benchmark the change

Every verification runs the [offline coverage benchmark](evaluations/benchmark.py). A missed fault or rejected valid example fails the build. Keep the cases independent of model access. For a change to engineering advice, also compare the old and new guidance on the affected task using the [evaluation instructions](evaluations/README.md). Include a failure and a valid alternative. Report any tie, regression or untested claim with the change.

## Bring in a source

Run `python tools/intake.py --watch` locally. Drop a public HTTPS link into `research/inbox/` as an Internet shortcut or a line in a text or Markdown file. See [how intake works](research/README.md#local-inbox) before enabling model calls. When two reviewers agree, the watcher writes the reviewed set of related edits to this checkout and validates the handbook. It leaves Git commits and pushes separate.

## Change a handbook

Each handbook owns its [version](handbooks/engineering/VERSION) and [change notes](handbooks/engineering/CHANGES.md). The Markdown is authoritative. The JSON and ZIP are generated on demand.

- **Patch** for a clarification that leaves the assessment unchanged. **Minor** for a new audit capability. Group edits into releases. **Major** when an existing assessment would need a different interpretation.
- Use an independent tag such as `engineering/v0.1.0` for a published release. Cite the version and revision in each assessment. A new commit to research alone does not release a handbook.
- Keep a permanent ID when the intended result stays the same. For a different result, issue a new ID, preserve the old anchor and record the replacement. Never recycle retired numbers.
- Before adopting a change, [check the source and counterexamples](research/README.md#review-a-link). If a simpler procedure performs as well, remove the unnecessary steps.
