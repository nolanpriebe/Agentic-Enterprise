# Agentic Enterprise

Three handbooks for teams moving from individual coding sessions to shared, measurable engineering work.

## Audit a repository

Give your agent a trusted checkout of this project or the extracted combined ZIP. Replace both paths in this prompt.

```text
Follow <handbook-root>/.agents/skills/audit-enterprise/SKILL.md.
Audit <repository> at HEAD using tracked files and local Git history. Keep it read-only.
```

You get **one transformation roadmap** across all three books. It shows what agents can take on today, which capabilities would help at your scale, what already works and what to change first. Each recommendation points to an example you can adapt. If the evidence leaves a choice open, the roadmap explains what would change the decision.

For stronger conclusions, include authorized records of assignment, CI, review, deployment, acceptance and corrections. A checkout can show how a job is configured. It rarely shows what happened after delivery. Authorize [implementation](.agents/skills/apply-engineering/SKILL.md) separately.

## Explore a recommendation

An engineer drafts a patch locally and a hosted worker checks it. Two jobs ran. How much work did the team accept? [See how to connect the records](handbooks/agent-platforms/08%20Observability%20and%20operational%20control.md#a-shared-view-of-agent-work) so operators can find work waiting for review and team leads can count the accepted result once.

Ask the agent to expand any recommendation in place.

```text
Walk me through PLT-09 here. Show where to make the first change,
what we can reuse, when a different approach would fit and how to test it.
```

To browse without an agent, run `python tools/audit.py guide` in the handbook folder. Add an ID like `PLT-09` for the chapter example or `ENG-M11` for a specific practice. Links are relative to that folder.

## Choose a narrower question

| Decision | Handbook | Read-only audit |
| --- | --- | --- |
| Which features can agents change independently? What verifies the result? | [Engineering](handbooks/engineering/00%20Start%20here.md) | [Audit the codebase](.agents/skills/audit-engineering/SKILL.md) |
| Which work belongs on shared runners? Who can see, approve and stop it? | [Agent Platforms](handbooks/agent-platforms/00%20Start%20here.md) | [Audit execution](.agents/skills/audit-agent-platforms/SKILL.md) |
| Are teams completing more comparable work at an acceptable cost and quality? | [Measurement & Adoption](handbooks/measurement-adoption/00%20Start%20here.md) | [Audit the claim](.agents/skills/audit-measurement-adoption/SKILL.md) |

## Try one change

**Existing repository.** Pick a feature with several callers. Can each one use the same public interface to reach the code that owns the rule?

<details>
<summary>Which billing callers share an encoder?</summary>

![Keep the invoice encoder. Give refunds and statements their own shared encoder per format.](.github/eng-m11.svg)

<sub>Source · [Engineering, example roadmap for a billing service](handbooks/engineering/00%20Start%20here.md#example-roadmap-for-a-billing-service) · One folder per format. Callers keep input handling and scheduling.</sub>

| Server callers | Public `encode` operation | Change |
| --- | --- | --- |
| Invoice creation and nightly reissue | `invoices/messages/` | Keep the existing interface. |
| Refund command and job | `refunds/messages/` | Route both through one proposed interface. |
| Statement command and job | `statements/messages/` | Route both through one proposed interface. |

</details>

**New repository.** Define the first user action, one working example and one that must fail. Decide what enforces the rule and what the first run must show.

<details>
<summary>What can stop a bad change?</summary>

<a href="handbooks/engineering/01%20How%20agents%20work%20with%20software.md#which-repeated-mistake-costs-you-the-most">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/enforcement-dark.svg">
    <img src="handbooks/engineering/figures/enforcement.svg" alt="A direct read can return the right timeout. Removing the feature’s environment access closes that shortcut.">
  </picture>
</a>

<sub>Source · [Engineering 1, settings example](handbooks/engineering/01%20How%20agents%20work%20with%20software.md#where-does-a-rule-actually-hold) · Only settings may read environment variables.</sub>

| How the feature gets the timeout | Can a value test pass? | After removing direct access (L1) |
| --- | --- | --- |
| Settings reads the environment and supplies the timeout. | Yes | The allowed path still works. |
| The feature reads the environment itself. | Yes | The feature cannot make that read. |

The host can require approval, but a reviewer can miss that shortcut. Check enforcement on each path. Decide separately who starts, verifies and approves the work.

</details>

Use a lookup for known import errors. For ambiguous cases, let a supervised agent propose a fix. Leave release decisions with the service’s authorized approver. If work must continue when the laptop closes, try an existing runner with draft-only access. Confirm the operator can stop it. Retire the agent step when the lookup handles those cases just as well.

## Work offline

Use Python 3.10 or later. Run `python tools/handbook.py pack --book all` in the source checkout to build `dist/agentic-enterprise.zip`. Extract the trusted copy separately from the target.

For a single book, use `python tools/handbook.py pack` or `python tools/handbook.py catalog` for JSON. These tools and the evidence commands below default to Engineering. Append `--book agent-platforms` or `--book measurement-adoption` for another book.

### Optional conformance assessment

Use these commands only when you need a check-by-check record. For a roadmap, the prompt at the top is enough.

- `python tools/audit.py plan` lists chapter capabilities and checks without inspecting the target.
- `python tools/audit.py check --revision REV` reads the skill’s assessment JSON from standard input. Replace `REV` with the target identifier. The checker reconciles reported coverage. Verify the inventory and evidence separately.

For a focused assessment, add the same chapter to both commands, for example `--chapter 2`. See the [research index](research/README.md) for sources.
