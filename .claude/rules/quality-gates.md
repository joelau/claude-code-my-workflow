---
paths:
  - "quality_reports/**/*.md"
---

# Quality Review & Scoring Rubrics

> **Framing:** Thresholds are **advisory at the harness level**. The `/commit` skill optionally runs `quality_score.py` on changed review reports and halts on failure until the user fixes or explicitly overrides. There is no git pre-commit hook that blocks a direct `git commit` — if you bypass the skill, you bypass the review.

## Thresholds

- **80/100 = Commit** — good enough to save
- **90/100 = PR** — ready for deployment
- **95/100 = Excellence** — aspirational

## Review reports (.md)

| Severity | Issue | Deduction |
|----------|-------|-----------|
| Critical | Empty file | -100 |
| Major | Report unusually short (<400 chars) | -20 |
| Major | Missing summary/verdict section | -15 |
| Major | Missing concerns section | -15 |
| Minor | Contains TODO / TBD / XXX placeholders | -10 |

(The full rubric lives in `scripts/quality_score.py`. Edit there to change scoring.)

## Enforcement (by the /commit skill only)

- **Score < 80:** Halt within `/commit`. List blocking issues. User may override with an explicit natural-language signal ("commit anyway" / "skip quality gate") and a reason — the override is logged in the commit body.
- **Score < 90:** Allow commit within `/commit`, warn. List recommendations.
- **Direct `git commit`** (bypassing the skill): no enforcement.

## Quality Reports

Generated **only at merge time**. Use `templates/quality-report.md` for format.
Save to `quality_reports/merges/YYYY-MM-DD_[branch-name].md`.
