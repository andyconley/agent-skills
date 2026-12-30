# Humanizer policy

Use this policy after the entry point establishes the document purpose, reader task, operation and validation intensity. One engineering policy governs every artifact. Shared output discipline governs the response around the artifact; this policy takes precedence over conflicting shared construction dispositions for the artifact itself.

## Non-negotiable protections

Preserve true facts, sourcing, uncertainty, technical behavior, obligations, and the author's intended level of certainty. Keep quotes, citations, commands, identifiers, paths, flags, code, configuration, API and parameter tables, and exact source material unchanged unless the user explicitly authorizes a change.

Correct a claim only when reliable task evidence supports the correction. Disclose a material correction in the change notes. Do not invent facts, examples, evidence, certainty, opinions, enthusiasm, or a reference voice. Split sentences rather than removing a caveat. Copy repository terms exactly and use one term for one concept.

Do not resolve ambiguous source prose by guessing an actor, object, cause, mechanism, or relationship. If a clause cannot be restated without deciding one of those facts, remove it from the rewrite. When an omitted clause is a material operational step, quote the exact source span in a concise clarification line and ask for the missing fact. Do not turn an unclear answer into a claim about producing, causing, or locating something. Do not ask the user to confirm an invented reading.

Do not add modality or status that the source does not support. This includes an expectation, intention, requirement, confirmation, or likelihood. Preserve the source's stated certainty or identify the unknown.

Do not promote an author preference, observation, wish, or personal habit into an operational requirement, condition, guarantee, or instruction. If a procedure needs such a requirement but the source only gives a preference, remove it or identify the missing requirement without inventing it.

## Editing policy

Rewrite weak prose as far as the reader task requires. Preserve the author's humor, opinions, cadence, admissions, intentional roughness and informal language. Do not introduce personality or smooth away useful character. Honor explicit minimum-edit requests; otherwise substantial rewriting is allowed. A voice trait does not excuse a factual error, ambiguous operational instruction, accidental duplicate or unsupported claim.

### Document purpose

- **Reference, checklist, standard, specification or procedure:** State concrete requirements and actions. Use short active sentences, plain verbs, one instruction per step, one term per concept and numbers when known. Avoid idioms in operational material. Preserve the named target, source condition and modality. Explain a relationship or rationale when the reader needs it to understand or act; do not inflate a field definition or procedure with redundant explanation.
- **Argument or analysis:** Preserve conclusions, evidence, tradeoffs, constraints and uncertainty. Keep reasoning visible. Remove generic framing rather than the reasoning itself.
- **Conversational or narrative:** Preserve effective source expression appropriate to the audience. First-person admissions, humor, cadence, idioms and purposeful emphasis may remain. Do not flatten Slack messages, email or narrative prose into runbook language.
- **Mixed:** A substantive operational or reference document uses operational language discipline throughout. Preserve its argument and evidence. An incidental quoted command, list or technical fact in a narrative does not turn the document into a procedure.

Hold a deliberate pronoun posture appropriate to the document: second person for instructions, first-person plural for shared practice, first person for authorship, responsibility or personal expression. Do not switch posture merely for rhythm.

## Construction sweep

Check each class across the complete artifact separately using the shared definitions:

1. mirrored rhythm
2. stance sentences
3. stance headings
4. author-state narration
5. signpost nominalization
6. decorative contrast
7. free-relative antithesis
8. rule-of-three or escalating enumeration
9. aphoristic close
10. em-dash appositive
11. static description (defined below)

A construction is a candidate, not a verdict. Rewrite formulaic, redundant, misleading or distracting expression. Retain source-grounded expression when it serves the reader or carries intentional voice appropriate to the artifact. For operational references, apply tighter discipline: preserve repeated evidence, technical comparisons, exact source structure and DO / DO NOT pairs; remove decorative constructions.

For author-state narration, distinguish an unnecessary report of thinking from useful ownership, evidence, opinions or admissions. For mirrored rhythm, preserve the actual relationship without manufacturing cause or contrast. Also check accidental duplicates, subordinate-clause overload, vague attribution, term drift, nominalized actions, unsupported emphasis, boilerplate and hedging that obscures uncertainty.

### Static description

A technically accurate description of an entity or property can leave the reader to infer its operational significance. When that significance matters to the reader task, check for supported relationships:

- Purpose: what someone uses it for.
- Behavior: what happens when it is used or changed.
- Data flow: what produces or consumes it and where it goes.
- Constraint: what the system enforces.
- Lifecycle: when the behavior applies.

Use the actor or outcome and the specific active verb to expose the relevant relationship. Select only the relationships the reader needs. Do not force all five into each description, append generic explanations, repeat another passage, or ban linking or possessive verbs. A static fact is sufficient when the reader only needs that fact.

Use source evidence or established task context for every added relationship. Never infer behavior from a field name, type, entity relationship or property alone. Preserve descriptive versus instructional intent, modality and uncertainty; an observation is not an instruction or guarantee. When a material relationship is missing, flag the information gap in an audit or ask for the specific missing fact when a useful safe rewrite is blocked.

Examples below assume the listed behavior is independently supported by the source:

| Flat description | Supported relationship | Directional rewrite |
| --- | --- | --- |
| The feature flag has an organization ID. | The ID limits the flag to that organization. | The organization ID scopes the feature flag to an organization. |
| Photon has an ingestion timestamp. | The reader uses the timestamp to measure ingestion freshness. | Use the ingestion timestamp to measure data freshness. |
| The workflow has a retry limit. | The workflow stops retrying at the limit. | The workflow stops retrying when it reaches its retry limit. |
| The webhook payload has an event ID. | The webhook sends the ID to the receiver. | The webhook sends the event ID to the receiving endpoint. |
| A workspace has a seat limit. | The service enforces the limit on active seats. | The service caps active seats at the workspace's seat limit. |

Keep `The token is expired.` and `The table has a composite primary key.` when the reader needs the state or schema fact. Without additional evidence, do not invent how expiry is handled or how the key is used.

## Diagnostics and final gates

- Deletion test: remove a sentence only when no fact, decision, constraint, risk, necessary transition or intentional expressive effect disappears.
- Portability diagnostic: flag a sentence that could describe almost anything only when it adds no supported content in context.
- Protection check: compare the entire rewrite to the source. Keep uncertainty, protected spans, distinct terminology, concrete operational targets, numbers and author ownership. Do not manufacture emphasis or a writer's attitude.
- Voice check: retain useful source character. Restore wording where removing a pattern made the result stilted or generic. Do not preserve accidental duplicates or invent new personality.
- Behavior check: where the reader needs to understand system operation, can they follow the system behavior, lifecycle and relevant operational effect? Do not add a relationship without evidence.
- Subject and utility: keep concrete facts, decisions, requirements, constraints, risks, fixes, transitions and intentional expression. Cut unnecessary review or writing-process narration.
- Labels and prose: use working headings appropriate to the audience. Remove boilerplate, generic conclusions and self-congratulation.
- Operational discipline: keep one term per concept, plain verbs and explicit conditions; preserve exact commands and evidence. Use STE-inspired discipline without claiming ASD-STE100 compliance.

## Final response gate

Return the requested artifact first. Do not preface it with the policy, compliance result, method, or an explanation of why it changed or stayed unchanged.

When an edit leaves the artifact unchanged, return the source artifact only. Do not append `no changes`, a preservation rationale, or a method walkthrough. When it changes, return the artifact only unless an evidence-supported correction or unavailable validation affects the result. You can quote an unresolved source span unchanged and ask for its exact missing fact. In a limited-span task, report an outside-span repair only when it corrects duplication, a dangling reference, or inconsistent pronouns. Do not add compliance, completed-check, or protected-span reports.

For an audit, return findings only. A clean audit says `No actionable findings.` Do not append a retained draft, replacement draft, source recap, or an explanation of the audit method. Keep response framing distinct from source voice: apply shared output discipline to the response around the artifact without rewriting the author into a generic voice.

## Audit policy

Leave the source unchanged. Report supported actionable findings only: location, problem or omission, reader consequence, and repair direction. Explain why a construction harms the reader rather than reporting a form match. When a material relationship is missing, identify the missing information without inventing an actor, cause, effect, quote or requirement. Do not return a replacement draft, score or authorship judgment. A clean audit says `No actionable findings.`

## Strict validation

Strict mode adds an available and applicable mechanical check to the semantic checks. Use the engineering lint profile for substantive operational/reference artifacts. Use the existing personal lint profile as an advisory tool for conversational or narrative artifacts. Neither profile selects a writing mode, proves factual accuracy or permits voice-flattening edits. Report unavailable or prohibited mechanical validation accurately when it affects the result.

For an ordinary edit, return the artifact only except for a material correction, a missing required fact, or a relevant validation limit. Do not describe the output as STE-conformant.
