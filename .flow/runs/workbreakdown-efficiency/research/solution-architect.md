# Solution architect: options for decisions (a) to (f)

Solutioning note. Read-only. The coordinator wrote this from the role's report, with the coordinator's finding at the end.

**(a) A test for whether a child may reconcile**
- Options:
  - The child is not done.
  - The child shares design-named scope.
- The role recommended "not done", because it is deterministic.

**(b) Which changes trigger a deep read**
- Options:
  - The list's coarse `updated` date.
  - Field-level change queries. These are incomplete: they miss description, link and comment changes.
- The role recommended the `updated` date. Its rule: a done child gets a deep read only when a design source names it, or when it changed after the oldest dated design source.

**(c) The Epic's source date**
- Options:
  - The Epic's `updated` date. It is inflated by rank and field churn.
  - The date its description last changed.
- The role recommended the last description change, taken from one read of the Epic's change history. The fallback is the created date, with the gap recorded in `unknowns`.

**(d) The single winner when both the Epic and a card decide a claim**
- Options:
  - Recency decides, and `source_order` breaks a tie.
  - The card always wins. That conflicts with the 1.5.0 rule.
- The role recommended recency. The Epic, and the superseded card rather than only the absorbing card, are both cited.

**(e) The scope of lazy asset reads**
- Options:
  - Read an asset only for proposed children.
  - Read an asset for any description the manifest writes.
- The role recommended any written description. Each asset is read at most once, and existing children are verified from the registry.

**(f) The self-check**
- Options:
  - Check each child while writing it, then parse the manifest once.
  - Run one checklist after drafting.
- The role recommended checking while writing.

**Chunks:**
1. Attribution
2. Bulk list and deep-read triggers
3. Lazy asset reads
4. Single-pass self-check, merged after the attribution chunk
5. Release

**Risks:**
- The target may be unreachable if most children are open.
- AC-S4 and AC-S5 conflict with the lazy-read answer.
- Some hosts can't read an Epic's change history.
- Existing pins will break and need rewording.

## Coordinator finding: the test fails on the fixture

On `gate-b`, only about 29% of children are done. The oldest dated design source is from 2026-09-01, and nearly every child changed after it. So any sound deep-read trigger selects almost every child. Narrowing the deep reads cannot reach the speed target.

The real lever is the number of calls a full read needs. Against live Jira, one search can return every child with its comments and change history. The snapshot stores one file per card, which hides that saving.

The maintainer chose option B: the skill reads all children in one bulk query, and the harness's `prepare` step serves a per-Epic bulk file that stands in for that query.
