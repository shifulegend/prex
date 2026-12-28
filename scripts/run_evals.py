#!/usr/bin/env python3
"""Validate preX evals and the repo invariants they depend on.

The eval cases in evals/evals.json describe expected agent behaviour.
This runner makes them executable checks: schema, scenario coverage,
skill frontmatter, reference completeness, and README claims.
No third-party dependencies. Exit code 0 means every check passed.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAILURES = []


def check(condition, message):
    if condition:
        print(f"  ok  {message}")
    else:
        print(f"FAIL  {message}")
        FAILURES.append(message)


def read(rel):
    path = ROOT / rel
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def main():
    print("evals/evals.json")
    try:
        evals = json.loads(read("evals/evals.json"))
    except json.JSONDecodeError as exc:
        print(f"FAIL  evals.json is not valid JSON: {exc}")
        return 1
    check(isinstance(evals, list) and len(evals) >= 3, "at least 3 eval cases")

    queries, behaviours = [], []
    for i, case in enumerate(evals, 1):
        label = f"case {i}"
        check(case.get("skills") == ["prex"], f"{label}: skills is ['prex']")
        query = case.get("query", "")
        check(isinstance(query, str) and len(query.strip()) >= 10,
              f"{label}: query is a real prompt")
        check(isinstance(case.get("files"), list), f"{label}: files is a list")
        expected = case.get("expected_behavior", [])
        check(isinstance(expected, list) and len(expected) >= 3
              and all(isinstance(b, str) and b.strip() for b in expected)
              and len(set(expected)) == len(expected),
              f"{label}: >=3 unique expected behaviours")
        queries.append(query.lower())
        behaviours.extend(b.lower() for b in expected)

    joined_q, joined_b = " ".join(queries), " ".join(behaviours)
    check("from scratch" in joined_q, "coverage: greenfield scenario")
    check("existing" in joined_q, "coverage: brownfield scenario")
    check("team" in joined_q, "coverage: team scenario")
    for term in ("interview", "ears", "plan mode", "claude.md"):
        check(term in joined_b, f"coverage: expected behaviour mentions {term}")

    print("SKILL.md")
    skill = read("SKILL.md")
    check(skill.startswith("---\n"), "frontmatter present")
    check(re.search(r"^name:\s*prex\s*$", skill, re.M) is not None,
          "frontmatter name is prex")
    check("/prex" in skill, "invocation command documented")
    batch_a = skill.split("### Batch A", 1)[-1].split("### Batch B", 1)[0].lower()
    check("edge case" not in batch_a and "what are you building" in batch_a,
          "interview opens with the idea, not edge cases")
    batch_c = skill.split("### Batch C", 1)[-1].lower()
    check(batch_c.index("7. **first feature to build")
          < batch_c.index("8. **tricky situations"),
          "tricky situations asked only after the first feature")
    for rel in ("references/sdd-frameworks.md", "references/ears-framework.md",
                "references/canonical-templates.md"):
        check(rel in skill and (ROOT / rel).is_file(), f"linked reference exists: {rel}")

    print("references/")
    ears = read("references/ears-framework.md").lower()
    for pattern in ("ubiquitous", "event-driven", "state-driven",
                    "unwanted", "optional"):
        check(pattern in ears, f"EARS pattern documented: {pattern}")
    check("alistairmavin.com/ears" in ears, "EARS official source linked")

    sdd = read("references/sdd-frameworks.md")
    for name in ("OpenSpec", "Spec Kit", "BMAD", "Kiro"):
        check(name in sdd, f"framework documented: {name}")
    check(sdd.count("https://") >= 4, "official source link per framework")
    check("do not invent" in sdd.lower(),
          "guardrail: verify current docs, do not invent commands")

    print("README.md")
    readme = read("README.md")
    check("spec-driven development" in readme.lower(),
          "searchable keyword: spec-driven development")
    check("assets/demo.gif" in readme and (ROOT / "assets/demo.gif").is_file(),
          "demo GIF linked and present")
    check((ROOT / "assets/demo.cast").is_file(), "demo asciinema cast present")
    last_section = readme.rstrip().rsplit("\n## ", 1)[-1]
    check(last_section.startswith("Related")
          and "github.com/shifulegend/claude-ready" in last_section,
          "cross-reference to claude-ready is the final section")
    ears_lines = [ln for ln in readme.splitlines() if " SHALL " in ln]
    check(len(ears_lines) >= 2, "README EARS examples present")

    print()
    if FAILURES:
        print(f"{len(FAILURES)} check(s) failed")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
