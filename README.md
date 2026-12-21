# Agentic Enterprise

Three handbooks for teams deciding what to delegate to agents and how to tell whether it worked.

Follow one library migration from a single service to a planned rollout across 100. Engineering covers the change and its verification. Agent Platforms covers execution and control. Measurement & Adoption shows how to decide whether to expand.

<a href="handbooks/engineering/01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/enforcement-dark.svg">
    <img src="handbooks/engineering/figures/enforcement.png" alt="L1 structure, L2 types and L3 static checks can block violations automatically. L4 tests cover only the cases they run. L5 instructions and L6 human review rely on judgment.">
  </picture>
</a>

<sub>Source · [Engineering 1, enforcement levels](handbooks/engineering/01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most) · Original handbook synthesis. L1–L3 block violations only on paths they cover.</sub>

[Engineering](handbooks/engineering/00%20Start%20here.md) · [Agent Platforms](handbooks/agent-platforms/00%20Start%20here.md) · [Measurement & Adoption](handbooks/measurement-adoption/00%20Start%20here.md) · [Research](research/README.md)

## Which handbook do I need?

An agent issues a refund, gets no reply and tries again. The dashboard shows two successes.

| Question | Handbook | Read-only audit |
|---|---|---|
| Do the website and the nightly job apply the same refund rule? | [Engineering](handbooks/engineering/00%20Start%20here.md) | [Audit the codebase](.agents/skills/audit-engineering/SKILL.md) |
| Could the retry repeat a side effect or inherit another run’s permissions? | [Agent Platforms](handbooks/agent-platforms/00%20Start%20here.md) | [Audit execution](.agents/skills/audit-agent-platforms/SKILL.md) |
| Did customers get refunds sooner? What did both attempts cost? | [Measurement & Adoption](handbooks/measurement-adoption/00%20Start%20here.md) | [Audit the claim](.agents/skills/audit-measurement-adoption/SKILL.md) |

## How many places would you edit to change one rule?

Follow a route or command to the code that makes the decision.

[![Following the same rule leads to three folders on the left (features, web and jobs) and one on the right (orders).](.github/eng-m11.svg)](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m11)

<sub>Source · [ENG-M11, feature ownership](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m11) · The folder names are examples. Trace who owns the rule.</sub>

## Ask an agent to check feature ownership

Replace `<handbook>` and `<target>` with absolute paths to the handbook root and the repository under review. To audit this checkout, use its root for both.

```text
Follow <handbook>/.agents/skills/audit-engineering/SKILL.md.
Audit only ENG-M11 in <target>. Keep both folders read-only.
For each feature, cite its entry points, owning folder (if any) and tests.
Trace the callers. Do any repeat or bypass the rule?
Report what works, any gaps and what you couldn't verify.
```

For a full review, ask the [audit skill](.agents/skills/audit-engineering/SKILL.md) to cover all ten chapters and every [catalogue entry](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#index). Authorize fixes separately with [apply-engineering](.agents/skills/apply-engineering/SKILL.md).

## Use one handbook offline

Run from the repository root with Python 3.10 or newer. These commands default to Engineering. Append `--book agent-platforms` or `--book measurement-adoption` to select another handbook.

| Command | Result |
|---|---|
| `python tools/audit.py plan` | List audit questions. Add `--chapter 2` for structure. |
| `python tools/handbook.py catalog` | Export the selected guidance as JSON. |
| `python tools/handbook.py pack` | Build a ZIP in `dist/`. Unpack it separately from the target. |
