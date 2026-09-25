# Acceptance-criteria amendments: workbreakdown efficiency

These amendments qualify the approved `acceptance-criteria.md`, which stays unchanged. They were decided by the maintainer during solutioning.


- **2026-09-25, AC-S4.** The criterion becomes: no gate Draft opens a template asset other than `registry.yaml` and the assets for templates on which its manifest writes a description.
- **2026-09-25, AC-S5 dropped.** Assets are read lazily, so no rule text moves out of them.
- **2026-09-25, the constraint "only the skill".** It is relaxed for one measurement-neutral change. The private release check's workspace `prepare` step also writes a per-Epic bulk file, which stands in for one Jira search that returns every child with its comments and change history. No check, expectation, snapshot, or answer key changes.

## Maintainer rulings after the smoke run (2026-09-25)

- **AC-S2 counts tool calls.** "Turns per gate Draft" means tool calls, the unit the definition's evidence measured, not model responses.
- **Gate 1 runs despite the smoke miss.** The smoke Draft took 11.1 minutes, of which about 4 minutes was writing the final answer. The speed targets in AC-S1 and AC-S2 will be renegotiated on gate 1's data, and output trimming (R-S5) stays deferred to a later release.
- **Gate 1 is the only gate (maintainer, 2026-09-25).** 1.7.0 ships on gate 1's result, with no second gate. The speed target is set from gate 1's data, and a judged check that misses becomes a learning item, not a blocker. Future workbreakdown releases validate lightly: smoke runs of only the cases a change touches, one review per release, and the full gate only for contract or Apply changes.
