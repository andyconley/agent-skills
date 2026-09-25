# Adversarial review, architecture: workbreakdown efficiency definition

Reviewer: solution-architect, read-only. The coordinator wrote this from the role's report.

**Verdict:** the capability boundaries are mostly sound. Design choices remain, so the next lane is `flow-solution`, not `flow-plan`.

- **F1. The claim that turn count dominates on every host is overstated.** The evidence comes from one model on one host. Per-turn time grows with the context. *Disposition: reword the assumption. Fewer round trips and less accumulated context reduce Draft time on any host, but the size of the saving is measured only on the gate model. The time targets stay tied to Opus.*
- **F2. R-S1 contradicts SOP step 1,** which says to read every child in full, and the approved R1.1 wording. *Disposition: the definition states that R-S1 supersedes both.* Nothing downstream assumes full reads:
  - The contract already allows a partial `read` set.
  - Review works from the manifest.
  - Apply re-reads live Jira before it writes.

  Four gaps are left for solutioning:
  - "Reconciliation candidate" is circular. It needs a proxy that can be computed before any proposal.
  - Undated design sources need a rule. The default is to read every child in full.
  - A bulk list needs a completeness check against the total count.
  - A trivial update makes the trigger fire. That errs toward safety, but it may reduce the saving.
- **F3. Template assets hold rule text that the registry does not.** *Disposition: R-S2 is conditional on every asset rule having a home in the contract or the description-templates reference. AC-S4 exempts `registry.yaml`.*
- **F4. R-A1 fits the `sources.conflicts` schema,** because refs are free text. It needs two rules. *Disposition: solutioning defines both:*
  - **The Epic's source date,** for example the date its description last changed, which may need the Epic's change history.
  - **One winner,** when both the Epic and a card decide the same claim.
- **F5. R-A1 read as "Jira beats design" would contradict the 1.5.0 source-authority rule:** recency decides, and only an asked `source_order` replaces it. *Disposition: reword R-A1 as attribution under the recency rule. Jira evidence is cited as the winner when its dated decision is later, or when an asked order ranks it first. The other earlier decisions hold. R-S5 is deferred until R-S1 has been measured.*
