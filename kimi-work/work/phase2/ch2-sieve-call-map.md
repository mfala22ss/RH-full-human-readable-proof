# ch2-sieve: attempts 1 to 3, all mapped

## Attempt 1: input estimates

- `GlobalSieve.lean:172-179`: `sieve` is fed by `one_sided_poisson`, `sum_frequencies_le` and the Bessel band limits.
- `GlobalSieve.lean:180-181`: `one_le_b`, root-discriminant positivity, nonvanishing of the group order, `one_le_abs_kappa`, and the band-limit constants are extracted explicitly.

## Attempt 2: specialization to the Bessel kernels

- `GlobalSieve.lean:184-190`: apply `S.one_sided_poisson`. The hypothesis `hP` is fulfilled by frequency gain and normalization, and the nonnegative weights derive from the Bessel kernels.
- `GlobalSieve.lean:190-200`: the induction product is interpreted using `frameScaleSq` and the pad tuples. Frequency estimates produce the predecessor product, exactly the scale $c_i=vol(\mathcal O)\prod frameScaleSq^{-2}$.

## Attempt 3: constants and error terms

- `GlobalSieve.lean:201-210`: identities `prod_range_succ`, `denomIndex` and `Fin.cases` identify the last factor. The final estimates use `IsAdmissible.prod_band_le_inv_deg`, `k_le_b`, `rd_le_b`, and the root-discriminant and Bessel-degree bounds.
- The resulting formula matches the declaration's product of $c_i$ times a sum of the main energy and the frequency error. It does not imply invisible square-cancellation beyond the displayed error.
