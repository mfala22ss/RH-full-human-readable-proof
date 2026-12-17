#!/bin/bash
set -euo pipefail
ROOT_DIR="$(pwd)"
export PYTHONPATH="$ROOT_DIR/work/phase8"
# The documents carry this same fixed date, making the PDF replay byte-reproducible.
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-$(date -u -d '2026-12-17 00:00:00 UTC' +%s)}"
export FORCE_SOURCE_DATE="${FORCE_SOURCE_DATE:-1}"
printf 'Phase 8 build root: %s\n' "$ROOT_DIR"

python3 work/phase8/generate_report.py
python3 work/phase8/build_documents.py
mkdir -p deliver/phase8/logs .scratch/phase8/build

build_one() {
  local doc="$1"
  cd "$ROOT_DIR/deliver/phase8"
  latexmk -g -lualatex -interaction=nonstopmode -halt-on-error -file-line-error \
    -outdir="$ROOT_DIR/.scratch/phase8/build/$doc" "$doc.tex" \
    > "$ROOT_DIR/deliver/phase8/logs/$doc-latexmk.log" 2>&1
  cp "$ROOT_DIR/.scratch/phase8/build/$doc/$doc.pdf" "$ROOT_DIR/deliver/phase8/$doc.pdf"
  cp "$ROOT_DIR/.scratch/phase8/build/$doc/$doc.log" "$ROOT_DIR/deliver/phase8/logs/$doc.log"
  cd "$ROOT_DIR"
}

for doc in paper derivations provenance referees; do
  build_one "$doc"
done
python3 work/phase8/lint.py > deliver/phase8/logs/lint-driver.log
# This verifies the twelve local companions, not another copy of the compact build.
python3 work/phase8/verify_companions.py > deliver/phase8/logs/companions-driver.log
python3 work/phase8/validate_documents.py > deliver/phase8/logs/document-validation-preliminary.log
# Include the measured quality report, then rebuild and validate once more.
cd "$ROOT_DIR"
python3 work/phase8/build_documents.py
for doc in paper derivations provenance referees; do
  build_one "$doc"
done
python3 work/phase8/lint.py > deliver/phase8/logs/lint-driver.log
python3 work/phase8/validate_documents.py > deliver/phase8/logs/document-validation.log
