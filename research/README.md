# Research

Start here when a talk, article or repository changes how you think about engineering. This is the optional reading list. A source can inform several handbooks without becoming a rule in any of them.

## Local inbox

From a full checkout, run `python tools/intake.py --watch` or use `python tools/intake.py` for a single scan. In `research/inbox/`, save a Windows .url shortcut or put one bare public HTTPS URL per line in a UTF-8 .txt or .md file up to 128 KiB. Wait for two stable scans. The watcher uses no model while idle. Stop it with Ctrl+C or create `.intake/STOP`. Remove that file before restarting.

Only submit material you can share with the configured providers. The folder is local and Git-ignored. URL checks catch obvious private addresses and secrets but cannot establish that a link is public. Keep signed, internal and personal links out. Runs consume the signed-in CLI accounts' quotas.

1. The reader skips known URLs. For X it sends only the post ID to FxTwitter and checks the post and quoted source. For attached X videos, YouTube and direct video links, the shared `watch` skill downloads temporary media locally. It uses captions or your configured transcription backend and samples up to 12 frames per clip. Configure local WhisperX if audio must stay on your machine.
2. The reader compares the chapters, full catalogue, templates, procedures and audit skill. A decision already explained in a reference counts as covered. Reviewers see the full text of mechanisms named in the proposed difference. It records a duplicate or unrelated item as **skip**, existing guidance as **covered** and a promising unresolved idea as **research** in the local receipt. For a change, it names a decision that would differ and a test with a valid counterexample. Clarifications, limits and stronger checks replace existing guidance. Only a distinct decision can add prose. When a previous approach loses to a simpler one, the reader can propose **supersede** or **retire** with the observed before, after and control results. A test someone intends to run is insufficient. Include dependent edits in the same vote. Astra 6.3 High, Fable 5.2 High and Neon XHigh independently see the same proposed edit, destination chapter or mechanism, chapter audit checks and source evidence. For video each receives the transcript and sampled images. A voter describes a timestamped observation. Missing material evidence means **incomplete**. Two yes votes apply the complete reviewed change automatically. A separate Neon critique has no vote.
3. The watcher writes only the reviewed passages. It may retire standalone chapter prose. It preserves required audit fields and permanent IDs. It serializes writes, stops on a changed destination and rolls back its own edits if validation fails. On restart, an interrupted change with no completed receipt is rolled back where the text still matches what the watcher wrote. A completed receipt keeps the edit and prevents a second vote. The local `.intake/` receipt records the result, reasons and media coverage. An **applied** result is already in the local Markdown. No second vote or human approval follows. Git publishing stays separate. To retry an incomplete run, move its receipt outside the folder and run one scan.

## Review a link

1. **Check for an earlier source.** Run `python tools/handbook.py source "URL"` in the repository. This local lookup recognizes common video and post URLs and strips tracking parameters. For a new upload, compare the speaker, recording date, examples and distinctive transcript passages before counting it as independent evidence. Prefer the original. If the original is unclear, say so.
2. **Extract the decision.** What failed, under what conditions, and what did the practitioner change? Record the demonstrated outcome and the most plausible alternative explanation. Separate observations, predictions and personal preferences.
3. **Look for disagreement.** Check who produced the evidence, whether it still matches the current system and whether another team can reproduce it. A release count or a popular repository cannot answer those questions. Find the existing ID or chapter. Look for independent replications and a counterexample. Several people repeating one launch post count as one source. Convergence earns a test. A single clear counterexample can narrow an existing rule.
4. **Choose a disposition.** Ignore duplicates and out-of-scope material. Link supporting evidence once. A first-hand example can support a conditional suggestion or experiment without a benchmark. Say what someone observed, what remains uncertain and how to test it. Keep unverified claims of improvement in research. Include guidance only if it affects an engineering decision. State when to use it and how to tell if it fails.
5. **Try removing something.** Compare the simpler approach on a real failure and a valid alternative. If a rule survives only because of a specific model, harness or vendor, keep that detail here and specify when to revisit it. Retire redundant rules without reusing their IDs.

For an unresolved claim, keep one short note under `research/` with the original URL, competing evidence, affected IDs, next experiment and what would change the decision. Reference the note from this index. Keep private sources and raw transcripts out of published work.

**Example.** A talk recommends five agents to review every change. The durable question is whether a reviewer independent of the author catches faults that would otherwise escape. Replay known faults and clean changes under ENG-M40. Compare missed faults, false alarms, wait time and cost with one reviewer. Do not prescribe a number from the talk.

**Scope test.** If an agent run cannot be linked to the revision it verified, explain how to record the revision, outcome and evidence. A tutorial on configuring a particular monitoring dashboard belongs in the tool’s own documentation.

## Engineering sources

The numbers below are engineering chapters. M numbers identify proposed mechanisms inspired by these sources. The speakers did not prescribe the entire catalogue.

| Source | What to inspect | Applies to |
|---|---|---|
| [Lauren Tan · All Code Is Slop (Except Mine)](https://www.youtube.com/watch?v=O_zcc6Xl12g) | How architecture prevents recurring mistakes, how to verify behavior and when to model a state machine. The replay used English captions. At 14:36, faster startup comes with higher idle memory use. | 1–5, ENG-M11, ENG-M39 |
| [Lauren Tan · longer session](https://x.com/0xSoural/status/2121966479369212299) | Building a product control tool, learning from failed runs and keeping changes reversible. At 27:12, a fix on the main branch still needs a release. | 1, 4, 6, 8–10 |
| [Cursor · pstack](https://github.com/cursor/plugins/tree/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack) | Reviewed snapshot. Compare how the skills and automation restrict writes, maintain verification and test edits to instructions. | 3–10, ENG-M39, ENG-M40 |
| [Addy Osmani · How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | Protect checks from the change being judged and assess reviewer quality. | 4, 6, ENG-M35, ENG-M40 |
| [Matt Pocock · Codebase design](https://github.com/mattpocock/skills/tree/7dd7987c1ed67ba8703b93955830fc755546ec21/skills/engineering/codebase-design) | Compare interface designs. Decide when adapters justify another abstraction. | 2, 5, 7, ENG-M7, ENG-M28 |
| [@_khrus · deepening modules](https://x.com/_khrus/status/2118971805885239777) | Review touched modules and schedule deeper maintenance where useful. | 2, 10, ENG-M4, ENG-M34 |
| [Zonder Labs · Why is AI Slop so Frustrating to Read?](https://zonderlabs.com/slop) | Detect writing that sounds clear but leaves readers without a decision. | 9, Reference C |
| [@elianiva_ · formal verification](https://x.com/elianiva_/status/2122227548893610250) | One practitioner example of formal checks and statecharts. | 5 |
| John Ousterhout · *A Philosophy of Software Design* | Module depth, encountered through Pocock and @_khrus. The book was not reviewed directly. | 2, ENG-M4 |
| [AWS Events · How the most advanced teams manage the full SDLC on an agentic stack](https://www.youtube.com/watch?v=4Qek_jhSWsI) | Review queues, previews and the cost of accepted outcomes. The shared computer at 47:51 motivates Chapter 10’s permission test. Chapter 5 uses illustrative figures. | 1, 4, 5, 10 |

## Evidence about scale

These studies suggest questions for a local trial. Agent volume, output volume and useful results measure different things.

| Source | Question to test | Applies to |
|---|---|---|
| [Anthropic · How employment is changing](https://www.anthropic.com/research/employment-at-anthropic) | Who spends time reviewing, repairing or waiting after a team automates a task? The company's adoption was not random. | 1, 10 |
| [Anthropic · Expectations for the future](https://www.anthropic.com/research/expectations-for-the-future) | Which statements reflect expectations and which describe observed work? | 1, future organizational research |
| [Anthropic · Evidence from scaling agents](https://www.anthropic.com/institute/scaling-agents) | Does more parallel work shorten time to the same verified result? What does coordination cost? Can a reviewer tell who sent a message under a shared identity? | 1, 5, 8, 10 |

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
