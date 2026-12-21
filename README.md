# Agentic Enterprise

Three handbooks for teams deciding what to delegate to agents, how to run it safely and whether to expand.

Open an existing ticket for a failed data import. Follow its links to the proposed fix, each run, the receiving team’s confirmation and any later correction. Use that ticket ID across all three books.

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

## Ask for a full audit

Choose a trusted skill above. Specify the target revision or dated export. Include authorized release and outcome records for claims about delivery.

```text
Follow [path to SKILL.md] for a full read-only audit of [target].
Use only [authorized sources]. We need to decide [decision].
Cover every chapter, procedure and catalogue entry in the plan.
Reconcile independent sources. Show what you inspected, what you sampled
and what remains unknown. Explain exclusions and cite the evidence.
Prioritize confirmed problems. For each, propose the smallest change,
how to prove it works and what to preserve. Include the coverage details.
```

Run each relevant skill separately and connect findings by request ID. Authorize [implementation](.agents/skills/apply-engineering/SKILL.md) separately.

## Work offline

Use Python 3.10 or later. Commands default to Engineering. Append `--book agent-platforms` or `--book measurement-adoption` to each command for another book.

From this repository’s root, `python tools/handbook.py pack` builds a ZIP in `dist/`. Use `python tools/handbook.py catalog` here for a JSON export. Unpack the ZIP separately from the target and run these commands from the unpacked root.

- `python tools/audit.py plan` lists checks without inspecting the target.
- `python tools/audit.py check --revision REV` reads the skill’s assessment JSON from standard input. Replace `REV` with the target identifier. The checker reconciles reported coverage. Verify the inventory and evidence separately.

For a focused audit, add the same chapter to both audit commands, for example `--chapter 2`. See the [research index](research/README.md) for sources.
