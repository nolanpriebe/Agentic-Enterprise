# 1. Finding work worth delegating

<a id="mea-05"></a>

[Contents](00%20Start%20here.md) · [MEA-05](#audit) · [2. Establishing a baseline](02%20Establishing%20a%20baseline.md) →

An engineer demonstrates a library upgrade in minutes. The migration lead offers to run the same agent on 100 services. The demonstration covered a standard call that a script could replace. The services taking weeks have custom encoders and other teams depend on exactly how they round amounts.

## Screen the work

Start with the teams responsible for a result. Compare their open work with recent completions, rejections and requests for help. Ask the receiving team which mistakes it fixes. Look for work that people repeat on laptops, requests they decline for lack of time and jobs already running on a schedule. A tool inventory alone can miss all three.

Follow one example upstream to the request and downstream to the person who can say whether the result was usable. Group requests that require the same judgment and the same check. A single queue may contain several kinds of work. Three teams preparing, reviewing and releasing the same change have one opportunity to deliver it.

Split the comparison where a contractor or regional boundary changes who can act or see the result. If only a local analyst may see failed imports, test triage there. Ask the accountable owner which counts and checks can be shared. Keep that region’s result open if nobody authorized can verify it.

| Work found | What limits the result | First comparison |
| --- | --- | --- |
| Uniform library calls across services | Repetitive edits with a known rule | Try a codemod, a script that rewrites matching code. Check that it skips custom calls. |
| Custom encoders with known examples | Each service needs a different edit. A consumer can check the messages. | Compare a supervised draft with the current hand edit on similar services. |
| Disputed return exceptions | Staff disagree about which warehouse may accept the goods. | Keep the decision with the policy owner. Try extracting order facts only if someone can check them. |
| Backlog of suspected routing errors | Staff can check a flagged order but cannot read a year's messages. | Try a lookup first. Compare which confirmed errors each approach finds in the same sample. |

Address serious harm immediately. Then compare recurring problems by the total harm and effort a change could prevent. Check who has time to review the work. If a shared reviewer can check ten changes this week and already has ten waiting, another draft cannot increase releases this week. A check that frees reviewer time could. A worker finishing its draft frees computing capacity while that draft still waits for review. Before adding a recurring check, find out whether an existing one can catch the error.

## Choose simpler tools when they fit

Try to remove the step first. If order records already list every destination, a template can fill the instructions. Check a **split return**, where items from one order must go to different warehouses. When the order needs interpretation, let an agent propose a draft while staff verify each destination against the order and decide whether to send it. Count single-destination and split returns separately from the start.

Consider a different handoff at an accounts payable desk. A clerk can check a proposed invoice code in minutes. A wrong entry may surface only when the accounting team reconciles the ledger at month end. A pilot can start with suggestions for clerks. To justify letting a tool post entries, the owner would also need evidence from reconciliation and authority to change the approval process.

For the migration, freeze the list of 100 existing services. Exclude new services already using the library. A [separate script trial](05%20The%20economics%20of%20agent%20work.md#price-the-real-alternative) used six services with uniform calls outside the 100. Before admitting each of the first ten services, confirm its custom encoder, receiving system, saved examples and available release owner. Classify the other 90 before expanding or forecasting wider use. Start with one supervised draft. Check that the receiving service reads the same values, including a rounding boundary. Passing covers only those inputs on that service. Other encoders need their own evidence. Without an agreed check, leave the migration with its owner.

## Set the limits before starting

The service owner reviews and releases the change. Choose a follow-up period long enough for the receiver to use the result and discover a fault. In this example, link the task to the candidate revision, deployment, consumer reads and any rollback over seven days. Follow a recent deployment through those records first. If the links break, a local trial can still answer whether a reviewer can use the draft. Hold any claim about releases until the owner can follow one.

Reserve review time and agree how much disruption the team can tolerate. In this pilot the campaign owner limits the first batch to ten services. The next batch waits until each release has had seven days of follow-up. The second rollback immediately blocks new starts and the operator stops active jobs. Count each pair of service and release ID once. Ignore repeat alerts for one rollback. A replacement release that rolls back on the same service counts again. The operator can pause sooner for harm such as incorrect billing, even when owners fix it in place. Only the campaign owner authorizes resumption. The rule limits exposure. Reaching it cannot establish that the failure rate changed.

The team can share the consumer check while keeping drafts local. To test delegation, [compare agent drafts with manual edits on fresh cases](04%20Measuring%20productivity%20and%20quality.md#decide-how-much-the-comparison-can-explain). Keep the required checks before publication and record when people intervene. If a script takes over or checking consumes the gain, retire the extra drafting step.

[Continue to chapter 2](02%20Establishing%20a%20baseline.md) →

**Capability.** Teams can find recurring work beyond current agent use, compare manual and scripted options and agree who checks the result and when to stop delegation.

## Audit

**Scope.** Use read-only evidence for each kind of work in the named teams and period, from unmet requests and local trials to scheduled jobs and proposed expansions. Identify the handoff under consideration and the owner of the result.

**Inventory.** Reconcile team and service lists with intake, backlogs, closed work, rejection reasons, shared jobs and authorized local examples. Match aliases by the original request or service. Separate acceptance rules, regional access limits and contractor responsibilities where they change the decision.

**Gaps.** An unsupported choice matters when it would change which work proceeds or who can act. Distinguish an omitted queue visible in intake from a queue you cannot inspect. A decision to stay manual can be sound.

**Coverage.** For each work group cite sources, demand, constraints, proposed step and disposition. Group teams only when the same evidence covers them. Identify inaccessible queues and propose a first observation for new work. Leave unsupported reach unknown.

### MEA-05.A Find opportunities beyond current use

**Trace.** Match the proposed list to incoming and declined work by team. Follow a delayed or returned case to the person who picked it up and identify the limiting step.

**Flag.** A company shortlist excludes recorded unmet demand solely because it generated no runs, or counts the same work at several desks.

**Keep.** A pilot can target one known delay with explicit exclusions. A single costly case can justify investigation without a volume forecast.

**Fix.** Restore the missing group or merge handoffs. Recount distinct requests and check whether the same constraint still makes the proposed group first.

### MEA-05.B Compare an existing route

**Trace.** Inspect current templates, scripts, manual decisions and failures. Match their input limits and results to typical cases and exceptions in the proposed group.

**Flag.** A pilot credits an agent for work already covered by a rule, or assumes a script handles exceptions it skips.

**Keep.** Retain a working script for uniform edits and human judgment for disputed cases. Missing comparison records leave relative value open.

**Fix.** Separate covered cases and propose a comparison on the remainder. Check a known exception and a routine case against the same acceptance rule.

### MEA-05.C Verify the result at the receiving end

**Trace.** Follow a task to the exact draft, approval, delivered version and recipient check or later correction. Check who can release it and when failures usually appear.

**Flag.** The proposed pilot treats a generated answer as a safe release despite an unresolved policy dispute or a known break in the evidence.

**Keep.** A supervised exercise can end at a checked draft. Unavailable release records limit release claims alone.

**Fix.** Recommend limiting the trial to the last verifiable step. Propose linking a known good and a rejected result to the owner's decision before widening it.

### MEA-05.D Bound the next delegation

**Trace.** Match admitted cases to eligibility evidence and review capacity. Trace a stop condition to the distinct events that count toward it and identify who may pause and resume.

**Flag.** A draft trial justifies unattended release, or the proposed batch exceeds known review capacity before anyone can halt it.

**Keep.** A person supervising one case can stop directly. Leave readiness open if the owner's limits cannot be checked.

**Fix.** Recommend a reviewable batch under existing authority. Show where a past failure would pause it and what evidence would permit another case.
