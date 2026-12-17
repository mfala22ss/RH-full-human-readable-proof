# Phase 10: Covolume and height according to STYLE.md

The proper paper is **[paper.pdf](paper.pdf)** (9 pages), with **[REPORT.md](reports/REPORT.md)** as its dependency and verification summary. Validation is **[VALIDATION.json](VALIDATION.json)**. Archive: `../phase10.zip`, with a sidecar SHA-256.

This package follows `STYLE.md` and the current reproduction skill. It covers Theorem C and its covolume prerequisites, not a full independent proof of RH/GRH. Older packages are not edited.

## Main files

- `paper.pdf` and `paper.tex`: journal-style paper in `amsart`, with definitions, proofs, faithfulness remarks and numbered open-dependency environments.
- `reports/claims.md`: exact partial inventory of thirteen source claims.
- `reports/issues.md`: corrected documentation defects and remaining reconstruction limits.
- `reports/REPORT.md`: source, proof status, reproduction methods, exact dependencies, commands and limitations.
- `checks/`: companion Lean declarations, axiom audit, models, and reproduction validators.
- `logs/`: alias `checks/` in this package; the same actual build and axiom records.
- `repro/`: place-holder for archive documentation only; runnable checks are collected in `checks/`.

The authoritative source and selected file provenance are `reports/SOURCE.md` and `reports/SHA256SUMS`, with accompanying LICENSE and NOTICE.

## Open dependencies

| ID | Meaning and boundary |
|---|---|
| OD-1 | Chain factorization and CostsSquares normalization. |
| OD-2 | Existence of a fit family; used only at the final existential instantiation. |
| OD-3 | Inverse Hecke-value height, including its dimension power. |
| OD-4 | Comparison forms, surjectivity, nonzero scalars, testedness, integrality and untwisted size. |
| OD-5 | Finite-place denominator estimates and explicit Auerbach coordinates. |
| OD-6 | Crude spanning forms and scale absorption into $db$. |
| OD-7 | Weighted-triangle injectivity used for chain nonvanishing. |

No open dependency is presented as independently reconstructed ordinary mathematics or as a verified classical literature citation. The new local companions check only their stated algebraic consequences.

## Verification completed

- 13 source claims inventoried and 13 declaration locations checked.
- 7 companion and 7 source reports: only `propext`, `Classical.choice`, `Quot.sound`, no unexpected axioms.
- 25 of 25 model checks passed.
- Final LaTeX status: 0 warnings, 0 fatal errors, 0 missing glyphs, 0 overfull hboxes/vboxes, 0 unresolved references or citations.
- Source worktree and snapshot hashes checked.

The primary mathematical proof remains conditional on OD-1 to OD-7. No human independent referee has assessed the paper. No full compact build or external submission was made.

## Rebuild locally

From the enclosing project root, with the existing exact pinned Lean environment:

```bash
latexmk -g -lualatex -interaction=nonstopmode -halt-on-error -outdir=reproductions/covolume-height-paper/build reproductions/covolume-height-paper/paper.tex
bash reproductions/covolume-height-paper/verify_lean.sh
python3 reproductions/covolume-height-paper/repro/models.py
python3 reproductions/covolume-height-paper/repro/check_lean_output.py
python3 reproductions/covolume-height-paper/repro/validate_document.py
```

No new toolchain installation is required. Compare artifacts in a separate extraction if preserving this immutable delivery.
