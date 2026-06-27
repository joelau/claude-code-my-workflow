# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.



---

## Reading order on session start

1. [MEMORY.md](MEMORY.md) — `[LEARN]` entries from prior sessions (auto-loaded)
2. Most recent file in [`quality_reports/plans/`](quality_reports/plans/) — active plan, if any

---

## Core Principles

- **Plan first** — enter plan mode before non-trivial tasks; save plans to `quality_reports/plans/YYYY-MM-DD_short-description.md`
- **Verify after** — compile/render and confirm output at the end of every task
- **Single source of truth**
  - Paper: `Manuscript/main.tex` → `./scripts/pandoc-manuscript.sh both` → `Manuscript/main.html` + `main.docx`
  - Slides: Beamer `Slides/*.tex` is authoritative; `Quarto/*.qmd` mirrors derive via `/translate-to-quarto`
- **Quality gates** — nothing ships below 80/100 (enforced by `/commit`, not by a git hook)
- **[LEARN] tags** — when corrected, append `[LEARN:category] wrong → right` to [MEMORY.md](MEMORY.md)

The manuscript draft currently lives in `master_supporting_docs/drafts/`. Key references (Tappolet, Deonna, Tye, Mitchell, Wringe, Yip) are in `master_supporting_docs/supporting_papers/`. `Manuscript/` and `Slides/` are empty stubs awaiting the first authored file.

---

## Commands

```bash
# Manuscript (3-pass XeLaTeX + bibtex) — invoke via /compile-manuscript
cd Manuscript && TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
BIBINPUTS=..:$BIBINPUTS bibtex main
TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex

# Pandoc conversion (HTML + Word) — derives from main.tex
./scripts/pandoc-manuscript.sh both    # or: html | docx

# Beamer slides (same 3-pass pattern) — invoke via /compile-latex
cd Slides && TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode <file>.tex

# Deploy Quarto slides to docs/ for GitHub Pages — invoke via /deploy
./scripts/sync_to_docs.sh <LectureN>

# Quality score (0–100; halts /commit if < 80)
python scripts/quality_score.py <path>

# Environment sanity check
./scripts/validate-setup.sh
```

LaTeX preambles live in `Preambles/` and must be on `TEXINPUTS` when compiling from `Manuscript/` or `Slides/`. The centralized `Bibliography_base.bib` sits at repo root and must be on `BIBINPUTS`.

---

## Quality Thresholds (advisory)

| Score | Checkpoint   | Meaning                  |
|-------|--------------|--------------------------|
| 80    | Commit       | Good enough to save      |
| 90    | PR           | Ready for deployment     |
| 95    | Excellence   | Aspirational             |

`/commit` halts below 80 and asks for an explicit override reason.

---

## Architecture: the contractor / orchestrator pattern

The user describes a task; Claude plans, invokes a **skill**, and the skill internally runs implement → verify → review → fix → re-verify → score (max 5 rounds). This pattern is **not** a runtime — it is implemented inside specific skills. Important consequences:

- Exiting plan mode does not trigger the loop. You must invoke the right skill.
- `quality_score.py` is enforced only inside `/commit`. A direct `git commit` bypasses it.
- Cross-artifact review (paper ↔ R scripts) auto-activates inside `/review-paper` when detection signals fire — see [`.claude/rules/cross-artifact-review.md`](.claude/rules/cross-artifact-review.md).

Skills that fully implement the loop: `/commit`, `/qa-quarto`, `/review-paper --adversarial`, `/create-lecture`, `/data-analysis`, `/review-paper --peer`. Full protocol in [`.claude/rules/orchestrator-protocol.md`](.claude/rules/orchestrator-protocol.md).

Specialized agents under `.claude/agents/` each cover one dimension (proofreader, slide-auditor, pedagogy-reviewer, r-reviewer, domain-referee, methods-referee, editor, …). They are invoked by skills, not directly.

---

## Skills Quick Reference

### Paper writing

| Command                                       | What it does                                                         |
|-----------------------------------------------|----------------------------------------------------------------------|
| `/compile-manuscript [file]`                  | 3-pass XeLaTeX + bibtex for article manuscript                       |
| `/compile-latex [file]`                       | 3-pass XeLaTeX + bibtex for Beamer slides                            |
| `/proofread [file]`                           | Grammar/typo/overflow review                                         |
| `/review-paper [file]`                        | Manuscript review — `--adversarial` / `--peer <journal>` / `--stress`|
| `/seven-pass-review`                          | Seven-pass parallel adversarial review                               |
| `/respond-to-referees [report] [manuscript]`  | R&R cross-reference + response draft                                 |
| `/validate-bib`                               | Cross-reference citations (`--semantic` for DOI checks)              |
| `/verify-claims [file]`                       | Chain-of-Verification fact-check (forked context)                    |
| `/audit-reproducibility`                      | Verify numeric claims against R/Stata/Python outputs                 |

### Slides

| Command                | What it does                                                |
|------------------------|-------------------------------------------------------------|
| `/translate-to-quarto` | Beamer .tex → Quarto .qmd mirror (multi-phase)              |
| `/qa-quarto`           | Adversarial Quarto-vs-Beamer parity (critic-fixer loop)     |
| `/slide-excellence`    | Multi-agent fanout: visual + pedagogy + proofread           |
| `/visual-audit`        | Single-lens layout audit                                    |
| `/extract-tikz`        | TikZ → standalone PDFs → SVGs (0-indexed)                   |

### Research

| Command                          | What it does                              |
|----------------------------------|-------------------------------------------|
| `/lit-review [topic]`            | Literature search + synthesis             |
| `/research-ideation [topic]`     | RQ + hypotheses + empirical strategies    |
| `/interview-me [topic]`          | Multi-turn interview → structured spec    |

### Infrastructure

| Command             | What it does                                         |
|---------------------|------------------------------------------------------|
| `/commit [msg]`     | Stage → commit → PR → merge (halts < 80/100)         |
| `/deploy [LectureN]`| Render Quarto + sync to `docs/`                      |
| `/context-status`   | Session health + context usage                       |

---

## Two-tier memory

- [MEMORY.md](MEMORY.md) (committed, ≤200 lines) — generic learnings that help any forker
- `.claude/state/personal-memory.md` (gitignored) — machine-specific paths, tool versions, personal preferences

Rule of thumb: "Would a biology PhD student forking this repo benefit?" Yes → MEMORY.md. No → personal-memory.md.

---

## Folder map (only what isn't self-evident)

- `Preambles/` — `header.tex` (slides), `manuscript-preamble.tex` (paper); both expected on `TEXINPUTS`
- `master_supporting_docs/` — source PDFs of cited papers and the current paper draft
- `quality_reports/{plans,specs,session_logs,merges,peer_review_OJLS,…}/` — durable artifacts that survive context compression
- `explorations/` — research sandbox (see rules; not for production work)
- `docs/` — GitHub Pages output, auto-generated by `/deploy`; do not hand-edit
- `templates/` — session log + requirements spec templates
- `.claude/{skills,agents,rules,hooks,references}/` — the orchestration machinery
