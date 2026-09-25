# Brief: plan shaping for workbreakdown 1.7.0

Read these in this run first:
- `solution.md`, which is approved
- `acceptance-criteria.md`, with `acceptance-amendments.md`
- `definition.md`
- `research/*.md`

The public-safety rule from `briefs/define-research.md` applies. Work read-only, and return your report as your final message.

## Planning decisions (maintainer, 2026-09-25)

1. The shaper intent is sealed.
2. **ALL.md is found through the workspace snapshot README.** The private preparation step adds one line to the README describing the per-Epic `ALL.md`. The agent's prompt doesn't change.
3. **A smoke run comes first.** Before the first full gate, one FX-E2 Draft runs for an early speed reading. It doesn't count toward the two-gate budget.
4. One implementation run covers C1–C4, H and R.

## Evidence inventory

**The skill,** under `skills/workbreakdown/`:
- `SKILL.md`
- `references/work-breakdown-sop.md`: Breakdown procedure step 1, Cross-Epic consolidation and Source authority
- `references/manifest-contract.md`: `### sources`, `## Draft output` with its self-check paragraph, and Migration
- `references/jira-description-templates.md`
- `assets/jira-templates/registry.yaml`

**The tests:**
- `tests/workbreakdown/manifest-validator.rb`
- `tests/workbreakdown/workbreakdown-template-contract-test.rb`
- `tests/workbreakdown-contract-test.sh` (the `require_text` pins)

**Precedent:** `.flow/runs/workbreakdown-slice-b/` for plan, validation-plan and validation-results shape.

**The private release check** lives outside this repository. Refer to it generically.
