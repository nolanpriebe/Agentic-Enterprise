# Agentic Enterprise

An engineering handbook for teams that hand work to agents.

Start with a task that went wrong. What would catch the same mistake next time?

<a href="handbooks/engineering/01%20Principles.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/enforcement-dark.svg">
    <img src="handbooks/engineering/figures/enforcement.png" alt="Chapter 1. Structure, types and static checks can block violations automatically. Tests catch only the cases they cover. Written rules and human review depend on judgment.">
  </picture>
</a>

[Read the engineering handbook](handbooks/engineering/00%20Start%20here.md) · [Browse 40 mechanisms](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) · [Trace the research](research/README.md)

## How many places would you edit to change one rule?

Follow a route or command to the code that makes the decision ([ENG-M11](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m11)).

[![One repository splits the rule across features, web and jobs. In the other, the orders package owns it.](.github/eng-m11.svg)](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m11)

## Ask an agent

Replace `<handbook>` and `<target>` with absolute paths to the handbook root and the repository under review. To audit this checkout, use its root for both.

```text
Follow <handbook>/.agents/skills/audit-engineering/SKILL.md.
Audit only ENG-M11 in <target>. Keep both folders read-only.
For each feature, cite its entry points, owning folder (if any) and tests.
Trace the callers. Do any repeat or bypass the rule?
Report what works, any gaps and what you couldn't verify.
```

For a full review, ask the [audit skill](.agents/skills/audit-engineering/SKILL.md) to cover all ten chapters and every [catalogue entry](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#index). Authorize fixes separately with [apply-engineering](.agents/skills/apply-engineering/SKILL.md).

## Use the handbook offline

Run from the handbook root with Python 3.10 or newer. No third-party packages are required.

| Command | Result |
|---|---|
| `python tools/audit.py plan` | List audit questions. Add `--chapter 2` for structure. |
| `python tools/handbook.py catalog` | Export chapter audits and mechanisms as JSON. |
| `python tools/handbook.py pack` | Build a ZIP in `dist/`. Unpack it separately from the target. |
