# Definition: workbreakdown Draft speed and stale-design attribution

- **Status:** revised after adversarial review, pending maintainer approval
- **Run:** `workbreakdown-efficiency`
- **Skill:** `workbreakdown` 1.6.0

## Problem

### 1. Draft wall-clock time

On the final 1.6.0 release gate, a Draft took 5.5 to 14.1 minutes, with a median of about 8, and cost $2 to $4 on the gate model.

The time comes from sequential turns:
- API time equals wall time.
- A Draft runs 45 to 90 turns, at 7 to 9 seconds each, and each turn gets slower as the context grows.
- Each turn makes one tool call. Across 15 runs, no turn made more than one.
- The final answer is only 20 to 30% of output tokens.
- Most reads are of the Epic's own children, each opened individually and in full, because SOP step 1 requires it.
- A Draft also opens up to seven skill files before its first read of Jira.

At this speed, leads won't run Draft routinely.

### 2. Stale-design attribution (R1.3, FX-STALE-2)

The FX-STALE-2 check passes on about half of its attempts. It has been an accepted weakness since 1.5.0.

Detection works: every failing attempt flagged the stale design page. What fails is attribution. The conflict doesn't cite the Jira evidence that decides it. Either two design pages are cited against each other and one wins, or the card that absorbed the scope is cited instead of the card whose change superseded the design. A reader can't verify the winner.

## Audience

- **Leads** running Draft on Epics under an Initiative. Wall-clock time matters most to them.
- **Reviewers** auditing a Draft's sources and conflicts.
- **The maintainer.**

## Desired outcome

A Draft is fast enough to run routinely. Each source conflict names the evidence that decides it. No other kind of accuracy gets worse.

The two requirement sets, speed and attribution, are defined together but can ship independently. A delay in one must not hold back the other.

## Success criteria

- **Speed, on the gate.** The median gate Draft is under 5 minutes, and none is over 8. Gate wall-clock is a proxy. How long an interactive run feels to a lead isn't measured.
- **Attribution.** FX-STALE-2 passes under the rerun rule.
- **No regression.** Every other release-check criterion still passes.
- **Portability.** Every change is plain instruction and contract text.

## Requirements

### Speed

- **R-S1. List the Epic's own children first.** This supersedes SOP step 1's rule to read every child in full, and the approved R1.1 wording.
  - **The list.** A Draft lists all of the Epic's direct children in one query where the host supports it: key, summary, status, links, description, and updated date. It confirms the list is complete against the total count. When the query lacks a field, it fetches only that field. If no bulk query works, it reads each issue.
  - **Deep reads.** A Draft reads a child's comments and change history only when one of these holds:
    - The child may reconcile with a proposed item. Solutioning defines a test for this that can run before anything is proposed.
    - A design source names the child.
    - The child changed after the oldest dated design source the Draft relies on. Solutioning decides which changes count, so that trivial updates don't trigger a deep read of every child.
  - **Design sources.**
    - When there are no design sources, the date trigger does not apply.
    - When a design source has no date, every child gets a deep read.
  - **Recording.** `sources.existing_children[].read` records what was read for each child.
- **R-S2. Draft doesn't read template assets.** It takes required keys and template hashes from `registry.yaml`. Rendering and Apply still read the assets. This applies only after every rule the asset text carries has a home in the contract or the description-templates reference.
- **R-S4. Single-pass self-check.** The Draft self-check happens while the manifest is being written. The final YAML parse and quoting check stays.
- **Instruction, unmeasured.** The skill tells the model to issue independent reads together where the host supports it. No criterion depends on this.

### Attribution

- **R-A1. Conflicts name their deciding evidence, under the recency rule.** When a conflict's winner is Jira evidence, that evidence is a listed source and the conflict's `winner`. The winner is the latest dated decision, or the first source kind under an asked `source_order`. The evidence can be:
  - the Epic, when its current scope decides the claim, or
  - a card whose own status, description or link change resolved the claim.

  A design page is not recorded as winning over another design page when later-dated Jira evidence decides the claim.

  Solutioning defines:
  - the Epic's source date, such as the date its description last changed
  - the single-winner rule when both the Epic and a card decide the same claim

  The rule is stated in the SOP, shown in a worked example in the contract's `sources` section, and included in the self-check. The `sources.conflicts` schema doesn't change.

## Non-goals

- Changing the fixture, the snapshot, the answer key, or the private release check.
- Trimming the Draft's output. This was R-S5, and it is deferred until R-S1's effect is measured. No criterion could verify it while the checker stays unchanged.
- A compact or partial manifest, or deferred descriptions.
- A second, slimmer copy of the rules for Draft only.
- Depending on one vendor's features, models, or parallel tool calls. Time targets apply to the gate model only.
- Measuring how long an interactive run feels to a lead.
- Changing Review, Audit, or Apply, except where they share rules touched here.
- Estimates, and any Jira write path.

## Constraints

- Only the skill changes: `SKILL.md`, the references, the tests and `VERSION`. Timing and read-depth are measured from the existing gate transcripts and manifests by analysis outside the checker. The checker doesn't change.
- The release check stays the measure, run on Opus.
- Schemas 2, 3 and 4, the template sets, the registry, and every approved manifest stay valid.
- The 1.5.0 source-authority rule stands: recency decides, and only an asked `source_order` replaces it.
- The public repository rule applies.

## Assumptions

- Fewer round trips and less accumulated context reduce Draft time on any host. The size of the saving is measured only on the gate model.
- Nothing downstream assumes full reads of the Epic's children:
  - The contract already allows a partial `read` set.
  - Review works from the manifest.
  - Apply re-reads live Jira in its preflight.

## Evidence

- `research/efficiency-levers.md`
- `research/stale-design-failures.md`, verified against the failing manifests
- `reviews/define-*.md`
- the final 1.6.0 gate transcripts

## Open questions for solutioning

- **The tests R-S1 needs:**
  - a test that a child may reconcile, runnable before anything is proposed
  - which changes count toward the date trigger
- **R-A1's rules:** the Epic's source date, and the single-winner rule.
- **R-S2:** confirm where each asset rule will live.
- **The target.** Confirm that R-S1 and R-S2 can reach the speed target. If they can't, renegotiate the target rather than weaken the requirements.

## Next lane

`flow-solution`. The open questions are design choices, not implementation steps.
