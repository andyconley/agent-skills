# Plan research: scope, stop points and traceability (product-manager)

## In scope / out of scope

**In scope (C1–C4, H, R):** attribution rule + worked example + self-check line (C1); bulk child-read rewrite of SOP step 1 + SKILL Draft line + batching instruction (C2); lazy asset reads (C3); single-pass self-check, merges after C1 (C4); harness `ALL.md` stand-in + private analysis script + canary + README line (H); VERSION 1.7.0, migration note, up to two gates (R).

**Out of scope:** fixture/snapshot/answer key/private checker changes (beyond the one measurement-neutral `prepare` addition); output trimming (R-S5, deferred); compact/partial manifest; a Draft-only rules copy; vendor/model/parallel-tool-call dependence; interactive-feel timing; Review/Audit/Apply changes outside shared rules; estimates; Jira writes.

## Step order and stop points

1. C1 (attribution) — independent, can land first or in parallel with C2/C3.
2. C2 (bulk read) — rewrites SOP step 1; touches step-1 pins.
3. C3 (lazy assets) — independent of C1/C2.
4. C4 (self-check) — **after C1**, since it shares a paragraph with C1's self-check line.
5. H (harness) — before any gate; **run the canary first**: replay deep-read triggers against FX-STALE-1/2/3. Stop if any deciding card falls outside the deep-read set — fix triggers before gating.
6. R (release) — smoke run (one FX-E2 Draft, uncounted) for an early speed reading, then gate 1.

**Stop points:**
- Canary failure (H, pre-gate): a deciding stale-design card missed by the deep-read triggers — stop, fix C2/C1 triggers, rerun canary.
- Smoke run far off target: no formal gate on it, but if the single smoke Draft is grossly over target, treat as signal to inspect before spending a gate — don't burn gate 1 blind.
- Gate 1 missing the speed target: run gate 2 (max two full gates); if gate 2 also misses, stop and renegotiate the target with the maintainer per decision 4 — don't ship past two gates.
- Any contract conflict (e.g., a pin or template-set/registry compatibility diff going non-empty): stop, AC-R2 fails, fix before continuing.
- Private data in a public diff: stop immediately — Jira keys, names, private repo names/paths must not land in public-suite pins, mutants, worked examples, or the migration note.

## Acceptance traceability

| AC | Chunk | Observable evidence |
|---|---|---|
| S1 (median <5min, max ≤8min) | R | Private analysis on gate transcripts, first attempts only |
| S2 (median ≤30 turns) | C2, R | Private analysis turn counts |
| S3 (`read` recorded per child, deep-read set matches trigger) | C2 | Manifest `sources.existing_children[].read`; transcript/manifest analysis vs. snapshot |
| S4 as amended (no asset opens beyond `registry.yaml` + written-template assets) | C3 | Transcript tool-path check |
| A1 (FX-STALE-2 passes under rerun rule) | C1 | Private release check result |
| A2 (public pins + mutants on rule/example/self-check) | C1 | Public suite mutant kills, validator pass on worked example |
| R1 (all other Slice B criteria, negative controls, Slice A reruns, checker self-test) | C1–C4, R | Full Slice B run |
| R2 (public suite, validate-skills, install-test, Vale; empty compat diff) | C1–C4, R | Public CI + diff |
| P1 (plain instruction/contract text, no vendor/model/parallel-call dependence) | C1–C4 | `/flow-review` security reviewer sign-off |

Note: AC-S5 is dropped by amendment — no chunk owns it.

## Ambiguities to record as interpretations

- **"Median" scope:** covers Draft runs only (the gate's Draft attempts), not Review or Audit runs. Definition and AC-S1 both say "Draft"; nothing in scope measures Review/Audit time.
- **Whether Review/Audit must not regress in time:** not stated as a criterion. Interpretation: only AC-R1 (all other Slice B criteria pass) applies — no explicit time bound on Review/Audit, so a regression there is only caught if it fails an existing functional check, not a timing one. Worth flagging to the maintainer as a gap rather than assuming silently.
- **What counts as a "Draft run" for S1/S2:** first attempt of each gate run only (stated explicitly in AC-S1 and the proof strategy); reruns are reported separately, not folded into the median.
- **ALL.md as a stand-in:** explicitly a measurement-neutral proxy for one Jira bulk search — labeled as such in the snapshot README per the owned-risk mitigation. It's an acknowledged gap versus a real host (hosts may cap comment/history volume); the fallback path and completeness check in the skill are what carry real-host behavior, and the canary is the check against silently missing an amendment.

## Done criteria

All of C1–C4, H, R merged; canary clean pre-gate; at most two full gates on Opus with AC-S1/S2 measured on first attempts; every AC above green (S5 excluded, dropped); `/flow-review` security sign-off on P1; VERSION bumped to 1.7.0 with migration note; existing pins (step-1, self-check) reworded in the same chunk that changes their target text.

## Deferred

R-S5 (output trimming) — explicitly deferred until R-S1's effect is measured, no checker exists to verify it yet. A second gate beyond two, or a renegotiated speed target, is deferred to the maintainer's decision if gate 2 misses AC-S1.

