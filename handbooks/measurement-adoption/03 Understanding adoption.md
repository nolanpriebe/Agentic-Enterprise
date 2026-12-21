# 3. Understanding adoption

<a id="mea-01"></a>

[Contents](00%20Start%20here.md) · [MEA-01](#audit) · [4. Measuring productivity and quality](04%20Measuring%20productivity%20and%20quality.md) →

A shared agent platform can report twice as many runs after a team moves work off laptops. People may still delegate exactly the same tasks.

## Start from the queue

Choose the eligible work before opening the activity logs. Decide what counts as use. At the fictional returns desk an agent must have worked on the requested draft, even if a clerk later discarded it. An offer alone tells you only that help was available. Track whether the draft reached the customer separately.

Take all domestic requests received in the pilot week. Give each original return one row. A customer with two separate returns counts twice. Use the return authorization to link a correction in a new conversation to the original request. If the authorization comes later, preserve the intake ID and record the match. Leave uncertain links open.

![The same 18 assisted requests represent 90% of the 20 offered help and 45% of all 40 eligible requests.](figures/eligible-requests.svg)

<sub>Source · [Returns desk pilot](#start-from-the-queue) · One fictional week of domestic returns.</sub>

| Records by original request ID | What to count |
| --- | --- |
| Queue, offer and team | Keep all 40 eligible requests, including those with no reply. Staff could request a draft on 20. Group by offer, team and task type. |
| Local and hosted attempts | Eight requests had local help and 14 had hosted help. Four used both. Count 8 + 14 − 4 = 18 assisted requests. |
| Uptake and coverage | Staff used help on 18 of 20 offers (90% uptake). That covers 18 of 40 eligible requests (45% coverage). |
| Send records | Staff replied within 24 hours on 18 of 20 requests with an offer and 16 of 20 without one. That makes 34 of 40 on time (6 missed). |
| Use and delivery among the 20 offers | 17 assisted and timely, one assisted but late, one timely without help, one neither assisted nor timely. |
| Correction records | Three of the 34 timely replies needed correction within seven days, all in the group offered help. |

The pilot design capped coverage at 50%. Even the identical counts of 18 assisted requests and 18 timely replies hide a difference. One assisted draft stalled in review, and one manual reply went out on time.

Staff chose which requests received offers. If they favored orders that looked easy, 90% uptake may tell you little about the other half of the queue. Compare offered and withheld work by difficulty and shift before predicting use elsewhere. Keep eligible cases in view even when staff chose a script or declined help.

## Connect local and shared work

A clerk can record local use on the ticket. A hosted job can carry the same ID through retries and handoffs. For a recurring report, first combine attempts by original ID and mark whether any qualifying help occurred. Separately find the first actual send and any later correction for each original. Attach both summaries to the full queue, retaining requests with no match. Joining every attempt directly to every reply would multiply rows. Check for one row per original and compare the actual IDs in both directions. Forty distinct rows can still hide a missing request replaced by one from another week. List unmatched records and ambiguous links from each source before trusting the total.

When one revision changes two services, match each service and its path in the revision to its own deployment. A shared rollback can affect both. In the migration, hosted logs confirm help on six of the first ten services. Only after owners link local task records to the other four drafts can the team report ten assisted services. That covers all ten services attempted and just ten of the 100 targets. The job history for `billing-ledger` alone shows two worker attempts. Across local and hosted work there were at least eleven. Keep them all when counting effort.

A scheduled job complicates this count. It might scan every service, suggest an edit for only a few and leave some changes to engineers. If the claim is adoption of automated scanning, check which services the job actually read. If the claim is agent drafting, count services with evidence of a draft. A scheduled trigger establishes neither.

A missing feed can imitate non-use. Compare source dates, access failures and paused jobs with the queue. If the desk can verify only the 14 hosted requests and help was restricted to 20, total use lies between 14 and 20. Delivery remains measurable from send records. Avoid collecting transcripts to close a gap that cannot change the decision.

## Track repeat use and legitimate non-use

For staff adoption, count distinct people who used help among those eligible in that period. Exclude shared service accounts from the people count. For repeat use, follow the same people or teams into a fixed next period. Suppose twelve engineers tried help, eight got another eligible task and five used it again. Two chose a script. One lost access. Report five of eight repeating and account for the other three. The four without another task tell you little about willingness to return. Apply the same test to teams. A team may keep using a workflow even as the people operating it change.

Ask about specific skipped and abandoned cases. A codemod may cover every remaining uniform service. An engineer may keep a delicate rounding change manual. A clerk may abandon a draft because checking the destinations takes longer than writing it. Fix an access problem where people want help. Improve or retire the draft step when it creates rework. Avoid targets that reward unnecessary use.

Track the step people entrust to the tool. An agent may suggest tests, prepare a complete draft or carry a change through verification while the owner still releases it. Compare requests reaching each step, those taken back by people and those requiring repair. More repeat use can justify investigating the next step. It cannot establish that removing review is safe.

## Compare teams over time

Use the same definitions in each period. Show each team's counts before combining them. If one team uses help on 9 of 10 eligible tasks and another on 9 of 90, coverage is 18 of 100. The average of their percentages is 50%, which gives both teams equal weight. Keep changes in team mix, offer policy and reporting coverage visible.

[Uber's skill evaluation](../../research/README.md#engineering-sources) records the skill version and whether a person or the agent invoked it, without sending prompt or file contents in those events. Apply that distinction when a default changes. A rise in automatic calls could explain a jump in activity while people make the same choices. Compare actual loaded versions and work steps across local and hosted tools. Licenses can show entitlement, and tokens at list prices estimate usage charges. Neither counts delegated requests.

[Continue to chapter 4](04%20Measuring%20productivity%20and%20quality.md) →

**Capability.** Teams can link offers and local or shared attempts to eligible requests, verify delivery independently and explain repeat use or non-use where the evidence allows.

## Audit

**Scope.** Work from read-only records. Use one item per team, workload and period covered by the adoption decision, including eligible groups outside the tool logs. Distinguish claims about people, requests, repeated use and steps delegated.

**Inventory.** Match rosters, intake, offer assignments and service lists against local task notes, hosted histories, loaded versions, sends and corrections. Reconcile team aliases, handoffs, scheduled work, empty days and source availability.

**Gaps.** A duplicate, an unjustified exclusion or a mislabeled measure can invalidate a rate. A missing channel limits total use while independent outcomes and verified lower bounds may stand. Preserve justified manual and scripted choices.

**Coverage.** For each group cite the eligibility rule, counts by source, overlaps, unresolved matches and periods observed. Group only equivalent evidence. Keep inaccessible channels unknown. With no second opportunity, state when repeat use could first be observed.

### MEA-01.A Rebuild eligibility and offers

**Trace.** Reconcile the dated queue and staff roster to assignments, withheld offers, unanswered work and access records. Compare the mix of offered and withheld cases. Check which eligible groups, if any, disappeared from the activity report.

**Flag.** The report drops eligible non-users from coverage or treats uptake among selected volunteers as the likely rate for everyone.

**Keep.** Offer uptake and workload coverage can differ. A pilot can report only offered cases if it labels that boundary.

**Fix.** Restore omitted arrivals and recompute use per offer and per eligible request. Compare periods at the same offer policy where possible.

### MEA-01.B Reconcile attempts and handoffs

**Trace.** Match local, hosted, retried and abandoned attempts to originals. Trace one overlap and any shared revision back to the affected requests or services.

**Flag.** A handoff creates two assisted requests, or a broken feed becomes evidence of zero use.

**Keep.** A hosted-only total or a confirmed lower bound can stand with local use unknown. A reliable ticket flag can replace detailed run history.

**Fix.** Collapse attempts by original ID, compare the set of original IDs with intake and list unmatched or ambiguous records. Recount with plausible missing matches to bound the claim.

### MEA-01.C Count delivery independently

**Trace.** Follow timely, late and unanswered requests through actual send times and correction links. Cross-check both assisted and unassisted cases against the deadline.

**Flag.** A draft counts as a sent reply, a missing reply drops out or equal totals are taken to mean the same requests succeeded.

**Keep.** Independent delivery records can establish timeliness despite unknown use. Open deadlines remain pending.

**Fix.** Join the first send per request back to all arrivals. Reconcile the timely, missed and pending groups to intake and compare their overlap with use.

### MEA-01.D Explain return and non-use

**Trace.** Follow first users or teams to their next eligible period. Check continuing access, manual and scripted alternatives, abandoned drafts and documented reasons for skipping help.

**Flag.** New users masquerade as repeat users, a team without more work counts as a dropout or a sound manual choice triggers compulsory use.

**Keep.** Record an unknown reason when evidence is absent. Preserve deliberate non-use and report only the repeat opportunities observed.

**Fix.** Rebuild the same group across periods. Separate lost access from choice and check the next comparable opportunity after any proposed remedy.

### MEA-01.E Verify what changed at scale

**Trace.** Compare delegated steps, interventions, automatic activations and effective versions by team and period. Recalculate the combined rate from distinct counts.

**Flag.** Automatic calls, tokens or new reporting channels imply deeper delegation, or an unweighted team average is labeled as the share of all tasks.

**Keep.** Activity can describe infrastructure demand. An equally weighted team measure answers a team-level question when labeled.

**Fix.** Compare the same teams and steps under consistent definitions. Reconcile the change to new coverage, mix and within-team use before recommending a wider handoff.
