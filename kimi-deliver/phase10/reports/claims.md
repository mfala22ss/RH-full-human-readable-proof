# Partial claim inventory

This inventory covers only the covolume/height slice `Data.integral_forms_long`; it is not an inventory of every theorem in `grh-compact`. The thirteen source declarations are treated as exact existing Lean results, with separate evidence status for ordinary prose reconstruction.

| ID | Paper result | Formal declaration and location | Depends on |
|---|---|---|---|
| R1 | Height products and natural powers | `HeightLe.mul`, `.prod`, `.pow`, `src/New/Heights/Heights.lean:47-60` | Definition 2.2 |
| R2 | Product formula over rationals | `log_product_formula`, `Heights.lean:28-30` | Prime factorization |
| R3 | Nonnegativity for constant one | `HeightLe.nonneg`, `Heights.lean:65-77` | R2 and `isAlgebraic_of_padic` |
| R4 | Chain volume is nonzero | `Data.iotaAtLevel_injective`, `ChainNorms.lean:53-55`; `RowVolume.lean:50-51` | OD-7 |
| R5 | Factorization of chain volume | `Data.volume_iota_eq_prod_liftVolume`, `RowVolume.lean:37-58` | OD-1, R4, R1 |
| R6 | Compressed determinant is nonzero | `det_compressedGramOp`, `LiftVolumeHeight.lean:35-37`, source's inline `T`/`sep` at 113-117 | OD-4, companion `Phase09Section02.compressed_det_ne_zero_of_comparison` |
| R7 | Archimedean determinant estimate | `Data.norm_det_compressedGramOp_arch_le`, `LiftVolumeHeight.lean:76-95` | OD-4 and characteristic-root aggregation companion |
| R8 | Finite-place determinant estimate | `Data.norm_det_compressedGramOp_padic_le`, `LiftVolumeHeight.lean:47-70` | OD-5 plus fit denominator exponents |
| R9 | One-lift volume-ratio height | `Data.heightLe_liftVolume_ratio`, `LiftVolumeHeight.lean:103-127` | R6-R8 and OD-3 |
| R10 | One determinant | `one_determinant`, `OneDeterminant.lean:129-149` | Full basis, global injectivity, nonzero scalar, exact local matrices |
| R11 | Forward row-volume height | `Data.heightLe_volume_rows`, `LongForms.lean:39-58` | R4, R10, OD-6, active fit structure |
| R12 | Reciprocal squared height | `Data.heightLe_volume_ratio_sq`, `LongForms.lean:19-32` | R5, R9, CostsSquares scale comparison |
| R13 | Theorem C | `Data.integral_forms_long`, `LongForms.lean:63-71` | R3, R11, R12, R4, OD-2 |
