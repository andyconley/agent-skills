# Implementation handoff: workbreakdown 1.7.0

Read `plan.md`, `validation-plan.md` and `research/plan-architect.md` first. This file holds what a cold session needs beyond them.

## Where things are

- **Public skill:** worktree `~/agent-skills-worktrees/workbreakdown-efficiency`, branch `claude/workbreakdown-efficiency`, local only. Files: `skills/workbreakdown/{SKILL.md,VERSION}`, `references/{work-breakdown-sop.md,manifest-contract.md,jira-description-templates.md}`, `tests/workbreakdown-contract-test.sh`, `tests/workbreakdown/workbreakdown-template-contract-test.rb`.
- **Private release check:** the KB worktree, `utilities/workbreakdown-release-check/`, on the KB branch `claude/nostalgic-kapitsa-82d9e6`. Evidence goes under the KB run folder `.flow/runs/workbreakdown-efficiency/evidence/`.
- **Frozen snapshot:** `gate-b`, under the Slice B run's evidence in the KB. Don't change it.

## Rules

- `agent-skills` is public. Examples use placeholders such as `EPIC-200` and `docs/design/state.md`. Grep every diff before committing.
- No Jira writes. The agent under test gets no Jira credentials, Bash, network or MCP, and runs on Opus.
- Commit before mutation checks. Judge each mutant by exit code.
- Only `claude/*` branches. Move files to the Trash rather than deleting them.
- Don't edit a running gate's inputs. Update the harness README in the same change as its function.
- No estimates.

## Settled at check-in

The architect's two open decisions are settled in `plan.md`, "Implementation check-in answers": a listed child records `description`, `status` and `links`, and the order is C1, C2, C3, C4, H, R.
