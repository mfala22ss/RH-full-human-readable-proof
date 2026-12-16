# Section 2: Architecture before the machinery

## Journal-format source review

This package was rewritten under `STYLE.md`, with theorem-family environments, explicit source locations, definitions before defined terms and numbered open dependencies. It is a local review, not an independent referee report or a new proof of RH or GRH.

The covolume model, rank-one heuristic, local partner operation and admissible scales are reviewed at their declared dependency boundaries. The models are not substitutes for the valuations or determinant constructions.

## Main artifacts

- `section-02.pdf`, the simplified 4-page formal review with references to the original compact source, guided paper and derivations.
- `section-02.tex`, the PDF source.
- `section-02.lean`, the independent local companion with its scope stated explicitly.
- `section-02.zip`, the complete package, including this README, `VALIDATION.json`, logs, sample-page images, `SHA256SUMS` and `sha256-verify.txt`.

## Dependency and fidelity findings

- The partner cap is exactly $u-\min(u,v)=\max(u-v,0)$.
- The fixed prime $P.d$ and local prime $p$ are distinguished explicitly; the local-ask character factor is $(1-\chi_{P.d}(p))/2$ and the partner uses $p^e$.
- The constructor is eventual and the level is verified prime by N_prime. Positive row dimension is a separate input.

## Corrections retained in this version

- The local-ask notation is now faithful to fixed P.d versus local p; an earlier draft conflated them. The compact source was not modified.
- The Data.tops reference is corrected to AdmissibleData.lean:127. The compact source was not modified.

## Numbered open dependencies

- **Open dependency 5.1.** The full local valuation argument of the rank-one case is not established here; the precise model hypotheses and exceptional estimates remain required.
  Location or scope: norm_schurJet_le, src/New/Curve/JetDivisibility.lean:57.
- **Open dependency 5.2.** No expanded ordinary mathematical proof of Data.integral_forms_long is reproduced in this section.
  Location or scope: src/New/Endgame/LongForms.lean:63.
- **Open dependency 5.3.** No global compact Lean 4.35.0 replay was performed here.
  Location or scope: Compact source references were inspected at commit 72fead1..

## Reference map

The compact declarations are read at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The PDF has line-specific links to the original compact source. It also names the corresponding parts of `deliver/phase7/paper.pdf` and `deliver/phase7/derivations.pdf`; its supplement occupies bundle pages 307 to 481.

These locations are documentary references, not added proof assumptions or an independent replay. Heuristic material is enclosed in a remark headed `Heuristic`.

## Verification actually executed

The Lean companion returned 0 under Lean 4.33.1, committing only the explicit hypotheses of its 6 printed axiom reports. The reports contain no more than `propext`, `Classical.choice` and `Quot.sound`, with the smaller subset allowed when fewer are used.

Reproduce from project root:

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/02-architecture/section-02.lean
(cd deliver/section-audits/02-architecture && sha256sum -c SHA256SUMS)
```

The package does not establish any compact module by this local compilation. It imports installed Mathlib only, not the pinned compact Lean 4.35.0 project. The source declarations and open dependencies are kept separate from that limitation.

The PDF was checked for zero fatal errors, missing glyphs, unresolved references and rerun warnings, and for embedded fonts. Remaining box warnings are measured in `VALIDATION.json`. Its text has no em or en dash and no prohibited wording from `STYLE.md`; the literal axiom identifier `Quot.sound` is retained as required.
