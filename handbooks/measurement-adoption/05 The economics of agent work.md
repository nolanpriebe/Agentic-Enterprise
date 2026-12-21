# 5. The economics of agent work

<a id="mea-03"></a>

[Contents](00%20Start%20here.md) · [MEA-03](#audit) · [6. Scaling across the organization](06%20Scaling%20across%20the%20organization.md) →

Count what the extra agent costs across all attempts, including discarded drafts, review and repairs. Compare how many results the team can accept by the deadline under the same staff budget.

## What did the extra agent buy?

At the fictional returns desk, staff proposed a second agent to draft a competing reply so clerks could pick the better answer quickly. In a replay, the two drafts sometimes named different warehouses, and a clerk had to check both.

The desk can spare 100 staff minutes per batch. In a replay of the 20 requests offered help, the same clerks tracked how much time they needed with each setup. They counted replies ready to send within 24 hours under the usual checks. None went to customers.

| Replay | Ready on time | Agent and tool charges | Staff minutes |
| --- | --- | --- | --- |
| One agent | 18 of 20 | $24 | 100 |
| Two agents | 19 of 20 | $60 | 140 |

Include failures, retries and discarded drafts in both rows. Count staff minutes for directing, comparing and fixing replies, including work on cases that miss the deadline. Two clerks reviewing together for five minutes use ten staff minutes. Count waiting toward the 24-hour deadline when measuring elapsed time.

The second agent cost an extra $36 and 40 staff minutes for one more reply ready on time. At the desk's limit of 100 staff minutes, the clerks had cleared only 15 replies with two agents, against 18 with one. Keep one agent. More drafts lengthened the review queue.

If only split returns stall, test a second agent on them alone. Keep it only if the gain repeats within available staff time and replies hold up after delivery. When one agent already meets the deadline for every case, skip the comparison unless another outcome would change the choice.

## Price the real alternative

Compare an agent with the simplest approach that could deliver the same work. A codemod is a script that rewrites code according to fixed rules.

The fictional migration uses a blended cost of $100 per staff hour and seven days of follow-up. The codemod is a separate sample of 6 easier schema-only services outside the 100.

| Option | Durable | Total inputs | Per durable upgrade |
| --- | --- | --- | --- |
| Manual baseline | 11 of 12 | 66.0 hours, $0 fees | $600 (6.0 hours) |
| Agent wave 1 | 8 of 10 | 44.0 hours, $400 fees | $600 (5.5 hours) |
| Codemod (easier cases) | 6 of 6 | 15.0 hours, $0 fees | $250 (2.5 hours) |

Wave 1 used 12.0 authoring, 18.0 review, 5.0 release, and 9.0 repair hours plus $400 across attempts, or $4,800 for 8 surviving upgrades. Under an 18-hour weekly review cap, 1.8 review hours per service clears 10 services weekly versus 12 at 1.5 hours. Try automating the wire-format checks and measure the review time again.

## Audit

**Decision.** Does the next agent improve enough outcomes to justify the extra spend and staff time?

**Inspect.** Compare the same work with and without the extra agent. At the deadline, reconcile accepted outcomes with the work still in the queue. Check charges and staff time for all attempts, including failures. Compare the agent setup against simpler deterministic alternatives, such as a codemod, when one fits the task.

**Gap.** The team leaves failed attempts out of the cost or counts extra drafts as deliveries while review is backed up.

**Accept.** The team shows what the extra agent achieves within budget. If a known limit already rules out expansion, the team can keep the simpler setup.
