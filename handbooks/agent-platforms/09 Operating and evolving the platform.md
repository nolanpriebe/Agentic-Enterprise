# 9. Operating and evolving the platform

<a id="plt-04"></a>

[Contents](00%20Start%20here.md) · [PLT-04](#audit) · [Research](../../research/README.md) →

A scheduling tool expects milliseconds since 1970. An older skill supplies seconds. The tool accepts the number and schedules the work decades too early. A fresh session loads the corrected skill, but an agent resuming yesterday's task still follows the old instructions.

## Which callers will see the change?

Trace a test job scheduled for midnight UTC on 1 January 2030. Match the shared skill version each worker loaded to the tool version that handled its call. Check the value sent and the time the service stored. The service expects `1893456000000`. If it receives `1893456000`, it records a date in January 1970.

Compare a fresh worker with one that started before the update. If you only know which skill the platform offers today, the older worker's version remains unverified.

Include a caller that already sends milliseconds. Multiplying every input by 1,000 fixes the old caller and breaks the correct one.

Use an explicit unit at the tool boundary. If a worker cannot tell which unit applies, stop before scheduling. Refresh its instructions or keep it on a compatible tool until the task ends.

Record the loaded skill and tool versions on every run alongside the destination reference. When updating a shared migration skill across 100 services, let the first few repositories serve as the gradual rollout and verify their outcomes before widening admission.

If you roll back a changed skill or tool, check which skill and tool combinations still run, look for jobs already scheduled at the wrong time and list every destination touched by the regressed version. Keep that platform rollback distinct from reverting a faulty merged migration. The platform operator identifies affected releases. The service owner decides how to restore the application.

## Can you remove the extra step?

As models improve, retest whether helper skills and wrappers still earn their keep. Try the same cases with the agent calling the tool directly. Drop the conversion skill if both callers store the intended time, ambiguous requests still stop and the same access limits hold. Keep the test for the old error.

If tool descriptions crowd out the task, try loading rarely used tool descriptions on demand. Keep critical, frequently used or often misused tools visible.

Replay requests that need a deferred tool without naming it. Keep the shorter list only if the agent completes the right action on time, still stops when required and saves tokens after discovery and retries.

## Audit

**Decision.** Can existing and new callers use the changed tool or skill safely?

**Inspect.** In fresh and resumed sessions, identify which skill version each caller loaded and which tool version handled its request. Compare what the caller sent with what the service stored. Check a past failure, a valid caller and a request that must stop. Confirm that run records link loaded versions to affected destinations by reference.

**Gap.** An older session silently writes the wrong time, or a shared correction breaks a caller that already supplied the right unit.

**Accept.** Supported callers produce the intended result and incompatible requests stop before a write. A direct tool call can replace the skill if it passes the same checks and preserves the same access limits.
