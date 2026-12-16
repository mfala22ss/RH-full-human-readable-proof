# Section 3: Relation to other expositions

## Journal-format source review

This package was rewritten under `STYLE.md`, with theorem-family environments, explicit source locations, definitions before defined terms and numbered open dependencies. It is a local review, not an independent referee report or a new proof of RH or GRH.

Deduction roles are compared with Banks, Rubinstein’s outline and zeta paper, and Adriazola’s manuscript, without treating different objects or quantifier orders as the same theorem.

## Main artifacts

- `section-03.pdf`, the simplified 4-page formal review with references to the original compact source, guided paper and derivations.
- `section-03.tex`, the PDF source.
- `section-03.lean`, the independent local companion with its scope stated explicitly.
- `section-03.zip`, the complete package, including this README, `VALIDATION.json`, logs, sample-page images, `SHA256SUMS` and `sha256-verify.txt`.

## Dependency and fidelity findings

- The thirteen v2 hypotheses have 0 closed by compact, 5 partial and 8 open comparisons in this record. This is not a judgment that any v2 statement is false.
- The nonzero constant in the outline equation (8.28) is not identified with the possibly zero sequential scalar of one_square.
- Different windows, word models, level normalizations and slope calculations cannot be identified solely by role.

## Corrections retained in this version

- The partial indices are data for the recorded comparison, not a new theorem about v2. The compact source was not modified.
- No additional closed-by-compact claim is inferred from the companion’s computed index counts. The compact source was not modified.

## Numbered open dependencies

- **Open dependency 2.1.** The proof details of Theorems A to C assigned by Banks’s outline to the formal development are not supplied as an independent ordinary proof in this review.
  Location or scope: Data.short_forms, Data.enough_forms and Data.integral_forms_long..
- **Open dependency 4.2.** An exact declaration-, quantifier- and witness-level correspondence for all thirteen Rubinstein v2 hypotheses has not been supplied.
  Location or scope: H0, H1, H4, H7 and H12 remain narrower partial comparisons..
- **Open dependency 5.1.** Common definition, quantifier and scalar witnesses for the original-window hypotheses and alternative budget branches have not been established.
  Location or scope: The original manuscript assemblies and Corollary 17.19..
- **Open dependency 6.1.** No global compact Lean 4.35.0 replay or independent referee approval is supplied by this comparison.
  Location or scope: Source locations were inspected at commit 72fead1..

## Reference map

The compact declarations are read at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The PDF has line-specific links to the original compact source. It also names the corresponding parts of `deliver/phase7/paper.pdf` and `deliver/phase7/derivations.pdf`; its supplement occupies bundle pages 307 to 481.

These locations are documentary references, not added proof assumptions or an independent replay. Heuristic material is enclosed in a remark headed `Heuristic`.

## Verification actually executed

The Lean companion returned 0 under Lean 4.33.1, committing only the explicit hypotheses of its 1 printed axiom reports. The reports contain no more than `propext`, `Classical.choice` and `Quot.sound`, with the smaller subset allowed when fewer are used.

Reproduce from project root:

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/03-relations/section-03.lean
(cd deliver/section-audits/03-relations && sha256sum -c SHA256SUMS)
```

The package does not establish any compact module by this local compilation. It imports installed Mathlib only, not the pinned compact Lean 4.35.0 project. The source declarations and open dependencies are kept separate from that limitation.

The PDF was checked for zero fatal errors, missing glyphs, unresolved references and rerun warnings, and for embedded fonts. Remaining box warnings are measured in `VALIDATION.json`. Its text has no em or en dash and no prohibited wording from `STYLE.md`; the literal axiom identifier `Quot.sound` is retained as required.
