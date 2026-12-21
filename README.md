# Agentic Enterprise

Three handbooks for teams moving from individual coding sessions to shared, measurable engineering work.

## Audit a repository

Give your agent a trusted checkout of this project or the extracted combined ZIP. Replace both paths in this prompt.

```text
Follow <handbook-root>/.agents/skills/audit-enterprise/SKILL.md.
Audit <repository> at HEAD using tracked files and local Git history. Keep it read-only.
```

You get **one transformation roadmap** across all three books. It maps the features agents can change independently, where the work will run and how to measure the results. It tells you what to keep, what to change first and when to delegate more.

For example, if file uploads and nightly imports validate the same data twice, give both callers one validation function. Keep their existing tests. Have CI check drafts from either route and link each attempt to the original ticket. Before moving work off laptops, measure where it waits. More workers won't clear a review backlog.

For stronger conclusions, include authorized records of assignment, CI, review, deployment, acceptance and corrections. A checkout can show how a job is configured. It rarely shows what happened after delivery. Authorize [implementation](.agents/skills/apply-engineering/SKILL.md) separately.

## Choose a narrower question

| Decision | Handbook | Read-only audit |
| --- | --- | --- |
| Can another engineer reproduce the failure and show that the receiver now reads the right values? | [Engineering](handbooks/engineering/00%20Start%20here.md) | [Audit the codebase](.agents/skills/audit-engineering/SKILL.md) |
| Where did each attempt run? Who could stop it? Who could approve a release? | [Agent Platforms](handbooks/agent-platforms/00%20Start%20here.md) | [Audit execution](.agents/skills/audit-agent-platforms/SKILL.md) |
| Across similar tickets, did imports recover sooner? What did review and repair cost? | [Measurement & Adoption](handbooks/measurement-adoption/00%20Start%20here.md) | [Audit the claim](.agents/skills/audit-measurement-adoption/SKILL.md) |

## Try one change

**Existing repository.** Trace each caller through the [code that owns the rule](.github/eng-m11.svg) to the consumer. Where must someone still correct repeated mistakes?

**New repository.** Define the first user action, one working example and one that must fail. Decide what enforces the rule and what the first run must show.

<details>
<summary>What can stop a bad change?</summary>

<a href="handbooks/engineering/01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/enforcement-dark.svg">
    <img src="handbooks/engineering/figures/enforcement.png" alt="Removing direct access can enforce a settings rule. Types and value tests can miss where the value came from. Required checks and human approval can block a merge.">
  </picture>
</a>

<sub>Source · [Engineering 1, enforcement levels](handbooks/engineering/01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most) · The handbook distinguishes structure from types in Lauren Tan’s codebase layer.</sub>

A test can confirm the right timeout even when the code bypasses settings. The host can require approval, but a reviewer can miss that shortcut. Check enforcement on each path. Decide separately who starts, verifies and approves the work.

</details>

Use a lookup for known import errors. For ambiguous cases, let a supervised agent propose a fix. Leave release decisions with the service’s authorized approver. If work must continue when the laptop closes, try an existing runner with draft-only access. Confirm the operator can stop it. Retire the agent step when the lookup handles those cases just as well.

## Work offline

Use Python 3.10 or later. Run `python tools/handbook.py pack --book all` in the source checkout to build `dist/agentic-enterprise.zip`. Extract the trusted copy separately from the target.

For a single book, use `python tools/handbook.py pack` or `python tools/handbook.py catalog` for JSON. These tools and the evidence commands below default to Engineering. Append `--book agent-platforms` or `--book measurement-adoption` for another book.

- `python tools/audit.py plan` lists chapter capabilities and checks without inspecting the target.
- `python tools/audit.py check --revision REV` reads the skill’s assessment JSON from standard input. Replace `REV` with the target identifier. The checker reconciles reported coverage. Verify the inventory and evidence separately.

For a focused audit, add the same chapter to both audit commands, for example `--chapter 2`. See the [research index](research/README.md) for sources.
