"""
GUIDE version check
===================

The GUIDE version is stated in many files. `GUIDE_VERSION` in skill/build_skill.py is the
authority; this script fails when any other site disagrees with it, so a release cannot ship
with one of them left behind.

    python check_versions.py

It reads files only: no model, no network. It exits non-zero on any mismatch, so it runs in CI.
The generated files (the skill references, the plugin mirror) are covered by
`python skill/build_skill.py` followed by `git diff --exit-code -- skill`, not here.

When a release adds a place that states the version, add it to SITES.

It also checks the counts. The number of archetypes, dimensions and agents is stated in prose
across the repository. The true figures are counted from the files, and a statement of a
different total fails. History is exempt (see COUNT_EXEMPT).

Author: Jeremy Terhune
Copyright 2026 Jeremy Terhune
License: Apache-2.0 (see LICENSE and NOTICE in the repository root)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# (file, pattern with one group that must equal the version, what the site is)
SITES = [
    ("skill/guide-instructional-design/package.json", r'"version":\s*"([^"]+)"', "skill package.json"),
    ("skill/guide-instructional-design-plugin/.claude-plugin/plugin.json", r'"version":\s*"([^"]+)"', "plugin.json"),
    ("skill/guide-instructional-design/SKILL.md", r"Evaluator \(v([\d.]+)\)", "SKILL.md footer"),
    ("skill/guide-instructional-design/references/00_archetype_index.md", r"Tracks GUIDE v([\d.]+)\.", "index header"),
    ("skill/guide-instructional-design/references/00_archetype_index.md", r"Evaluator \(v([\d.]+)\)", "index footer"),
    ("skill/guide-instructional-design/references/NOTICE.md", r"^Version ([\d.]+)", "skill NOTICE"),
    ("skill/README.md", r"Version: \*\*([\d.]+)\*\*", "skill README header"),
    ("skill/README.md", r"\(currently ([\d.]+)\)", "skill README versioning section"),
    ("skill/guide-instructional-design-plugin/PIPELINE.md", r"Tracks GUIDE \*\*v([\d.]+)\*\*", "PIPELINE.md header"),
    ("skill/guide-instructional-design-plugin/PIPELINE.md", r"\*Tracks GUIDE v([\d.]+)\.", "PIPELINE.md footer"),
    ("guide_pipeline.py", r"Evaluator \(v([\d.]+)\)", "guide_pipeline.py docstring"),
    ("CITATION.cff", r"^version: ([\d.]+)", "CITATION.cff"),
    ("README.md", r"\*\*Latest:\*\* \[v([\d.]+)\]", "README Latest line"),
    ("README.md", r"releases/tag/v([\d.]+)\) \(", "README Latest link"),
    ("README.md", r"# Printable rubric \(v([\d.]+)\)", "README file tree"),
    ("README.md", r"\(Version ([\d.]+)\) \[Computer software\]", "README citation"),
    ("STATUS.md", r"Last checked: [\d-]+, at v([\d.]+)\.", "STATUS header"),
    ("CHANGELOG.md", r"^## \[(\d+\.\d+\.\d+)\]", "CHANGELOG newest release heading"),
    ("CHANGELOG.md", r"^\[Unreleased\]: .*compare/v([\d.]+)\.\.\.HEAD", "CHANGELOG Unreleased link"),
]


# Files that state earlier counts on purpose: history, records of past runs, and tables of text swaps.
COUNT_EXEMPT = ("CHANGELOG.md", "STATUS.md", "self-evaluations/", "docs/build_rubric_docx.py",
                "docs/archetype_11_evidence_and_decisions.md", "archetypes/edge_cases_", "check_versions.py")
COUNT_SUFFIXES = (".md", ".json", ".cff", ".py", ".yml")
# (pattern, which count it states, smallest number that can only be a total)
COUNT_PATTERNS = [
    (r"\b(\d+) archetypes\b", "archetypes", 9),
    (r"\b(\d+) (?:evaluation |theory-grounded )?dimensions\b", "dimensions", 54),
    (r"\b(\d+)[- ]agents?\b", "agents", 12),
]


def true_counts() -> dict[str, int]:
    archetypes = len(list((ROOT / "archetypes").glob("handoff_*.md")))
    agents = len(list((ROOT / "skill" / "guide-instructional-design-plugin" / "agents").glob("*.md")))
    return {"archetypes": archetypes, "dimensions": archetypes * 6, "agents": agents}


def count_problems() -> list[str]:
    """Statements of a total that differ from the files: an old count left behind."""
    counts = true_counts()
    problems = []
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT).as_posix()
        if not path.is_file() or path.suffix not in COUNT_SUFFIXES or rel.startswith((".git/", ".claude/")):
            continue
        if any(rel.startswith(e) for e in COUNT_EXEMPT):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for pattern, what, floor in COUNT_PATTERNS:
                for found in re.finditer(pattern, line):
                    stated = int(found.group(1))
                    if stated >= floor and stated != counts[what]:
                        problems.append(f"{rel}:{number}: says {stated} {what}, and there are {counts[what]}")
    return problems


def guide_version() -> str:
    text = (ROOT / "skill" / "build_skill.py").read_text(encoding="utf-8")
    found = re.search(r'^GUIDE_VERSION = "([^"]+)"', text, re.MULTILINE)
    if not found:
        raise SystemExit("GUIDE_VERSION not found in skill/build_skill.py")
    return found.group(1)


def main() -> int:
    version = guide_version()
    problems = []
    for rel, pattern, what in SITES:
        text = (ROOT / rel).read_text(encoding="utf-8")
        found = re.search(pattern, text, re.MULTILINE)
        if not found:
            problems.append(f"{rel}: {what} not found (pattern {pattern!r})")
        elif found.group(1) != version:
            problems.append(f"{rel}: {what} says {found.group(1)}, expected {version}")
    stale = count_problems()
    for p in problems + stale:
        print(f"  FAIL  {p}")
    if problems:
        print(f"\n{len(problems)} version site(s) disagree with GUIDE_VERSION = {version}.")
    if stale:
        print(f"\n{len(stale)} statement(s) of an old count.")
    if problems or stale:
        return 1
    counts = true_counts()
    print(f"All {len(SITES)} version sites say {version}.")
    print(f"No stale counts: {counts['archetypes']} archetypes, {counts['dimensions']} dimensions, "
          f"{counts['agents']} agents.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
