# Validation results: workbreakdown 1.7.0

## C1 attribution (fee2d0f)

- Contract suite, `validate-skills`, `install-test`: exit 0. Vale strict on the SOP and contract: 0 errors, 0 warnings, 0 suggestions.
- Compatibility: no fixture, template asset or registry file changed. The Ruby test gained assertions and lost none.
- Public-safety grep of the diff: clean.
- Mutants, on the committed tree, judged by exit code:
  - M76 (remove the attribution rule): caught, exit 1, by its pin.
  - M77 (make the design page the example's winner): caught, exit 1. The Ruby test alone also catches it: "schema 4 example has no conflict the Epic wins".
  - M77b (date the Epic evidence before the design page, winner unchanged): caught, exit 1, by the Ruby latest-date assertion.
  - M78 (remove the attribution self-check line): caught, exit 1, by its pin.
- **Review (quality and test, read-only):** request changes, 0 Critical, 2 Important.
  - Important, fixed in 9c10ce6: the tie sentence and the "never" sentence ignored an asked `source_order`. They now defer to it, and the "never" sentence is scoped to "when recency decides".
  - Important, fixed in 9c10ce6: the contract self-check was unconditional on recency. It now accepts "the kind an asked `source_order` ranks first".
  - Suggestion, fixed: the second clause of the self-check line and the tie sentence are now pinned (mutants M78b and M76b, both caught with exit 1).
  - Suggestion, fixed: the Ruby latest-date check accepts any source that shares the latest date.
  - Suggestion, deferred: the SOP mentions sources with no date, but the contract requires a date on every conflict source. This tension predates 1.7.0.
- After 9c10ce6, the suite passes, Vale reports 0 errors, 0 warnings and 0 suggestions, and M77 is still caught.

## C2 bulk child read (b59e6e7)

- Contract suite, `validate-skills`, `install-test`: exit 0. Vale strict: 0 errors, 0 warnings, 0 suggestions, after one long SKILL sentence was split.
- Compatibility: no fixture, asset or registry change. Public-safety grep: clean.
- Mutants, all caught with exit 1: M71 (bulk query replaced by per-child reads), M72 (design-source trigger removed), M73 (no-design-sources rule removed), M73b (the description fetch for a listed child removed).

- **Review (quality and test, read-only):** request changes, 0 Critical, 4 Important, all fixed in 3f6ba7c:
  - A listed child claimed `description` even when the host's list had none. It now records status and links, plus the description when it was returned or fetched.
  - Step 1 said "comments and change history", but AC-S3 checks the read-set tokens. It now says a deep read adds `amendments` and `link_history`.
  - "Not done" was undefined. It now means a status category that is not done, matching the change protocol.
  - The date trigger assumed recency decides. When an asked `source_order` ranks a Jira kind above design pages, step 3 now deep-reads the done children that step 1 skipped.
  - Unpinned text was pinned: the not-done trigger and the list-first field list.
  - Two suggestions were also applied: page a short bulk query until the count matches, or record the gap; and batch the Epic's change history with the other reads.
  - New mutants, all caught with exit 1: M72b (not-done trigger removed), M72c (`updated date` dropped from the list), M73c (the read-set vocabulary sentence removed), M73d (the asked-order deep read removed).

## C3 lazy asset reads (f3c99ca)

- Contract suite, `validate-skills`, `install-test`: exit 0. Vale strict: 0 errors, 0 warnings, 0 suggestions. No fixture, asset or registry change. Public-safety grep: clean.
- Mutants, both caught with exit 1: M74 (the guide's lazy-read rule weakened to read every asset) and M74b (the SKILL line removed).
- Contract L22 ("Verify the packaged asset hash") is unchanged. It is a Review/Apply check, and a Draft takes the hash from the registry.

## C4 single-pass self-check (a1d250a)

- Contract suite, `validate-skills`, `install-test`: exit 0. Vale strict: 0 errors, 0 warnings, 0 suggestions. Public-safety grep: clean.
- Pins replaced in this step: the "Before returning a Draft" pin, the manifest YAML-parse pin and the SKILL self-check pin. Two `reject_text` checks guard against the old wording returning.
- Mutants, all caught with exit 1: M75 (the per-child check restored to a before-returning pass), M75b (the SKILL line restored to the old wording), M75c (the root-block check and the single parse removed).
- **Review of C3 and C4 (quality and test, read-only):** request changes, 0 Critical, 2 Important, both fixed in the commit after a1d250a:
  - The contract ran dependency checks per child, but they need the whole graph. The dependency and rank invariants, every root block, and the conflict-winner check now run after the last child.
  - The SKILL summary dropped the root-block step. It now reads "then check the root blocks and parse the manifest once".
  - Two suggestions were applied: the C3 scope clause is pinned (mutant M74c), and a `reject_text` guards against "every manifest invariant" returning.
  - New mutants, both caught with exit 1: M75d (dependency and rank invariants dropped from the post-child check) and M74c (the lazy-read scope clause removed).
  - The review found nothing unreachable after C3: asset guidance text also lives in the SOP, the quality reference and the contract, and a Draft still reads an asset when it writes that description.

## R release (ca95c59)

- VERSION is 1.7.0, and SKILL.md carries it in its description and version line. The migration note is in the contract and pinned.
- Contract suite, `validate-skills`, `install-test`: exit 0. Vale strict: 0 errors, 0 warnings, 0 suggestions.
- Compatibility diff against `main` for `skills/workbreakdown/assets` (template assets and the registry) and `tests/workbreakdown/fixtures`: 0 lines.
- Public-safety grep of the full `skills` and `tests` diff against `main`: clean.
- Mutants, both caught with exit 1: M79 (the migration note reworded) and M79b (VERSION reverted to 1.6.0).

## H harness (KB c40f538)

- `prepare` writes `children/<EPIC>/ALL.md` after the controls run. On FX-E2 it holds all 30 cards, matching the card files. In the no-history control it holds 30 cards and no change history. A sibling Epic with non-`AE` child keys holds all 18 of its cards.
- The workspace README names each `ALL.md`. The frozen snapshot is unchanged (git status clean).
- **Canary (`ruby speed.rb canary`): clean, exit 0.** All six deciding child cards for FX-STALE-1, FX-STALE-2 and FX-STALE-3 fall in the deep-read set. Each is named by a design source and updated after the oldest dated design source (2026-09-01), and two are also not done. The two Epics in the cases are covered by the Epic change-history read that R-A1 requires.
- **Baseline, 1.6.0 final gate (`speed.rb analyze` on 20260925T153807Z), first attempts:** median 8.0 minutes, max 14.1. Median turns 23 (range 16 to 29). Tool calls 44 to 89, with up to 12 calls in one response.
- **Evidence correction.** The definition says a Draft made one tool call per turn. That is wrong. Several tool calls share one model response ID, so the earlier count measured transcript events, not responses. By response, 1.6.0 already meets AC-S2's 30-turn median. By tool call, it misses. The gate report shows both, and the maintainer decides which unit AC-S2 means.

## Smoke run (KB evidence smoke-1)

- One FX-E2 Draft on 1.7.0: every per-run check passes (S1 to S4, R1.1, R2.1, R2.2, R2.7, R5, P1), and the checker self-test caught 10 and missed none. The cross-run R1.2 check fails only because a single-run smoke has no FX-E1 Draft.
- **Speed:** 11.1 minutes, against 14.1 for the same run on 1.6.0. 24 responses, 55 tool calls, 3 template asset reads, none extra. It read `ALL.md` instead of individual cards.
- **Where the time went:** about 4.0 minutes writing the final answer (about 58K characters), about 4.8 minutes in four long thinking pauses, and about 2.3 minutes on reads.
- **Maintainer decision:** run gate 1 anyway. AC-S2 counts tool calls. The speed targets will be renegotiated on gate 1's data, recorded in `acceptance-amendments.md`.

## Gates 1 and 2 (KB evidence gate-1, gate-2), 1.8.0 at b15b7a7

- **Gate 1: correctness GREEN.** Every check passes. One judged check, R2.2 on FX-E1, failed its first attempt and passed both reruns. Model claude-opus-5-5.
- **Gate 2: NOT GREEN.** On FX-E5, the first attempt failed P1: it cited a precedent path it never read. The third attempt failed S4 and R2.7: it wrote a Spike's `reviewers` as one comma-joined string, so the schema rejected the manifest. The names were the asked reviewers.
- **Speed (first attempts, 9 Draft runs per gate):**
  - Gate 1: median 5.9 minutes, max 10.4.
  - Gate 2: median 6.3 minutes, max 9.5.
  - Median tool calls: 56 in both gates. Median responses: 20 in gate 1 and 22 in gate 2.
  - No gate Draft read an extra template asset, and none skipped a triggered deep read.
- **Fix (contract and test):**
  - `manifest-contract.md` now says a Spike's reviewers are a YAML list with one name per entry, never a comma-joined string.
  - The Ruby contract test rejects the string form.
  - The contract suite passes.
- **Re-check (KB evidence fix-e5-1 to fix-e5-3):**
  - Three FX-E5 Drafts on the fixed skill each passed 9 of 9 per-run checks on their first attempt.
  - Every Spike's `reviewers` was a list.
  - The cross-run R1.2 check fails only because each single-run check has no FX-STALE-1 Draft.
- **Against the renegotiated targets** in `acceptance-amendments.md` (2026-12-08):
  - Both gates meet AC-S1: median 7 minutes or less, max 11.
  - Both gates meet AC-S2: median 60 tool calls or fewer.
