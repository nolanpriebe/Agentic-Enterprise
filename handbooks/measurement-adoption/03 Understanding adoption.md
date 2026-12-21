# 3. Understanding adoption

<a id="mea-01"></a>

[Contents](00%20Start%20here.md) · [MEA-01](#audit) · [4. Measuring productivity and quality](04%20Measuring%20productivity%20and%20quality.md) →

How much eligible work received help? How much arrived on time? A single task can use several agents or none. Count the task once and record those answers separately.

## Start from the queue

In the fictional returns desk pilot, a supervisor adds 14 returns handled by hosted agents to eight handled on laptops. That makes 22 requests in a pilot that offered help on only 20. Four started on a laptop and moved to a hosted agent, so the supervisor counted each of them twice.

Take all 40 domestic return requests received during the pilot week, including unanswered cases. On 20 requests, staff could ask an agent to draft the instructions. Count each original request once, keeping retries, handoffs and follow-up messages under that request. A customer with two separate returns counts twice.

| Question | Count | What it tells us |
| --- | --- | --- |
| How often did staff use an agent? | 8 + 14 − 4 = 18 requests | Staff took up 18 of 20 offers (90%), covering 18 of 40 eligible requests (45%). |
| How often did staff send instructions within 24 hours of receipt? | 18 of 20 with an offer and 16 of 20 without | The desk replied to 34 of 40 on time. Six missed the deadline. |

The two counts of 18 cover different requests. One agent draft stalled in review, and a clerk sent one timely reply without using the offer.

To measure adoption among people, count distinct staff who used help against all staff eligible that week. Verify the count by tracing a handoff and a missed deadline back to the queue. A flag on the request can record local and hosted use. If only hosted use is visible, report at least 14 assisted requests and leave total use open. The desk can still count what it sent.

For the migration, count each target service once among the 100 existing services, excluding new repositories started on the target library, and link service, candidate revision, release, and outcome. Hosted logs confirm six of the first ten. At this point, report at least six assisted services. In this example, the owners later confirm four more through local task records linked to the remaining drafts.

## Track repeat use and legitimate non-use

Two weeks at 45% could involve entirely different teams. Among teams that tried the agent and had another eligible task, how many used it again? Separate deliberate non-use from lost access. Teams without another opportunity tell you little about repeat use.

Record manual and deterministic choices alongside assisted counts. For example, an engineer who edits a delicate wire-format rounding module by hand, or runs a deterministic codemod on uniform services, is making a sound technical call. Keep token burn, license counts, and raw prompt volume out of adoption reports, because model or harness updates alter token spend without changing real delegation.

## Audit

**Decision.** How often did staff use agents on eligible requests, and how many replies did they send on time?

**Inspect.** Match local runs, hosted runs and replies to the original requests in the dated queue. Trace handoffs and include unanswered requests. Compare the share of eligible requests that received agent help across periods. Token counts and rates measure usage at list prices. An update can change tokens per request without changing adoption. Track repeat use across waves and record legitimate manual or deterministic non-use separately from rollout friction.

**Gap.** The team counts a request twice after a handoff or excludes unanswered requests from the denominator when calculating the delivery rate.

**Accept.** A queue export counts each request once and records use and delivery separately. A hosted-only count can support a claim limited to hosted use.
