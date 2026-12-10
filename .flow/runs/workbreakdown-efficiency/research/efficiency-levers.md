# Solution architect: ways to cut Draft wall-clock time on any model

Research question: which changes, written only in the skill's own instructions and output contract, would cut Draft wall-clock time and still work on any model or provider? What does each risk?

Read-only. The coordinator wrote this from the role's report.

## Where the time goes

A turn takes about the same time in every run: roughly 7.3 s at 45 turns, and 9.4 s at 90. The final answer is about 7k to 16k tokens, which is only 20 to 30% of the output tokens. The rest is reasoning and tool-call arguments.

**The number of turns is the main lever, and output size is second.**

A Draft opens up to 7 skill files before it reads anything from Jira. It then reads the Epic's own children one at a time. The SOP applies the rule "one search per sibling" only to sibling Epics. For the Epic's own children, procedure step 1 says to read everything but not how.

## Levers

- **L1. List the Epic's own children first, with one bulk query.** This has the largest effect.
  - **How it works.** One search returns every direct child with its key, summary, status, links, description and `updated`. Comments and changelog are read in depth only when the child:
    - is a reconciliation candidate,
    - is named by a design source, or
    - was updated after the oldest design source the Draft relies on.
  - **Effect.** Turns drop from about 45–90 to about 20–35.
  - **Risk.** Moderate, and aimed at stale-design detection, because amendments live in comments and changelog. The rule that updated cards get a deep read keeps stale designs detectable. `sources.existing_children[].read` already records how deeply each child was read, so no schema change is needed.
  - **Portability.** High: the instruction can say to prefer one query and fall back to per-issue reads.
- **L2. Tell the model to batch independent calls.** This does no harm where a host doesn't support it. But no turn in the measured runs made more than one call, and batching depends on the host and model. Count it as a bonus, not a planned saving.
- **L3. A Draft reads only the registry, not the template assets.**
  - **How it works.** A Draft manifest carries description keys, not ADF. The registry already supplies the required keys and the template hashes.
  - **Effect.** Saves 0 to 6 turns.
  - **Risk.** Low.
- **L4. Remove duplicated output.** This has a medium effect, but it touches the output contract.
  - **How it works.**
    - Merge the reconciliation table and the child table.
    - Point to the manifest for conflicts, shaping and consolidation instead of restating them, while keeping the contract's literal lines.
    - Don't repeat descriptions for `existing` children.
  - **Effect.** About 15 to 25% less final output.
  - **Risk.** Output items are part of the contract, and the private release check reads some of them.
- **L5, rejected. Defer descriptions, or make the manifest compact by default.** The contract requires a complete manifest. Apply can't add template content after approval, and Review needs the full descriptions.
- **L6. Run the self-check once, in a single pass.** Check each child while writing it, then emit the manifest once. Keep the YAML parse as the final check. The effect is uncertain: perhaps a few thousand reasoning tokens.
- **L7, rejected. A slimmer reference file for Draft only.** It saves only 2 to 3 turns and creates a second copy of the rules that will drift.

## Ranked recommendation

1. **L1**, with the rule that a child updated after the design source gets a deep read.
2. **L3.**
3. **L2**, as an instruction.
4. **L4**, only if it stays compatible with the release check.
5. **L6.**
6. Reject **L5** and **L7**.

## Realistic targets

- **Turns:** a median Draft at 30 or fewer, with a ceiling of about 40.
- **Wall-clock:** a median of 5 minutes or less, with the slowest at 8 minutes or less.
- **Stale-design detection:** it must not regress, and it should improve.
- **Measurement:** count deep reads per child, so a regression in amendment reading shows up in the data.
