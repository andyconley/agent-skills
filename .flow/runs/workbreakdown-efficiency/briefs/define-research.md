# Brief: definition research for workbreakdown efficiency and stale-design accuracy

You are one research role in `/flow-define` for the run `workbreakdown-efficiency`. Work read-only, and return your report as your final message.

## Public-safety rule (hard)

The report goes into a public repository. It must not contain:
- Jira keys from the private fixture (use FX-* case IDs)
- people's names, company, project or customer names
- private repository names or absolute local paths

Refer to the private harness as "the private release check".

## Confirmed scope (maintainer, 2026-09-25)

The two problems are defined together:
1. **Draft wall-clock time and cost.** Wall-clock time matters more than dollars.
2. **Stale-design detection accuracy (R1.3 FX-STALE-2).**

Constraints:
- **The skill only.** The fixture and the release check are out of scope.
- **Model and provider agnostic.** The skill must work for any capable model or provider. The same skill directory is installed for Claude Code and Codex. No improvement may depend on one vendor's features.

## Measured evidence (final 1.6.0 gate)

- Drafts took 5.5 to 14.1 minutes.
- API time equals wall time, so the model's work is the whole cost.
- Each Draft ran 45 to 90 turns with about one tool call per turn. Zero turns issued more than one tool call.
- Output tokens per Draft were 31k to 81k. The final answer was 28 to 63 KB.
- The slowest Draft had the most turns and the largest output.
- Most reads are the Epic's own children, each opened individually.

## Evidence inventory

The skill is at `skills/workbreakdown/`:
- `SKILL.md`
- `references/work-breakdown-sop.md`
- `references/manifest-contract.md`: the Draft output items, including item 11 and the self-check
- `references/jira-change-protocol.md`
- `references/ticket-quality-and-completion.md`
- `assets/jira-templates/`

Earlier runs are under `.flow/runs/`: `workbreakdown-slice-a-completion` and `workbreakdown-slice-b` (HANDOFF, validation-results, review).
