# Reproduction report: covolume and height

**13 source claims inventoried for this bounded slice; 13 exact existing Lean declarations reviewed; 7 small companion theorems compiled with only standard axioms; 0 source results refuted. Nine distinct documentation defects corrected (I1-I9); deep input reconstruction remains open (I10). Literature correspondence not already verified remains UNVERIFIED (I11). Model reproduction: 25/25 items agree.**

## 1. Paper and scope

The source is L. Alpöge with Claude, *The Generalized Riemann Hypothesis for Dirichlet L-functions, in Lean 4*, compact edition, at <https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact>. Source inspected on 2026-12-17. Lean 4.35.0; Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`.

Only `Data.integral_forms_long` and its local covolume/height prerequisites are covered. We reproduce a conditional ordinary-mathematical proof of Theorem C, with the seven formal inputs identified in `paper.tex`. It is not a reproduction of the full analytic RH or GRH argument. This package supersedes the two earlier guide presentations without editing them or Phase 8.

## 2. Main results and proof strategy

`claims.md` lists R1-R13. The argument has four steps:

1. The height product identity and the product formula imply nonnegativity for the constant family one.
2. The chain map is injective, so its covolume is nonzero; the chain factorization and comparison forms reduce one lift to a compressed determinant.
3. Archimedean estimates, fit denominators, the Hecke ratio with exponent $-d$, and one-determinant integral clearing give the forward height at most $V+2\delta+db$.
4. The reciprocal squared height at most $2d(2L-mainHeight)$, nonzero chain volumes, and the admissible comparison $db\le dL$ yield $d(mainHeight-3L)\le V+2\delta$.

The source's main height is not automatically positive, and no sequential square-law scalar nonzero assumption is used. Compare `paper.tex`, Theorems 6.1 and 6.2.

## 3. Issues

The full evidence table is `issues.md`. There are no refuted source theorems. I1-I7 require substantive repairs; I8-I9 require dependency and normalization repairs. I10 is an intentional open scope limit, and I11 records unverified bibliographic correspondence. No source correctness problem is inferred from a corrected exposition defect.

| ID group | Evidence | Disposition |
|---|---|---|
| I1, I4, I5 | Exponent, range, size, separation and exponential normalization errors | Corrected and checked by local reason/the source lines and models |
| I2, I6, I7 | Missing exact premises | Restored, including CostsSquares, global injectivity and IsFitFamily |
| I3 | Companion mismatch and unnecessary injectivity | New compiled proof `Phase09Section02.compressed_det_ne_zero_of_comparison` |
| I8 | Wrong weighted-chain provenance and invalid line | OD-7; ChainNorms ends at 55 |
| I9 | Hidden normalization scale step | CostsSquares condition and scale comparison displayed |
| I10 | Deep constructions not reconstructed prose-wise | Still open |
| I11 | Classical theorem-level comparison not obtained | UNVERIFIED, not used as virtual evidence |

## 4. Reproduction

| Item | Method and evidence | Expected | Observed | Verdict |
|---|---|---|---|---|
| Product formula at $q=-6/5$ | Python/SymPy log and prime-valuation calculation | zero within $10^{-14}$ | symbolic residue below tolerance | Agree |
| Degree-two norm | Direct normalization $(1+\sqrt2)(1-\sqrt2)$ | $N=-1$, log absolute norm zero | Agree |
| Compressed determinant identity | Exact $2	imes2$ matrix identities with $\eta=3$ | determinant 9 on both sides | Agree |
| Characteristic-root bound | Product of $1/2$ and $3$, exponent $eta=\log3$ | determinant 1.5 at most 9 | Agree |
| Hecke scaling | Compare $d=1$ with $d=2$ after review | at $d=2$, ratio 1/4 | Agree; catches old missing power |
| Theorem C scalar rearrangement | Independent symbolic remainder and explicit model values | nonnegative premise 108; result 280 at most 404 | Agree |

Full output is `repro/checks/examples.log`. The 25 checks come from `repro/models.py`, not from authors' numerical programs. They test normalization and guard against common sign/exponent errors; they are not independent general proofs.

## 5. Lean status

| Result groups | Statement fidelity | Evidence and disposition |
|---|---|---|
| R1-R3 | Matches the pinned definitions and direct elementary steps | Proved in ordinary text; `HeightLe.nonneg` axiom report inspected |
| R4-R5 | Matches nonzero volume and factorization, with CostsSquares | Conditional on OD-1/OD-7, with ordinary kernel/nonvanishing explanation |
| R6-R8 | Matches comparison determinant, arch and finite-place inputs | Conditional on OD-4/OD-5; root aggregation and nonvanishing independently checked companions |
| R9 | Exact source height and ratio | Corrected intermediate ratio to $-d$, following source power `D.rowDim`; conditional on OD-3/OD-4/OD-5 |
| R10 | Exact global injectivity and local recombination premises | Reconstructed proof from source, completion and absorption conditional on OD-6 |
| R11 | Exact forward bound plus fit-structure hypothesis | Conditional on OD-2/OD-6; no fit witness is silently imported by the conditional lemma |
| R12 | Exact reciprocal bound | Product height calculation; CostsSquares-to-$2L$ comparison included |
| R13 | Exact four row hypotheses and conclusion | Reciprocal-height cancellation proved in text with OD-2 supplied existentially by the source |

Seven companion reports and seven source axiom reports are recorded in `logs/lean-audit.txt` and `logs/lean-validation.json`. All fourteen contain only `propext`, `Classical.choice` and `Quot.sound`. No `sorry`, `admit`, `native_decide` or custom axiom occurs. Compiling a local abstraction is not evidence that its fit-family or comparison-form constructions have been reproved.

## 6. External assumptions

The named inputs are formal source dependencies, not independently checked classical literature results.

| ID | Lean source | Statement and scope check | Used by |
|---|---|---|---|
| OD-1 | `Data.volume_iota_eq_prod_liftVolume`, `RowVolume.lean:37` | Exact factorization, `exists c`, nonzero volume and `CostsSquares (m*m)c`; source declaration only | R4, R5, R12 |
| OD-2 | `Data.exists_isFitFamily`, `FitTwistsExist.lean:24` | Existence with coprimality, denominator and ramified-ratio bounds; existence used at Theorem C only | R13 |
| OD-3 | `heightLe_inv_heckeValueProd_div`, `HeckeValueHeight.lean:223` | Exact inverse Hecke-height bound and source-level power behavior | R9, R12 |
| OD-4 | `exists_comparison_forms`, `ComparisonForms.lean:200` | Nonzero scalars, surjective comparison, testedness, integrality and untwisted size only | R6-R9 |
| OD-5 | `Data.norm_det_compressedGramOp_padic_le`, `LiftVolumeHeight.lean:47` | Local denominator determinant bound and Auerbach coordinates | R8, R9 |
| OD-6 | `Data.crude_rows` and `one_determinant` | Span/inverse scalars, completion and admissible absorption into $db$ | R10, R11 |
| OD-7 | `exists_isTriangle`, `IsTriangle.eq_zero_of_weightedChain` | Exact input for injectivity, rather than downstream OD-1 | R4 |

No input is given a bibliographic "checked against primary literature" label. Their exact Lean declarations and their scope are the check actually performed. Auerbach coordinates, test constructions and scale guarantees beyond those declarations are not independently reproved in this package.

## 7. Commands and versions

Final commands, from the enclosing project root:

```bash
latexmk -g -lualatex -interaction=nonstopmode -halt-on-error -outdir=reproductions/covolume-height-paper/build reproductions/covolume-height-paper/paper.tex
bash reproductions/covolume-height-paper/verify_lean.sh
python3 reproductions/covolume-height-paper/repro/models.py
python3 reproductions/covolume-height-paper/repro/check_lean_output.py
python3 reproductions/covolume-height-paper/repro/validate_document.py
```

Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679` were already present. No new toolchain or credentials were installed. Source revision `72fead102f663d5c7a407964a13dc0cf9d977207` is verified as clean. `verify_lean.sh` rebuilds only the local companion `.build` directory and runs `Paper/Audit.lean`; every requested command in the final state exits zero.

The final paper is `build/paper.pdf`, 9 pages, using `amsart` and LuaLaTeX. The final rendering reports no fatal errors, no LaTeX warnings, no missing glyphs, no overfull boxes, and no unresolved references or citations. Model logs and Lean axiom-validate output are in `logs/`.

## 8. Not done

- No complete reconstruction of fit-family existence, comparison-form existence, Auerbach coordinates or crude-grid spanning families.
- No Theorems A and B, analytic endgame, exchange/seesaw chapters or independent principal GH or GRH proof.
- No complete 9,843-job compact build replay or independent human expert referee assessment.
- No theorem-by-theorem verification of the named external literature, including the still outstanding Montgomery-Vaughan comparisons from the larger workplan.
- The 24 EXPLAINED / 21 CHECKED grades in older material are not promoted. The source's kernel verification is kept separate from the prose's independently supplied argument.
- No external platform write, submission, credential import, or modification of the previous guide.

The independent adversarial review was performed by a separate DeepSeek reviewer (`m1`, `smxrd95xr`, 98 recorded calls), not by independent human referees. Its source-line findings were checked and repaired by this coordinator; the new final presentation is then checked by focused Lean compilation and the numerical/model scripts.
