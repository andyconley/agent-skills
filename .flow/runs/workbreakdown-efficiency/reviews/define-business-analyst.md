# Adversarial review, requirements: workbreakdown efficiency definition

Reviewer: business-analyst, read-only. The coordinator wrote this from the role's report.

## Can the criteria be measured?

- **AC-S1, AC-S2 and AC-S4** can be measured from the gate transcripts.
- **AC-A1, AC-A2, AC-R1 and AC-R2** can be measured with the existing rerun rule and the mutant pattern.
- **AC-S3 cannot be measured with the checker unchanged.** It needs a comparison of each child's updated date with the oldest design source. *Disposition: measure it with a separate transcript analysis, or scope it down.*
- **AC-P1 is a human review.** *Disposition: name the reviewer and the lane step where it happens.*

## Edge cases

1. **An Epic with many children.** The date trigger can fire broadly on cards that changed for unrelated reasons, such as a sprint move or a status change. Turns then scale with the number of children again. *Disposition: narrow the trigger to changes that matter for scope, or bound the deep reads.*
2. **No design sources.** The trigger has no reference date. *Disposition: state that it is inert, because there is nothing to be stale against.*
3. **A host with a partial bulk query,** for example one without descriptions. *Disposition: state the fallback, which fetches only the missing field in bulk or per card.*
4. **R-A1's "winner".** The requirement must tie "winner" to the existing `sources.conflicts.winner` field, so no schema change is implied.
