# Phase 2 reproducibility notes

No additional agents or swarms were used. No E4/E5 or explicit-formula targets were touched. No new Prove2Me theorem, proof, milestone, or submission was made.

## W1

The authoritative status file is `blueprint/entries.json`: 28 CHECKED and 17 INFERRED. Call maps are in `work/phase2/<label>-call-map.md`, with reports after batches 5, 10, 15, 20, and 23. Exact blockers are in `GAPS.md`.

## W2

`drafts/` contains the three extracted proof drafts, all logs, and `manifest.json`. The driver is `work/phase2/w2/check.sh`. It compiles each definition preamble and each draft separately using `lake env lean`; it does not run `lake build` or publish anything.

## W3

`work/phase2/w3/classify_edges.py` writes `blueprint/edge-kinds.json` from the saved original comparison plus the source-backed classification. Original platform counts are checked for consistency, not recomputed to force agreement.

## W4

`work/phase2/w4/fill_citation_audit.py` records the completed comparison in `paper/citation-audit.json`. Primary-source downloads, extracted text, and page images are under `work/phase2/w4/sources/`.

## W5

The definition review is `work/phase2/w5/definition-review.md`; the ten-question packet is `REVIEW-PACKET.md`.

## Rendering

Do not run the Phase 1 static generator. The Phase 2 renderer is `.scratch/rh-grh-readable/phase2-renderer/render_phase2.py`. It reads `blueprint/entries.json` and reuses only pure presentation functions from the older script.

 Commands used after that render:

```sh
cd paper
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build-45 rh-grh-readable-proof.tex > build-45/build.log 2>&1
cp build-45/rh-grh-readable-proof.pdf rh-grh-readable-proof.pdf

cd ../blueprint
../.scratch/leanblueprint-venv/bin/leanblueprint pdf > build/pdf.log 2>&1
cp print/print.pdf blueprint.pdf
PATH="$PWD/../.scratch/leanblueprint-venv/bin:$PATH" ../.scratch/leanblueprint-venv/bin/leanblueprint web > build/web.log 2>&1

cd ..
POSTPROCESS_WEB=1 python3 .scratch/rh-grh-readable/phase2-renderer/render_phase2.py
python3 .scratch/rh-grh-readable/phase2-renderer/validate_phase2.py
```

The native tool performs a transitive reduction. `POSTPROCESS_WEB=1` restores and classifies all 59 graph edges, including all 14 explanatory-only labels. The final blueprint is copied from `blueprint/print/print.pdf`, not from the older `blueprint/build/print.pdf`.

 Artifact checks are PASS. The article is 30 pages and the native blueprint PDF is 17 pages. All 208 internal HTML links resolve. PlasTeX reports 17 unresolved-label warnings and they remain recorded. A later read-only milestone refresh failed with a 401 API-key response; no write was attempted. No full compact Lean 4.35.0 build was replayed.
