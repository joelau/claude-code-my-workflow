# Review

A personal Claude Code harness for **reviewing law and humanities papers**.

## What it does

Drop a manuscript into `papers/` and invoke one of the review skills:

| Skill | Use |
|---|---|
| `/review-paper papers/<file>` | One comprehensive review report. Add `--adversarial` for an iterative critic-fixer loop, or `--peer <journal>` for a simulated editor + 2 referees pipeline. |
| `/seven-pass-review papers/<file>` | Seven parallel lenses (abstract, intro, method, results, robustness, prose, citations) synthesised into one report. Heavier but more thorough. |
| `/proofread papers/<file>` | Grammar / typos / terminology only. |
| `/verify-claims <text>` | Chain-of-Verification fact-check (forked context). |
| `/validate-bib papers/<file>` | Citations ↔ bibliography cross-check. |
| `/lit-review <topic>` | Literature search to assess the paper's novelty and positioning. |

All reports are written to `quality_reports/`.

## Repo layout

```
papers/             # drop manuscripts here
quality_reports/    # every review writes here
scripts/            # quality_score.py
templates/          # session-log, quality-report, journal-profile, requirements-spec
.claude/            # skills, agents, rules, hooks, references
MEMORY.md           # auto-loaded reviewing lessons
CLAUDE.md           # session instructions for Claude Code
```

## Workflow

1. Drop manuscript in `papers/`.
2. Run a review skill.
3. Read the report under `quality_reports/`.
4. Iterate (`/review-paper --adversarial` for revision loop, `--peer <journal>` for a journal simulation, `--peer --r2` for R&R rounds).

That's it.
