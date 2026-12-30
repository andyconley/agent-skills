# Acceptance-criteria amendments: workbreakdown efficiency

These amendments qualify the approved `acceptance-criteria.md`, which stays unchanged. They were decided by the maintainer during solutioning.


- **2026-09-25, AC-S4.** The criterion becomes: no gate Draft opens a template asset other than `registry.yaml` and the assets for templates on which its manifest writes a description.
- **2026-09-25, AC-S5 dropped.** Assets are read lazily, so no rule text moves out of them.
- **2026-09-25, the constraint "only the skill".** It is relaxed for one measurement-neutral change. The private release check's workspace `prepare` step also writes a per-Epic bulk file, which stands in for one Jira search that returns every child with its comments and change history. No check, expectation, snapshot, or answer key changes.

## Maintainer rulings after the smoke run (2026-09-25)

- **AC-S2 counts tool calls.** "Turns per gate Draft" means tool calls, the unit the definition's evidence measured, not model responses.
- **Gate 1 runs despite the smoke miss.** The smoke Draft took 11.1 minutes, of which about 4 minutes was writing the final answer. The speed targets in AC-S1 and AC-S2 will be renegotiated on gate 1's data, and output trimming (R-S5) stays deferred to a later release.
- **Gate 1 is the only gate (maintainer, 2026-09-25).** 1.7.0 ships on gate 1's result, with no second gate. The speed target is set from gate 1's data, and a judged check that misses becomes a learning item, not a blocker. Future workbreakdown releases validate lightly: smoke runs of only the cases a change touches, one review per release, and the full gate only for contract or Apply changes.

## Maintainer ruling after two gates (2026-12-08)

The release ships as 1.8.0 after main moved past 1.7.x. Both full gates ran on claude-opus-5-5 and missed AC-S1: gate 1 had a median of 5.9 minutes and a maximum of 10.4, and gate 2 had 6.3 and 9.5. AC-S2 also missed. It counts tool calls, and the median was 56 tool calls per Draft in each gate, against 30. By model response the median was 20 in gate 1 and 22 in gate 2.

- **AC-S1 is renegotiated (decision 4).** The median Draft time must be 7 minutes or less, and no Draft may take more than 11. The new target comes from the 18 Draft first attempts across both gates, which had a median of about 6.2 minutes and a maximum of 10.4. The 1.6.0 baseline was a median of 8.0 and a maximum of 14.1.
- **AC-S2 is renegotiated (decision 4).** The median Draft makes 60 tool calls or fewer. Both gates had a median of 56, and the 1.6.0 final gate used 44 to 89 tool calls per Draft. AC-S2 still counts tool calls, not responses.
- **The 5-minute target is still the goal.** Output trimming (R-S5) is the next lever for it, in a later release.
- **The Spike reviewers flake is fixed before the release.** In one gate 2 attempt, a Draft wrote a Spike's reviewers as one comma-joined string. The contract now says the value is a list, and a regression test rejects the string form.
