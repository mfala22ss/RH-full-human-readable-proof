# Validation record

## Verdict

**PASS WITH RECORDED LIMITATIONS.** This is a build, package-invariant and source-review verdict, not a Lean 4.35.0 replay or independent referee verification.

## Package invariants

`scripts/validate_package.py` ran 34 checks successfully, including:

- all 45 entries have a current grade;
- counts are exactly 11 EXPLAINED, 27 CHECKED, 7 INFERRED;
- all 45 external comparison rows agree with current grades;
- the main paper is 73 pages, inside the required 60-90 range;
- the evidence bundle is 306 pages = 2 + 135 + 127 + 42;
- both legacy PDFs are byte-identical to `deliver/phase5/` originals;
- the current JustRH extraction has 21 hypothesis blocks;
- no placeholder or `native_decide` appears in the final small Lean check sources;
- all fonts reported by `pdffonts` are embedded;
- all three new builds are free of overfull boxes, fatal errors, unresolved references, mismatched labels and missing characters.

## Exact remaining log counts

| Metric | Main `paper.pdf` | Phase 6 supplement | Evidence cover |
|---|---:|---:|---:|
| Overfull boxes | 0 | 0 | 0 |
| Fatal errors | 0 | 0 | 0 |
| Unresolved references | 0 | 0 | 0 |
| Mismatched labels | 0 | 0 | 0 |
| Missing-character messages | 0 | 0 | 0 |
| Underfull boxes | 118 | 152 | 0 |
| Overfull vertical boxes | 0 | 0 | 0 |
| Underfull vertical boxes | 1 | 2 | 0 |
| Long-table shrinkage notices | 7 | 8 | 0 |
| Embedded-font rows checked | 13 | Shared merged output | Shared merged output |

The merged record has 59 font rows, all embedded. Underfull and shrinkage notices remain in `gates/`, rather than being filtered out of the validation narrative. Representative rendered pages were inspected manually with `view_image`.

## Checks actually rerun

- `python3 deliver/phase6/checks/numerical.py` ran successfully previously and generated `checks/numerical.json`. IEEE underflow in the first direct float comparison was not accepted; logarithmic comparisons are used now.
- `python3 deliver/phase6/scripts/validate_package.py` reran `lean deliver/phase6/checks/SpineBChecks.lean` and `lean deliver/phase6/checks/OneSidedChecks.lean`. Both exited 0 with empty output.
- All 80 files listed in the Phase 5 manifest pass `sha256sum -c SHA256SUMS`. The accepted Phase 5 package has 81 files including the unlisted manifest itself.
- The final three LaTeX documents were regenerated and the final PDF bundle assembled locally with `pdfunite`.

A rejected early use of `native_decide` on a real logarithm remains in the residual record, not in the final Lean sources. The final alternative proof uses a specified elementary exponential comparison.

## Checks not completed

- No local replay of the compact Lean 4.35.0 project; small checks are under Lean 4.33.1.
- No independent referee approval. Grades, acceptance decisions, and source comparisons are self-review.
- `chktex` is unavailable, not passed.
- No `docs/06` was read; the document was not found. The supplied inline standard was used.
- No thirteen-hypothesis Rubinstein v2 audit: **0 of 13 read or audited, 13 not obtained**. Rubinstein outline v1.5.15 was also not obtained.
- `spine-data` and `spine-landau` retain their primary book-comparison obligations.
- Seven entries stay INFERRED, as listed in `reports/GAPS.md`.
- No Prove2Me writes or authentication import were performed.

The main paper and supplement both satisfy the requested page-count and layout constraints without filling them from a new global proof claim. The older main paper and blueprint are preserved unchanged inside `derivations.pdf`.
