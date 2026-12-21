# Research

This optional reading list serves all three handbooks. A source can inform several decisions. Publish guidance once, where the decision belongs. Engineering covers software behavior and the codebase. Agent Platforms covers shared execution and authority. Measurement & Adoption covers claims about organizational results.

## Local inbox

Run `python tools/intake.py --watch` in a full checkout. Drop public HTTPS links into `research/inbox/` as Windows shortcuts or one link per line in UTF-8 `.txt` or `.md` files up to 128 KiB. Markdown links and bullets work. The watcher waits for two matching scans and uses no models while idle. Stop with Ctrl+C or create `.intake/STOP` and remove it before restarting.

| To do this | Run |
| --- | --- |
| Submit one new link directly | `python tools/intake.py "URL"` |
| Scan the inbox once | `python tools/intake.py` |
| List unresolved ideas and the evidence still needed, offline | `python tools/intake.py --research` |
| Revisit one unresolved idea after new evidence arrives | `python tools/intake.py --research "URL"` |
| Retry unfinished submissions | `python tools/intake.py --retry` |
| List indexed sources and models offline | `python tools/intake.py --replay --plan` |
| Review the source tables again or resume a replay | `python tools/intake.py --replay` |
| Revisit one indexed link | `python tools/intake.py --replay "URL"` |

Submit only public material you can share with the configured providers. Keep signed, internal and personal links out. The inbox and receipts stay local and Git-ignored. Live runs consume your signed-in CLI quotas.

**What the reviewers receive.** The reader collects the page text and supported figures, or uses public web search when direct reading fails. GitHub links select the named file, a subtree at the linked revision or the root README. Large subtrees are summarized by file. For X, the reader sends the post ID to FxTwitter and checks posts, quoted posts, attached articles and their media. Posts with more than four images or four clips remain incomplete. Converting PNGs requires ffmpeg. The shared `watch` skill uses captions or configured transcription and samples up to 12 frames per clip. Reviewers receive the same evidence and identify their visual observations. Missing material evidence leaves a source **incomplete**.

**When a figure helps.** Astra can propose a diagram when the order of a handoff or the difference between decision paths is easy to miss. The chapter explains the takeaway and links to the figure. A single set of labels produces both the SVG and a text table. A small caption links to the submitted source and states the limits of the example. The reader can use a source image as evidence without reproducing it. If a figure fails validation twice, the reader can submit the paragraph alone. Saving a new SVG requires hard links on the same filesystem as the local receipts.

**Where a link goes.** Drop it once. The reader checks all three handbooks and picks the decision most affected. For example, a retry could expose a duplicated business rule (Engineering), a second write by a replacement worker (Agent Platforms) or two deliveries counted for one order (Measurement & Adoption). One proposal can change only one book. Other observations stay in the local receipt.

**When nothing changes.** Ordinary submissions skip known links. Generic or recycled advice gets **skip**. Existing guidance gets **covered**. A useful idea with uncertain evidence or no clear home stays in **research**. Use `--research` to revisit it. Use `--retry` for an interrupted review or missing evidence.

**Before voting.** A separate read compares the draft with all three books and earlier proposals accepted in the same replay. Would the same task now have two answers? For example, a slow rollback is still reversible. Requiring approval for every slow rollback would contradict the existing stop rule. A duplicate gets **covered**. An unresolved conflict stays in **research** with the passage and reason. Invalid checks remain **incomplete**. Reviewers see the relevant passage and make their own judgments.

**What the vote decides.** Astra proposes a change and, when useful, a diagram. Two of three reviewers must approve the decision, its placement and any dependent edits. Retiring or superseding advice also requires observed results and controls. If two reject the illustration, the same round needs two explicit approvals for the text alone to proceed.

**Who writes it.** Neon explains the approved decision in plain language. It can split a dense passage into short paragraphs. The approved diagram, targets and operations stay fixed. Astra and Fable independently check that a reader would still know what to do, how to test it and when to make an exception. They can flag a misleading rewrite without reopening the original decision.

**What lands.** If either check finds a problem, Neon gets one correction and both read it again. Missing checks or unresolved problems leave the submission **incomplete**. A deletion with no new prose skips editing. The tool applies the checked text automatically and saves both versions locally. Git publishing stays separate.

**Replay.** The command reads the public source tables below, independently of inbox receipts. It checkpoints each decision in `.intake/`. Run it again after an interruption to resume and retry incomplete sources. A changed handbook, source list or model ID starts a new comparison. Set `INTAKE_ASTRA_MODEL`, `INTAKE_FABLE_MODEL` or `INTAKE_NEON_MODEL` to test a replacement. Use `--replay --fresh` when the evidence changed at an existing URL or a provider updated the same model name.

Intake checks the handbook before spending quota and validates it again after editing. Before writing, intake and replay check that the handbooks still match what the reviewers read. Compatible edits apply together. Identical edits land once. Competing changes to one paragraph stay out, including their dependent edits. The command reports conflicts and incomplete sources with a nonzero exit. If validation fails or a write is interrupted, recovery restores only text that still matches what intake wrote.

## Review a link

**Finding new sources.** When scouting for new material, start with the research, engineering and blog posts of Anthropic, OpenAI, Google DeepMind, xAI (Grok) and SpaceX. Include first-hand accounts from Silicon Valley startups, articles, talks and bookmarks shared for review. Use the original publication date. Search the past six months and extend to nine months only for especially relevant work. Skip duplicates and send relevant originals through the same intake and voting process regardless of publisher. This age limit applies only to new discoveries.

1. **Check for an earlier source.** Run `python tools/handbook.py source "URL"` in the repository. This local lookup recognizes common video and post URLs and strips tracking parameters. For a new upload, compare the speaker, recording date, examples and distinctive transcript passages before counting it as independent evidence. Prefer the original. If the original is unclear, say so.
2. **Extract the decision.** What failed, under what conditions, and what did the practitioner change? Record the demonstrated outcome and the most plausible alternative explanation. Separate observations, predictions and personal preferences.
3. **Look for disagreement.** Check who produced the evidence, whether it still matches the current system and whether another team can reproduce it. A release count or a popular repository cannot answer those questions. Find the existing ID or chapter. Look for independent replications and a counterexample. Several people repeating one launch post count as one source. Convergence earns a test. A single clear counterexample can narrow an existing rule.
4. **Choose a disposition.** Ignore duplicates and out-of-scope material. Link supporting evidence once. A first-hand example can support a conditional suggestion or experiment without a benchmark. Say what someone observed, what remains uncertain and how to test it. Keep unverified claims of improvement in research. Bring a lesson from any field into the owning handbook only when using an agent changes the decision. State when to use it and how to tell if it fails.
5. **Try removing something.** Compare the simpler approach on a real failure and a valid alternative. If a rule survives only because of a specific model, harness or vendor, keep that detail here and specify when to revisit it. Retire redundant rules without reusing their IDs.

Unresolved submissions stay in the local receipt. If a public question is worth sharing, add one row here with the original source, affected decisions and the evidence that would settle it. Keep private sources and raw transcripts out of published work.

**Example.** A talk recommends five agents to review every change. The durable question is whether a reviewer independent of the author catches faults that would otherwise escape. Replay known faults and clean changes under ENG-M40. Compare missed faults, false alarms, wait time and cost with one reviewer. Do not prescribe a number from the talk.

**Scope test.** A reviewer cannot tell which revision an agent verified. Engineering explains how to match the result to the revision. If two runs shared a log and mixed their evidence, Agent Platforms covers how to distinguish them. If both runs counted as deliveries, Measurement & Adoption covers how to count the request once. Dashboard setup belongs in the tool’s documentation.

## Engineering sources

Bare numbers refer to Engineering chapters and ENG-M numbers to its proposed mechanisms. PLT and MEA identify Agent Platforms and Measurement & Adoption chapters. These references show where to test an idea. The sources do not prescribe the catalogue.

| Source | What to inspect | Applies to |
|---|---|---|
| [Lauren Tan · All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g) | How architecture prevents recurring mistakes, how to verify behavior and when to model a state machine. The replay used English captions. At 14:36, faster startup comes with higher idle memory use. | 1–5, ENG-M11, ENG-M39 |
| [Lauren Tan · longer session](https://x.com/0xSoural/status/2121966479369212299) | Building a product control tool, learning from failed runs and keeping changes reversible. At 27:12, a fix on the main branch still needs a release. | 1, 4, 6, 8–10 |
| [Cursor · pstack](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack) | Reviewed snapshot. Compare how the skills and automation restrict writes, maintain verification and test edits to instructions. | 3–10, ENG-M39, ENG-M40 |
| [Addy Osmani · How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | Protect checks from the change being judged. Trace a known bug from the reviewer’s initial findings through verification to the final report. Where did it disappear? | 4, 6, ENG-M35, ENG-M40 |
| [Matt Pocock · Codebase design](https://github.com/mattpocock/skills/tree/7dd7987c1ed67ba8703b93955830fc755546ec21/skills/engineering/codebase-design) | Compare interface designs. Decide when adapters justify another abstraction. | 2, 5, 7, ENG-M7, ENG-M28 |
| [@_khrus · deepening modules](https://x.com/_khrus/status/2118971805885239777) | Review touched modules and schedule deeper maintenance where useful. | 2, 10, ENG-M4, ENG-M34 |
| [Zonder Labs · Why is AI Slop so Frustrating to Read?](https://zonderlabs.com/slop) | Detect writing that sounds clear but leaves readers without a decision. | 9, Reference C |
| [@elianiva_ · formal verification](https://x.com/elianiva_/status/2122227548893610250) | One practitioner example of formal checks and statecharts. | 5 |
| John Ousterhout · *A Philosophy of Software Design* | Module depth, encountered through Pocock and @_khrus. The book was not reviewed directly. | 2, ENG-M4 |
| [AWS Events · How the most advanced teams manage the full SDLC on an agentic stack](https://www.youtube.com/watch?v=4Qek_jhSWsI) | Review queues, previews and the cost of accepted outcomes. The shared computer at 47:51 motivates Chapter 10’s permission test. Chapter 5 uses illustrative figures. | 1, 4, 5, 10 |
| [OpenAI · Harness engineering](https://openai.com/index/harness-engineering/) | Each worktree ran its own app with separate logs. Can two agents reproduce different bugs at once and each show evidence from the right build? | 4, PLT-03 |
| [Uber · Evaluating agent skills](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/) | Concurrent sessions overwrote a shared commit message. A deployment skill gave seconds to an API expecting milliseconds. Replay the same prompts with and without the skill and compare errors as well as answers. | 9, PLT-03, PLT-04 |
| [Anthropic · Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) | On a simulated support desk, a mandatory second lookup cost more without improving results. Remove that instruction alone. Can the agent still detect a failed refund? | 8, 9, PLT-04 |
| [LangGraph · Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | LangGraph restarts the interrupted step. If the agent wrote to another system before pausing, check that system for a duplicate after resumption. | 10, PLT-02 |
| [Uber · JUnit migration](https://www.uber.com/us/en/blog/junit-migration/) | AI edits across multiple test files failed. Uber used automated rewrites and kept AI for debugging. Which cases can a rewrite handle while preserving the tests? | 3, 5, 7 |
| [Anthropic · Migrating the API to Rust](https://www.anthropic.com/research/migrating-api-to-rust) | Both versions processed the same model reply. An agent copied a tool description and passed the comparison without calling the service. Would an update to the description reach both versions? | 5, 6, ENG-M22 |
| [Anthropic · Our PRs doubled every 45 days](https://claude.dev/blog/our-prs-doubled-every-45-days/) | After approval, distinguish a requested edit from a change that adds risk. What evidence covers the merged revision in each case? Check incidents and reverts alongside human review time. | 6, ENG-M40, MEA-04 |

## Evidence about scale

These studies suggest questions for a local trial. Agent volume, output volume and useful results measure different things.

| Source | Question to test | Applies to |
|---|---|---|
| [Anthropic · How employment is changing](https://www.anthropic.com/research/employment-at-anthropic) | Who spends time reviewing, repairing or waiting after a team automates a task? The company's adoption was not random. | 1, 10 |
| [Anthropic · Expectations for the future](https://www.anthropic.com/research/expectations-for-the-future) | Which statements reflect expectations and which describe observed work? | 1, future organizational research |
| [Anthropic · Evidence from scaling agents](https://www.anthropic.com/institute/scaling-agents) | Figure 8 uses model estimates of human effort. What actually reached users? Does parallel work shorten time to the same verified result after coordination costs? Can a reviewer tell who sent a message under a shared identity? | 1, 5, 8, 10, PLT-01, MEA-01, MEA-02, MEA-03 |
| [Anthropic · The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) | Agent requests exhausted a shared quota and blocked merges. In a simulation, a read replica could be stale. Can urgent work proceed while reviewers still check the current revision? | 6, PLT-03 |
| [Pan et al. · HarnessTax](https://arxiv.org/abs/2612.05657) | Enabling subagents raised costs without improving success on one benchmark. On local tasks, what extra verified outcomes does another agent buy? | PLT-04, MEA-03 |
| [Brynjolfsson, Li and Raymond · Generative AI at Work](https://academic.oup.com/qje/article/140/2/889/7990658) | Gains from AI assistance varied with support staff experience. Did the two groups have a similar mix of experienced and new staff? | MEA-02 |

## How to maintain guidance

| Source | Idea to borrow |
|---|---|
| [Defense Standardization Program · Performance specifications](https://www.dsp.dla.mil/Policy-Guidance/FAQs/Performance-Specifications/) | Describe the required result and an objective test. Specify a method only when it matters. |
| [NASA · Requirements Verification Matrix](https://www.nasa.gov/reference/appendix-d-requirements-verification-matrix/) | Trace each mandatory requirement to its source and verification method. Chapter 6 accepts a direct link to the clause. |
| [NIST · Assessment procedures](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) | Tailor the depth of assessment to the risk. |
| [NIST · OSCAL profiles](https://pages.nist.gov/OSCAL/learn/concepts/layer/control/profile/) | Let a project select relevant requirements from a common catalogue. |

## Related implementations

These are precedents to compare, not dependencies. Their published experiments have not been independently reproduced here.

| Project | What to borrow | Limit |
|---|---|---|
| [Harness Engineering](https://github.com/lopopolo/harness-engineering/blob/trunk/sources/AGENTS.md) | Separate primary evidence, interpretation and operational playbooks. | Repeated sources can share one origin. |
| [Harness Score](https://github.com/paladini/harness-score) | Check claims about repository contents deterministically where possible. | A scanner cannot establish that a team actually runs a workflow. |
| [Redpanda Skills](https://github.com/redpanda-data/skills/blob/main/skills-sync-routine.md) | Compare changes upstream with affected guidance and evaluation cases. | Product-specific details expire quickly. |
| [Docker Skills](https://github.com/docker/skills/blob/main/catalog.yaml) | Version components within one shared repository. | A distribution version alone cannot identify which guidance changed. |
