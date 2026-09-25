# Acceptance-criteria amendments: workbreakdown efficiency

These amendments qualify the approved `acceptance-criteria.md`, which stays unchanged. They were decided by the maintainer during solutioning.


- **2026-09-25, AC-S4.** The criterion becomes: no gate Draft opens a template asset other than `registry.yaml` and the assets for templates on which its manifest writes a description.
- **2026-09-25, AC-S5 dropped.** Assets are read lazily, so no rule text moves out of them.
- **2026-09-25, the constraint "only the skill".** It is relaxed for one measurement-neutral change. The private release check's workspace `prepare` step also writes a per-Epic bulk file, which stands in for one Jira search that returns every child with its comments and change history. No check, expectation, snapshot, or answer key changes.
