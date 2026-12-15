# spine-A: attempts 1 to 3, all mapped

## Attempt 1: choose the scalar and spanning set

- `ShortAndEnough.lean:141-145`: `exists_rat_log_eq_and_padic_norm_eq` constructs $q>0$ with $\log q=\sum_l\lfloor allowedLoss(l)-\mathbf 1_{nonsplit}(l)gain(l)\rfloor\log l$ and the matching $\ell$-adic norms.
- `ShortAndEnough.lean:146`: `D.seesaw.choose_spec` fixes $\Psi$, its scalar and the spanning source set $S$.
- `ShortAndEnough.lean:147`: `D.span_short_ramifiedColumns` shows that the corresponding integral ramified columns span.

## Attempt 2: archimedean length

- `ShortAndEnough.lean:147-153`: scalar multiplication of the projected Poincaré map and `normSqAt_goodProjTranslate_le` reduce the norm bound to `weylNormSq_Bmu_le`.
- `LocalStatement.lean:201-227`: the latter computes the excess as $B+h_0+2\sum gain\log p+\mathcal B$ with $B=2\log q+\mathcal B$.
- `ShortAndEnough.lean:150-153`: substituting $\log q$, then applying `heightPerRow_le`, `Int.floor_le`, `sum_allowedLoss_mul_log_le` and the scale inequalities identifies this with $h_{main}-m\,rem+\mathcal B\log b$. This is why both $\log q$ and the level budget are needed, and why the scalar can trade length for integrality.

## Attempt 3: finite-place index

- `ShortAndEnough.lean:154-168`: at each $\ell$, `exists_indexDvd_Bmu_divisible` returns a submodule with $p$-power index and every $B_\mu$ value integral after the prescribed rescaling.
- `IndexDvd.sup` puts that local matrix into `Data.IndexLe`. `goodProjTranslate_mem_integralForms` proves all images integral and `S` checks integrality of all translates. Combining them gives $\mathcal IIndexDvd$ splitting with denominator at most $\#t\cdot finrank(Column)\cdot\mathcal B$.
- `ShortAndEnough.lean:165-168`: the determinant lower bound has logarithm at least the allowed-loss exponent, so the sum of these exponents is bounded by $\#t\cdot finrank(Column)\cdot\mathcal B$ by `sum_allowedLoss_mul_log_le`. Thus the finite-place index is as stated, while the archimedean clause remains exactly (a).
