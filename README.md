# Agentic Enterprise

How do you know when an agent can take on more work? Start with a task that went wrong. Change the environment so the next attempt can detect the same failure. Measure what happens when you take the extra scaffolding away.

[Read the engineering handbook](handbooks/engineering/00%20Start%20here.md) · [Browse 40 mechanisms](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) · [Trace the research](research/README.md)

## Try one question

**Could someone change a feature without hunting through unrelated folders?** Start at a route or command and follow it to the code that makes the decision. Check who owns the state, how callers reach it and where tests exercise it. A folder named `features/` can hide scattered rules. An ordinary language package can isolate the feature well. [ENG-M11](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m11) gives a concrete layout and a way to test it.

Give an agent access to this checkout and the target repository. Try this prompt.

> Follow .agents/skills/audit-engineering/SKILL.md. Audit ENG-M11 in the checkout I specify. Start from product actions. Show one verified problem or explain why the existing design works. Cite paths, name missing evidence and propose the smallest useful change. Leave the repository untouched.

For a broader review, ask for all catalogue IDs and all ten chapter topics. [The audit skill](.agents/skills/audit-engineering/SKILL.md) keeps local requirements separate from recommendations. No service, model subscription or particular number of agents is built into the method.

## Keep it small

Engineering is the first handbook. It covers codebases and the parts of an agent's working environment that change engineering outcomes. For now, chapters 8–10 cover harnesses. Split a subject out only when it has a distinct user, independent evidence and a release cycle of its own.

A project chooses which conventions to adopt. Preserve the problem, the intended result and how to check it. Keep model rankings, tool recipes and exploratory claims out of the permanent rules. For observability, start with a question a team needs answered, such as which build an agent actually verified.

## Work on this repository

Run `git config --local core.hooksPath .githooks` once per clone if it has no custom hooks. Run `python tools/verify.py --base origin/main` to check work in progress. The pre-push hook tests the outgoing commit in a temporary directory, so an uncommitted repair cannot hide a broken push. CI runs the same checks on pull requests and pushes to main. GitHub branch protection is a separate repository setting.

Use [review-handbook](.agents/skills/review-handbook/SKILL.md) for the judgment calls a script cannot make. When adding another handbook, give it a directory under `handbooks/`, its own VERSION, change notes and an entry point. Verification discovers its local links and version. Add a domain check only when a real failure warrants it.

## Bring in a source

Run `python tools/intake.py --watch` locally. Drop a public HTTPS link into `research/inbox/` as an Internet shortcut or a line in a text or Markdown file. See [how intake works](research/README.md#local-inbox) before enabling model calls. When two reviewers agree, the watcher writes the exact paragraph to this checkout and validates the handbook. It leaves Git commits and pushes separate.

## Use the tools

Run from this checkout with Python 3.10 or newer. No third-party packages are required.

| Command | Result |
|---|---|
| `python tools/handbook.py check` | Validate IDs, index entries, local links and diagram text. |
| `python tools/handbook.py catalog` | Export the version, ten chapter audits and mechanism catalogue as JSON. |
| `python tools/handbook.py source "URL"` | Check the research index for known links without fetching or saving anything. |
| `python tools/handbook.py pack` | Build a portable ZIP under `dist/`. Unpack it in a separate folder to preserve relative links. |
| `python -m unittest discover -s evaluations` | Exercise the repository tooling. Use the [behavioral trial](evaluations/README.md) to evaluate an agent. |

## Change a handbook

Each handbook owns its [version](handbooks/engineering/VERSION) and [change notes](handbooks/engineering/CHANGES.md). The Markdown is authoritative. The JSON and ZIP are generated on demand.

- **Patch** for a clarification that leaves the assessment unchanged. **Minor** for a new audit capability. Group edits into releases. **Major** when an existing assessment would need a different interpretation.
- Use an independent tag such as `engineering/v0.1.0` for a published release. Cite the version and revision in each assessment. A new commit to research alone does not release a handbook.
- Keep a permanent ID when the intended result stays the same. For a different result, issue a new ID, preserve the old anchor and record the replacement. Never recycle retired numbers.
- Before adopting a change, [check the source and counterexamples](research/README.md#review-a-link). If a simpler procedure performs as well, remove the unnecessary steps.
