# Brief: solutioning for workbreakdown efficiency and attribution

Read `definition.md`, `acceptance-criteria.md`, `research/*.md` and `reviews/define-*.md` in this run first. The public-safety rule from `briefs/define-research.md` applies. Work read-only, and return your report as your final message.

## Maintainer answers (2026-09-25)

1. The definition is approved.
2. **R-S2 becomes lazy asset reads.** A Draft reads a template asset only when it proposes a new child on that template. Asset rule text is not copied into the contract.
3. **A done child skips deep reads,** unless a design source names it or it changed after the oldest dated design source.
4. **Gate budget.** Renegotiate the speed target if two full gates miss it.
5. **One release, 1.7.0,** covering speed and attribution together.

## Open design decisions

- **(a) A test for whether a child may reconcile.** It must be computable before anything is proposed.
- **(b) Which changes count toward the date trigger.** The bulk list gives an updated date, while field-level change needs the changelog, which is itself a deep read.
- **(c) The Epic's source date** for attribution.
- **(d) The single-winner rule** when both the Epic and a card decide a claim.
- **(e) The lazy asset-read rule's exact scope.** This includes update children, and existing children bound to a template.
- **(f) The self-check as a single pass.**
- **(g) How speed and read depth are measured** without changing the checker.
