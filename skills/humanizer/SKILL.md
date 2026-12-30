---
name: humanizer
description: Audit or rewrite prose for technical clarity and natural author voice. Remove AI-shaped writing, clarify supported system behavior, and preserve facts and protected text. Use doc-flow-review first for structural review. Version 4.9.0.
---

# Humanizer

**Version: 4.9.0.** Report this value exactly when asked which version is running.

Edit or audit the supplied draft using one engineering policy. Rebuild weak prose when needed while preserving the author's useful voice, humor, opinions, cadence, and informal language. Apply stricter language to operational and reference material.

Read [the policy](references/policy.md) before editing or auditing. If unavailable, say so and do not claim a compliant result. Also read `references/pattern-classes.md` and `references/final-gates.md` for construction definitions and gates. The local policy governs the edited artifact, including its contextual exceptions to shared construction and voice rules. The shared contract in `references/agent-output-discipline.md` governs the surrounding agent response and doc-flow-review remains unchanged.

## Resolve the request

1. Preserve explicit user constraints and protected spans: facts, uncertainty, obligations, quotes, citations, commands, identifiers, paths, flags, code, configuration, and exact source material.
2. Identify the audience and reader task. Distinguish operational/reference documents from argumentative, narrative or conversational writing. Ask one focused question only when the purpose materially affects a safe rewrite and cannot be determined.
3. Select **audit** only when asked to inspect, diagnose or audit without rewriting; otherwise edit. Honor explicit requests for minimum edits or voice preservation without switching policies. A legacy personal-mode request is an explicit voice-preservation/minimum-edit request, not a separate mode.
4. Select **strict** for `strict`, `high`, `hard pass`, `vale pass`, or `lint pass`; otherwise use normal validation.

## Workflow

1. Read the local policy and shared definitions. Identify protected spans, substantive claims, unknowns, audience, reader task and source voice traits.
2. Run the construction sweep one class at a time, including static description. Diagnose the reader problem before rewriting. Preserve supported behavior and intentional voice; do not invent actions, relationships or requirements.
3. Compare the complete result against the source. Verify referents, certainty, technical meaning, protected text, terminology, progression and voice. Restore useful source wording where the rewrite loses meaning or character.
4. Run semantic checks and the applicable final gates. In strict mode, add an applicable mechanical check; do not report internal checks as part of the edited artifact.

## Edit and audit

For an edit, return the requested rewrite only. Add one concise exception line only for an evidence-supported correction or an unavailable validation that affects the result. You can also quote an unresolved source span unchanged and ask for its exact missing fact. In a limited-span task, report an outside-span repair only when it corrects duplication, a dangling reference, or inconsistent pronouns. Do not add scores, authorship probabilities, policy selection, completed-check reports, method narration, or a preamble.

For an audit, leave the draft and source unchanged. Report only supported findings. Each finding gives an exact span or unambiguous location, the applicable pattern or problem, its reader consequence, and a short repair direction. Replacement wording is optional. An omission identifies the affected passage and missing information; do not invent a quote. A clean audit says that it found no actionable issues. Do not return a replacement draft, score, or authorship judgment.

Apply comments to the requested span and only the adjacent text needed to repair duplication, a dangling reference, or inconsistent pronouns. Keep the established document purpose and voice.

## Validation

Normal and strict work both run the construction sweep, deletion and portability diagnostics, protection and voice checks, and applicable final gates. Strict mode adds the applicable optional mechanical check when it is available; it does not make a skipped or inapplicable check pass.

When a target is a file and the repository wrapper is available, use:

```text
scripts/lint-prose.sh --profile engineering -- <target>
scripts/lint-prose.sh --profile personal -- <target>
```

Use the engineering lint profile for operational/reference artifacts. For conversational or narrative drafts use the existing personal profile as an advisory lint configuration; it is not a separate writing policy. A lint match never overrides the local policy or source facts. If Vale, the wrapper, or its configuration is unavailable, complete the semantic checks manually and state the actual limit only when it affects the result. A tool or configuration failure is not a prose finding.

## References

- [Unified editing policy](references/policy.md) — required for every edit and audit.
- `references/agent-output-discipline.md` — response contract and engineering construction names.
- `references/final-gates.md` and `references/pattern-classes.md` — final gates and diagnostic classes.
