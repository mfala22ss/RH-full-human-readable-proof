# ch3-lift-ratio: attempts 1 to 3

## Attempt 1: determinant and nonzero separation

- `ComparisonForms.lean:200-222`: `exists_comparison_forms` supplies the comparison matrix, adjoint relation, surjectivity, tests, integrality and scalar data.
- `LiftVolumeHeight.lean:35-45`: `det_compressedGramOp` relates the lift volume to the determinant of the compressed Gram operator.
- `LiftVolumeHeight.lean:103-120`: injectivity proves this determinant nonzero, and `equivOfDetNeZero` supplies the separated dual vector used by the archimedean and $p$-adic estimates.

## Attempt 2: archimedean and local bounds

- `LiftVolumeHeight.lean:76-101`: `norm_det_compressedGramOp_arch_le` uses the separated vector to control all archimedean conjugates.
- `LiftVolumeHeight.lean:47-72`: `norm_det_compressedGramOp_padic_le` uses integrality of the comparison forms for each prime and avatar.
- `LiftVolumeHeight.lean:121-131`: factor $u(\vartheta)$ out of `heightLe_of_eq_zpow_mul`, combine it with `heightLe_inv_heckeValueProd_div` and identify $r_Dk(B_0\log b-\mathsf U)$ after a denominator cancellation.

## Attempt 3: verdict

Keep INFERRED. The precise outstanding inputs are `norm_det_compressedGramOp_arch_le` and `norm_det_compressedGramOp_padic_le`, including the determinant-separated vector test and $p$-adic valuation bound. A scalar $z$-power rewrite of height is not itself enough to explain the required estimates.
