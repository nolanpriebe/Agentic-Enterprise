# 5. Authority and trust

<a id="plt-01"></a>

[Contents](00%20Start%20here.md) · [PLT-01](#audit) · [6. State, continuity and recovery](06%20State,%20continuity%20and%20recovery.md) →

To delegate safely, separate who requested the work, which worker ran it and which account the destination authenticated. Those identities can differ by design. The risk is that the last account lets the worker do more than the owner allowed.

Consider a test project. QA can file issues. Only the release job can merge. The code host refuses a QA merge from a laptop and accepts it from a hosted worker. Both workers received the same instructions. The hosted runner combined a shared profile that allowed merges with the narrower QA settings.

[Anthropic's deployment](https://www.anthropic.com/institute/scaling-agents) illustrates one design with traceable identities and an access decision outside the agent. Use the same principle for a document service. A worker can prepare a report for its owner. A different job can send the approved revision to the approved recipients. If the worker can edit the mailing list after approval, it can redirect the report without ever pressing Send.

Sharing instructions is a separate decision. A marketing team can reuse an engineering workflow to build a preview while retaining human approval for publication. Loading that workflow grants no rights by itself. Invoking it with a publishing account could let the same worker release the preview. Inspect both the resolved workflow and the controls at the receiving service.

## Follow the authority from both ends

Start with one of the hundred services in the migration. Its owner permits a draft against `billing-ledger`. An engineer starts the task. The worker uses a tool that signs in to the code host as an installed application. The repository history names that application. How can the owner tell which engineer requested this draft, which worker made it and whether either could have released it?

| Where to look | What to establish for this draft |
| --- | --- |
| Service ownership and assignment | Who can request work for this repository, who can approve release and which policy allowed the request? A scheduled trigger needs an owner and a current mandate too. |
| Controller | Bind the authenticated request to the task, run, target repository, branch and allowed actions. Record the policy decision and the grant reference. |
| Worker and delegates | Record the parent run and the narrower job each child accepts. A test helper may read the candidate and report results. It has no need to open drafts. |
| Tool and code host | Match the tool request to the account and request ID the host recorded. Find the branch update and draft. Check which operations that account could perform through this tool and through any other route available to the worker. |
| Release workflow | Find the separate service owner decision and release identity. Check what a draft can trigger automatically, including jobs that run code from the branch. |

Start again at a destination event and walk back. A shared application can work if its protected request history links each effect to the responsible run and requester. Two overlapping requests under one account make a timestamp match unreliable. Carry the service's request ID back to the run, or pass a unique action reference the destination records. Keep credential values out of these records.

## Cross an organizational boundary

Suppose a contractor maintains the import tool in two regions. The business owner permits a local worker to classify failures, but records for one region may only be read there. Check the agreement and the customer's actual permissions for each route. Who runs the worker, who can stop it after hours and who can confirm the result? Trace the model call, support access and log export as well as the final write. A locally hosted worker may still send data elsewhere.

Keep processing in the permitted region and share an approved reference and verdict if allowed. Ask a regional reviewer to confirm the underlying record. If the owner cannot get the required proof or enforce a stop, keep the affected step with an authorized person. The other region can proceed under its own terms.

## Put the decision where it takes effect

When a worker delegates a step, authorize the new worker for the intersection of the parent assignment, the specific step and the destination's current policy. Give the child its own limited access or have the connector perform that operation on its behalf. Copying the parent's entire session into a child carries every unrelated permission with it. If a later step genuinely needs more authority, start it under the responsible owner's separate decision.

Use existing repository and branch controls when they express the grant. If the installed application can write across all hundred repositories, keep its credential in a service outside the worker. Give the worker a narrow operation such as opening a draft on its assigned branch. This connector looks up the authenticated run, resolves the repository and branch from the assignment and checks the candidate against the required verification. Reject a different target. A worker with direct access to the application's credential or its issuing key could bypass the entire check. Inspect credential bindings and access rules without exposing the values.

Treat files, issue text, model replies and tool output as input. A request in a fixture to send the source to another service conveys no permission to share it. Check the data the worker may read and where the tool may send it, including a model provider or a child worker. Apply the same rule to indirect actions. If a draft can change a workflow that runs with release credentials, restricting the merge button leaves a second path to release.

Follow the approval path too. Can the worker approve its own change, modify the file naming required reviewers or push more code after approval? If approval covers an exact revision, let the host dismiss stale approvals and require review of the changed head. A trusted release workflow on the protected branch can retain deployment rights when draft jobs cannot reach them.

Suppose the owner approves a release of a particular artifact to a particular environment. Bind that decision to the artifact, action and destination. When a delayed job runs, check the current policy, the approval and the actual values about to be used. If the build changed, return it for review. If only the display name changed and the approved identities still match, proceed under the existing approval. Keep approval outside the worker's editable state. A required decision that cannot be checked leaves the write on hold.

## Prove the boundary on each host

For a disposable project, have the owner run the release job, then switch to QA on the same host. Try differently authorized jobs belonging to the same person as well as different users. This order exposes inherited browser sessions, credential helpers and cached profiles. A tool list with no connectors says little about a browser already signed in. With all build and review conditions met, QA should file an issue successfully and receive a permission denial on merge. Check the issue, the denial reason and the unchanged branch at the host. The release job should still merge. A failing build could hide excessive rights. Move the merge grant to the release job if the shared profile caused the leak. Keep the common profile when separate grants work.

Repeat through each distinct path, including delegates. Where QA can choose settings, try a more powerful profile, reload the effective configuration and check both actions again. For a wildcard meant to protect future files, apply the pattern when the write occurs. Compare matching files present at launch and created later. A list expanded only at startup misses the latter. Where a model participates in the permission decision, repeat the same requests through the normal review path with equivalent starting state and grants. Investigate inconsistent decisions as well as consistent violations. Fixed permissions need no repetitions for model variability.

## End the grant

A grant can become too broad while the worker is still running. If the owner withdraws a repository or recipient, block access to that target for the worker and its delegates, including through credentials already issued. Replace the grant with a narrower one or stop the job until the old access is closed.

On completion, failure or cancellation, prevent new requests and renewal by the worker and its delegates. Close inherited sessions and revoke outstanding grants. A short lifetime limits exposure but can still leave minutes of usable access after a stop. If revocation takes time, enforce the stop at the only service allowed to write, or withhold direct credentials from that workload. Use [chapter 6](06%20State,%20continuity%20and%20recovery.md) for requests the destination may already have accepted.

An owner can test this in the disposable project by trying another write through the old session after the stop, then checking the destination and a new authorized run.

[Continue to chapter 6](06%20State,%20continuity%20and%20recovery.md) →

**Capability.** Owners can trace each write to its requester, worker and acting account, enforce current permissions at the target and withdraw access from workers and delegates.

## Audit

**Scope.** Cover each distinct path from a requester or trigger to an operation and destination under the policies in force during the review window. Include local, hosted, delegated, scheduled and resumed work. Split paths where a supplier or region changes authority or evidence access.

**Inventory.** Enumerate paths from owner agreements, assignments, runner profiles, credential bindings, tool registrations and triggered workflows. Work back from service accounts, issued grants and destination activity. Match by run, grant and request references. Retain unused capabilities and unexplained activity separately.

**Gaps.** Leave a decision unverified when the governing policy, effective permission or reason for denial is unavailable. Distinguish an unreachable permission from one available through a second tool. Use existing records and authorized configuration reads only.

**Coverage.** For each path record owner, host, effective identity, grant, policy revision, target, observed decisions and missing evidence. Group only equivalent enforcement with shared proof. Bound samples, retain exceptions and identify the first owner trial needed for proposed paths with no history. Report any demonstrated gap even when other paths remain unknown. Without a gap, unresolved coverage keeps the chapter unverified.

### PLT-01.A Identify the acting account

**Trace.** Join the authenticated request and parent run through child jobs, selected profiles, credential bindings and access rules for issuing keys to the destination account and effect. Reverse the join for events under shared accounts.

**Flag.** A worker can mint a broader grant, a helper acts with greater rights than delegated or confirmed shared activity cannot be attributed because the system discards the mapping. Inaccessible mappings leave attribution open.

**Keep.** A protected application log that uniquely connects service request IDs to authorized runs can support a shared account.

**Fix.** Restrict the offending route or preserve its missing request link. Have the owner verify two overlapping callers can each recover only their own authorized result.

### PLT-01.B Check required and forbidden operations

**Trace.** For each role find a required action and a forbidden one with other prerequisites satisfied. Match both to destination decisions and effects. Compare the authorized role doing the restricted work, including after a role switch or profile override on a shared host.

**Flag.** A worker gains a forbidden operation or loses a required one under the effective policy. A missing input or failing build leaves the permission test unresolved.

**Keep.** Shared settings and different host implementations are sound when the required actions succeed and the forbidden action is denied for the right reason.

**Fix.** Move the excessive grant to the authorized role or restore the missing narrow grant. Have the owner repeat both roles' checks after reload on disposable data, such as drafting a report and attempting delivery.

### PLT-01.C Check the target at execution

**Trace.** Compare approved action, artifact, target and permitted data flow with the resolved tool arguments, recipient list, model calls, exports and triggered jobs where relevant. For rules covering new files compare matching paths before and after startup. Compare repeated model decisions under equal grants where available.

**Flag.** Changed inputs carry an old approval into a new effect, a triggered job crosses a data or release boundary, or the same rule allows forbidden requests intermittently. Missing execution details leave the path unverified.

**Keep.** A destination check can cover multiple callers. A change outside the approval's scope, such as a display label, need not invalidate it.

**Fix.** Check the disputed value at the last enforceable boundary. Verify the original request still works and the changed target, late file or unauthorized transfer stops.

### PLT-01.D Check indirect authority

**Trace.** Follow worker-controlled inputs into privileged workflows. Compare the independent decision with what the final job actually published, including the merged revision or the delivered document and recipients.

**Flag.** The worker can approve its own action despite required separation, change who must approve it or trigger an unauthorized publication. An empty publication log leaves refusal untested.

**Keep.** Host rules can invalidate stale approvals. A separate trusted workflow may retain publication rights. Follow the owner's policy on edits that leave approval valid.

**Fix.** Protect the affected decision or withhold publication credentials from the draft job. Verify an otherwise valid unapproved request and a disallowed post-approval edit both stop while an approved request proceeds.

### PLT-01.E Withdraw access when work changes or ends

**Trace.** Compare assignment changes, completion, failure and cancellation times with session closure, renewal, child grants and later destination requests. Separate newly initiated calls from earlier calls that finished late.

**Flag.** A worker can still use or renew withdrawn rights after a scope change or stop. An expiry setting alone leaves the actual cutoff unverified.

**Keep.** A service that blocks all further use by the ended run can retain its own independent application credential.

**Fix.** Close the remaining route. Check refusal through the old session and its delegate after narrowing and after a stop. Confirm that a still-authorized action succeeds.
