# humanizer-lint

`humanizer-lint` is an installation-free Markdown prose linter. It uses only
the Python 3 standard library and loads its adjacent rule data from
[`rules.json`](rules.json). The data is a port of this repository's local
AgentVoice Vale rules; Vale remains the repository integration.

## Requirements and Installation

Python 3 is the only runtime requirement. No package installation is needed:
run the executable directly from a checkout, or place this `tools` directory
on a machine with Python 3.

## Invocation

Both `--mode engineering|personal` and `--policy reference|argument` are
required. Supply one or more UTF-8 paths for multiple paths. Use `-` for stdin.

```sh
skills/humanizer/tools/humanizer-lint --mode engineering --policy reference README.md
printf 'Worth noting.\n' | skills/humanizer/tools/humanizer-lint --mode personal --policy argument -
skills/humanizer/tools/humanizer-lint --mode engineering --policy reference one.md two.md
skills/humanizer/tools/humanizer-lint --mode engineering --policy reference --json README.md
```

Engineering mode preserves each rule's Vale severity and exits 1 only if at
least one error diagnostic exists; warning-only and suggestion-only input
exits 0. Personal mode runs only `CorporateFiller`, the one rule that
`tools/vale/.vale-personal.ini` enables, reports it as `advisory`, and always
exits 0. The policy value is required contract input; it does not alter the
local rule set.

## JSON output and text output

Text diagnostics are deterministic and use this schema:

```
path:line:column: severity rule_id: message; replacement: replacement-or-null
```

`message` is the Vale template rendered with the matched text. A substitution
uses its configured replacement from `rules.json`; existence rules report
`replacement: null`. For example, `Worth noting.` renders `Avoid stance phrase
'Worth noting'. State the point directly.` and `Turn off the switch.` renders
`Use the plain verb 'disable' instead of the phrasal verb 'Turn off'.`

`--json` emits deterministic compact JSON with this versioned schema:

```json
{"version":1,"diagnostics":[{"path":"...","line":1,"column":1,"rule_id":"...","severity":"...","matched_text":"...","message":"...","replacement":null}]}
```

Diagnostics sort by path, source position, rule ID, and matched text. JSON
always includes stable `message` and `replacement` keys; substitutions hold
the configured replacement, and existence rules hold `null`.

## Exit status

| Status | Meaning |
| --- | --- |
| 0 | Clean input, advisory personal mode, or engineering findings with no errors. |
| 1 | Engineering mode found one or more error-level diagnostics. |
| 2 | Invalid command usage or invalid rule data. |
| 3 | An input path or stdin could not be read as UTF-8. |

## Matching

Each rule compiles to one alternation wrapped in word boundaries, as Vale does
for rules without `nonword`. `turn on` does not match `Return on`, and
overlapping triggers in one rule report once.

## Markdown masking and limits

Fenced code (including an unclosed fence, which runs to the end of the file),
indented code blocks outside list items, inline code, link destinations, HTML
comments, and GFM table cells are masked without changing source offsets.
Headings, paragraphs, lists, blockquotes, alerts, link labels, and YAML front
matter remain lintable, as they are in Vale. Files ending in `.txt` are linted
as plain text; stdin is treated as Markdown.

Matches never cross a block. Blank lines separate paragraphs, and each heading
and list item is its own block. Ordinary wrapped lines inside a block are
joined for sentence checks; the end of a block and `.`, `?`, and `!` end a
sentence. The LongSentence rule reports sentences of 37 or more words.

## Provenance and Limitations

The rule-data location is [`rules.json`](rules.json). Its messages, triggers,
levels, and substitutions are copied from the local AgentVoice Vale rules in
`tools/vale/styles/AgentVoice`, and the acceptance test compares them against
those files. The matcher is a deterministic heuristic, not a full Markdown
parser: Markdown constructs it does not model can still produce findings that
differ from Vale. It does not replace Vale and does not claim ASD-STE100
compliance. The Markdown-masking and wrapped-sentence approach is adapted from
`danyuchn/asd-ste100-skill` at the commit recorded in [`NOTICE`](NOTICE),
which also carries its MIT license terms.
