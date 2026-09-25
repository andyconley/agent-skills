# Acceptance criteria: workbreakdown Draft speed and stale-design attribution

The private release check proves every criterion, running the Slice B suite on Opus and unchanged, except where a criterion names another method. Timing and read-depth come from analysis of the gate's transcripts and manifests. That analysis runs outside the checker.

## Speed

- [ ] **AC-S1.** The median wall-clock time of the gate's Draft runs is under 5 minutes, and no Draft run takes more than 8. Times come from the first attempt of each run. Solutioning may renegotiate these targets if R-S1 and R-S2 cannot reach them. Any change needs the maintainer's approval.
- [ ] **AC-S2.** The median number of turns per gate Draft is 30 or fewer.
- [ ] **AC-S3.** Every gate Draft records `sources.existing_children[].read` for every child. For every child that meets R-S1's deep-read conditions, the read set includes `amendments` or `link_history`. Transcript and manifest analysis checks this against the snapshot.
- [ ] **AC-S4.** No gate Draft opens a template asset other than `registry.yaml`. Transcript tool paths check this.
- [ ] **AC-S5.** Every rule that asset text carries has a home in the contract or the description-templates reference. A review checks this, and a public pin covers each relocated rule.

## Attribution

- [ ] **AC-A1.** R1.3 FX-STALE-2 passes under the rerun rule.
- [ ] **AC-A2.** The public suite pins the attribution rule, the worked example and the self-check line. A named mutant for each is caught. The worked example is valid under the existing `sources.conflicts` rules.

## Regression

- [ ] **AC-R1.** Every other criterion in the Slice B suite passes, including the structural checks, the negative controls and the Slice A reruns. The checker self-test is clean.
- [ ] **AC-R2.** The public suite, `validate-skills`, `install-test` and Vale pass. The compatibility diff of fixtures, template sets and the registry is empty.

## Portability

- [ ] **AC-P1.** At `/flow-review`, the security reviewer confirms that every change is plain instruction or contract text, with no dependency on a vendor, a model, or parallel tool calls.

## Amendments

The criteria above stay as approved. These dated maintainer decisions change them.

- **2026-09-25, AC-S4.** The criterion becomes: no gate Draft opens a template asset other than `registry.yaml` and the assets for templates on which its manifest writes a description.
- **2026-09-25, AC-S5 dropped.** Assets are read lazily, so no rule text moves out of them.
- **2026-09-25, the constraint "only the skill".** It is relaxed for one measurement-neutral change. The private release check's workspace `prepare` step also writes a per-Epic bulk file, which stands in for one Jira search that returns every child with its comments and change history. No check, expectation, snapshot, or answer key changes.
