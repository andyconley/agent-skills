# Solution: workbreakdown Draft speed and stale-design attribution (1.7.0)

- **Status:** approved by the maintainer on 2026-09-25.
- **Inputs:**
  - `definition.md` (approved)
  - `acceptance-criteria.md`, with its Amendments
  - `research/*.md`
  - `reviews/define-*.md`

## Problem

A Draft takes about 8 minutes at the median and up to 14. That time is spent in 45 to 90 sequential turns with one tool call each, and most of those turns read the Epic's own children one at a time.

Separately, stale-design conflicts cite the wrong evidence as the winner.

Both are fixed in skill text, plus one change to how the harness prepares its workspace for measurement. The change is measurement-neutral.

## Maintainer decisions (2026-09-25)

1. The definition is approved.
2. Template assets are read lazily. No rule text moves out of the assets.
3. A done child skips deep reads, unless a design source names it or it changed after the oldest dated design source.
4. The speed target is renegotiated if two full gates miss it.
5. Speed and attribution ship together in one release, 1.7.0.
6. **Option B.** The main lever is reading all children in one bulk query. The harness's `prepare` step writes a per-Epic bulk file, which stands in for that query. No check changes.
7. AC-S4 is amended and AC-S5 is dropped, as recorded in `acceptance-criteria.md`.

## Applicable rules and precedent

- **The 1.5.0 source-authority rule** (SOP, Source authority): recency decides, and only an asked `source_order` replaces it. R-A1 works within this rule.
- **The Slice B two-pass sibling read** (SOP, Cross-Epic consolidation): list-first reading already exists for siblings. R-S1 mirrors it for the Epic's own children, and prefers full cards in bulk.
- **Contract closed shapes** and the rule that `existing_children[].read` is "a nonempty subset": the read depth is recorded without any schema change.
- **Apply stays fail-closed.** Apply re-reads live Jira in its preflight, so a Draft's read depth never authorizes a write.
- **Anti-duplication.** No second copy of rules. Asset rule text stays in the assets.

## Options considered

| Decision | Chosen | Rejected, and why |
|---|---|---|
| Speed lever | One bulk query that returns full cards, with targeted deep reads as the fallback (B) | Skill only, narrowing deep reads (A): on active Epics almost every child meets a sound trigger, so the saving is about 1 to 2 minutes. Summary-match triggers (C): they depend on judgment and put stale-design evidence at risk. |
| Test for "may reconcile" | Status not done | Scope match against design sources: judgment-based, and inert when there are no design sources |
| Date trigger | The list's `updated` date, for done children only | Field-level change queries: they miss description, link and comment changes |
| Epic source date | The date of its last description change, from one read of its change history, with the created date as fallback | Its `updated` date: inflated by rank and field churn |
| Single winner | Recency, with `source_order` breaking a tie | The card always wins: contradicts the 1.5.0 rule |
| Asset reads | Only for templates the manifest writes a description on, each read at most once | Only for proposed children: update descriptions need the same guidance. Copying rules into the contract: duplication. |
| Self-check | Check each child while writing it, then parse the manifest once | One checklist after drafting: a second pass over the whole manifest |

## Design

### R-S1: read the Epic's own children in bulk

This rewrites SOP step 1.

- **Bulk query.** Read all of the Epic's direct children with one query that returns each child's key, summary, status, links, description, updated date, comments and change history. Confirm the query is complete against the total count.
- **When comments and change history can't come back in bulk,** list the children first. Then read comments and change history in depth only for a child that:
  - is not done, or
  - is named by a design source, or
  - changed after the oldest dated design source.

  When there are no design sources, only the not-done test applies. When a design source has no date, every child gets a deep read.
- **Fallback.** When no bulk query works, read each issue.
- **Recording.** Record each child's read depth in `sources.existing_children[].read`.
- **Batching.** Issue independent reads together where the host supports it. This instruction is unmeasured.

### R-S2: lazy asset reads

A Draft reads a template asset only when its manifest writes a description on that template: a proposed child, an `update` child that changes its description, or an Epic update. It reads each asset at most once. To verify an existing child or Epic, it takes the required keys and hashes from `registry.yaml`.

### R-S4: single-pass self-check

Check each child while writing it:
- its template's required keys
- the child and dependency invariants
- no angle-bracket tokens
- for each conflict, that its winner is the latest-dated deciding evidence

Then parse the whole manifest once as YAML and apply the quoting rule. The "rewrite, never append" wording stays.

### R-A1: attribution

**The rule**, in the SOP's Source authority section. When Jira evidence decides a conflict, list it as a source and name it as the winner.
- List the Epic when its current scope decides the claim.
- List each card whose own status, description or link change resolved the claim. That is the superseded card, not only the card that absorbed its scope.
- When the Epic and a card both decide the claim, the later-dated one wins, and `source_order` breaks a tie.
- Never record a design page as winning over another design page when later-dated Jira evidence decides the claim.

**The Epic's source date** is the date its description last changed, or its created date. When its change history can't be read, use the created date and record the gap in `unknowns`.

**The worked example** is a second conflict in the contract's `sources` example: a design page against the Epic, with the Epic as the winner. It is valid under the current rules.

**The self-check** gains a line for this rule.

### Harness preparation (private, measurement-neutral)

For the Slice B suite, the private release check's `prepare` step also writes `children/<EPIC>/ALL.md`. It concatenates every child card in full: description, comments and change history. This stands in for one Jira search that returns full cards. The snapshot README describes it as a search result. The frozen snapshot, every check, every expectation and the answer key are unchanged.

## Proof strategy

- **Public suite.**
  - Pins and named mutants starting at M71 cover:
    - the bulk query and its fallback
    - the deep-read triggers
    - the done-child exemption
    - lazy asset reads
    - the single-pass self-check
    - the attribution rule and its self-check line
  - The worked example passes the existing validator, and pins check its winner and sources.
- **Private analysis,** outside the checker. From the first attempt of each gate run's transcript and manifest, it computes:
  - wall-clock time
  - turns
  - tool calls per turn
  - asset paths opened
  - read depth against the triggers, with "may reconcile" treated as a proxy
- **Regression canary, before any gate.** Replay the triggers against the snapshot's FX-STALE-1, FX-STALE-2 and FX-STALE-3 cards. Every card that decides a case must fall inside the deep-read set.
- **Gate.** At most two full Slice B gates on Opus. AC-S1 and AC-S2 use first attempts only, and the report says separately how many runs needed a rerun.

## Chunks (one release, each can merge on its own)

| # | Chunk | Covers |
|---|---|---|
| C1 | Attribution: the rule, the worked example, the self-check line, pins and mutants | R-A1, AC-A1, AC-A2 |
| C2 | Bulk child read: rewrite SOP step 1, the SKILL Draft line, and the batching instruction | R-S1, AC-S2, AC-S3 |
| C3 | Lazy asset reads | R-S2, AC-S4 as amended |
| C4 | Single-pass self-check. It shares a paragraph with C1, so it merges after C1. | R-S4 |
| H | Harness: the per-Epic `ALL.md` in `prepare`, the private analysis script and the canary, with a README update | Measurement |
| R | Release: VERSION 1.7.0, the migration note, and up to two gates | AC-S1, AC-R1, AC-R2 |

## Owned risks

- **The target may still be missed** if turn latency is dominated by reasoning rather than reads. Owner: maintainer. Mitigation: renegotiate after two gates (decision 4). The private analysis reports turns and time so the cause is visible.
- **The bulk file makes the gate easier than a real host,** because a host may cap how many comments or how much change history it returns. Owner: maintainer. Mitigation:
  - label `ALL.md` as a stand-in
  - keep the completeness check and the fallback in the skill
  - pin the fallback path
- **Fewer deep reads on a fallback host could miss a stale amendment.** Owner: maintainer. Mitigation: the canary, and deep reads for every child that isn't done.
- **Existing pins break.** The step-1 and self-check pins need rewording. Owner: maintainer. Mitigation: update them in the same chunk.
- **The Epic's change history may be unavailable.** Owner: maintainer. Mitigation: fall back to the created date, record the gap, and let the card evidence still carry the attribution.

## Migration note (draft)

Version 1.7.0 changes how a Draft reads Jira and leaves every approved manifest valid.
- A Draft reads the Epic's children in one bulk query where the host allows it, with targeted deep reads otherwise.
- It reads a template asset only when it writes a description on that template.
- When Jira evidence decides a conflict, the conflict names that evidence as the winner, under the recency rule.

## Next lane

`flow-plan`, to shape C1 to C4, H and R into a plan and a validation plan.
