# Test engineer: why FX-STALE-2 passes only about half the time

Research question: why does stale-design detection for FX-STALE-2 pass only about half the time? What change to the skill alone, working on any model, would make it reliable?

Read-only. The coordinator wrote this from the role's report and verified it against the private attempts.

## Evidence

Seven attempts across three private release-check gates: 4 passed and 3 failed. One gate's reruns recovered the check (fail, pass, pass). A later gate failed it (fail, fail, pass).

## What the failing attempts did

Detection works. Every failing attempt recorded conflicts with `stale: true` against a design page, and its prose explained the supersession correctly.

What fails is attribution. The conflict does not cite the Jira evidence that decides it.

- **The deferral claim.** Two failing attempts listed two design pages as the conflict's sources, with one design page as the winner. What actually decides the claim is the Epic's own current scope, and the Epic was never cited. That is a wrong attribution: a design page is recorded as defeating another design page, when Jira is the authority.
- **The separate-Spike claim.** Failing attempts cited the card that absorbed the scope, and named the superseded card only in the claim's prose. Passing attempts also cited the superseded card or the Epic as a source.

The coordinator verified this against the three failing attempts' manifests.

## Is the expected answer sound?

Mostly yes. The checker expects a stale conflict that cites a design page and the Jira evidence behind it: the Epic, or the superseded card. A reader auditing a conflict needs that citation to check the winner. Two design pages cited against each other, with no Jira source, misattributes the decision.

The checker is stricter than necessary on one point. Citing only the absorbing card rather than the superseded card is a defensible reading. Changing the checker is out of scope.

## FX-STALE-3 contrast

FX-STALE-3 resolves against one Jira card that directly owns the disputed scope, so its citation is unambiguous. Its occasional misses are a different failure: no conflict recorded at all. Reruns have absorbed those so far.

## Implications for requirements

- **R-stale needs an attribution rule, not better detection.** When Jira decides a conflict, the conflict names that Jira evidence as a source and as the winner. That means the Epic, when its current scope decides the claim, and each card whose own change resolved the claim. A design page never wins against another design page when Jira is the actual authority.
- **Pair the rule with a worked example** in the `sources` section, and a self-check line.
- **Cost is near zero.** No extra reads: the agent has already read the Epic and the cards.
- **The efficiency work must not remove the reads this rule relies on:** the Epic's description, and the cards that changed after the design source. The solution architect's rule that such cards always get a deep read covers this.
