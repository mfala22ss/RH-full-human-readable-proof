# ch1-quad-twist: attempts 1 to 3

## Attempt 1: final contradiction

- `ZeroFreeTwist.lean:193-196`: choose positive $\eta$ small enough that $\beta\ge 1/2+9\eta$, and suppose no prime has the claimed nonvanishing property.
- `ZeroFreeTwist.lean:197-206`: `not_summable_residueClass_prime_div` gives non-summability of the weighted prime-divisor series in the unit class. This is Dirichlet's theorem in `Mathlib/NumberTheory/LSeries/PrimesInAP.lean:379-380`.
- The finite sum over characters is transformed into summability of the same series using `LSeriesSummable_logMul_of_lt_re` and `LSeriesSummable_of_sum_norm_bigO`. Their exact statements are in `Mathlib/NumberTheory/LSeries/Deriv.lean:98-100` and `Mathlib/NumberTheory/LSeries/SumCoeff.lean:75-78`.
- If every prime is bad, the zero-density estimate applied separately to each $\xi$ bounds the non-summable partial sums by $O(x^{1-\eta/2})$. Taking a smaller exponent makes the resulting logarithmically weighted series converge, contradicting the non-summability result.

## Attempt 2: zero-density call

- `zero_density_quadTwist` at `ZeroFreeTwist.lean:147-188` is the only substantive estimate behind the contradiction. It changes $\xi$ to a primitive character, chooses parity, and uses `three_lines_bound_of_LFunction_eq_zero` and `sum_thetaTailIntegral_le`.
- Reciprocity converts the twist into the Jacobi-symbol sum estimated in the same file.
- The good-prime theorem itself is now completely mapped, but its background is not located as a theorem number in Jutila yet.

## Attempt 3: verdict

Keep INFERRED. Exact outstanding step: `zero_density_quadTwist` at `ZeroFreeTwist.lean:147-188`. Needed: the precise theorem, page and hypotheses for the smoothed mean-square zero-density estimate for quadratic twists. This is also a W4 item. No status is upgraded on the strength of the theorem name.
