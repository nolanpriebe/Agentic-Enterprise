# 9. Operating and evolving the platform

<a id="plt-04"></a>

[Contents](00%20Start%20here.md) · [PLT-04](#audit) · [Research](../../research/README.md) →

A shared workflow can change what a hundred workers do while every service team believes it is still running yesterday's process. Some sessions load a new default, others keep a cached copy, and a tool may change underneath both. Before changing the default, work out who will receive it, who can decline it and how to find every result that might need repair.

## Give a shared component an owner

Start with a recipe maintained by the team that uses it. When a second team adopts it, name the maintainer, the supported callers and the result each depends on. The maintainer owns compatibility and withdrawal. Each receiving team owns its local inputs, permitted actions and acceptance tests. Designated operators can distribute an approved version and pause the affected campaign. Only the campaign owner can authorize its restart. Sending another team's documents or reverting its releases requires separate authority.

Publish the recipe where teams already review changes. [Uber's account of shared skills](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/) describes distributing one source to local and hosted users. Making a skill available, loading it by default and allowing unattended execution are separate decisions. A useful local tool can remain optional indefinitely.

Suppose a communications team reuses an engineering workflow for previews. An upstream update adds automatic publication after tests pass. The credentials have not changed. The effective workflow now asks for a different action. Compare the resolved steps before and after local overrides, then verify that the receiving team's human approval still governs publication. A preview that passed its checks without approval must remain a preview. Keep the shared configuration if the host enforces that rule and approved publication still works.

## Find the versions actually in use

Compare the registry with installed copies, repository imports, local overrides, active jobs, paused tasks and requests reaching the tool. Trace a request back to the version that served it. Include direct callers and jobs that refresh only when they restart. A quiet scheduled caller can return long after interactive users have upgraded.

Record what loaded when it loaded. A release label such as `v1.4` works if it identifies immutable content. Otherwise retain the resolved revision or content digest. Where behavior depends on them, keep the model ID, harness and runner image, effective permission profile, tool definition and service version beside the attempt. Record a reload during a run at the affected call. A registry snapshot taken today cannot reconstruct yesterday's state.

## Make incompatible calls safe

Consider a scheduling tool that expects milliseconds since 1970. An older skill supplies seconds. Both are integers, so a type check passes while a document is scheduled decades too early. Work from the intended time to the value the service stored. In this rehearsal the date is May 2026 and the owner wants midnight UTC on 1 January 2030.

| Caller | Request at the boundary | Safe result |
| --- | --- | --- |
| Resumed caller on a supported seconds interface | `scheduled_at_seconds = 1893456000` | Convert once. The service stores `1893456000000` milliseconds. |
| Current caller | `scheduled_at_ms = 1893456000000` | Store the supplied value unchanged. |
| Unknown caller with an ambiguous field | `time = 1893456000` with no agreed unit | Refuse before scheduling. Return the supported fields. |
| Caller using the wrong unit in the new field | `scheduled_at_ms = 1893456000` | For this future-only service, reject the January 1970 date before creating a job. |

Have the tool require one supported interpretation and validate the allowed time range. Multiplying every value by 1,000 breaks correct callers. Guessing by the number of digits can misread a legitimate historical date in a different application. Keep a versioned seconds interface while callers migrate, or stop incompatible callers and refresh them. On resumption, check for an existing job before sending a corrected request.

## Evaluate a change before widening it

Build a small set of cases from actual refusals, rejected outputs, operator interventions and clean work. Remove sensitive details and preserve the initial conditions and later human corrections. A transcript ending in the right answer may include a person supplying the missing unit. Decide whether the new worker will have that information.

1. **Run the old path first in a disposable environment.** Establish that the test exposes the previous fault, preserves a valid alternative and records the intended stop. Include an unrelated task where the skill should stay inactive. Keep expected answers out of task names and workspace hints.
2. **Change one thing.** Hold the inputs, external policy, model and budget steady when comparing skills. For a model change hold the skill steady. Check what actually loaded and compare fresh, cached and resumed callers. Where choices vary, repeat the unchanged setup too. Differences between identical runs can make a small apparent gain inconclusive.
3. **Check effects and failures.** Read stored times, recipient lists, duplicate jobs and denied calls directly. Compare missing work, repair effort, latency and usage including retries. Use blind human comparison for judgments that cannot be read from the destination. A preferred answer cannot excuse a forbidden send.
4. **Choose the first live group.** With the owners' approval, include a caller likely to expose the change and a caller that already works. Keep other callers on a known safe version or hold affected work if none is safe. Define the observation period, stop conditions and who can widen the rollout. Apply the [admission limits](07%20Orchestration%20and%20scale.md) before opening another group.

If the change fails, keep affected writes blocked and follow [Run the pause from the evidence](08%20Observability%20and%20operational%20control.md#run-the-pause-from-the-evidence) before restarting. Restore a compatible version or hold callers that cannot read older state. Check what long-lived jobs and queued requests will actually use. Changing the published default may leave loaded copies untouched.

List destinations touched since the first affected load, including uncertain writes. The operator identifies jobs scheduled for the wrong time. The document owner decides whether to cancel, correct or contact recipients after checking what already went out. In the migration, restoring a skill cannot undo a merged change. The service owner checks the running artifact and decides how to restore the application. Turn the missed case into a repeatable test.

## Remove work the platform no longer needs

Try the same cases with a direct tool call. Drop the conversion helper if both supported callers still schedule correctly, ambiguous inputs stop and authority remains unchanged. Keep the regression case. If an extra lookup merely repeats a definitive receipt, try removing it. Keep reconciliation for a lost reply. A [simulated support desk trial](https://claude.dev/blog/unhobbling-agent-harnesses/) motivates that comparison. It cannot establish what your destination guarantees.

If rarely used tool descriptions crowd out the assignment, try loading them on demand. Leave critical, frequently used or often misused operations visible. Give the worker a task that needs a deferred tool without naming it. Count discovery and retries. Keep the shorter list only if the right action still finishes on time, forbidden requests stop and total context use falls.

Before withdrawing an old version, check the longest relevant schedule and resume interval, contact remaining owners and retire or redirect dormant references. If old tasks can resume indefinitely, reject unsupported calls clearly at execution. Remove obsolete grants, triggers and distribution entries when the last dependency goes. Keep the failure case and proof of what replaced the control.

**Capability.** Maintainers can identify the versions each caller loaded, verify compatibility at the destination before wider use, restore affected results and retire unused dependencies.

## Audit

**Scope.** Cover each distinct combination of caller and shared component in use or eligible to resume across the change window. Include local copies, default and optional skills, models, policies, tool interfaces and retiring paths where they affect behavior.

**Inventory.** Reconcile registry and change history with resolved imports, overrides, installed versions, scheduled and paused jobs, actual loads, tool requests and destination activity. Retain unsupported callers, direct calls and dormant references.

**Gaps.** Read existing evidence only. Missing load history, mutable labels, unavailable caller records or an unfinished observation window limit conclusions. A proposed change can have a sound design while its effects remain unverified.

**Coverage.** Record each combination's owner, effective versions, evidence of use, expected behavior, decision and affected destinations. Group only callers with common proof. Bound samples and list missing trials. Report demonstrated gaps first and keep other unresolved cases visible.

### PLT-04.A Resolve the running combination

**Trace.** Follow publication through local configuration and caches to each actual load and serving version. Compare fresh and resumed requests against the receiving owner's approval and permissions.

**Flag.** An inherited change bypasses a required decision or the platform attributes an effect to a version it did not use. A mutable label alone leaves identity open.

**Keep.** Different pinned versions or independent local settings can share a source when supported behavior and authority hold.

**Fix.** Preserve the missing load reference or pin the affected dependency. Verify a fresh and a resumed job, including an otherwise valid action lacking required approval.

### PLT-04.B Verify compatibility at the destination

**Trace.** Compare intended values with actual arguments, interpretation and stored effects for a previously failing caller, a valid caller and an ambiguous or unsupported request.

**Flag.** A caller silently changes meaning, a blanket conversion corrupts correct input or ambiguity reaches a write. A successful return alone leaves the effect unknown.

**Keep.** Separate versioned fields, a converter for a known input format or a clear refusal before any effect can satisfy the supported contract.

**Fix.** Enforce the disputed unit or constraint where the service accepts the request. Verify both supported inputs yield the intended effect once and the unsupported case creates nothing.

### PLT-04.C Test the basis for expansion

**Trace.** Compare the previous and proposed versions on equivalent ordinary, failing, forbidden and unrelated tasks. Inspect actual loads, external outcomes, human corrections, repeated-run variation and the evidence available when rollout widened.

**Flag.** A known regression passes the evaluation, answer cues supply the missing decision or rollout crosses an agreed stop. Unmatched conditions leave the claimed improvement uncertain.

**Keep.** Deterministic compatibility tests can settle a fixed conversion. A small owner-reviewed trial may suffice for a bounded change.

**Fix.** Add the missing counterexample or remove leaked hints. Have the owner compare unchanged and changed paths under equal limits before reopening admission.

### PLT-04.D Restore callers and affected results

**Trace.** Trace suspension through active sessions, queued jobs and stored state to each affected destination. Compare loaded versions after downgrade with the tested repair, owner decisions and evidence of restoration.

**Flag.** A withdrawn combination continues writing or recovery overlooks an already changed result. A registry rollback alone leaves downstream recovery unknown.

**Keep.** A hold with manual reconciliation can protect callers when an older version cannot process new state safely.

**Fix.** Hold incompatible callers and reconcile outstanding effects. Before restart, verify a delayed job cannot repeat a corrected action and an unaffected caller still works.

### PLT-04.E Retire a dependency safely

**Trace.** Compare the existing route with removal or deferred loading under the same grants. Include unnamed discovery, required stops, total calls and context, outstanding schedules and late resumptions.

**Flag.** Removal loses an essential check, leaves a dormant privileged trigger or increases total work despite a claimed saving. Without a comparison the benefit remains unknown.

**Keep.** Retain a helper that prevents a demonstrated failure or a direct call that preserves the result and limits with less work.

**Fix.** Remove one redundant step or restore the lost check at its boundary. Verify the old fault, a valid request, a required refusal and a late caller after withdrawal.
