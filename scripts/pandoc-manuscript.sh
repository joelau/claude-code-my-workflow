#!/usr/bin/env bash
# scripts/pandoc-manuscript.sh — Convert manuscript LaTeX to HTML or Word
# Usage: ./scripts/pandoc-manuscript.sh [html|docx|both]

set -euo pipefail

MANUSCRIPT_DIR="Manuscript"
SOURCE="$MANUSCRIPT_DIR/main.tex"
BIB="Bibliography_base.bib"
FORMAT="${1:-both}"

if [ ! -f "$SOURCE" ]; then
    echo "Error: $SOURCE not found" >&2
    exit 1
fi

if [[ "$FORMAT" == "html" || "$FORMAT" == "both" ]]; then
    pandoc "$SOURCE" \
        --bibliography="$BIB" \
        --citeproc \
        --standalone \
        --number-sections \
        -o "$MANUSCRIPT_DIR/main.html"
    echo "Created: $MANUSCRIPT_DIR/main.html"
fi

if [[ "$FORMAT" == "docx" || "$FORMAT" == "both" ]]; then
    pandoc "$SOURCE" \
        --bibliography="$BIB" \
        --csl="$MANUSCRIPT_DIR/apa.csl" \
        --citeproc \
        --number-sections \
        --reference-doc="$MANUSCRIPT_DIR/reference.docx" \
        -o "$MANUSCRIPT_DIR/main.docx"
    echo "Created: $MANUSCRIPT_DIR/main.docx"
fi
