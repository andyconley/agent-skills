#!/usr/bin/env python3
"""Acceptance checks for the standalone humanizer-lint PR1 contract."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "skills/humanizer/tools/humanizer-lint"
RULES = ROOT / "skills/humanizer/tools/rules.json"
FIXTURE = ROOT / "tests/fixtures/prose-lint/masking.md"
CHECKS = 0

def run(*args, input=None, cwd=None):
    return subprocess.run([str(CLI), *args], input=input, text=True, capture_output=True,
                          cwd=cwd or ROOT)

def require(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition: raise AssertionError(message)

def vale_rule(path):
    """Parse the deliberately small YAML subset used by the fixed Vale rules."""
    result={"tokens": [], "swap": {}}
    section=None
    for raw in path.read_text().splitlines():
        line=raw.strip()
        if not line or line.startswith("#"): continue
        if line in ("tokens:", "swap:"):
            section=line[:-1]; continue
        if section == "tokens" and line.startswith("- "):
            value=line[2:].strip()
            require(value[:1] in ("'", '"') and value[-1:] == value[:1], "source token quoting " + path.name)
            result["tokens"].append(value[1:-1])
        elif section == "swap" and ": " in line:
            old, new=line.split(": ", 1); result["swap"][old]=new
        elif ": " in line:
            key, value=line.split(": ", 1)
            if value in ("true", "false"):
                result[key] = value == "true"
            elif value[:1] in ("'", '"') and value[-1:] == value[:1]:
                result[key] = value[1:-1]
            else:
                result[key] = value
    return result

def main():
    require(CLI.exists() and os.access(CLI, os.X_OK), "CLI must be executable")
    data=json.loads(RULES.read_text())
    expected={"AphoristicClosers","AuthorState","CorporateFiller","DecorativeContrast","LongSentence","MirroredRhythm","PlainVerbs","PolishedHeadings","ReviewVoice","SignpostNominalization","StancePhrases","TermDrift","WeakSTE"}
    require(data.get("version") == 1 and {r["id"] for r in data["rules"]} == expected and len(data["rules"]) == 13, "complete rule inventory")
    # Full metadata and trigger inventory parity against the fixed local sources.
    source=(ROOT / "tools/vale/styles/AgentVoice")
    for rule in data["rules"]:
        upstream=vale_rule(source / (rule["id"] + ".yml"))
        require(rule["extends"] == upstream["extends"] and rule["level"] == upstream["level"], "metadata parity " + rule["id"])
        require(rule.get("message") == upstream.get("message"), "message parity " + rule["id"])
        require(rule.get("scope", "document") == upstream.get("scope", "document"), "scope parity " + rule["id"])
        require(rule.get("ignorecase", False) == upstream.get("ignorecase", False), "case parity " + rule["id"])
        require(rule.get("tokens", []) == upstream["tokens"], "complete token parity " + rule["id"])
        require(rule.get("swap", {}) == upstream["swap"], "complete swap parity " + rule["id"])
    positives={
        "AphoristicClosers":"It breaks loudly.", "AuthorState":"What I concluded is this.",
        "CorporateFiller":"This is robust.", "DecorativeContrast":"not only x but also y.",
        "LongSentence":" ".join("word" + str(i) for i in range(37)) + ".",
        "MirroredRhythm":"Today it is not ready.", "PlainVerbs":"Turn off the switch.",
        "PolishedHeadings":"# Key takeaways\n", "ReviewVoice":"It would benefit from detail.",
        "SignpostNominalization":"This section covers one mechanism.", "StancePhrases":"Worth considering.",
        "TermDrift":"We utilise the tool.", "WeakSTE":"This is simple."
    }
    for rule_id, sample in positives.items():
        result=run("--mode","engineering","--policy","reference","--json","-",input=sample)
        found={d["rule_id"] for d in json.loads(result.stdout)["diagnostics"]}
        require(rule_id in found, "positive coverage " + rule_id)
    negative=run("--mode","engineering","--policy","reference","--json","-",input="A concise factual sentence.\n")
    require(not json.loads(negative.stdout)["diagnostics"], "negative coverage")
    def diagnostics(sample, mode="engineering", policy="reference"):
        result=run("--mode",mode,"--policy",policy,"--json","-",input=sample)
        return [(d["line"], d["rule_id"], d["matched_text"]) for d in json.loads(result.stdout)["diagnostics"]]
    # Vale wraps triggers in word boundaries, so near-miss words stay clean.
    require(diagnostics("Return on investment. We leveraged robustness in subfolders.\n") == [], "word boundaries")
    # Overlapping tokens in one rule report once, as one Vale alternation does.
    require(diagnostics("The open question is genuinely open.\n") == [(1,"StancePhrases","The open question is genuinely open")], "one match per alternation")
    # Blocks bound matches and sentences: headings, paragraphs and list items stand alone.
    long_paragraph=" ".join("word" + str(i) for i in range(31))
    require(diagnostics("# Release notes for the platform team\n\n" + long_paragraph + "\n") == [], "blank line ends a sentence")
    require(diagnostics("## What changed\n\nWe fixed what broke\n") == [], "no matches across blocks")
    require(diagnostics("- " + long_paragraph + "\n- " + long_paragraph + "\n") == [], "list items end sentences")
    # Indented and unclosed code blocks and mismatched fence closers stay masked; front matter
    # stays lintable, as it is in Vale.
    require(diagnostics("Intro.\n\n    set up the cluster\n\nDone.\n") == [], "indented code masked")
    require(diagnostics("- item\n\n    set up the cluster\n")[0][1] == "PlainVerbs", "list continuation stays prose")
    require(diagnostics("```\nset up\n~~~\nset up\n") == [], "fence closes only on its own character")
    require([rule for _, rule, _ in diagnostics("---\ntitle: set up\n---\nPlain text.\n")] == ["PlainVerbs","WeakSTE"], "front matter linted")
    # Personal mode runs only the rules tools/vale/.vale-personal.ini enables.
    require({rule for _, rule, _ in diagnostics("## Key takeaways\n\nWe leverage it.\n", "personal", "argument")} == {"CorporateFiller"}, "personal rule set")
    invalid=subprocess.run([str(CLI),"--mode","engineering","--policy","reference","-"],input=b"\xff\xfe bad\n",capture_output=True)
    require(invalid.returncode == 3, "invalid UTF-8 on stdin exits 3")
    # Every substitution entry is executable; regex alternatives are compared above
    # exactly, because generating safe prose for arbitrary regexes is not a parser test.
    for rule in data["rules"]:
        for old in rule.get("swap", {}):
            result=run("--mode","engineering","--policy","reference","--json","-",input=old + ".\n")
            found={d["rule_id"] for d in json.loads(result.stdout)["diagnostics"]}
            require(rule["id"] in found, "swap coverage " + rule["id"] + ": " + old)
    with tempfile.TemporaryDirectory() as temp:
        work=Path(temp); clean=work / "clean.md"; clean.write_text("A direct, short sentence.\n")
        bad=work / "bad.md"; bad.write_text("Worth noting.\n")
        warning=work / "warning.md"; warning.write_text("Turn off the switch.\n")
        mixed=work / "mixed.md"; mixed.write_text("Worth noting. Turn off the switch.\n")
        args=("--mode","engineering","--policy","reference","--json",str(bad))
        first=run(*args, cwd=work); second=run(*args, cwd=work)
        require(first.returncode == 1 and first.stdout == second.stdout, "deterministic engineering output")
        human_first=run("--mode","engineering","--policy","reference",str(bad),cwd=work)
        human_second=run("--mode","engineering","--policy","reference",str(bad),cwd=work)
        require(human_first.returncode == 1 and human_first.stdout == human_second.stdout, "deterministic human output")
        require(human_first.stdout == str(bad) + ":1:1: error StancePhrases: Avoid stance phrase 'Worth noting'. State the point directly.; replacement: null\n", "exact existence text diagnostic")
        doc=json.loads(first.stdout); require(doc["version"] == 1 and doc["diagnostics"], "versioned JSON")
        d=doc["diagnostics"][0]; require(set(d) == {"path","line","column","rule_id","severity","matched_text","message","replacement"}, "diagnostic fields")
        require(d["path"] == str(bad) and d["line"] == 1 and d["column"] == 1, "source positions")
        require(run("--mode","engineering","--policy","reference",str(clean),cwd=work).returncode == 0, "clean exits zero")
        require(run("--mode","personal","--policy","argument",str(bad),cwd=work).returncode == 0, "personal is advisory")
        require(run("--mode","engineering","--policy","reference",str(warning),cwd=work).returncode == 0, "warning-only engineering exits zero")
        require(run("--mode","engineering","--policy","reference",str(bad),cwd=work).returncode == 1, "error-only engineering exits one")
        require(run("--mode","engineering","--policy","reference",str(mixed),cwd=work).returncode == 1, "mixed engineering exits one")
        require(run("--mode","personal","--policy","reference",str(mixed),cwd=work).returncode == 0, "personal mixed findings exit zero")
        substitution_json=run("--mode","engineering","--policy","reference","--json",str(warning),cwd=work)
        substitution_doc=json.loads(substitution_json.stdout)["diagnostics"]
        plain=[item for item in substitution_doc if item["rule_id"] == "PlainVerbs"][0]
        require(plain["message"] == "Use the plain verb 'disable' instead of the phrasal verb 'Turn off'." and plain["replacement"] == "disable", "exact substitution JSON diagnostic")
        substitution_text=run("--mode","engineering","--policy","reference",str(warning),cwd=work)
        require(str(warning) + ":1:1: warning PlainVerbs: Use the plain verb 'disable' instead of the phrasal verb 'Turn off'.; replacement: disable\n" in substitution_text.stdout, "exact substitution text diagnostic")
        stdin=run("--mode","engineering","--policy","reference","--json","-",input="Worth noting.\n",cwd=work)
        require(stdin.returncode == 1 and json.loads(stdin.stdout)["diagnostics"][0]["path"] == "-", "stdin")
        require(run("--mode","bogus","--policy","reference",str(clean)).returncode == 2, "bad mode")
        require(run("--mode","engineering","--policy","bogus",str(clean)).returncode == 2, "bad policy")
        require(run("--mode","engineering","--policy","reference").returncode == 2, "missing input")
        require(run("--mode","engineering","--policy","reference",str(work / "missing.md")).returncode == 3, "unreadable input")
        # copied executable proves malformed sibling data fails with 2.
        copy=work / "humanizer-lint"; shutil.copy2(CLI, copy)
        (work / "rules.json").write_text('{"version":1,"rules":[{"id":"x","extends":"existence","level":"warning","tokens":["x"]},{"id":"x","extends":"existence","level":"warning","tokens":["x"]}]}')
        malformed=subprocess.run([str(copy),"--mode","engineering","--policy","reference",str(clean)],capture_output=True,text=True)
        require(malformed.returncode == 2, "duplicate rule data")
        (work / "rules.json").write_text('{"version":1,"rules":[{"id":"x","extends":"existence","level":"warning","tokens":["["]}]}')
        malformed=subprocess.run([str(copy),"--mode","engineering","--policy","reference",str(clean)],capture_output=True,text=True)
        require(malformed.returncode == 2, "malformed regex data")
        (work / "rules.json").write_text('{"version":1,"rules":[]}')
        malformed=subprocess.run([str(copy),"--mode","engineering","--policy","reference",str(clean)],capture_output=True,text=True)
        require(malformed.returncode == 2, "wrong rule inventory")
        (work / "rules.json").write_text('{"version":1,"rules":[{"id":"x","extends":"existence","level":"warning","tokens":["same"]},{"id":"y","extends":"existence","level":"warning","tokens":["same"]}]}')
        malformed=subprocess.run([str(copy),"--mode","engineering","--policy","reference",str(clean)],capture_output=True,text=True)
        require(malformed.returncode == 2, "conflicting trigger ownership")
        require(run("--help").returncode == 0, "help")
    masked=run("--mode","engineering","--policy","reference","--json",str(FIXTURE))
    got=json.loads(masked.stdout)["diagnostics"]
    positions={(d["line"], d["rule_id"]) for d in got}
    require((1,"PolishedHeadings") in positions and (3,"StancePhrases") in positions, "heading and prose lint")
    require((5,"StancePhrases") not in positions and (7,"StancePhrases") not in positions and (13,"StancePhrases") not in positions and (21,"StancePhrases") not in positions, "masked regions")
    require((9,"StancePhrases") in positions and (15,"StancePhrases") in positions and (18,"StancePhrases") in positions, "labels quotes alerts lint")
    label=next(d for d in got if d["line"] == 9 and d["rule_id"] == "StancePhrases")
    require(label["column"] == 2 and label["matched_text"] == "Worth noting", "masked source position")
    words36=" ".join("word" + str(i) for i in range(36)) + "."
    words37=" ".join("word" + str(i) for i in range(37)) + "."
    sentences=run("--mode","engineering","--policy","reference","--json","-",input=words36+"\n\n"+words37)
    longs=[d for d in json.loads(sentences.stdout)["diagnostics"] if d["rule_id"] == "LongSentence"]
    require(len(longs) == 1 and longs[0]["line"] == 3, "36/37 LongSentence boundary")
    notice=(ROOT / "skills/humanizer/tools/NOTICE").read_text(); readme=(ROOT / "skills/humanizer/tools/README.md").read_text()
    for phrase in (
        "Copyright (c) 2026 Dustin Yuchen Teng", "Permission is hereby granted, free of charge, to any person obtaining a copy",
        "The above copyright notice and this permission notice shall be included in all",
        "copies or substantial portions of the Software.",
        "THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR",
        "IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY",
        "IN NO EVENT SHALL THE", "AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER",
        "danyuchn/asd-ste100-skill", "8da6b6340aa22faf46fd07db8efbdea010cd38d9",
        "Adapted scope", "tools/vale/styles/AgentVoice/*.yml", "does not claim ASD-STE100 compliance",
    ): require(phrase in notice, "NOTICE contract")
    for phrase in (
        "Requirements", "Python 3", "Installation", "Invocation", "--mode engineering|personal",
        "--policy reference|argument", "-` for stdin", "multiple paths", "Engineering mode", "Personal mode",
        "JSON output", "message", "replacement", "deterministic", "Exit status", "0", "1", "2", "3",
        "Markdown masking", "37", "rules.json", "AgentVoice", "Vale", "Provenance", "Limitations", "NOTICE",
    ): require(phrase in readme, "README contract")
    print("prose-lint acceptance checks passed ({} assertions; 13 rules; 25 substitutions)".format(CHECKS))
if __name__ == "__main__": main()
