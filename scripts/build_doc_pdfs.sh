#!/bin/bash
# Typeset docs/NN-*.md to PDF next to each source.
# Usage: scripts/build_doc_pdfs.sh docs/00-summary.md [more files...]
# Needs pandoc and xelatex; uses Georgia and Menlo (macOS) and paper/header.tex.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
for src in "$@"; do
  out="${src%.md}.pdf"
  extra="-V fontsize=10pt"
  # The 45-steps document has an eight-column table: set it landscape.
  [[ "$src" == *11-the-45-steps.md ]] && extra="-V geometry:landscape -V fontsize=9pt"
  pandoc "$src" -o "$out" \
    --pdf-engine=xelatex \
    -H "$root/paper/header.tex" \
    --lua-filter="$root/scripts/breakable-code.lua" \
    -V mainfont=Georgia -V monofont=Menlo \
    -V geometry:margin=2.2cm -V papersize=letter $extra \
    -V colorlinks=true -V linkcolor=black -V urlcolor=blue \
    --resource-path="$(dirname "$src")"
  echo "built $out"
done
