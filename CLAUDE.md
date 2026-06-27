# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with this repository.

## What this repo does

A personal harness for **reviewing law and humanities papers** — judging suitability for publication and drafting constructive suggestions. Drop a manuscript into `papers/` and invoke one of the review skills. Reports land in `quality_reports/`.

This is not a writing or teaching tool. There is no slide deck workflow, no LaTeX compilation, no data analysis. If you find yourself wanting to compile something or render slides, you are in the wrong repo.

---

## Reading order on session start

1. [MEMORY.md](MEMORY.md) — `[LEARN]` entries from prior reviewing sessions (auto-loaded)
2. Most recent file in [`quality_reports/plans/`](quality_reports/plans/) — active plan, if any

---

## Core Principles

- **Plan first** — enter plan mode before non-trivial tasks; save plans to `quality_reports/plans/YYYY-MM-DD_short-description.md`.
- **Reports on disk** — every review writes a `.md` report under `quality_reports/` so it survives context compression.
- **[LEARN] tags** — when corrected, append `[LEARN:category] wrong → right` to [MEMORY.md](MEMORY.md).

---

## Skills Quick Reference

| Command | What it does |
|---|---|
| `/review-paper [paper]` | Comprehensive review — flags: `--adversarial`, `--peer <journal>`, `--peer --r2/--r3/--stress`. |
| `/seven-pass-review [paper]` | 7 parallel lenses (abstract, intro, method, results, robustness, prose, citations) → synthesised report. |
| `/proofread [paper]` | Grammar / typos / terminology consistency only. |
| `/verify-claims [text]` | Chain-of-Verification on factual claims (forked context). |
| `/validate-bib [paper]` | Citation ↔ bibliography cross-check (`--semantic` adds DOI verification). |
| `/lit-review [topic]` | Literature search + synthesis — useful for judging novelty / positioning of a paper under review. |
| `/commit [msg]` | Stage → commit → PR → merge. |
| `/context-status` | Session health and context usage. |

---

## Folder map

- `papers/` — drop manuscripts here (`.pdf`, `.docx`, `.md`, `.tex`).
- `quality_reports/` — every review writes here.
  - `plans/` — active plans (DRAFT / APPROVED / COMPLETED).
  - `specs/` — requirements specs for non-trivial reviewing tasks.
  - `session_logs/` — running notes per session.
  - `peer_review_*/` — outputs of `/review-paper --peer`.
  - `lit_reviews/` — outputs of `/lit-review`.
  - `merges/` — quality reports at merge time.
  - `decisions/` — decision records.
- `scripts/quality_score.py` — minimal scorer for review reports (≥80 to commit).
- `templates/` — `session-log.md`, `quality-report.md`, `journal-profile-template.md`, `requirements-spec.md`.
- `.claude/` — orchestration: `skills/`, `agents/`, `rules/`, `hooks/`, `references/`.

---

## Two-tier memory

- [MEMORY.md](MEMORY.md) (committed) — reviewing lessons that generalise across papers.
- `.claude/state/personal-memory.md` (gitignored) — machine-specific paths or per-author quirks.
