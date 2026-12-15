# Phase 6: guided proof reading and external comparison

## Main artifacts

- **`paper.pdf`**: 73-page new journal-density guided reading, source in `paper.tex` and `chapters/`.
- **`derivations.pdf`**: 306-page complete evidence bundle. It contains a 2-page cover, the unchanged 135-page Phase 5 main paper, the unchanged 127-page Phase 5 blueprint, and the new 42-page Phase 6 evidence supplement.
- **`VALIDATION.json`**: machine-readable 34-check package validation record.
- **`SHA256SUMS`**: checksums of the complete package.

The accepted Phase 5 files remain unchanged in `deliver/phase5/`. The two legacy PDFs here were compared byte-for-byte with those files. Raw legacy text is preserved without normalization; the new paper's rendered text was separately checked and contains neither U+2013 nor U+2014. `derivations.pdf` does not replace the earlier evidence with the shorter new paper.

## Current mathematical exposition status

**11 EXPLAINED / 27 CHECKED / 7 INFERRED**, all under self-review. The initial Phase 5 count of 15 / 21 / 9 was re-audited rather than accepted automatically. Six entries returned to CHECKED because their decisive proof calculations were only cited. `spine-B` and `spine-one-sided` were subsequently promoted after eight-part local explanations were checked against the pinned Lean source.

Proof grades are not Lean proof statuses. This package does not claim a new proof of RH or GRH, an independent kernel replay, or independent referee verification. The fixed source is `lsernau/grh-lean`, `grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

The pinned project requests Lean 4.35.0 but was not replayed globally. New elementary checks compile under **Lean 4.33.1**, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`.

## Reports and source comparisons

The `reports/` directory contains:

- `GRADE-REAUDIT.md`: the corrected starting count and all six demotions with the exact missing exposition.
- `RESIDUAL-WORK.md`: two promotions, their evidence and the seven remaining residuals.
- `COVERAGE.md` and `coverage.json`: all 45 entries, with current and Phase 5 grades distinguished, mapped to Banks, Rubinstein and Adriazola.
- `LANDMINES-AUDIT.md`: comparison of all 21 current numbered JustRH `hypothesis` environments and Corollary 17.19 alternatives. No manuscript landmine is marked certified merely from a compact analogue.
- `spine-B.report.md` and `spine-one-sided.report.md`: the two new eight-part reports, including the corrected `scaledInclusion` definition and the $maT$ and $t_0=10^6\log x$ normalizations.
- `ATTRIBUTION.md`: corrected current ledger, with only the two Montgomery and Vaughan comparisons pending.
- `ERRATA.md`: the toy $ay=200$ correction, the $20\le1600\le10^8\le10^{12}$ density-chain correction, and the earlier projection-definition omission.
- `SOURCES.md` and `source-downloads.json`: exact versions, hashes and unavailable links.

Obtained sources were Banks arXiv:2612.09198v1, Rubinstein shortened outline v1.5.14, Rubinstein zeta v1, and Adriazola revision `4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb`. Exact theorem status is taken from those texts, not inferred from paper titles or repository landing-page summaries.

## What is not complete

Seven entries remain INFERRED: `ch2-root`, `ch3-low-jumps`, `ch3-sparse-cups`, `spine-crude-rows`, `ch3-twist`, `spine-fit`, and `ch3-lift-ratio`. Exact blockers and line numbers are in `reports/GAPS.md` and `reports/RESIDUAL-WORK.md`.

Rubinstein zeta v2 and outline v1.5.15 were requested but their links returned 404. The older v1 and v1.5.14 were obtained and are named correctly. The index describes thirteen zeta-v2 hypotheses, but their statements were not obtained. **0 of 13 hypotheses were read or audited; 13 were not obtained.** No inference is made from older accounts or another repository.

Two primary textbook comparisons remain pending:

- `spine-data`: Montgomery and Vaughan Corollary 11.19;
- `spine-landau`: Montgomery and Vaughan Lemma 15.1.

`docs/06` was not found in the repository or attachments. The inline eight-part standard supplied by the user was used without claiming that document was read. `chktex` is unavailable, not passed. No external authors are represented as referees of this project.

## Build and validation status

The package was rebuilt locally. All three new PDFs compile with:

- no overfull boxes;
- no fatal errors;
- no unresolved references or citations;
- no mismatched labels;
- no missing-character diagnostics;
- fonts reported embedded (13 rows for `paper.pdf`, 59 for merged `derivations.pdf`).

Final logs do retain ordinary underfull warnings (118 for the paper and 152 for the supplement) and long-table shrinkage notices (7 and 8). These are not counted as harmless by omission or deleted from the logs. Sampled title, constructor, theorem, coverage and landmine pages were inspected in `gates/`.

Both small Lean checks compile cleanly with empty outputs and no `sorry`, `admit`, or `native_decide`. The Phase 5 package has 81 files. All 80 files listed in its checksum manifest pass; the manifest itself is the unlisted file. The two copied legacy PDFs are byte-identical to their accepted originals. There were **0 Prove2Me writes** and no authentication import.

The package status is therefore **PASS WITH RECORDED LIMITATIONS**, not independent referee approval or a global compact-project verification.

## Rebuilding from project root

The working directory layout includes complete source reports and the legacy inputs. Rebuild and validate with:

```sh
PHASE6_WORK=deliver/phase6 python3 deliver/phase6/scripts/render_paper.py
PHASE6_WORK=deliver/phase6 python3 deliver/phase6/scripts/render_evidence.py
latexmk -lualatex -interaction=nonstopmode -halt-on-error -outdir=.scratch/phase6/package-build deliver/phase6/paper/paper.tex
latexmk -lualatex -interaction=nonstopmode -halt-on-error -outdir=.scratch/phase6/package-build deliver/phase6/evidence/phase6-supplement.tex
latexmk -lualatex -interaction=nonstopmode -halt-on-error -outdir=.scratch/phase6/package-build deliver/phase6/evidence/cover.tex
pdfunite deliver/phase6/evidence/cover.pdf deliver/phase6/legacy/rh-grh-readable-proof.pdf deliver/phase6/legacy/blueprint.pdf deliver/phase6/evidence/phase6-supplement.pdf deliver/phase6/derivations.pdf
PHASE6_BUILD_DIR=.scratch/phase6/package-build python3 deliver/phase6/scripts/validate_package.py
(cd deliver/phase6 && sha256sum -c SHA256SUMS)
```

The last two commands regenerate checks of the delivered package; source proof compilation is confined to the small local checks named above. A full replay of the pinned compact project is neither claimed nor silently run by these commands. See `reports/SOURCES.md` for external-file provenance and acquisition dates.
