# Test engineer: how each acceptance criterion gets proven

Solutioning note for the proof strategy. Read-only. The coordinator wrote it from the role's report and marked its corrections **[coordinator]**.

## 1. Private analysis

A private, read-only analysis runs beside the release check, outside it.

**Inputs, per gate run:**
- the transcript: turns, tool calls and `duration_ms`
- the manifest
- the frozen `gate-b` snapshot: each child's updated date and status category, and the design sources with their dates

**Outputs, per run and aggregated:**
- wall-clock time and turn count
- tool calls per turn
- the files opened before the first Jira read
- template-asset paths opened, excluding `registry.yaml` and the templates for proposed children
- a per-child table comparing the read depth recorded with the read depth required

**Ground truth for the deep-read triggers:**
- **Named by a design source:** a key match against the design text. This is mechanical.
- **Changed after the oldest dated design source:** the child's `updated` date against the oldest source date. It is exempt when the child's status category is done and no design source names it.
- **May reconcile:** judged by the model, so it cannot be computed beforehand. As a proxy, check whether existing children that overlap the Draft's own proposals got a deep read. Report this proxy as a known blind spot, not as a pass or fail.

## 2. Public pins and named mutants

**Prose pins.** Each mutant removes one rule and a pin must catch it.

| Mutant | Rule removed |
|---|---|
| M71 | the list-first bulk-query sentence |
| M72 | one of the three deep-read triggers |
| M73 | the done-child exemption |
| M74 | the lazy-asset-read scope |
| M75 | the single-pass self-check |
| M76 | the attribution rule |
| M78 | the attribution self-check line |

**Validator test, M77.** The worked attribution example must pass the existing `sources.conflicts` validator.
- **[coordinator]** The validator cannot tell a design page wrongly winning over another design page from a correct attribution. That is semantics, not schema. So M77 is really two checks:
  - the example stays schema-valid (validator), and
  - pins on its winner and source refs, so the example keeps citing the Jira evidence (prose pins).

## 3. Gate plan

- **Budget:** at most two full Slice B gates.
- **AC-S1 and AC-S2** use first attempts only. Report the median and the maximum from first attempts, and say separately how many runs needed a rerun to pass a functional check.

## 4. Risks and a regression canary

- **Gaming risk.** A Draft skips a deep read on an updated child, and nothing catches it on this fixture, because nothing stale was there. Comments can also carry amendments without changing a field.
- **The canary.** Using the snapshot, replay the new trigger against the cards that decide FX-STALE-1, FX-STALE-2 and FX-STALE-3. Every card that carries the deciding amendment must fall inside the deep-read set. If any would not, the speed rule is unsafe, whatever the gate result.
  - **[coordinator]** The report said to use the answer key. The answer key covers link classification only, so the canary uses the FX-STALE case cards in `cases.yaml` instead.
