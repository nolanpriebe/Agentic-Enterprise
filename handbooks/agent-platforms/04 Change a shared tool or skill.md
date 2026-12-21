# 4. Change a shared tool or skill

<a id="plt-04"></a>

A scheduling tool expects milliseconds since 1970. An older skill supplies seconds. The tool accepts the number and schedules the work decades too early. A fresh session loads the corrected skill, but an agent resuming yesterday's task still follows the old instructions.

## Which callers will see the change?

Trace a test job scheduled for midnight UTC on 1 January 2030. Match the shared skill version each worker loaded to the tool version that handled its call. Check the value sent and the time the service stored. The service expects `1893456000000`. If it receives `1893456000`, it records a date in January 1970.

Compare a fresh worker with one that started before the update. If you only know which skill the platform offers today, the older worker's version remains unverified. Include a caller that already sends milliseconds. Multiplying every input by 1,000 fixes the old caller and breaks the correct one.

Use an explicit unit at the tool boundary. If a worker cannot tell which unit applies, stop before scheduling. Refresh its instructions or keep it on a compatible tool until the task ends. If you roll back, check which combinations still run and look for jobs already scheduled at the wrong time.

## Can you remove the extra step?

Try the same cases with the agent calling the tool directly. Drop the conversion skill if both callers store the intended time, ambiguous requests still stop and the same access limits hold. Keep the test for the old error.

When unused tool descriptions consume much of the starting context, try loading rarely used descriptions on demand. Keep descriptions visible from the start for tools agents use often, frequently misuse or need for a critical step. Replay requests that require a deferred tool without naming it. Check whether agents find it in time, complete the right action and still stop when required. Keep the full list if discovery and retries erase the token savings or required behavior suffers.

## Audit

**Decision.** Can existing and new callers use the changed tool or skill safely?

**Inspect.** Trace the skill and tool versions each caller actually used to the request and stored result. Compare a past failure, a valid caller and a request that must stop.

**Gap.** An older session silently writes the wrong time, or a shared correction breaks a caller that already supplied the right unit.

**Accept.** Supported callers produce the intended result and incompatible requests stop before a write. A direct tool call can replace the skill.
