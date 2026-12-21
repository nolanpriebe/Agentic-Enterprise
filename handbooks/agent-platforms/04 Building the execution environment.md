# 4. Building the execution environment

<a id="plt-08"></a>

[Contents](00%20Start%20here.md) · [PLT-08](#audit) · [5. Authority and trust](05%20Authority%20and%20trust.md) →

A worker that can run a project’s build can also run code from that project. Design the environment around what that code can reach. A new checkout separates source files. It does little for a browser profile, a writable package cache or a test database shared by every job on the host.

Start with a disposable local container or virtual machine when the data and tools are allowed there. Use an existing hosted runner when credentials must stay off laptops, jobs must continue after sign-off or several teams need isolation from one another. Test the actual mounts, accounts, network routes and cleanup on every host you intend to use.

## Give each process only the access it needs

Keep the code that enforces policy outside the area the worker can modify. A practical first implementation uses a trusted launcher, a restricted workspace for the build and a protected job for publication. The same CI system can supply all three. Decide which process makes each external call before setting network rules.

| Component | What it needs | What to keep away |
| --- | --- | --- |
| Launcher | Resolve a trusted runner image and policy, fetch the exact input revision and allocate private storage. | Never run a repository setup script under the launcher’s host account. |
| Harness | Read approved context, call the metered model endpoint, invoke allowed tools and report events to the controller. | Keep the credential that issues grants and any unrestricted service token outside the harness. |
| Build and test processes | Write in a private working copy, home and temporary directory. Read dependencies from a trusted mirror and reach only assigned test services. | Exclude personal profiles, host credential helpers, host management sockets, cloud metadata and unrelated networks. |
| Publishing connector | Receive a candidate reference, check the run’s current permission and reach the assigned destination. | Do not execute build code with publishing credentials. Make the connector inaccessible for operations beyond this assignment. |
| Verifier | Read the protected check result and actual destination record. | Keep evidence used to authorize publication outside worker-writable files. |

This split lets the build reach only the package mirror when it needs no other service. The harness can still call the model. The connector can still reach the repository. If all three run in one process with the same access, a rule written for the build alone does not describe the effective boundary. Either reduce what the combined process can reach or move the sensitive operation out.

For each tool call, the harness checks the tool name, argument types and target against the assignment. A read tool can restrict a path to the checkout after resolving links. A shell tool can start other programs, so the operating system must enforce its file and network limits too. Send the model only the permitted portion of the result. A passing network rule for the model endpoint says nothing about which customer records may appear in a request.

## Make a clean run reproducible

Give the attempt its own working copy at a known revision, temporary directory, home, browser profile and test namespace. Start with an explicit list of environment variables. A read-only dependency cache can be shared when its publisher is trusted, its contents are safe for every reader and its key covers the lockfile and toolchain. Give jobs a private place to write new entries. Never let an unreviewed build populate the cache used by a privileged release.

Build the application from the candidate and give its preview a unique address. Point the tests and log queries at that instance. For browser tests, bind the profile and debugging port to the run. Check which process owns the port and which build is serving it. Stop if the intended preview is missing instead of silently falling back to the developer’s open window. If two workers both open the host’s default preview, a screenshot can prove that *a* fix worked while saying nothing about the candidate being judged. [OpenAI’s harness engineering account](https://openai.com/index/harness-engineering/) describes separate application instances and temporary logs and metrics for each worktree. Check absolute paths and external services separately. They may still be shared.

Before discarding the environment, save the minimum evidence the next person needs. Record task and attempt, input and candidate revisions, runner image, dependency lock, loaded harness and tool versions, policy, relevant check results, destination references and exit reason. Keep sensitive payloads out of general logs.

For a hosted-only failure, reproduce the candidate with the same image and dependency versions where authorized. Compare the actual test command, discovered cases, service versions and permitted routes. If the protected dataset cannot leave the host, reproduce with a reduced fixture or rerun in an approved test environment. A local success on a substitute input leaves the protected case open.

## Design shutdown before enabling unattended runs

A timeout can stop the harness and leave a database, file watcher or detached test server running. Start the worker and its descendants in a unit the host can destroy, such as a disposable virtual machine or a container with its own process namespace and enforced resource limits. Bound CPU, memory and disk where one worker could starve its neighbors. Use an external timer that continues when the model stalls.

The host should stop accepting new calls, terminate the execution unit, verify that it is gone and discard private state even on failure. Track sibling containers and remote builds by run ID. They need their own cancellation path if the assignment requires them to stop. [OpenAI’s sandbox description](https://openai.com/index/inside-the-codex-sandbox/) explains how restrictions follow child processes. A separate job launched through a service API runs under that service’s controls.

If cleanup fails on a reusable runner, withhold it from further assignments until reset. Preserve the failure record outside the workspace. [Chapter 5](05%20Authority%20and%20trust.md) covers ending access. [Chapter 6](06%20State,%20continuity%20and%20recovery.md) covers requests that may already have changed another system.

## Rehearse a stop and a second run

An authorized platform owner can use a disposable clone and synthetic data for this exercise. Try it on the least complex host first.

1. Start a build with a known revision, a harmless marker in its private home, a background helper and a long test. Give the job a fifteen-minute timeout for this exercise. Verify a permitted dependency read and a denied request to a controlled test endpoint. Confirm the reason for denial.
2. Stop the job from outside the harness. Inspect the host and any delegated test service for live work. Check that a neighboring job still sees its own preview and logs. Repeat with the timer expiring and with an unexpected worker exit.
3. Start a second job on the same pool. Check that it sees neither the marker nor the earlier session, files or processes. Locate the old run’s record from outside the workspace. Verify a normal build still completes.

Compare the guarantees each host promises. A local job that returns a patch may have no path to the repository. A hosted job may use a restricted connector. Both can meet the same isolation requirement. Keep a single local setup when it meets the need. If just one build needs additional access, approve a separate profile for that build and leave the default narrow.

[Continue to chapter 5](05%20Authority%20and%20trust.md) →

**Capability.** On each host, jobs use isolated state and reach only the tools and services they need. The host enforces limits and leaves a clean environment for the next run.

## Audit

**Scope.** Bound the runner pools, host types, profiles and versions in use or proposed. Use one item per materially distinct execution environment, including local launchers, reusable workers, remote tools and privileged exceptions.

**Inventory.** Match launcher settings, runner registrations, images, mounts, network policy and tool definitions to job histories, active process or service inventories, access records and cleanup reports. Identify the actual host behind each alias and retain unexplained or retired profiles still running.

**Gaps.** A container label, clean checkout or successful exit cannot establish isolation. Missing host evidence, hidden network rules or absent failure records leave the affected property unknown. Do not infer interference from identical paths in separate namespaces.

**Coverage.** Cite each profile’s build, effective restrictions, observed job and teardown evidence. Group hosts only under shared proof. Record unexamined pools and permission limits. On a new runner distinguish static exposure from untested behavior and name the smallest owner rehearsal needed.

### PLT-08.A Separate workspaces and shared state

**Trace.** Follow resolved mounts and paths for home, temporary files, browser state, caches, test services, previews and logs. Match profile, endpoint, process owner and build to the intended candidate across concurrent and successive jobs.

**Flag.** One job can read another’s private files, alter trusted inputs or present a different build’s results as its own. A shared name alone leaves reach unresolved.

**Keep.** Private namespaces, a proven reset or a trusted read-only cache can preserve separation. A single locked preview suffices when the right build is loaded and no private state survives.

**Fix.** Isolate the leaking path or bind the preview to the run. Verify distinct markers and candidate outputs during overlap and after reuse, preserving permitted cache reads.

### PLT-08.B Establish what code and tools can reach

**Trace.** Map the launcher, harness, shell, child processes and remote tools to effective accounts, inherited variables, sockets, mounts and network destinations. Compare policy with permitted and denied requests and the data actually sent.

**Flag.** Build code can reach a host credential store, change enforcement settings, transmit excluded context or use an alternate route around a restriction. A failed request with no denial reason leaves enforcement uncertain.

**Keep.** A protected harness can use the model endpoint while a separate build reaches only its mirror. A separately authorized profile can allow a required service.

**Fix.** Remove the exposed mount or inherited access, or separate the sensitive tool. Verify a permitted build and model call alongside a blocked route from the build and a descendant.

### PLT-08.C Verify limits and shutdown outside the harness

**Trace.** Compare active limits with usage and recorded manual stops, timeouts and crashes. Follow each run ID into process groups, detached helpers, sibling containers and delegated jobs. Check host cleanup and the next assignment.

**Flag.** Required work continues after shutdown, one job exhausts a protected neighbor’s resources or a runner returns to service with private state intact. A parent exit alone leaves cleanup unverified.

**Keep.** Destruction of a disposable host can settle local cleanup. Independently owned remote work may continue if explicitly permitted, bounded and traceable.

**Fix.** Include the missed process or remote job in the stop path and withhold failed resets. Verify a normal exit, forced stop and timeout with a clean successor and an unaffected neighbor.

### PLT-08.D Compare promised behavior across hosts

**Trace.** Match the same workload to its input and candidate, loaded image and tools, check selection, effective time and spend controls, exit reason and retained result on each supported profile. Compare approved differences and known failures.

**Flag.** Moving hosts silently drops a required limit, changes the check or leaves no way to identify the tested candidate. A missing replay on a restricted host leaves equivalence unverified.

**Keep.** Different formats, more restrictive policies and hosted-only testing are valid when the required controls hold and the result remains attributable. A local-only deployment needs no hosted counterpart.

**Fix.** Pin the missing dependency, restore the omitted limit or retain the missing reference. Compare the same failing and passing candidates on eligible hosts and confirm each produces the expected evidence.
