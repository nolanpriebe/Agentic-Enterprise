# Sources and open questions

Test each mechanism in Reference A on your codebase and tune every threshold marked “suggested.” Much of the catalogue was designed for this handbook. The full set remains untested on a real codebase.

## What does the handbook assume?

- Tools can extract module exports and trace references between modules in every language you use. Most of Reference A depends on this.
- Each reviewable change has a machine-readable description. CI runs on every change.
- Human owners have time to review and approve changes to rules and guard files.

## Which practices does the handbook recommend?

| Question | Recommendation | See |
|---|---|---|
| Where do I document an interface? | Express its contract in types, tests and an example file. Put design decisions in the change description. | 2, 7, M22, M27, M29 |
| Does a test adapter count as a second adapter? | Yes, if the same contract suite covers it and the production adapter. | 2, M7, M24 |
| Can I ship a rule with its fixes? | A new rule may include only mechanical fixes that clear every violation without weakening existing checks. An inline exception may accompany only its own statement. Both require human approval and merge. | 3, M35, M38 |
| How do I judge module depth? | Use export counts, pass-through detection and clone counts as clues. The review skill makes the final judgment. | 2, M2, M3, M19 |
| How many reviewers do I need? | Use one tuned reviewer per change. Before self-merge, use independent verifiers for new behavior, redesigns and large new diffs. | 6, M30 |
| Who chooses a design? | The agent scores designs against a rubric and recommends one. The owner confirms the choice in the design record. If parallel designs converge, sharpen the constraints and rerun before recommending one. | 7, M27, M28 |
| What can execution zones share? | Share declarations only by default. With human approval, zones may share pure helpers in `src/shared/pure/` if the files pass M8. | 2, M14 |

## What remains open?

- Should M22 allow documentation comments on entry-point exports? It bans them by default.
- Where should the platform end in a third-party application framework? Allowing the framework package everywhere weakens M21 for that package.
- How should features register when a language cannot load code by file name? M12’s generated root remains untested.
- Do export budgets encourage agents to pack too many options into each export? In observe mode, M2 reports exports with more than 4 parameters or any on/off flag parameter. Both limits are suggested.
- How often should a team repeat the model comparison in chapter 8? The procedure covers changes to tools, models and tasks, but sets no fixed schedule.
- Who owns architecture rule files across teams? The handbook assumes one owner per file.
- Should changes have a size limit? The handbook sets none.

## Where did these practices come from?

See the [research index](../../research/README.md#engineering-sources) for the talks, repositories, articles and limitations behind the handbook.
