---
name: compile-manuscript
description: Compile an article-class LaTeX manuscript with XeLaTeX (3 passes + bibtex). Use when user says "compile the paper", "build the manuscript", "compile main.tex", "render the paper", or asks why the manuscript isn't producing a PDF. Operates on `Manuscript/*.tex`.
argument-hint: "[filename without .tex extension, default: main]"
allowed-tools: ["Read", "Bash", "Glob"]
---

# Compile Article Manuscript

Compile an article-class manuscript using XeLaTeX with full citation resolution.

## Steps

1. **Navigate to Manuscript/ directory** and compile with 3-pass sequence:

```bash
cd Manuscript
TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode ${ARGUMENTS:-main}.tex
BIBINPUTS=..:$BIBINPUTS bibtex ${ARGUMENTS:-main}
TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode ${ARGUMENTS:-main}.tex
TEXINPUTS=../Preambles:$TEXINPUTS xelatex -interaction=nonstopmode ${ARGUMENTS:-main}.tex
```

**Alternative (latexmk):**
```bash
cd Manuscript
TEXINPUTS=../Preambles:$TEXINPUTS BIBINPUTS=..:$BIBINPUTS latexmk -xelatex -interaction=nonstopmode ${ARGUMENTS:-main}.tex
```

2. **Check for warnings:**
   - Grep output for `Overfull \\hbox` warnings
   - Grep for `undefined citations` or `Label(s) may have changed`
   - Report any issues found

3. **Open the PDF** for visual verification:
   ```bash
   open Manuscript/${ARGUMENTS:-main}.pdf          # macOS
   # xdg-open Manuscript/${ARGUMENTS:-main}.pdf    # Linux
   ```

4. **Report results:**
   - Compilation success/failure
   - Number of overfull hbox warnings
   - Any undefined citations
   - PDF page count

## Why 3 passes?
1. First xelatex: Creates `.aux` file with citation keys
2. bibtex: Reads `.aux`, generates `.bbl` with formatted references
3. Second xelatex: Incorporates bibliography
4. Third xelatex: Resolves all cross-references with final page numbers

## Important
- **Always use XeLaTeX**, never pdflatex
- **TEXINPUTS** is required: manuscript preamble lives in `Preambles/`
- **BIBINPUTS** is required: `Bibliography_base.bib` lives in the repo root
- Default file is `main` if no argument is provided
