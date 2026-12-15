# spine-volume: attempts 1 to 3

## Attempt 1: finite-dimensional determinant identities

- `RowVolume.lean:11-15`: `normDet_sq_eq_pow_mul_det` gives $\det(u^*u)=a^{\dim U}\det S$ when $(ux,uy)=a(x,Sy)$.
- `RowVolume.lean:25-30`: `liftVolume` and `𝔷` are exactly these squared determinants for one lift and for the full chain.
- `RowVolume.lean:37-44`: obtain `auxLift_injective_and_hasSum_inner`, `hasSum_inner_triLift`, a common Hecke-Rallis test and a weighted-chain equality. These specify the $a$ and $S$ used in the determinant identity.

## Attempt 2: factorization and nonzero factors

- `RowVolume.lean:45-48`: `stdLevelIndex_lastResLevel_eq` gives the common scalar whose square-cost is recorded by `CostsSquares`.
- `RowVolume.lean:48-50`: apply `normDet_sq_eq_pow_mul_det` to each `goodLift` and to the chain `Θ`; use injectivity to show every determinant is nonzero.
- `RowVolume.lean:51-54`: the simplification identifies the power of the common constant with `rowDim` and the other factors with $\lambda_j$, yielding $0\ne\mathfrak z(\vartheta)=\|c(\vartheta)\|^{rowDim}\prod_j\lambda_j(\vartheta)$.

## Attempt 3: verdict

Keep INFERRED. Exact outstanding step: the `K` inner weighted-chain identity produced by `choose _ k _ t K` at `RowVolume.lean:44`. To understand why this turns a chain of many lifts into a product requires the Hecke-Rallis test and the grid-path argument behind it. The determinant identity alone is only the packaging.
