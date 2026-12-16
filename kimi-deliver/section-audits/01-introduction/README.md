# Section 1: The introduction and the covolume comparison

## Journal-format source review

This package was rewritten under `STYLE.md`, with theorem-family environments, explicit source locations, definitions before defined terms and numbered open dependencies. It is a local review, not an independent referee report or a new proof of RH or GRH.

The source zero statements and the elementary covolume cancellation are reviewed. The analytic and automorphic inputs are not independently reconstructed here.

## Main artifacts

- `section-01.pdf`, the simplified 4-page formal review with references to the original compact source, guided paper and derivations.
- `section-01.tex`, the PDF source.
- `section-01.lean`, the independent local companion with its scope stated explicitly.
- `section-01.zip`, the complete package, including this README, `VALIDATION.json`, logs, sample-page images, `SHA256SUMS` and `sha256-verify.txt`.

## Dependency and fidelity findings

- The Covolume cancellation requires positive dimension and positive scales, including $x>0$.
- The main Mathlib Riemann statement has no extra critical-strip hypothesis; its pole and specified trivial-zero exclusions are stated explicitly.
- Nonvanishing of the chain volume is supplied independently of the sequential scalar.

## Corrections retained in this version

- Positive scale positivity is now explicit in the companion. The compact source was not modified.
- Data.𝔷 is cited at RowVolume.lean:30. The compact source was not modified.

## Numbered open dependencies

- **Open dependency 5.1.** The exact statement and hypotheses of Montgomery and Vaughan Corollary 11.19, compared with the scaled prime-window declaration.
  Location or scope: src/Lib/Analytic/Primes/AuxiliaryPrimes.lean:69.
- **Open dependency 5.2.** The exact residue, growth, meromorphic and endpoint conventions of Montgomery and Vaughan Lemma 15.1, compared with the compact form of Landau’s theorem.
  Location or scope: src/Lib/Analytic/Landau/PolarLandau.lean:88.
- **Open dependency 5.3.** No global replay of the compact Lean 4.35.0 project and no global main-theorem axiom printout was performed in this review.
  Location or scope: Local declarations were inspected at compact commit 72fead1..

## Reference map

The compact declarations are read at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The PDF has line-specific links to the original compact source. It also names the corresponding parts of `deliver/phase7/paper.pdf` and `deliver/phase7/derivations.pdf`; its supplement occupies bundle pages 307 to 481.

These locations are documentary references, not added proof assumptions or an independent replay. Heuristic material is enclosed in a remark headed `Heuristic`.

## Verification actually executed

The Lean companion returned 0 under Lean 4.33.1, committing only the explicit hypotheses of its 3 printed axiom reports. The reports contain no more than `propext`, `Classical.choice` and `Quot.sound`, with the smaller subset allowed when fewer are used.

Reproduce from project root:

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/01-introduction/section-01.lean
(cd deliver/section-audits/01-introduction && sha256sum -c SHA256SUMS)
```

The package does not establish any compact module by this local compilation. It imports installed Mathlib only, not the pinned compact Lean 4.35.0 project. The source declarations and open dependencies are kept separate from that limitation.

The PDF was checked for zero fatal errors, missing glyphs, unresolved references and rerun warnings, and for embedded fonts. Remaining box warnings are measured in `VALIDATION.json`. Its text has no em or en dash and no prohibited wording from `STYLE.md`; the literal axiom identifier `Quot.sound` is retained as required.
