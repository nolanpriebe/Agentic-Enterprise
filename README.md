# Agentic Enterprise

An engineering handbook for teams that hand work to agents.

How do you know when an agent can take on more work? Start with a task that went wrong. Change the environment so the next attempt can detect the same failure. Measure what happens when you take the extra scaffolding away.

<a href="handbooks/engineering/01%20Principles.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/enforcement-dark.svg">
    <img src="handbooks/engineering/figures/enforcement.png" alt="Chapter 1. Structure, types and static checks can block violations automatically. Tests catch only the cases they cover. Written rules and human review depend on judgment.">
  </picture>
</a>

[Read the engineering handbook](handbooks/engineering/00%20Start%20here.md) · [Browse 40 mechanisms](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) · [Trace the research](research/README.md)

## Try one question

**Could someone change a feature without hunting through unrelated folders?** Start at a route or command and follow it to the code that makes the decision. Check who owns the state, how callers reach it and where tests exercise it. A folder named `features/` can hide scattered rules. An ordinary language package can isolate the feature well. [ENG-M11](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m11) gives a concrete layout and a way to test it.

[![The same feature in two repositories. On the left the rule lives in three folders and the trace winds past all of them. On the right one package holds it.](.github/eng-m11.svg)](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#eng-m11)

Give an agent access to this checkout and the target repository. Try this prompt.

```text
Follow .agents/skills/audit-engineering/SKILL.md.
Audit ENG-M11 in the checkout I specify. Start from product actions.
Show one verified problem or explain why the existing design works.
Cite paths, name missing evidence and propose the smallest useful change.
Leave the repository untouched.
```

For a broader review, ask for all catalogue IDs and all ten chapter topics. [The audit skill](.agents/skills/audit-engineering/SKILL.md) keeps the target read-only and separates local requirements from recommendations. To authorize changes, give [apply-engineering](.agents/skills/apply-engineering/SKILL.md) a separate request naming the findings to fix.

## Keep it small

Pick one recurring mistake. Read the chapter that covers it and try the audit check at the end. Each [catalogue entry](handbooks/engineering/11%20Reference%20A%20-%20Mechanism%20catalogue.md#index) gives you a question to ask, the purpose of the check and a way to test it.

A project chooses which conventions to adopt. Preserve the problem, the intended result and how to check it. For observability, start with a question a team needs answered, such as which build an agent actually verified.

## Use the handbook offline

Run from this checkout with Python 3.10 or newer. No third-party packages are required.

| Command | Result |
|---|---|
| `python tools/audit.py plan` | List every audit question. Add `--chapter 2` for structure alone. |
| `python tools/handbook.py catalog` | Export the version, ten chapter audits and mechanism catalogue as JSON. |
| `python tools/handbook.py pack` | Build a portable ZIP under `dist/`. Unpack it in a separate folder to preserve relative links. |
