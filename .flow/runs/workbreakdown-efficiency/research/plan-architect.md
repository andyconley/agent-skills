# Plan research: file-level changes (architect)

I checked this plan against the files only. It needs a validator test change, because the contract's schema-4 example is never run through `validate_sources` (C1). The report follows the public-safety rule.

## C1 Attribution (R-A1)

**SOP, Source authority (L59–67).** Insert after L61:
- "When Jira evidence decides a conflict, list it as a source and name it as the winner. List the Epic when its current scope decides the claim. List each card whose own status, description, or link change resolved the claim: the superseded card, not only the card that absorbed its scope. When the Epic and a card both decide the claim, the later-dated one wins, and `source_order` breaks a tie. Never record a design page as winning over another design page when later-dated Jira evidence decides the claim."
- "The Epic's source date is the date its description last changed, taken from one read of its change history, or else its created date. When its change history cannot be read, use the created date and record the gap in `unknowns`."

"The later-dated one wins" sits inside L61, so an `asked` order still replaces recency. The SOP's step 3 re-resolution still applies. No existing pins break.

**Contract schema-4 example (L295–304).** Append a second conflict:
```yaml
    - claim: State reads include archived cells.
      sources:
        - ref: docs/design/state.md
          date: "2026-01-10"
        - ref: EPIC-200
          date: "2026-03-02"
      winner: EPIC-200
      material: true
      stale: true
```
It passes `validate_sources`: the refs are distinct, both dates are valid, and EPIC-200 is a listed source. Nothing requires the Epic to appear in `existing_children`.

**Template test (`workbreakdown-template-contract-test.rb` L900).** Add three checks (M77):
- `validate_sources(example.fetch("sources"))`. Today only consolidation is validated.
- Assert that some conflict's winner equals `scope.epic_key`.
- Assert that every example conflict's winner carries the latest date among its sources.

**New pins in `workbreakdown-contract-test.sh`:**
- M76: "When Jira evidence decides a conflict, list it as a source and name it as the winner."
- "List the Epic when its current scope decides the claim."
- "the superseded card, not only the card that absorbed its scope"
- "Never record a design page as winning over another design page"
- "The Epic's source date is the date its description last changed"
- Manifest: "winner: EPIC-200"
- M78, the self-check line: see C4.

## C2 Bulk child read (R-S1)

**SOP step 1 (L18).** This conflicts with "read every existing Epic child". The rewrite keeps the pinned opener:

"1. **Read existing work first.** Before proposing any child, read all of the Epic's direct children with one query that returns each child's key, summary, status, links, description, updated date, comments, and change history. Confirm the query is complete against its total count. When comments and change history cannot come back in bulk, list the children first. Then read comments and change history only for a child that is not done, is named by a design source, or whose `updated` date is after the oldest dated design source. When there are no design sources, only the not-done test applies. When a design source has no date, read every child in depth. When no bulk query works, read each child. Record each child's read depth in `sources.existing_children[].read`. Issue independent reads together where the host supports it. An amendment is a dated Jira edit or comment that changes a decision." The Reconcile and Resolve sentences after it stay unchanged.

**The sibling read (L33) does not change.** The two passes differ on purpose: siblings are listed first, and the Epic's own children prefer full cards.

**Contract `### sources` (L390).** Append after the "read is a nonempty subset…" sentence, which is pinned at rb L935 and must stay intact: "A child read in full lists all five. A child that was only listed lists what the list returned."

**SKILL.md Draft line (L32).** Replace "Read existing work first: reconcile every proposed item against the Epic's existing children under the SOP's source-authority rules." with "Read existing work first: read the Epic's children in one bulk query where the host allows it, with targeted deep reads otherwise, and reconcile every proposed item against them under the SOP's source-authority rules."

**`jira-change-protocol.md`.** "Read the Epic, all direct children in full…" (pin L115) stays. Apply and Audit remain fail-closed.

No current pins break. New pins:
- M71: "read all of the Epic's direct children with one query"
- "Confirm the query is complete against its total count."
- "When no bulk query works, read each child."
- M72: "is named by a design source, or whose \`updated\` date is after the oldest dated design source"
- M73: "When there are no design sources, only the not-done test applies."
- "When a design source has no date, read every child in depth."
- `reject_text "$SOP_FILE" "read every existing Epic child"`
- SKILL: "read the Epic's children in one bulk query where the host allows it"

## C3 Lazy asset reads (R-S2)

**`jira-description-templates.md`, after L3.** Add: "A Draft reads a template asset only when its manifest writes a description on that template: a proposed child, an `update` child that changes its description, or an Epic update. It reads each asset at most once. To verify an existing child or Epic, take the required keys and hash from `registry.yaml`."

**SKILL.md L26.** Append: "Read a bundled template only when the manifest writes a description on it."

**Contract L22.** "Verify the packaged asset hash" is a Review/Apply check on schema-2 v1 manifests. It does not conflict, because a Draft takes the hash from the registry. Leave it.

No pins break. New pins:
- M74: "A Draft reads a template asset only when its manifest writes a description on that template"
- "It reads each asset at most once."
- "take the required keys and hash from \`registry.yaml\`"

## C4 Single-pass self-check (R-S4), merged with C1's line

**Contract `## Draft output` L512.** Final paragraph text:

"Check each child while you write it, and fix any gap before moving on. Check its description against its template's required keys, and check the child and dependency invariants in this contract. Check that no value contains an angle-bracket token such as `<resource>`: name the actual value, or record the gap in `unknowns`. Check that each conflict's winner is the latest-dated deciding evidence, and that the Epic or card whose change decided it is a listed source. Every precedent lists at least one searched location. After the last child, check the root blocks against this contract, then parse the manifest once as YAML, and apply the quoting rule above to every value, including values inside lists and nested maps. Do not return a manifest you have not checked. When the check finds a gap, rewrite the manifest itself. Never add a field the contract does not name, and never append a correction after the manifest."

"Check the root blocks" keeps the invariant coverage that today's "every manifest invariant" provides. It is a check of the root blocks, not a second pass over the children.

**SKILL.md L32.** Replace "Check every description against its template's required keys before returning the manifest." with "Check each child against its template's required keys while writing it, then parse the manifest once."

**Pins that break:**

| Test line | Current pin | Replacement |
|---|---|---|
| L217 | "Before returning a Draft, check every description against its template's required keys" | "Check each child while you write it, and fix any gap before moving on." (M75) |
| L150 | "Parse the manifest as YAML, and apply the quoting rule…" | "parse the manifest once as YAML, and apply the quoting rule above to every value, including values inside lists and nested maps." |
| L218 | the SKILL "Check every description…" sentence | "Check each child against its template's required keys while writing it, then parse the manifest once." |

L211, L118 and L119 survive unchanged. New M78 pin: "Check that each conflict's winner is the latest-dated deciding evidence". Add `reject_text "$MANIFEST_FILE" "Before returning a Draft, check every description"`.

## R Release 1.7.0

- `skills/workbreakdown/VERSION` becomes 1.7.0.
- SKILL.md L3 and L8 carry the new version. They are pinned to VERSION at test L23 and L55, so they follow automatically.
- Contract Migration: after L456, add the migration note from solution.md as written ("Version 1.7.0 changes how a Draft reads Jira and leaves every approved manifest valid." plus its three bullets).
- New pin: "Version 1.7.0 changes how a Draft reads Jira and leaves every approved manifest valid." The L53 and L54 pins stay.
- CHANGELOG.md appears to be generated by release tooling. Don't edit it by hand.
- The gates run in the private release check: one FX-E2 smoke Draft first, then at most two full gates.

## Decisions for you

1. **What a list-only child records under `read`.** It depends on whether the fallback list returns descriptions. Decide whether it must, because reconciling a not-done child needs its description.
2. **Order the C2 edits to follow C1.** C2 edits the contract's `### sources` section, and C1's example edit sits next to it.

The files to change:
- `skills/workbreakdown/SKILL.md`
- `skills/workbreakdown/VERSION`
- `skills/workbreakdown/references/work-breakdown-sop.md`
- `skills/workbreakdown/references/manifest-contract.md`
- `skills/workbreakdown/references/jira-description-templates.md`
- `tests/workbreakdown-contract-test.sh`
- `tests/workbreakdown/workbreakdown-template-contract-test.rb`
