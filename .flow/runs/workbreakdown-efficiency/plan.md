# Plan: workbreakdown Draft speed and stale-design attribution (1.7.0)

- **Inputs:** `definition.md`, `acceptance-criteria.md` with `acceptance-amendments.md`, `solution.md` (approved at be55b7b), `research/plan-architect.md`, `research/plan-test-engineer.md`, `research/plan-product-manager.md`.
- **Handoff:** `implementation-handoff.md`. **Proof:** `validation-plan.md`.

## Planning decisions (maintainer, 2026-09-25)

1. The shaper intent is sealed as written.
2. The snapshot README in each prepared workspace says `ALL.md` is a search result for the Epic's children, so a Draft can discover it.
3. A smoke run comes first: one FX-E2 Draft, outside the two-gate budget.
4. One implement run covers C1 to C4, H and R.

## Implementation check-in answers (maintainer, 2026-09-25)

1. The plan is approved. Steps run in the order C1, C2, C3, C4, H, R.
2. **A listed child's read depth.** The fallback list returns each child's description, status and links, and a listed child records those three under `read`. When a host's list lacks descriptions, the Draft fetches only the description for each child that is not done. This restores the definition's "fetch only that field" rule, which the solution text omitted.
3. If gate 1 misses the speed target, the analysis goes to the maintainer and gate 2 runs without waiting.
4. Review and Audit timing has no criterion. It is recorded as a known gap.

## Lifecycle record

- **Acceptance amendments.** The approved `acceptance-criteria.md` is unchanged. `acceptance-amendments.md` holds the maintainer's amendments: AC-S4 now allows `registry.yaml` plus the assets for templates the manifest writes, AC-S5 is dropped, and the skill-only constraint is relaxed for the harness `ALL.md`.
- **Orchestration manifest.** Flow freezes approved artifacts by digest. Solution-lane role entries that were added after definition approval were rolled back to restore the approved manifest, so the solution-architect and test-engineer work in that lane is recorded in `research/` and not in the manifest.

## Desired outcome

A gate Draft finishes in under 5 minutes at the median and 8 at most, and each stale-design conflict names the Jira evidence that decides it. No other release-check criterion regresses.

## Scope

**In scope**
- C1 attribution, C2 bulk child read, C3 lazy asset reads, C4 single-pass self-check, in the public skill and its tests.
- H in the private release check: `prepare` writes `ALL.md`, an analysis script, a canary, and README updates.
- R: VERSION 1.7.0, the migration note, the smoke run and up to two gates.

**Out of scope**
- Fixture, snapshot, answer key and checker changes, except the measurement-neutral `prepare` addition.
- Output trimming (R-S5), compact manifests, a Draft-only rules copy.
- Review, Audit and Apply changes outside shared rules. `jira-change-protocol.md` keeps its full-read preflight.
- CHANGELOG edits, which the release tooling generates.

## Steps

Order: C1, C2, C3, C4, H, R. C2 edits the contract's `### sources` section next to C1's example, and C4 rewrites the paragraph that C1 adds a line to. Each step ends with the per-step gates in `validation-plan.md` and one Conventional Commit on `claude/workbreakdown-efficiency`.

| Step | Files | Change |
|---|---|---|
| C1 | SOP Source authority; contract schema-4 example and Draft self-check paragraph; `workbreakdown-template-contract-test.rb`; `workbreakdown-contract-test.sh` | The attribution rule and the Epic's source date. A second example conflict with the Epic as winner. The example's `sources` block runs through `validate_sources`, with assertions on the winner and on latest-date wins. Pins and mutants M76 to M78. |
| C2 | SOP step 1; contract `### sources`; SKILL Draft line; contract test | The bulk-query rewrite of step 1, keeping the pinned opener. The read-depth sentences for `read`. The SKILL line. Pins, a `reject_text` on "read every existing Epic child", mutants M71 to M73. |
| C3 | `jira-description-templates.md`; SKILL L26; contract test | The lazy-asset rule and pins, mutant M74. Contract L22 stays: it is a Review/Apply check. |
| C4 | Contract `## Draft output` final paragraph; SKILL L32; contract test | The merged single-pass paragraph from `plan-architect.md`. Pins at test L150, L217 and L218 are replaced in this step. A `reject_text` on the old wording, mutant M75. |
| H | KB `utilities/workbreakdown-release-check/`: `run.sh` prepare, a new analysis script, a new canary, `README.md` | `children/<EPIC>/ALL.md` for Slice B workspaces, labeled in the snapshot README. The analysis script reads each gate run's transcript and manifest. The canary replays the triggers on the FX-STALE deciding cards from `cases.yaml`. |
| R | `VERSION`; contract Migration section; contract test | 1.7.0, the migration note from `solution.md`, and its pin. Then the smoke run and gates. |

The exact texts, pins that break, and replacements are in `research/plan-architect.md`. Where the Phase 1 check-in changes a text, the check-in answer governs.

## Stop points

- **Canary miss.** A deciding stale-design card falls outside the deep-read set: stop, fix the triggers, rerun the canary. No gate runs until it is clean.
- **Smoke run far off target.** Inspect the transcript before spending gate 1.
- **Gate 1 misses the speed target.** Report the analysis to the maintainer and run gate 2, since two gates are authorized. Gate 2 missing: stop and renegotiate the target (decision 4).
- **Compatibility diff non-empty or a pin conflict:** stop and fix before continuing.
- **Private data in a public diff:** stop immediately.

## Interpretations

- **The medians** cover first-attempt Draft runs only. Reruns are reported separately.
- **Review and Audit timing** has no criterion. A regression there is caught only if it fails an existing functional check. This is recorded as a known gap.
- **`ALL.md`** is a stand-in for one bulk search. The skill's completeness check and fallback carry real-host behaviour, and the canary guards against a missed amendment.

## Acceptance traceability

| Criterion | Step | Evidence |
|---|---|---|
| AC-S1 | R | Analysis of first attempts |
| AC-S2 | C2, R | Analysis turn counts |
| AC-S3 | C2 | `existing_children[].read` against the triggers and the snapshot |
| AC-S4 (amended) | C3 | Transcript asset paths |
| AC-S5 | none | Dropped by amendment |
| AC-A1 | C1 | FX-STALE-2 in the release check, under the rerun rule |
| AC-A2 | C1 | Pins, mutants M76 to M78, validator pass on the example |
| AC-R1 | all | Full Slice B run and checker self-test |
| AC-R2 | all | Public suite, `validate-skills`, `install-test`, Vale, compatibility diff |
| AC-P1 | all | Security reviewer at `/flow-review` |

## Done

C1 to C4, H and R committed; the canary clean; at most two gates; every criterion above met or renegotiated by the maintainer; the handback ready for `/flow-review`.
