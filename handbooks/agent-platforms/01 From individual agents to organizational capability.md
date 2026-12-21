# 1. From individual agents to organizational capability

<a id="plt-05"></a>

[Contents](00%20Start%20here.md) · [PLT-05](#audit) · [2. Anatomy of an agent platform](02%20Anatomy%20of%20an%20agent%20platform.md) →

Share capabilities whose drift would weaken security or reliability across hosts. Short-lived credentials, spend and cancellation controls, and versioned tool interfaces belong in shared infrastructure when inconsistency creates real risk.

Centralizing makes sense even for a single team when work cannot safely run on a developer laptop. For instance, a scheduled job may need access that policy prohibits on personal devices.

Multiple teams doing similar work often move faster locally. Prompts, repo scripts, and custom test wrappers shift weekly as codebases change and newer models handle edge cases directly. Centralizing unstable wrappers creates a platform bottleneck and preserves dead workarounds. Delete shared helpers once direct calls pass the same verification checks.

## How the split works in practice

In the example throughout this book, a team replaces a serialization library in one service, with 100 existing services in scope. A downstream consumer must still read the same wire format and get the same rounding. Try a supervised change locally. Before starting unattended work, test repository grants, spending limits and cancellation. Existing code-host controls can suffice if they pass the tests in chapter 5. Each team can keep its rounding fixtures, build scripts, and prompt edits local.

## Audit

**Decision.** Which tasks need shared controls, and which can teams safely manage themselves?

**Inspect.** List shared runners, token brokers, and workflow wrappers alongside local team scripts. Verify whether sensitive or unattended single-team jobs still run with broad laptop credentials, and whether product teams wait on central changes to edit fast-moving prompts or repo scripts.

**Gap.** High-risk single-team jobs run with unmanaged local tokens because nobody else shares the workflow, or multiple teams stall behind a central queue for repo-specific tweaks.

**Accept.** Security boundaries, cancellation, and run records live in shared infrastructure whenever risk requires them. Changing repository workflows stay local, and redundant helpers are removed once models pass checks directly.
