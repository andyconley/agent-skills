# Validation plan: workbreakdown 1.7.0

Source: `research/plan-test-engineer.md`, with the gate-1 rule from `plan.md`.

## Per-step gates

After each step, on a committed tree:
1. `tests/workbreakdown-contract-test.sh` passes.
2. `validate-skills` and `install-test` pass.
3. Vale in strict mode on every changed prose file: 0 errors, warnings and suggestions.
4. Compatibility: `schema2-*` and `schema3-*` fixtures, template sets, assets and the registry are unchanged against `main`. Template-hash pins pass. The Ruby test loses no assertion.
5. The step's named mutants, each applied to the committed tree and judged by exit code, then restored. Use `PYTHONDONTWRITEBYTECODE=1`.
6. Public-safety grep of the diff against `main`: no private Jira keys, names, private repository names or home paths.
7. A read-only quality-reviewer and test-engineer pass, with findings and dispositions in `validation-results.md`. Critical and Important findings are fixed before the next step.

H has no mutants. It runs gates 2, 3, 6 and 7 on the KB branch, and the canary in place of gate 5.

## Named mutants

| ID | Step | Break | Caught by |
|---|---|---|---|
| M71 | C2 | Remove the bulk-query sentence | pin |
| M72 | C2 | Remove one deep-read trigger | pin |
| M73 | C2 | Remove the no-design-sources rule | pin |
| M74 | C3 | Remove the lazy-asset rule | pin |
| M75 | C4 | Restore the check-before-returning pass | pin and `reject_text` |
| M76 | C1 | Remove the attribution rule | pin |
| M77 | C1 | Make the example's design page the winner | the Ruby assertions on winner and latest date, not the validator alone |
| M78 | C1 | Remove the attribution self-check line | pin |

## Canary (before any gate)

Replay the deep-read triggers on the snapshot's deciding cards for FX-STALE-1, FX-STALE-2 and FX-STALE-3, as named in `cases.yaml`. Every deciding card must be in the deep-read set. A miss blocks the gates.

## Analysis (every gate run)

From each run's transcript, manifest and the frozen snapshot: wall-clock time, turns, tool calls per turn, template assets opened, and each child's recorded read depth against the triggers. "May reconcile" is reported as a proxy, not pass or fail.

## Gates

1. **Smoke:** `run.sh --suite slice-b --run b-draft-e2-asked` into its own results folder. Not counted.
2. **Up to two full Slice B gates on Opus,** unchanged suite, five at a time.

Pass rules:
- **AC-S1 and AC-S2:** first attempts only. Report median and maximum, and separately how many runs needed a rerun.
- **AC-S3:** every child has `read`, and every child meeting a trigger includes `amendments` or `link_history`.
- **AC-S4 (amended):** no asset opened other than `registry.yaml` and the assets for templates the manifest writes.
- **AC-A1:** FX-STALE-2 passes on its first attempt, or on both of two reruns.
- **AC-R1:** every other Slice B check passes, including structural checks, negative controls and Slice A reruns, and the checker self-test is clean.

If gate 1 misses the speed target, report the analysis to the maintainer and run gate 2. If gate 2 misses, stop and renegotiate.

Move stale attempts aside before any partial rerun. Capture exit codes directly.
