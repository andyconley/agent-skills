# Work Breakdown Manifest Contract

The manifest is the reviewed desired-state contract between planning and Jira. Every Draft includes a complete manifest, even when no Jira change is expected.

The manifest must parse as YAML. Quote a string value in double quotes when it contains `: ` or ` #`, starts with a quote, bracket, brace, `*`, `&`, `!`, `%`, `@`, or a backtick, or would otherwise read as a number, date, or boolean. Escape any double quote inside it.

## Identity and approval

- Use schema version 2 for child-only reconciliation.
- Use schema version 3 or 4 only when the manifest must verify or update the scoped Epic.
- Schema version 4 adds optional Draft provenance, cross-Epic consolidation, and per-child classification. Its Epic rules are the schema-3 rules, plus the `unbound` disposition and the jira-epic-v3 panel.
- Give the manifest a stable manifest ID and integer revision.
- Bind approval to the exact content. For a standalone YAML file, calculate SHA-256 over its exact UTF-8 bytes after converting line endings to LF; include the final trailing newline.
- Approval is external to the YAML. A manifest cannot authorize itself.
- Any content change after approval creates a new revision or digest and requires new approval.
- Record Jira-assigned keys in the Apply result. Do not edit the approved artifact.

## Template binding

template_set names the registry and version. The selected template must declare compatibility with that set version. Every nonlegacy, schema-3, or schema-4 description names an exact template_id and template_sha256 and contains all reviewed values needed by that template.

New Drafts use template-set version 4. A schema-2 manifest bound to version 1 may omit template_sha256; resolve its template_id through the immutable v1 registry entry and verify the packaged asset hash. Never require a rewrite, migrate an approved manifest, or add fields to it.

Grandfathering covers the template asset and its declared key set. It does not cover content. The quality rules in [ticket-quality-and-completion.md](ticket-quality-and-completion.md) apply to every description in every template set. A v1-bound description with an unresolved template token, an `N/A` or `None` filler value, or generic evidence is rejected, and it may still use only the keys its own registry entry declares.

Reject an unknown set version or a template that does not list template_set.version in `compatible_set_versions`. When that metadata is absent, only the template's own `set_version` is compatible.

## Closed shapes

Reject unknown fields instead of ignoring them.

- Root: schema_version, manifest_id, revision, template_set, scope, epic, children, dependencies, rank, unknowns.
- Schema-4 root: the root fields, plus optional shaping, sources, and consolidation.
- Schema-4 child: the child fields, plus optional classification.
- template_set: id, version.
- scope: parent_key, epic_key.
- Schema-2 epic: outcome, target_duration.
- Schema-3 existing epic: disposition, verify.
- Schema-4 unbound epic: disposition, observed.
- observed: description_adf_sha256.
- Schema-3 update epic: disposition, template_id, template_sha256, expected_current, changes.
- Epic verify: template_id, template_sha256, description_adf_sha256, description.
- expected_current: description_adf_sha256.
- Epic changes: description only.

## Schema 2: child-only

Schema 2 may describe the Epic outcome for planning context. It cannot authorize any Epic write.

~~~yaml
schema_version: 2
manifest_id: cell-state-m1
revision: 1

template_set:
  id: jira-house-templates
  version: 3

scope:
  parent_key: INIT-100
  epic_key: EPIC-200

epic:
  outcome: A consumer retrieves current system state through the supported API.
  target_duration: 2 sprints

children:
  - ref: source-inventory
    jira_key: WORK-201
    type: Spike
    variant: investigation
    template_id: jira-spike-investigation-v2
    template_sha256: 988d1188e66b2afe7932b5dc6be0da2f29af51b62cff483df91855056fb7e960
    disposition: existing
    verify:
      summary: Inventory supported state sources
      done_when: Supported sources, gaps, and recommendations are recorded.

  - ref: source-adapters
    jira_key: WORK-202
    type: Task
    template_id: jira-task-v2
    template_sha256: fedfeda541933a2a379bf7569703b138e078aa9ee730438a839977824bdd06b3
    disposition: update
    changes:
      summary: Implement supported-source adapters
      done_when: Supported sources produce the canonical state model.
      evidence:
        - Automated component-test result
        - Verified sample output
      estimate: 3
      description:
        result: Supported-source adapters produce the canonical state model.
        context: Current adapters return inconsistent source data.
        acceptance_criteria:
          - Each supported source maps to the canonical state model.
          - Source errors retain source-specific evidence.
        validation:
          - Run the adapter contract suite against every supported source fixture.

  - ref: prove-status
    jira_key: null
    type: Story
    template_id: jira-story-v3
    template_sha256: c19201ccb6e6f59671c0d33b45df3524d9d0662b3563d133e1f6f02c2774fef4
    disposition: proposed
    fields:
      summary: Prove current state reads
      done_when: Consumer-facing scenarios pass against representative state data.
      evidence:
        - Retained functional-test result
        - Published API behavior reference
      estimate: 3
      description:
        outcome: A permitted consumer receives current state from a supported source.
        scenarios:
          - id: current-state-read
            given: A consumer has valid credentials and access to a supported system.
            when: The consumer requests current state.
            then: The response returns the current canonical state.
        documentation:
          - id: state-api-reference
            artifact: Supported state fields and freshness behavior
            audience: API consumer
            intended_location: docs/api/state.md
        automated_tests:
          - scenario_id: current-state-read
            level: functional
            suite_or_location: tests/functional/state-read
            environment: representative-system
            expected_evidence: Retained CI result
        instrumentation:
          - id: state-read-success
            class: operational
            signal: Successful current-state reads
            purpose: Shows that permitted consumers receive current state
            implementation_target: State-read service telemetry
            expected_observation: The counter increases during the functional scenario

dependencies:
  - action: ensure
    blocker: {ref: source-inventory}
    blocked: {ref: source-adapters}
  - action: ensure
    blocker: {ref: source-adapters}
    blocked: {ref: prove-status}

rank:
  mode: scoped-relative
  order: [source-inventory, source-adapters, prove-status]

unknowns:
  - Supported platform versions
~~~

Reject schema 2 when epic contains disposition, verify, expected_current, or changes.

## Schema 3: scoped Epic authority

Schema 3 keeps the child contract and adds exactly one Epic disposition. epic.disposition must be exactly `existing` or `update`. Reject any other value instead of interpreting it.

### Verify only

~~~yaml
schema_version: 3
manifest_id: cell-state-m1
revision: 2
template_set: {id: jira-house-templates, version: 2}
scope: {parent_key: INIT-100, epic_key: EPIC-200}

epic:
  disposition: existing
  verify:
    template_id: jira-epic-v2
    template_sha256: 18fefffa6ebb6fe385616ecc0dce1756a6238ce11cd5f41d972557313d42342e
    description_adf_sha256: 9f2c4b7a1e5d8036c4a91b2e7f60d3a85c19e4b70d2f6a83915ce4d70b8a2f61
    description:
      milestone_outcome: A consumer retrieves current system state through the supported API.
      problem: Current integrations cannot retrieve one supported, current representation of system state.
      acceptance_criteria:
        - condition: A permitted consumer retrieves current state from every supported source.
          evidence: Passing functional-test report from the named verification environment.
          acceptor: API owner
        - condition: Stale source data is identified and never returned as current.
          evidence: Passing stale-data scenario and retained response.
          acceptor: Service owner
        - condition: Unsupported sources return the documented failure contract.
          evidence: Passing failure-contract scenario and published API documentation.
          acceptor: Support owner
      success_measures:
        - Supported consumers complete state reads within the agreed service target during the first 30 days.

children: []
dependencies: []
rank: {mode: scoped-relative, order: []}
unknowns: []
~~~

existing verifies the exact approved description and digest and never mutates the Epic. Apply validates the template, hash, description keys, criteria, and ADF digest with the same rules as update.

### Exact description update

~~~yaml
schema_version: 3
manifest_id: cell-state-m1
revision: 3
template_set: {id: jira-house-templates, version: 2}
scope: {parent_key: INIT-100, epic_key: EPIC-200}

epic:
  disposition: update
  template_id: jira-epic-v2
  template_sha256: 18fefffa6ebb6fe385616ecc0dce1756a6238ce11cd5f41d972557313d42342e
  expected_current:
    description_adf_sha256: 9f2c4b7a1e5d8036c4a91b2e7f60d3a85c19e4b70d2f6a83915ce4d70b8a2f61
  changes:
    description:
      milestone_outcome: A consumer retrieves current system state through the supported API.
      problem: Current integrations cannot retrieve one supported, current representation of system state.
      acceptance_criteria:
        - condition: A permitted consumer retrieves current state from every supported source.
          evidence: Passing functional-test report from the named verification environment.
          acceptor: API owner
        - condition: Stale source data is identified and never returned as current.
          evidence: Passing stale-data scenario and retained response.
          acceptor: Service owner
        - condition: Unsupported sources return the documented failure contract.
          evidence: Passing failure-contract scenario and published API documentation.
          acceptor: Support owner
      success_measures:
        - Supported consumers complete state reads within the agreed service target during the first 30 days.

children: []
dependencies: []
rank: {mode: scoped-relative, order: []}
unknowns: []
~~~

For update:

- scope.epic_key is the only Epic identity.
- the selected template set must support a non-legacy Epic template: `jira-epic-v2` for sets 2 and 3, and `jira-epic-v2` or `jira-epic-v3` for set 4.
- template_id must name one of those templates, and the asset hash must match the installed registry.
- expected_current.description_adf_sha256 is required and must be exactly 64 lowercase hexadecimal characters. Any other value, including a template token, an empty string, or a description of how to obtain the digest, is a manifest rejection.
- Compute it by removing only `localId` properties from raw live ADF, then serializing UTF-8 JSON with sorted object keys, preserved array order, and no insignificant whitespace, then calculating SHA-256.
- Capture the digest from live Jira before approval. Apply never computes, fills, refreshes, or substitutes this value. A digest derived from the state Apply just read proves nothing and satisfies no gate.
- When the live Epic has no description, or its description is empty, the digest is the digest of the empty document `{"type":"doc","version":1,"content":[]}`. A manifest naming that sentinel is rejected when the live description is non-empty, and a manifest naming any other digest is rejected when the live description is absent or empty. Either mismatch is material drift and produces zero writes.
- changes may contain only description.
- The description contains every required key and only approved conditional keys.
- Acceptance criteria contain 3–5 binary conditions with evidence and an acceptor when known.
- Omitted Epic fields are preserved. They never become empty write values.

Schema 3 does not authorize Epic creation, deletion, reparenting, retyping, ranking, or project, status, sprint, security, reporter, or arbitrary-field changes. It also does not authorize any non-field write on the Epic, including comments, attachments, watchers, worklogs, and labels.

## Schema 4: Draft provenance and classification

Schema 4 records how a Draft was shaped, which sources it read, what it found across the Initiative's other Epics, and why each child has its classification. All four blocks are optional, and a schema-4 manifest without them is valid. The Epic block follows the schema-3 rules, plus the `unbound` disposition and the jira-epic-v3 panel described below. The example is abridged: its Epic description and child template bindings follow the schema-3 and child rules. Reject shaping, sources, consolidation, or a child classification in a schema-2 or schema-3 manifest.

~~~yaml
schema_version: 4
manifest_id: state-read-breakdown
revision: 1
template_set:
  id: jira-house-templates
  version: 4
scope:
  parent_key: INIT-100
  epic_key: EPIC-200
epic:
  disposition: existing
  verify:
    template_id: jira-epic-v2
    template_sha256: 18fefffa6ebb6fe385616ecc0dce1756a6238ce11cd5f41d972557313d42342e
    description_adf_sha256: 9f2c4b7a1e5d8036c4a91b2e7f60d3a85c19e4b70d2f6a83915ce4d70b8a2f61
    description: {} # the reviewed Epic description, as in schema 3
shaping:
  spike_shape:
    value: vertical-slice
    source: reused
    from_epic: EPIC-201
  task_granularity:
    value: per-flow
    source: asked
  reviewers:
    value: [API owner]
    source: asked
  source_order:
    value: [jira-amendment, jira-description, design-page]
    source: default
sources:
  jira_context: present
  existing_children:
    - jira_key: WORK-203
      read: [description, status, links, link_history]
  conflicts:
    - claim: State reads use the cached projection.
      sources:
        - ref: docs/design/state.md
          date: "2026-01-10"
        - ref: WORK-203
          date: "2026-02-03"
      winner: WORK-203
      material: true
      stale: true
    - claim: State reads include archived cells.
      sources:
        - ref: docs/design/state.md
          date: "2026-01-10"
        - ref: EPIC-200
          date: "2026-03-02"
      winner: EPIC-200
      material: true
      stale: true
children:
  - ref: choose-transport
    type: Spike
    variant: design
    disposition: proposed
    classification:
      question: Which transport carries state reads within the payload limit?
      precedent:
        searched: [src/transport, docs/design]
        verdict: none
    # template binding and fields as for any proposed child
  - ref: build-endpoint
    type: Task
    disposition: proposed
    classification:
      precedent:
        searched: [src/api/handlers]
        verdict: found
        location: src/api/handlers/status.rb
    # template binding and fields as for any proposed child
  - ref: wire-transport
    type: Task
    disposition: proposed
    classification:
      placeholder:
        defined_by: choose-transport
    # bound to jira-task-placeholder-v3; its summary starts with [PLACEHOLDER]
consolidation:
  status: run
  claims:
    - claim: "State reads use the cached projection."
      claimed_by: [EPIC-200, EPIC-201]
      owner: EPIC-200
      rationale: "EPIC-200 builds the projection, and EPIC-201 only reads it."
      confirmation:
        state: proposed
  order:
    source: rank
    value: [EPIC-199, EPIC-200, EPIC-201]
  exceptions:
    - blocker: TASK-310
      blocked: build-endpoint
      blocker_epic: EPIC-201
      blocked_epic: EPIC-200
      reason: "The later milestone's fixture must exist before the endpoint can be tested."
      approver: "Program lead"
      approval_evidence: "Decision log entry, 2026-09-18"
dependencies:
  - action: ensure
    blocker: {jira_key: TASK-310}
    blocked: {ref: build-endpoint}
rank:
  mode: scoped-relative
  order: [choose-transport, build-endpoint, wire-transport]
unknowns: []
~~~

### Unbound Epic

Schema 4 adds one Epic disposition, `unbound`, for a live Epic whose description fits no non-legacy Epic template, such as an Epic written before the templates existed. It contains only `observed.description_adf_sha256`, captured from live Jira by the same rules as expected_current. It never authorizes an Epic write, and schema 3 rejects it. Apply verifies the digest and treats a mismatch as drift. To change such an Epic, propose an `update` with a complete template-shaped description, which needs the Epic owner's agreement.

~~~yaml
epic:
  disposition: unbound
  observed:
    description_adf_sha256: 9f2c4b7a1e5d8036c4a91b2e7f60d3a85c19e4b70d2f6a83915ce4d70b8a2f61
~~~

### shaping

shaping records the answers that shaped the Draft. Its entries are spike_shape, task_granularity, reviewers, and source_order, and each is optional. Reject any other entry.

- Each entry contains value, source, and, only for a reused answer, from_epic.
- source is asked, reused, or default.
- from_epic is the Jira key, such as EPIC-201, of the Epic whose panel the answer came from: a sibling Epic, or this Epic when its own panel recorded the answer. It is required when source is reused and rejected otherwise.
- spike_shape.value is vertical-slice or by-layer.
- task_granularity.value is per-flow or finer.
- reviewers.value lists at least one nonempty reviewer name, and its source is asked or reused, never default. When no reviewer is known, omit the entry and record the gap in unknowns.
- source_order.value lists at least one nonempty source kind, most authoritative first. The portable default is [jira-amendment, jira-description, design-page].

### sources

sources records what the Draft read and how it resolved disagreements between sources. Its keys are jira_context, existing_children, and conflicts, and each is optional.

- jira_context is present or absent.
- existing_children lists each existing Epic child the Draft read, as jira_key plus read. read is a nonempty subset of description, amendments, status, links, and link_history, with no repeats. A child read in full lists all five. A child that was only listed lists status and links, plus description when the list returned it or the Draft fetched it. existing_children must be empty or omitted when jira_context is absent.
- conflicts lists each disagreement between sources. A conflict contains claim, sources, winner, material, and stale.
  - claim is the nonempty statement the sources disagree on.
  - sources lists at least two entries with distinct refs, ignoring surrounding whitespace, each a ref and a valid ISO calendar date in `YYYY-MM-DD` form. Quote the date so YAML keeps it as text.
  - winner equals the ref of one listed source.
  - material and stale are true or false.
- A schema-4 manifest with jira_context absent is rejected. Schema 4 always binds a live Epic digest, so a Draft without Jira context emits schema 2.

### consolidation

consolidation records the Draft's cross-Epic check. Its keys are status, claims, order, and exceptions. status is required, and the other keys are optional.

- status is run, skipped, or no-siblings. skipped means the invocation request opted out. no-siblings means the Initiative has no other Epic, or the Epic has no Initiative parent. A skipped or no-siblings block has no claims and no exceptions, and its order is omitted or unknown.
- claims lists each decision that the scoped Epic and at least one sibling Epic both claim. A claim contains claim, claimed_by, owner, rationale, and confirmation, and no two claims share the same claim text.
  - claim and rationale are nonempty text.
  - claimed_by lists at least two distinct Jira keys, and owner is one of them.
  - confirmation.state is proposed or confirmed. A confirmed owner also records confirmed_by and evidence as nonempty text. The evidence is the lead's direct confirmation to the active user, or a Jira comment or amendment by the lead's own account, cited by author and date. A proposed owner records neither.
- order records milestone order as source and value. order.source is declared, rank, or unknown. value lists unique Epic Jira keys in milestone order, and value is empty exactly when source is unknown. A known order includes the scoped Epic.
- exceptions lists each approved later-to-earlier edge. An exception contains blocker, blocked, blocker_epic, blocked_epic, reason, approver, and approval_evidence.
  - blocker and blocked are the edge's two tickets, each a Jira key or a child ref, and they differ. A child ref is a child of the scoped Epic, so its Epic field names the scoped Epic.
  - When blocker or blocked is a proposed child, dependencies holds an ensure entry for that exact edge, because a proposed child has no live links.
  - blocker_epic and blocked_epic are both in a known order, and blocker_epic comes later than blocked_epic.
  - reason, approver, and approval_evidence are nonempty text.
  - An exception excuses exactly that one edge, and no two exceptions name the same edge. Exceptions require a known order.
- An exception annotates a later-to-earlier edge. It never adds, removes, or reverses a Blocks link, and Apply writes only the edges named in dependencies.
- consolidation.claims records who owns a decision. sources.conflicts records disagreement about a fact.

### classification

classification is an optional child key. Its keys are question, precedent, and placeholder. Reject any other key. In schema 4, every Spike, existing or proposed, requires a classification with a question and a precedent.

- question is the nonempty open question the child answers.
- precedent contains searched and verdict, and may contain location.
  - searched lists at least one nonempty location the Draft looked in.
  - verdict is none, found, or unverified.
  - location is the one path where the precedent lives. It is required when verdict is found and optional otherwise.
- placeholder is allowed only on a Task bound to jira-task-placeholder-v3, and in schema 4 that template requires it. It contains only defined_by, which is either the ref of a Spike child in the same manifest or an existing Jira key.

A child bound to jira-spike-design-v3 or jira-spike-investigation-v3 states its question and precedent in its description in every schema. In schema 4 it also requires classification.question and classification.precedent, and the description's question and precedent must equal them. A verdict of none is a finding, not filler, so the description quality rules do not reject it. Its reviewers name people from a source or a shaping answer. Write reviewers as a YAML list with one name per entry, such as `[API owner, Data owner]`, never as one comma-joined string. When nobody is known, omit reviewers and record the gap in unknowns.

A Task bound to jira-task-placeholder-v3 holds undesigned work. Its summary starts with `[PLACEHOLDER] `, and no other template may use that prefix in a summary the manifest sets. An existing card whose live summary already carries the prefix is verified as it is. It carries no estimate. Its description's defined_by names a Spike ref in the manifest or an existing Jira key, and in schema 4 it equals classification.placeholder.defined_by. The description quality rules apply to it in full.

A Task that relies on an existing pattern carries classification.precedent with verdict found and a location. Draft never converts a Spike to a Task on verdict unverified, including when it cannot read the repository.

### breakdown_conventions

breakdown_conventions is an optional description key of jira-epic-v3. It renders as the Epic's Breakdown conventions panel and has the same shape and rules as shaping.

- It is allowed only in schema 4.
- On an Epic update, it must equal the manifest's shaping block exactly.
- On a verified Epic, it is the live Epic's record and may differ from this Draft's shaping.
- It is written only through the guarded Epic description update. Schema 4 adds no other Epic write.
- An update replaces the whole description, so an update of an Epic whose live description has a panel must carry breakdown_conventions. A schema-3 update cannot carry it, so updating such an Epic requires schema 4. Review reports a missing panel as `invalid-manifest`.
- An unbound Epic has no description in the manifest, so it carries no panel.
- A malformed live panel cannot be verified. Draft reports it and proposes an Epic update whose breakdown_conventions equals shaping, which needs the Epic owner's agreement like any Epic update.

### Migration

Version 1.5.0 changes what a new Draft produces and leaves every approved manifest valid.

- Schema 2 and 3 manifests remain valid. Template sets 1–3 remain valid and frozen.
- Schema 4 adds optional blocks only, plus the `unbound` Epic disposition for an Epic that fits no template.
- New Drafts use template set 4. It adds jira-epic-v3 with the Breakdown conventions panel, the v3 design and investigation Spikes with question and precedent, and the jira-task-placeholder-v3 placeholder Task.

A new Draft emits schema 4 when it has Jira context and schema 2 otherwise. It has Jira context when it can read the live Epic ADF and the Epic's existing children. Its output states which case applies.

Version 1.6.0 adds the optional consolidation block and Audit's semantic link findings, and leaves every approved manifest valid.

- A new Draft checks its Epic against the Initiative's other Epics, unless the request opts out, and records the result in `consolidation`.
- Graph review checks edges between milestone Epics against milestone order and recorded exceptions.
- Audit returns a findings block for semantic link defects and classifies each link's history.

Decision: cross-Epic ownership, milestone order, and order exceptions share one optional schema-4 key, following the sources precedent. Three alternatives were rejected. Reusing `sources.conflicts` would give a winning source a second meaning as an owning Epic. Two root keys would add a second acceptance surface for one Draft step. Recording exceptions on dependency entries would leave live links that are outside `dependencies` unable to carry one.

Version 1.8.0 changes how a Draft reads Jira and leaves every approved manifest valid.

- A Draft reads the Epic's children in one bulk query where the host allows it, with targeted deep reads otherwise.
- It reads a template asset only when it writes a description on that template.
- When Jira evidence decides a conflict, the conflict names that evidence as the winner, under the recency rule.

## Child invariants

Each child uses a unique stable ref and exactly one disposition:

| Disposition | Jira key | Payload | Meaning |
| --- | --- | --- | --- |
| existing | Required | verify required | Verify only. Report drift; do not mutate. |
| update | Required | changes required | Change only named fields. Preserve omitted fields. |
| proposed | Null or omitted | fields required | Create one direct Epic child. |

Allowed child types are Spike, Task, and Story. A v2 Spike also names variant: design or variant: investigation.

Every child defines or verifies summary and done_when. Include evidence and estimate when known. Put material gaps in unknowns; do not invent values.

changes and fields may contain only summary, done_when, evidence, estimate, and description. A nonlegacy description requires an exact template ID and hash. A schema-2, template-set-1 manifest may omit the hash; the immutable registry entry supplies it. Description keys match the registered required and conditional keys. Apply cannot add template content after approval. Omission of a description preserves the live description.

For a Story, give each scenario, documentation artifact, and instrumentation signal a stable ID. Planned fields cover observable scenarios, contextual documentation, automated integration or functional tests mapped by scenario ID, and the smallest signal set that proves the Story outcome or an operational decision. Each signal names its class, precise signal, purpose, implementation target, and expected observation. The intended test suite or location and the verification environment are optional at plan time; supply them when known and record material gaps in `unknowns`. Every documentation artifact names its artifact, audience, and intended location; only its owner is optional.

For each documentation, automated-test, and instrumentation obligation, supply either a nonempty plan or one complete approved exception—not both. An exception names the obligation, reason, approver, and approval evidence.

At `IN REVIEW`, evidence covers every planned artifact, scenario, and signal exactly once. Tests have status `passed` and use the planned environment when one was named. Documentation is `published`, `updated`, or `confirmed_current`; confirmation identifies the reviewer and applicable revision or review record. Instrumentation evidence names a representative environment and contains implementation evidence, observed output, and a retained reference. Unit tests, manual tests, instrumentation code without output, and output without implementation evidence do not satisfy the gate.

For every excepted class, `review_evidence.approved_exceptions` contains the obligation, status `confirmed`, and the same approval-evidence reference recorded in the plan. It contains no entry for a planned class and does not repeat the reason or approver.

For a Story whose approved template cannot represent the current evidence fields, Review or Audit may consume a separate lifecycle-evidence record. It identifies the exact Story key and template, maps automated evidence to stable scenario IDs, and supplies documentation, automated-test, and instrumentation evidence or a complete exception for each class. When the old description has no IDs, the record binds one unique ID to each exact scenario text. The bindings cover the existing scenarios exactly once. The record is evidence only: it does not become manifest content, migrate the template, or authorize Apply.

Derive the parent from scope.epic_key and the Jira issue type from type. The manifest cannot delete or archive issues; move issues between projects or parents; change issue type, status, sprint, reporter, security, or permissions; or mutate a link type other than Blocks.

## Dependency invariants

- action is ensure or remove.
- Use `action: ensure` to add a required edge and `action: remove` to remove one exact observed edge.
- Each endpoint contains exactly one ref or jira_key.
- A local ref names a declared child. Use jira_key for an external endpoint.
- At least one endpoint uses a local ref. Never change a link between two external issues.
- Absence from dependencies means preserve the live link. It is never deletion permission.
- remove is the only link-deletion authority. Bind it to the exact observed Blocks link ID and approved endpoints in the mutation journal.
- Interpret each pair as blocker -> blocked.
- Reject duplicate, reversed, cyclic, and unjustified transitive edges before Apply.

## Rank invariants

scoped-relative orders only manifest children relative to one another. It must preserve the relative order of unrelated live Epic children.

If exact placement among all live children matters, use full-live-order and include every live direct child. Any live mismatch is material drift and requires a new manifest revision.

## Draft output

Check each child while you write it, and fix any gap before moving on. Check its description against its template's required keys, and check the child invariants in this contract. Check that no value contains an angle-bracket token such as `<resource>`: name the actual value, or record the gap in `unknowns`. Every precedent lists at least one searched location. After the last child, check the dependency and rank invariants and every root block against this contract. Check that each conflict's winner is the latest-dated deciding evidence, or the kind an asked `source_order` ranks first, and that the Epic or card whose change decided it is a listed source. Then parse the manifest once as YAML, and apply the quoting rule above to every value, including values inside lists and nested maps. Do not return a manifest you have not checked. When the check finds a gap, rewrite the manifest itself. Never add a field the contract does not name, and never append a correction after the manifest.

Return:

1. Jira context: `Jira context: present`, or `No Jira context: design claims are unverified`. Without Jira context, the manifest is schema 2 and each design claim it relies on is an `unknowns` entry beginning `Unverified design claim:`.
2. Epic outcome.
3. Reconciliation table: each proposed item, mapped to the existing Jira key it reconciles to or to `new`.
4. Material conflicts: each with both sources, their dates, and the winner, matching `sources.conflicts`.
5. Shaping: whether the run was interactive or non-interactive, each answer with its source, which answers used a default, and any reviewer gap.
6. Divergence list: each shaping answer that differs from a sibling Epic's panel, naming the answer, the sibling Epic, the sibling's value, and the proposed value. Write `No divergence` when sibling panels were read and none differs, and `No sibling panels read` when there were none to read.
7. Consolidation: open this item with the literal line `Consolidation: <label>`. The label is `run` for `status: run`, `skipped by request` for `skipped`, `no sibling Epics` for `no-siblings`, or `not run, no Jira context` for a schema-2 fallback. When it ran, list each claim with its claimants, proposed owner, rationale, and confirmation state, or write `No claims`. Then state the milestone order with its source, or `Milestone order: unknown` when there is none.
8. Proposed child table: each child's ref, key or `new`, type, summary, observable completion, and the Epic exit condition or Story it serves. Name an exit condition the way the Epic names it, such as its slice ID.
9. Complete YAML manifest.
10. Dependency edge list or graph using A -> B for A blocks B.
11. Cycle, direction, duplicate, redundancy, missing-edge, orphan, later-to-earlier, and copied-acceptance checks. Report each copied-acceptance problem as `missing forward edge` or `misplaced acceptance`, naming the cards. List each edge between milestone Epics as forward, a recorded exception, a defect, or unordered when milestone order is unknown or omits one of its Epics. When consolidation did not run, write `Later-to-earlier and copied-acceptance checks: not run`.
12. Questions that materially affect the breakdown.

Use temporary references until Jira assigns keys. Do not create placeholder Jira keys.

## Review output

Report only material defects and the smallest corrections, as a findings block. The block is Review output, not manifest content.

~~~yaml
findings:
  - category: component-story
    ref: WORK-501
    correction: Merge the interface and API Stories into one demoable flow.
~~~

Each finding contains category, ref, and correction. ref is the child ref or Jira key the finding concerns. category is one of:

- `wrong-type`: wrong issue type or Spike variant.
- `misclassified-spike`: a Task that relies on an existing pattern whose precedent verdict is unverified or none. It stays a Spike until a precedent is found.
- `component-story`: a Story that is not a demoable user, partner, or system flow, such as a Story for one component or layer.
- `unverifiable-completion`: no independently verifiable completion.
- `missing-implementation`: missing implementation work.
- `missing-story-evidence`: missing Story scenarios, contextual documentation, mapped automated tests, or instrumentation that proves the Story outcome or an operational decision.
- `missing-review-evidence`: review-entry evidence missing for a Story entering IN REVIEW.
- `content-quality`: vague, trivial, repeated, or unsupported content.
- `too-broad`: work too broad to execute safely.
- `unsupported-assumption`: an assumption presented as fact.
- `stale-source`: a claim built on a design source that a later dated decision contradicts.
- `invalid-manifest`: invalid manifest or template binding.
- `dependency`: reversed, redundant, duplicate, missing, or cyclic dependencies, later-to-earlier edges between milestone Epics without a recorded exception, and copied acceptance reported as a missing forward edge or misplaced acceptance.

Review and Audit never flag a team's own Spike shape or Task granularity. Those are Draft defaults, not defects.

Return a corrected edge list only when an edge changes. Do not replace valid work.
