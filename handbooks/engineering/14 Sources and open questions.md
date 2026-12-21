# Sources and open questions

The handbook proposes 40 mechanisms. The project has no field validation of the full set operating together. Use a real task to test the relevant decision and preserve working alternatives. A complete audit accounts for every applicable outcome. It does not require installing every mechanism.

## What does the handbook assume?

| Assumption behind the examples | How to check it | What to do when it fails |
| --- | --- | --- |
| Tools can trace references and exports. | Compare the graph with actual entry points, generated clients, aliases, runtime loading and external consumers. | Bound the result to resolved edges. Inspect missing paths by hand before deleting a public symbol. |
| Required checks cover each change. | Match merged revisions and direct pushes with job results and host rules. Check a rejected change too. | Keep human review where automated enforcement remains unproven. On a new project specify the first rejection to observe. |
| Owners can inspect the work in time. | Compare waiting drafts, age of evidence, actual decisions and reassigned reviews by team. | Limit starts to review capacity and keep guard changes pending for the authorized owner. |
| A passing example predicts useful behavior. | Withhold a nearby failure and a valid alternative. Compare what a fresh reader discovers with what the check reports. | Narrow the claim or repair the test. A complete list of answers cannot establish independent discovery. |

## Which practices does the handbook recommend?

| Question | Recommendation | See |
|---|---|---|
| Where do I document an interface? | Express its contract in types, tests and an example file. Put design decisions in the change description. | 2, 3, M22, M27, M29 |
| Does a test adapter count as a second adapter? | Yes, if the same contract suite covers it and the production adapter. | 2, M7, M24 |
| Can I ship a rule with its fixes? | A new rule may include only mechanical fixes that clear every violation without weakening existing checks. A human owner must approve and merge the change. | 5, M35, M38 |
| Can I ship an inline exception with code? | Only when the exception and its statement cannot be separated. Include just that statement and its exception. A human rule owner other than the author must approve and merge the change. | 5, M35, M38 |
| How do I judge module depth? | Use counts to select candidates. Review the decisions callers must still make and the behavior a rewrite must preserve. | 2, M2, M3, M19 |
| How many reviewers do I need? | Use one tuned reviewer per change. Before self-merge, use independent verifiers for new behavior, redesigns and large new diffs. | 8, M30 |
| Who chooses a design? | The agent scores designs against a rubric. If parallel designs converge, sharpen the constraints and rerun the comparison. The agent recommends one design and the owner confirms the choice in the design record. | 3, M27, M28 |
| What can execution zones share? | Share declarations only by default. With human approval, zones may share pure helpers in `src/shared/pure/` if the files pass M8. | 2, M14 |

## What remains open?

- Should M22 allow documentation comments on entry-point exports? It bans them by default. Compare fresh callers using an executable example alone with callers also given a short contract note. Check which group handles an unexpected error.
- Where should the platform boundary fall when an application uses a third-party framework? Trace a provider change through direct imports and one isolated adapter. Check which callers still need framework types.
- How should features register when a language cannot load code by file name? M12’s generated root remains untested.
- Do export budgets encourage agents to pack too many options into each export? In observe mode, M2 reports an export if it has more than 4 parameters or any on/off flag parameter. Both limits are suggested. Compare the choices callers make before and after the budget takes effect.
- How often should a team repeat the model comparison in chapter 7? The procedure covers changes to tools, models and tasks, but sets no fixed schedule.
- Who owns architecture rule files across teams? Compare the ownership map with actual approvals when two services share a rule. Identify who can decide a disputed exception.
- Should changes have a size limit? The handbook sets none. Compare changes to the same behavior with different splits. Check whether the reviewer could isolate a fault and whether a single change could be reversed safely.

Test these choices before standardizing them. For example, compare a generated registration root with the existing registration mechanism. Add independent contributions and an unknown kind in an isolated trial. Compare conflicts, discovery order and visible failures. Keep the simpler mechanism if the supported entries load exactly once and unknown contributions are handled as agreed.

## Where did these practices come from?

[Lauren Tan's five layers at 02:23](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=143s) informed the enforcement model. This handbook separates codebase structure from types to give six enforcement levels. The order supplies neither measured costs nor a sequence of permissions.

[The release comparison at 16:32](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=992s) distinguishes new defects from older ones. The report includes a severe pre-existing defect. Keep severity and introduction separate when prioritizing fixes. A finding in a comparison run still needs evidence of repair in the delivered build.

[Uber's skill evaluation](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/) and the [pstack evaluation procedure](https://github.com/cursor/plugins/blob/67f6abcbeaa4b549c30f7fd7074424b3f747dcab/pstack/skills/poteto-mode/playbooks/eval.md) suggest comparing ordinary tasks with and without changed guidance. One is a deployment account and the other describes a procedure. Neither establishes the benefit of an instruction in another project.

The 100-service migration, its pause rule and the separate cost comparison in chapter 10 are illustrations. Use local release evidence before drawing a conclusion about reliability or cost.

See the [research index](../../research/README.md#engineering-sources) for the talks, repositories, articles and limitations behind the handbook.
