# `spine-ratio-sq`

The squared ratio of the untwisted and twisted row volumes has controlled height because its lift factors and its common scalar factor have controlled height.

## 1. Statement in plain words

For a fit family of twists, the reciprocal squared volume of a twisted family, normalized by the untwisted squared volume, has height at most twice the row dimension times the difference between twice the logarithmic error budget and the main height. The precise declaration is `Data.heightLe_volume_ratio_sq` at `src/New/Endgame/LongForms.lean:19-32`:

```lean
lemma Data.heightLe_volume_ratio_sq {θ} (o : D.IsFitFamily θ) : HeightLe (2 * D.rowDim *
  (2 * (D.logB * D.budget) - D.mainHeight)) fun ι ↦ D.𝔷 (1 : D.MFoldTwist) ^ 2 / D.𝔷 (θ ι) ^ 2
```

The height coefficient is real, so the natural numbers appearing in it are coerced to `ℝ`. No positivity or nonnegativity of the signed coefficient is an extra hypothesis of this lemma.

All source paths and line numbers below refer to `.scratch/grh-lean/grh-compact` at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. After a full path has been listed, a bare filename such as `LongForms.lean` abbreviates that same pinned path.

## 2. Objects, definitions, and exact locations

### 2.1 The indexed family and the height predicate

| Object | Exact Lean declaration and meaning used here |
|---|---|
| Ambient data | `Parameters` is at `src/New/Data/Different.lean:21-28`, and `Data (P : Parameters)` is the structure at `src/New/Data/AdmissibleData.lean:19-46`. The lemma fixes `D : Data P` through `src/New/Endgame/LongForms.lean:13-14`; the unrelated variables for later lemmas are not hypotheses here. |
| Index type | `PrimePadicIso` is the dependent pair of a prime and a ring isomorphism from `ℂ` to that prime's algebraic closure, at `src/New/Heights/Heights.lean:15-17`. It is written `ι` in the target. |
| Twists | `Data.MFoldTwist` is the twist structure with the nontrivial-power condition at `src/New/Exchange/LValueRatio.lean:25-28`. Its identity element is supplied by `Data.instOneTws` at line 34. The target has `θ : PrimePadicIso → D.MFoldTwist`, implicit at `LongForms.lean:19`. |
| Fit hypothesis | `Data.IsFitFamily` is the structure at `src/New/Selmer/FitTwists.lean:252-263`. Its fields record coprimality, denominator bounds with prime sums at most `D.B₀`, and height bounds for ramified-pair ratios. Here `o : D.IsFitFamily θ` is an assumption, not an assertion that a fit family has been constructed. |
| Height | `HeightLe` is defined at `src/New/Heights/Heights.lean:19-23`. A bound `HeightLe c y` supplies a nonzero complex witness `H`, a real `α`, and real numbers `e l` such that every complex automorphism `σ` satisfies `‖σ H‖ ≤ exp α`, every `ι` satisfies `‖ι.2 (H * y ι)‖ ≤ exp (e ι.1)`, and eventually `α + ∑ l ∈ range M with l.Prime, e l ≤ c`. This explains what is being transported through products; the proof below does not manufacture such a witness directly. |
| Height operations | `HeightLe.mono` at `Heights.lean:34-37` enlarges the coefficient and transports along pointwise norm inequalities. `HeightLe.mul` at lines 45-50 adds coefficients. `HeightLe.prod` at lines 52-55 sums coefficients over a finite product. `HeightLe.pow` at lines 57-60 multiplies the coefficient by the natural exponent. |

### 2.2 Volumes, scalar factors, and indices

| Object | Exact Lean declaration and meaning used here |
|---|---|
| Row dimension | `Data.rowDim` is `Module.finrank ℂ D.rows` at `src/New/Trace/GoodIdempotent.lean:117-121`, with `Data.rows` defined immediately above it. |
| One-lift volume | `Data.liftVolume` at `src/New/Rows/RowVolume.lean:21-23` is the square of the complexified determinant norm of `D.goodLift (ϑ.pow j) j`. `Data.goodLift` is the restriction of `Data.auxLift` to good forms at `src/New/Selmer/FitTwists.lean:235-237`. |
| Total row volume | `Data.𝔷` at `RowVolume.lean:29-30` is the square of the complexified determinant norm of `D.Θ ϑ`, where `Data.Θ` is defined at lines 25-27. |
| Factorization and nonvanishing | `Data.volume_iota_eq_prod_liftVolume` at `RowVolume.lean:32-58` provides `c`, a `CostsSquares (D.m * D.m)` proof, and, for every `ϑ`, both `D.𝔷 ϑ ≠ 0` and `D.𝔷 ϑ = ‖c ϑ‖ ^ D.rowDim * ∏ j ∈ Icc 1 D.m, D.liftVolume ϑ j`. The `choose c const _ vol` command at `LongForms.lean:21-22` names the cost proof `const` and the equality `vol`; the anonymous component is the nonvanishing conjunct. |
| Cost of the common scalar | `Data.CostsSquares` at `src/New/Exchange/CostOfSquares.lean:14-18` says that, for every fit `θ`, the family `fun ι ↦ (‖c (θ ι) / c 1‖ ^ 2 :)⁻¹` has height at most `n * (2 * D.t * D.x ^ 999)`. Thus `c` is not silently treated as free. |
| Lift indices | `Data.LiftIndex` is `Set.Icc 1 D.m` at `src/New/Seesaw/IndexTypes.lean:227-228`. The finite product in the target proof uses the corresponding finite set `Icc 1 D.m` at `LongForms.lean:24-26`. The subtype needed by the one-lift theorem is built by `⟨j, mem_Icc.1 h⟩` at line 26. |

For readability, write `Z ϑ` for `D.𝔷 ϑ` and `λ ϑ j` for `D.liftVolume ϑ j`. At `LongForms.lean:25`, `F j` will denote the family `fun ι ↦ λ 1 j / λ (θ ι) j`. At line 29, `Q` will denote `fun ι ↦ (‖c (θ ι) / c 1‖ ^ 2 :)⁻¹`. These are report abbreviations for the displayed source expressions, not new Lean declarations.

### 2.3 The coefficients and earlier estimates

| Object | Exact Lean declaration and meaning used here |
|---|---|
| Basic parameters | `D.m` is a field of `Data` at `AdmissibleData.lean:25`. `Data.k` is `D.r + 1 - D.m` at lines 80-82, and `Data.t` is `5 * D.r` at lines 84-85. The logarithmic fields, including `D.logB`, are declared at lines 23-25. `Data.x` is `D.logX.exp` at lines 51-52 and `Data.b` is `D.logB.exp` at lines 57-58. |
| Error budget | `Data.budget` is `D.f * D.a * D.logB ^ 3` at `src/New/Data/AdmissibleData.lean:141-143`. Here `Data.f` is the number of infinite places at lines 71-72, and `Data.a` is the rounded scale defined at lines 100-102. |
| Congruence budget | `Data.B₀` is `D.budget / (D.m * D.k)` at `src/New/Selmer/FitTwists.lean:249-250`. |
| Main height | `Data.mainHeight` is `D.m * D.k * D.dirCost` at `src/New/Endgame/ShortAndEnough.lean:30-32`. `Data.dirCost` is the infinite-place sum of `jetSize` minus `primeSum` at `src/New/Data/AdmissibleData.lean:149-151`; `Data.primeSum` is defined at lines 136-139 and `Data.jetSize` at lines 145-147. |
| One-lift height | `heightLe_liftVolume_ratio` at `src/New/Rows/LiftVolumeHeight.lean:97-105` gives, for `o` and each `j : D.LiftIndex`, the bound `HeightLe (D.rowDim * (D.k * (D.logB * D.B₀ - D.dirCost)))` for `F j`. Its proof continues through line 127. |
| Scale comparison | `Data.le_of_hasLogBound` at `src/New/Data/Magnitudes.lean:119-121` converts the inferred logarithmic upper and lower bounds into a real inequality. It supplies the common-scalar comparison at `LongForms.lean:30` and no stronger unlisted comparison is assumed below. |
| Denominator positivity | `Data.le_m` at `Magnitudes.lean:137` gives `10000 ≤ D.m`, and `Data.k_pos` at line 197 gives `0 < D.k`. The proof at `LongForms.lean:27` discharges its field denominator using `(HasLogBound.pos D).ne'`; `HasLogBound.pos` is at `Magnitudes.lean:43`. |

In the calculation, let `r`, `m`, and `k` be the real coercions of `D.rowDim`, `D.m`, and `D.k`. Let `ℓ = D.logB`, `B = D.budget`, `U = D.dirCost`, `B₀ = D.B₀`, `H = D.mainHeight`, and `L = ℓ * B`. These shorthands make the source normalization `L = D.logB * D.budget` and `H = m * k * U` visible.

## 3. Why this step is needed

The preceding inputs are the total-volume factorization and its scalar cost from `RowVolume.lean:37-58`, the one-lift height bound from `LiftVolumeHeight.lean:103-127`, and the additive height calculus from `Heights.lean:34-60`. This lemma combines them into a height bound for the total squared volume ratio, rather than for a separate lift or scalar.

The next consumer is `Data.integral_forms_long` at `LongForms.lean:63-71`. It squares `heightLe_volume_rows`, multiplies that family by the family bounded here, uses nonvanishing to identify the product with the constant family one, and applies `HeightLe.nonneg`. The coefficient proved here is therefore exactly the term that later cancels the main-height contribution in Theorem C.

Alpöge's own comments supply this architecture and the proof plan. The module comment at `LongForms.lean:16-18` identifies the squared ratio and its target coefficient. The comment at line 21 records the volume factorization, line 23 says how the `m` one-lift bounds normalize through `m * k * B₀ = budget` and `m * k * U = mainHeight`, and line 28 isolates the constants' height. The overview at `src/New/Main.lean:49-59` places this lemma between the one-lift estimate and the product-formula step.

## 4. Motivating proof idea

The total volume is not estimated as an indivisible determinant. Its factorization separates a product over the lifts from a common scalar raised to the row dimension. The lift product is handled first, because all its factors have the same bound and the number of factors is exactly what converts the congruence budget into the total error budget.

After that product has been bounded, squaring the total ratio doubles its lift contribution. Independently, the scalar ratio is raised to the row dimension, so its already proved cost must be multiplied by that dimension. Multiplication of the two families adds these contributions. The last step is not a new analytic estimate: it is an exact algebraic identification of the resulting family with the requested squared total-volume ratio. This is the strategy announced by Alpöge's three proof comments at `LongForms.lean:21-29`.

## 5. Complete calculation at the local dependency level

### 5.1 The product of the one-lift bounds

For every `j ∈ Icc 1 D.m`, `heightLe_liftVolume_ratio o ⟨j, mem_Icc.1 h⟩` at `LongForms.lean:26` gives

$$
\operatorname{HeightLe}\bigl(r\,(k\,(\ell B_0-U))\bigr)\,(F j).
$$

By `HeightLe.prod` (`Heights.lean:52-55`), the family `F = ∏ j ∈ Icc 1 D.m, F j` consequently has height at most

$$
\sum_{j\in\operatorname{Icc}(1,D.m)} r\,(k\,(\ell B_0-U)).
$$

There are exactly `D.m` summands, and the summand does not depend on `j`. This is the finite-sum simplification in the first `.mono` at `LongForms.lean:26-27`, not an asymptotic estimate.

The normalization in the source comment is an equality, derived at line 27 rather than invoked as a separately named lemma. Since `m ≠ 0` and `k ≠ 0` by the results listed in Section 2.3, unfolding `Data.B₀` and `Data.mainHeight` gives

$$
m k B_0 = m k\,\frac{B}{m k}=B,
\qquad
m k U = H.
$$

The first equality is the field calculation performed by `field_simp [(HasLogBound.pos D).ne']` at `LongForms.lean:27`. Therefore

$$
\begin{aligned}
\sum_{j\in\operatorname{Icc}(1,D.m)} r\,(k\,(\ell B_0-U))
 &= m\,r\,k\,(\ell B_0-U)\\
 &= r\,\bigl(\ell\,(m k B_0)-m k U\bigr)\\
 &= r\,(\ell B-H)\\
 &= r\,(L-H).
\end{aligned}
$$

Every step is an equality. `HeightLe.mono` needs only the resulting reflexive coefficient inequality and `fun _ ↦ le_rfl` for the family, exactly as at lines 26-27. This proves the local declaration `lifts` at lines 24-27:

$$
\operatorname{HeightLe}\bigl(r(L-H)\bigr)\,F.
$$

### 5.2 The common scalar really costs its own term

Applying the chosen `const : D.CostsSquares (D.m * D.m) c` to `θ` and `o` gives, before any squaring or row-dimension power,

$$
\operatorname{HeightLe}\bigl(m^2(2\,D.t\,D.x^{999})\bigr)\,Q.
$$

Here the natural product `D.m * D.m` has been written as `m²` after coercion. With the instances selected in the source, `D.le_of_hasLogBound` proves the exact comparison used at `LongForms.lean:30`, namely

$$
m^2(2\,D.t\,D.x^{999}) \le 2(\ell B)=2L.
$$

`HeightLe.mono` therefore produces the local declaration `consts` at lines 29-30:

$$
\operatorname{HeightLe}(2L)\,Q.
$$

This is the full contribution of `const`. It would be incorrect to start directly with `HeightLe (2L) Q` without naming both `Data.CostsSquares` and `Data.le_of_hasLogBound`.

### 5.3 The two powers and the final coefficient

`HeightLe.pow` at `Heights.lean:57-60` is used twice at `LongForms.lean:31`:

1. `(lifts.pow 2)` bounds `F²` by `2 * (r * (L-H))`.
2. `(consts.pow D.rowDim)` bounds `Q^D.rowDim` by `r * (2L)`.

`HeightLe.mul` at `Heights.lean:45-50` adds these coefficients. Thus the constructed family `F² * Q^D.rowDim` has height at most

$$
C_{\mathrm{built}} = 2\bigl(r(L-H)\bigr)+r(2L).
$$

The `grind` coefficient argument at `LongForms.lean:31` is the exact ring identity

$$
\begin{aligned}
C_{\mathrm{built}}
 &=2rL-2rH+2rL\\
 &=2r(2L-H).
\end{aligned}
$$

There is no hidden division by `r`, no sign assumption on `L-H`, and no extra error term. The sum of the two named power costs is exactly the target coefficient `2 * D.rowDim * (2 * (D.logB * D.budget) - D.mainHeight)`.

### 5.4 Identification with the squared total-volume ratio

It remains to show that the constructed family is the target family after applying each `ι.2` and taking norms. This is the second argument to the final `HeightLe.mono` at `LongForms.lean:31-32`.

For each `ϑ`, set

$$
C_\vartheta=(\|c\vartheta\|:\mathbb C),
\qquad
P_\vartheta=\prod_{j\in\operatorname{Icc}(1,D.m)}\lambda_\vartheta^{(j)}.
$$

The equality `vol ϑ`, originally `RowVolume.lean:38`, says

$$
Z_\vartheta=C_\vartheta^{D.rowDim}P_\vartheta.
$$

Finite products commute with division, so at each `ι` the lift product satisfies `F ι = P₁/P_{θ ι}`. Multiplicativity of the complex norm gives `Q ι = ((C_{θ ι}/C₁)^2)⁻¹`. Substitution of `vol`, followed by `mul_pow`, `div_pow`, and reassociation of powers, gives the exact identity in `ℂ`

$$
\begin{aligned}
(Z_1)^2/(Z_{\theta\iota})^2
 &=\frac{(C_1^{D.rowDim}P_1)^2}{(C_{\theta\iota}^{D.rowDim}P_{\theta\iota})^2}\\
 &=\left(\frac{P_1}{P_{\theta\iota}}\right)^2
   \left(\left(\frac{C_{\theta\iota}}{C_1}\right)^2\right)^{-D.rowDim}\\
 &=(F\,\iota)^2\,(Q\,\iota)^{D.rowDim}.
\end{aligned}
$$

This is precisely the identity produced at `LongForms.lean:32` by `simp [vol, mul_pow, div_pow, ← pow_mul]` followed by `ring`. Division and inversion are total operations in `ℂ`; this particular normal-form identity does not require an informal cancellation of nonzero denominators. The separate nonvanishing conjunct from `RowVolume` is nevertheless essential to the later constant-family argument discussed in Section 7.

Since `ι.2` is a ring isomorphism, it preserves this identity. Applying `congrArg (‖ι.2 ·‖)` gives equality of the two norms, and `.le` gives the pointwise inequality required by `HeightLe.mono`. Together with Section 5.3, this closes the proof of `Data.heightLe_volume_ratio_sq` at the stated dependency level.

## 6. A computed real-number toy example

**Toy arithmetic only.** The following numbers are not proposed as admissible `Data`, and no `HeightLe` witness is constructed. The example checks only the actual coefficient and scalar/product calculations; it does not prove the definition, its nonvacuity, or any source hypothesis.

Take the toy values `r = 2`, `m = 2`, `k = 5`, `ℓ = 2`, `B = 100`, `U = 4`, and, only for the raw scalar comparison, `D.t = D.x = 1`. Then

$$
B_0=\frac{100}{2\cdot5}=10,
\qquad H=2\cdot5\cdot4=40,
\qquad L=2\cdot100=200.
$$

Each one-lift coefficient is

$$
r\,k(\ell B_0-U)=2\cdot5(2\cdot10-4)=160.
$$

The two identical summands total `320`, which agrees with `r(L-H) = 2(200-40) = 320`. The raw common-scalar coefficient is

$$
(m^2)(2\cdot1\cdot1^{999})=4\cdot2=8\le400=2L.
$$

After the permitted monotone enlargement, squaring the lifts costs `2 * 320 = 640`, while raising the scalar family to `r = 2` costs `2 * 400 = 800`. Their sum is

$$
640+800=1440=2\cdot2\,(2\cdot200-40),
$$

which is exactly the target coefficient.

For an exact real product check, let `C₁ = 2`, `Cθ = 4`, `P₁ = 6`, and `Pθ = 1`, with the two lift ratios equal to `2` and `3`. Then `F = 2 * 3 = 6` and

$$
Q=((4/2)^2)^{-1}=1/4,
\qquad Q^r=(1/4)^2=1/16.
$$

The volume factorization gives `Z₁ = 2² * 6 = 24` and `Zθ = 4² * 1 = 16`. Both sides of the final identity compute to the same rational number:

$$
F^2Q^r=6^2\cdot\frac1{16}=\frac94,
\qquad
\frac{Z_1^2}{Z_\theta^2}=\frac{24^2}{16^2}=\frac{576}{256}=\frac94.
$$

The module-independent file `checks/RatioSqToy.lean` checks these exact computations with `norm_num` and proves the general scalar identity over both `ℝ` and `ℂ` with `simp` and `ring`. The log `checks/RatioSqToy.log` records Lean 4.33.1, exit status zero, and no diagnostics.

## 7. What breaks when an input is removed

- **Remove `o : D.IsFitFamily θ`.** The volume factorization still exists, but neither `heightLe_liftVolume_ratio o` nor `const θ o` is available. An arbitrary twist family therefore has no height bound from this argument. Existence of a fit family is not needed as an extra hypothesis here, but some supplied `o` is indispensable.
- **Remove `Data.CostsSquares` or the scale comparison.** The one-lift calculation remains valid, but `Q` has no proved bound `2L`. After `Q` is raised to `D.rowDim`, an uncontrolled scalar cost is multiplied by `r`; the final coefficient `2r(2L-H)` no longer follows.
- **Remove `vol`, the volume factorization.** The lemmas bound `F² Q^r`, not the syntactically different family `Z₁²/Zθ²`. `HeightLe.mono` cannot transport the bound without the pointwise norm comparison derived from `vol`.
- **Remove positivity of `m` or `k`.** The division in `Data.B₀ = B/(mk)` is total in Lean, but the identity `mk * B₀ = B` can fail when `mk = 0` and `B ≠ 0`. The step from the finite sum to `r(L-H)` uses this identity, not merely formal ring notation. The actual proof has the required positivity from the data and logarithmic bounds.
- **Shorten or alter the lift index interval.** `HeightLe.prod` would produce a different finite sum. The factor `m` is precisely what gives both `mk B₀ = B` and `mk U = H`; without exactly the indices `1 ≤ j ≤ m`, that normalization need not occur.
- **Omit either power in the final assembly.** Without `lifts.pow 2`, the lift contribution is only `r(L-H)`. Without `consts.pow D.rowDim`, the scalar contribution is only `2L`. Neither omission yields the coefficient or even the correct family in the target.
- **Remove the separate volume nonvanishing downstream.** The zero-safe algebraic identity in Section 5.4 still holds, so this is not a hidden hypothesis of that identity. However, `Data.integral_forms_long` uses `(Z _).1` at `LongForms.lean:69` to simplify the product of the forward and reciprocal squared ratios to one. Without nonvanishing, that later simplification is unjustified.

There is also no removed sign hypothesis being smuggled into the proof. The coefficient `L-H` may be signed; all uses of it in this lemma are ring equalities inside the real height coefficient.

## 8. Remaining deep inputs and verification limits

No algebraic or dependency-level gap remains in `LongForms.lean:19-32` after the calculations above. This conclusion is a local self-review, not independent referee approval and not an automatic grade promotion. The following earlier results remain deep inputs rather than being reproved by this report:

1. **Total-volume factorization and scalar cost.** `Data.volume_iota_eq_prod_liftVolume` at `RowVolume.lean:37-58` is used as an earlier proved result. A deeper explanation must justify its determinant factorization, the nonvanishing of every `D.𝔷 ϑ`, and the `CostsSquares (D.m * D.m)` estimate. Its local determinant identity `normDet_sq_eq_pow_mul_det` is at `RowVolume.lean:15-19`; the exchange and Hecke calculations supplying the full factorization occupy lines 39-58. Those are the exact next source blocks to explain, not an external theorem with a guessed reference.
2. **The one-lift height theorem.** `heightLe_liftVolume_ratio` at `LiftVolumeHeight.lean:103-127` uses the archimedean determinant estimate `norm_det_compressedGramOp_arch_le` at lines 76-95 and the nonarchimedean estimate `norm_det_compressedGramOp_padic_le` at lines 47-70. It also uses `heightLe_inv_heckeValueProd_div` at `src/New/Rows/HeckeValueHeight.lean:223-237` and the denominator bounds in `Data.IsFitFamily`. Explaining the two determinant estimates and the Hecke-value product is the remaining deep background for this input. The present report proves how their already stated output is multiplied and normalized, not those analytic and algebraic estimates themselves.
3. **The logarithmic scale interface.** The scalar comparison is an application of `Data.le_of_hasLogBound` at `Magnitudes.lean:119-121`, based ultimately on the `Data.scale` hypotheses at `AdmissibleData.lean:29-30`. A still lower-level exposition would expand the automatically selected `HasLogBound` instances. This report does not replace that source proof by a numerical assertion.
4. **Downstream inputs are separate.** `heightLe_volume_rows` at `LongForms.lean:39-58`, `exists_isFitFamily` at `src/New/Selmer/FitTwistsExist.lean:24-65`, and `HeightLe.nonneg` at `Heights.lean:65-77` are needed for the later Theorem C assembly. They are not silently claimed to have been explained by the present ratio lemma.

The focused check is deliberately limited. `lean --version` reported Lean 4.33.1 before compilation, and `lean checks/RatioSqToy.lean` exited zero with no diagnostics, as recorded in `checks/RatioSqToy.log`. This check is module-independent and is not a replay of the pinned Lean 4.35 compact project. No compact source was edited, no global compact build was run, and no external outline or named theorem was used to promote this exposition.
