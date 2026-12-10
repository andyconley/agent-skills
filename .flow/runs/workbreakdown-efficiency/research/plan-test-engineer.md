# Plan research: validation (test-engineer)

## Validation plan: workbreakdown 1.7.0

### 1. Per-step gates (C1, C2, C3, C4, H, R)

Run after each step, on a committed tree, before starting the next:
1. **Contract suite:** `tests/workbreakdown-contract-test.sh` (Ruby template contract test + every `require_text`/`reject_text` pin).
2. **Skill scripts:** `validate-skills` and `install-test` pass.
3. **Vale:** strict mode on every changed prose file, 0 errors/warnings/suggestions.
4. **Compatibility diff:** `schema2-*`/`schema3-*` fixtures, sets 1–3 template assets, and the registry unchanged against `main`; template-hash pins pass; the Ruby diff removes no assertion.
5. **Mutants:** the step's named mutants, each applied to a committed tree, judged by exit code, restored. `PYTHONDONTWRITEBYTECODE=1`.
6. **Public-safety grep:** diff against `main` for fixture Jira keys, names, private repo names, absolute home paths — must be empty.
7. **Review:** read-only quality-reviewer + test-engineer pass; findings/dispositions in `validation-results.md`; fix Critical/Important before the next step.

H has no mutants (measurement-neutral); it still runs gates 2, 3, 6, 7, plus the stale-case canary in place of gate 5.

### 2. Named mutants (M71+)

| ID | Chunk | Break | Caught by |
|---|---|---|---|
| M71 | C2 | Bulk-query/list-first sentence removed | `require_text` pin |
| M72 | C2 | One of the three deep-read triggers removed | trigger/`require_text` pin |
| M73 | C2 | Done-child exemption removed | `require_text` pin |
| M74 | C3 | Lazy-asset-read scope removed (assets read unconditionally) | `require_text` pin |
| M75 | C4 | Single-pass self-check collapsed to a second full pass | `require_text` pin |
| M76 | C1 | Attribution rule removed | `require_text` pin |
| M77 | C1 | Worked example regressed | two checks: schema-valid (existing `sources.conflicts` validator) **and** pins on the winner/source refs, so the example still cites the Jira evidence, not the design page |
| M78 | C1 | Attribution self-check line removed | `require_text` pin |

M77's dual nature is the key trap: the validator alone can't distinguish a correctly-attributed example from a wrongly-attributed one (schema vs. semantics), so it needs its own pins on winner and sources independent of the validator run.

### 3. Chunk H: private analysis and canary (before any gate)

**Inputs, per gate run:** transcript (turns, tool calls, `duration_ms`), the manifest, the frozen snapshot (each child's `updated` date/status category, design-source dates).

**Outputs, per run and aggregated:** first-attempt wall time; turn count; tool calls per turn; asset paths opened (excluding `registry.yaml` and templates the manifest actually writes a description on); per-child read depth recorded vs. required by the triggers, with "may reconcile" scored only as a proxy (existing children overlapping a proposal got a deep read) and reported as a known blind spot, not pass/fail.

**Stale-case canary, run before any gate:** replay the deep-read triggers against the cards deciding FX-STALE-1/2/3 in `cases.yaml` (not the answer key — it covers link classification only). Every deciding card must fall inside the deep-read set. A miss means the speed rule is unsafe regardless of gate outcome, and blocks proceeding to gate 1.

### 4. Gate sequence and pass rules

1. **Smoke run:** one FX-E2 Draft, early speed reading only. Doesn't count toward the two-gate budget.
2. **Up to two full Slice B gates on Opus**, unchanged suite.

Pass rules:
- **AC-S1/S2:** first attempts only; report median and max from first attempts, and separately how many runs needed a rerun to pass a functional check.
- **AC-S3:** every child's `sources.existing_children[].read` recorded; every child meeting a deep-read trigger includes `amendments` or `link_history`, checked against the snapshot.
- **AC-S4 (amended):** no template asset opened other than `registry.yaml` and assets for templates the manifest writes a description on.
- **AC-A1:** rerun rule — R1.3 FX-STALE-2 uses the judged 2-of-3 pattern (first-attempt pass passes; otherwise both reruns must pass).
- **AC-R1:** every other Slice B criterion passes unchanged, including structural checks, negative controls, Slice A reruns; checker self-test clean.

### 5. If gate 1 misses the speed target

Stop before gate 2. Report to the maintainer with the private analysis (wall time, turns, tool calls/turn, asset paths, read-depth table) so the cause — reasoning-bound vs. read-bound latency — is visible. Per the solution's decision 4, the target is renegotiated only after two full gates miss it, so gate 1 alone doesn't authorize renegotiation; it's a checkpoint for the maintainer to decide whether to spend gate 2 or adjust first.

Relevant paths: `.flow/runs/workbreakdown-efficiency/{solution.md,acceptance-criteria.md,acceptance-amendments.md,research/test-engineer.md}`, `.flow/runs/workbreakdown-slice-b/validation-plan.md`.
