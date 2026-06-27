#!/usr/bin/env python3
"""
Minimal quality scorer for review reports.

This is a reviewer-only tool: it scores `.md` review reports produced by
/review-paper, /seven-pass-review, /proofread, etc. There are no longer
any Quarto, Beamer, R, or LaTeX rubrics — those features were removed
when the repo was streamlined to a personal paper-review tool.

Scoring is intentionally lenient. A review report passes (≥80) unless
it is empty, missing required sections, or contains literal TODO markers.

Usage:
    python3 scripts/quality_score.py quality_reports/paper_review_X.md
    python3 scripts/quality_score.py quality_reports/**/*.md --summary
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

THRESHOLDS = {"commit": 80, "pr": 90, "excellence": 95}

REQUIRED_SECTIONS = (
    "summary",      # any heading containing "summary" or "verdict"
    "concern",      # "Major Concerns", "Minor Concerns", or similar
)


def score_report(path: Path) -> dict:
    content = path.read_text(encoding="utf-8", errors="replace").lower()
    issues: list[str] = []
    score = 100

    if not content.strip():
        return {"path": str(path), "score": 0, "status": "FAIL",
                "issues": ["empty file"]}

    if len(content) < 400:
        issues.append("report unusually short (<400 chars)")
        score -= 20

    for needle in REQUIRED_SECTIONS:
        if needle not in content:
            issues.append(f"no heading mentioning '{needle}'")
            score -= 15

    if "todo" in content or "tbd" in content or "xxx" in content:
        issues.append("contains placeholder marker (TODO/TBD/XXX)")
        score -= 10

    score = max(0, score)
    if score >= THRESHOLDS["excellence"]:
        status = "EXCELLENCE"
    elif score >= THRESHOLDS["pr"]:
        status = "PR_READY"
    elif score >= THRESHOLDS["commit"]:
        status = "COMMIT_READY"
    else:
        status = "BLOCKED"

    return {"path": str(path), "score": score, "status": status,
            "issues": issues}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", type=Path, nargs="+")
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    results = []
    exit_code = 0
    for p in args.paths:
        if not p.exists():
            print(f"error: {p} not found", file=sys.stderr)
            exit_code = 1
            continue
        if p.suffix != ".md":
            print(f"skip: {p} (only .md review reports are scored)",
                  file=sys.stderr)
            continue
        r = score_report(p)
        results.append(r)
        if not args.json:
            print(f"{r['path']}: {r['score']}/100 [{r['status']}]")
            if not args.summary:
                for issue in r["issues"]:
                    print(f"  - {issue}")
        if r["score"] < THRESHOLDS["commit"]:
            exit_code = max(exit_code, 1)

    if args.json:
        print(json.dumps(results, indent=2))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
