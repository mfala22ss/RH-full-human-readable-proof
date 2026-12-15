# 1. Statement in plain words

The combined absolute size of the main height and the scaled prime remainder is dominated by a deliberately generous scale monomial.

For every `D : Data P`, the declaration `Data.abs_mainHeight_add_remainder_le` at `src/New/Endgame/ShortAndEnough.lean:74-82` proves

$$
|D.mainHeight| + (D.m : ℝ) |D.remainder| ≤ D.b^2 D.x^{99}.
$$

The absolute values are essential to the later argument: neither the main height nor the remainder is assumed to be positive.

# 2. Every object, with its exact Lean declaration and location

All compact-source paths below are relative to the pinned source at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Paths under `checks/` are member-local validation files, not compact source.

Write

$$
X=D.logX,\qquad X_1=D.logX_1,\qquad B=D.logB,\qquad L=\log B,\qquad C=P.c.
$$

Thus `D.x = exp X`, `D.x₁ = exp X₁`, and `D.b = exp B` by `Data.x`, `Data.x₁`, and `Data.b` at `src/New/Data/AdmissibleData.lean:51-58`. These five letters are only report notation, not new Lean definitions.

| Object | Exact declaration and source location | Meaning used here |
|---|---|---|
| Parameters and admissible data | `Parameters` at `src/New/Data/Different.lean:23-28`; `Data` at `src/New/Data/AdmissibleData.lean:22-45` | The fixed parameter record and the conditional data on which the theorem depends. |
| Scale hypotheses | `Data.scale` at `src/New/Data/AdmissibleData.lean:29-30` | Supplies `1e12 * C ≤ L`, `100 * L ≤ X`, `1e6 * X ≤ X₁`, `1e6 * X₁ ≤ B`, and `6 * log (log X₁) ≤ L`. |
| Fixed parameter constant | `Parameters.c` at `src/New/Data/AdmissibleData.lean:15-17`; `Data.c_ge` at `src/New/Data/Magnitudes.lean:21-22` | Packages the fixed generator, dimension, level, constant, and cyclotomic derivative contributions; `Data.c_ge` gives `64 ≤ C`. |
| Numbers of lifts, ranks, places, and length | `Data.m` is a field at `src/New/Data/AdmissibleData.lean:25`; `Data.k` at `src/New/Data/AdmissibleData.lean:80-82`; `Data.f` at `src/New/Data/AdmissibleData.lean:71-72`; `Data.a` at `src/New/Data/AdmissibleData.lean:100-101` | Respectively the lift count, rank, number of infinite places, and finite-prime cutoff. |
| Field places | `Data.E` and `Data.Φ` at `src/New/Data/AdmissibleData.lean:60-66`; `Data.tops` at `src/New/Data/AdmissibleData.lean:126-127`; `Data.placeOfInt` at `src/New/Data/AdmissibleData.lean:111-113` | The field, its finite type of infinite places, the selected subset, and the place attached to an integer. |
| Weights | `Data.w` at `src/New/Data/AdmissibleData.lean:129-131`; `Data.nominalWeight` at `src/New/Data/AdmissibleData.lean:133-134`; `Data.nominalWeight_nonneg` at `src/New/Data/Weights.lean:21` | `nominalWeight σ` is `a / x` at thick places and `a / x₁` otherwise; `w 0` is the actual zeroth lift weight. |
| Main height | `Data.mainHeight` at `src/New/Endgame/ShortAndEnough.lean:30-32` | Exactly `D.m * D.k * D.dirCost`. |
| Direction cost | `Data.dirCost` at `src/New/Data/AdmissibleData.lean:149-151` | The finite sum over `σ : D.Φ` of `jetSize (w 0 σ) - primeSum (nominalWeight σ) σ`. |
| Jet size | `Data.jetSize` at `src/New/Data/AdmissibleData.lean:145-147` | For natural `j`, `log j! - j * log (P.bigOmega D.s / D.gProd)`. |
| Period and prime product | `Parameters.bigOmega` at `src/New/Data/Different.lean:85-87`; `Data.gProd` at `src/New/Data/AdmissibleData.lean:123-124`; `Data.rootDisc` at `src/New/Data/AdmissibleData.lean:77-78` | The period entering `jetSize`, the product of the two data primes, and the root discriminant used by the preceding period bounds. |
| Prime ask | `Data.primeSum` at `src/New/Data/AdmissibleData.lean:136-139` | The finite sum `∑ ν ∈ Icc 1 a, lambdaClass P.d 1 ν * (y / ν - nominalWeight (placeOfInt (-ν) * σ))⁺`. |
| Class weight | `lambdaClass` at `src/New/Endgame/PrimeError.lean:23-25`; `lambdaClass_nonneg_and_abs_le` at `src/New/Endgame/PrimeError.lean:41-43` | The residue-class von Mangoldt weight, with nonnegativity and `|lambdaClass d M ν| ≤ 2ν`. |
| Average ask | `Data.mainAsk` at `src/New/Endgame/ShortAndEnough.lean:34-37` | `a * (log a - 1 - chowlaSelbergConst P.d - (∑ τ, log (nominalWeight τ)) / f)`. |
| Remainder | `Data.remainder` at `src/New/Endgame/ShortAndEnough.lean:39-42` | `∑ τ ∈ D.tops, (primeSum a τ - mainAsk)`. |
| Analytic constant | `chowlaSelbergConst` at `src/Lib/General/NumberTheory/QuadField.lean:35` | Enters `mainAsk`; only its absolute bound by `P.c` is needed here. |
| Logarithmic bounds | `Data.HasLogBound` at `src/New/Data/Magnitudes.lean:18-19`; `Data.HasLogUpper` and `Data.HasLogLower` at `src/New/Data/Magnitudes.lean:37-41` | `D.HasLogUpper F ℓ` means `|F| ≤ exp ℓ`; `D.HasLogLower F ℓ` means `exp ℓ ≤ F`. |
| Final comparison | `Data.HasLogBound.pos` at `src/New/Data/Magnitudes.lean:43`; `Data.lt_of_hasLogBound` and `Data.le_of_hasLogBound` at `src/New/Data/Magnitudes.lean:117-121` | Positivity from a lower bound, then comparison of an upper-bound exponent with a lower-bound exponent. |

For later use, put

$$
n_{\sigma,\nu}=D.nominalWeight(D.placeOfInt(-\nu)\sigma),
\qquad
PS_\sigma(y)=D.primeSum\ y\ \sigma.
$$

These are also report abbreviations only. Every sum over places in this proof is finite because `D.Φ` is the finite type `InfinitePlace D.E`, and the prime sum runs over the finite interval `Finset.Icc 1 D.a`.

# 3. Why this step is needed

The preceding local definitions express `mainHeight`, `dirCost`, `mainAsk`, and `remainder`, while `Data.heightPerRow_le` at `src/New/Endgame/ShortAndEnough.lean:48-70` puts the short-form height in the shape `mainHeight - m * remainder + budget`. Here `Data.budget = f * a * logB³` is defined at `src/New/Data/AdmissibleData.lean:141-143`. The crude lemma itself does not invoke `heightPerRow_le`; it supplies a separate absolute backstop for that shape.

The direct consumer is `star_inequality` at `src/New/Main.lean:121-145`. Its local error `L_main = D.logB * D.budget`, called `L` at `src/New/Main.lean:126`, is distinct from this report's `L = log B`. It sets `h = mainHeight - m * remainder + L_main` at line 127 and uses the present theorem at lines 128-130 to obtain `-h ≤ b²x⁹⁹`. Concretely, the two elementary signs `-mainHeight ≤ |mainHeight|` and `remainder ≤ |remainder|`, positivity of `m`, and positivity of `L_main` give

$$
-h ≤ |mainHeight| + m|remainder| - L_{main} ≤ b²x⁹⁹.
$$

At `src/New/Main.lean:136-138`, multiplication by the missing-dimension factor `4 / b²` cancels the `b²`, leaving the harmless `4 d x⁹⁹` contribution. The final scale comparison is at line 145.

Alpöge's source comments supply this architecture. `src/New/Endgame/ShortAndEnough.lean:72-77` labels the result a crude bound and says that `|λ(ν)| ≤ 2ν` bounds the asks. `src/New/Main.lean:105-115` says that `D.le_of_hasLogBound` compares monomials through exponents, lists the resulting missing-dimension error, and explicitly calls powers such as 99 slack.

# 4. Motivating proof idea, before the algebra

First replace each prime ask by a finite elementary sum bound. The positive part removes the nominal weight after an inequality, while `2ν` cancels the denominator `ν`; this leaves exactly `a |2y|`, not an analytic prime-number estimate.

Then work entirely in exponential coordinates. Products add exponents, finite sums add the cardinality exponent, and subtraction costs one additive unit after taking a maximum. Logarithms and factorials receive explicit finite exponents from the earlier instances. No sign is guessed for `jetSize`, `mainAsk`, `dirCost`, or the remainder: the upper-bound class bounds absolute values throughout.

Finally, compare the resulting exponent with `2B + 99X`. This is the content behind Alpöge's comment that the class-weight estimate bounds the asks and the `Main.lean` explanation of exponent absorption. The following calculation exhibits all coefficients instead of saying only "expand" or "absorb".

# 5. Complete calculation, justified by earlier source results

## 5.1 The exact finite prime-sum estimate

For `ν ∈ Icc 1 D.a`, `Data.nominalWeight_nonneg` gives `nσ,ν ≥ 0`. Since `ν ≥ 1`,

$$
0 ≤ \left(\frac{y}{ν}-n_{\sigma,\nu}\right)^+ ≤ \frac{|y|}{ν}.
$$

Indeed, the number inside the positive part is at most `|y| / ν`, and zero is also at most `|y| / ν`; the positive part is the maximum of those two numbers. Now `lambdaClass_nonneg_and_abs_le` gives `|lambdaClass P.d 1 ν| ≤ 2ν`, so

$$
\left|lambdaClass\ P.d\ 1\ ν\left(\frac{y}{ν}-n_{\sigma,\nu}\right)^+\right|
≤ 2ν\frac{|y|}{ν}=|2y|.
$$

Summing with `abs_sum_le_sum_abs` and computing the cardinality of `Icc 1 a` yields

$$
|PS_\sigma(y)| ≤ \sum_{ν=1}^{a}|2y| = a|2y| = |a(2y)|.
$$

This is exactly the anonymous local declaration at `src/New/Endgame/ShortAndEnough.lean:78-81`: if `D.HasLogUpper (D.a * (2*y)) ℓ`, then `D.HasLogUpper (D.primeSum y σ) ℓ`, by `h.1.trans'`. The finite coefficient is therefore explicit: `a` terms, each bounded by `|2y|`, using the class-weight coefficient `2ν`.

## 5.2 The instance rules and all logarithm and factorial terms

The following earlier declarations generate the finite bounds:

- `Data.hasLogBound_mul` at `src/New/Data/Magnitudes.lean:63` adds exponents for products.
- `Data.hasLogBound_add` at `src/New/Data/Magnitudes.lean:65-66` uses `max ℓ ℓ' + 1` for upper bounds on sums. The unnamed subtraction instance at `src/New/Data/Magnitudes.lean:101-102` gives the same rule for `F - G`, via `abs_sub` and `Data.hasLogUpper_of_abs_le` at `src/New/Data/Magnitudes.lean:94`. Explicitly, `|F-G| ≤ |F|+|G| ≤ 2 exp(max ℓ ℓ') ≤ exp(max ℓ ℓ' + 1)`.
- The unnamed absolute-value instance at `src/New/Data/Magnitudes.lean:99` preserves an upper exponent. The instances at `src/New/Data/Magnitudes.lean:68-74` handle inverses, division, and natural powers.
- The finite-sum instance at `src/New/Data/Magnitudes.lean:184-186` adds the exponent bounding the finite cardinality to the common summand exponent, using `norm_sum_le_of_le`.
- The low-priority logarithm instance at `src/New/Data/Magnitudes.lean:104-106`, from upper and lower exponents `ℓ, ℓ'` for `F`, gives `F.log` the upper exponent

$$
\max(99+L)(\max(\ell,-\ell')-99B)+1.
$$

- The factorial instance at `src/New/Data/Magnitudes.lean:192-193` deduces a bound for `log A!` from the same bound for `A log A`, using `Nat.factorial_le_pow` and nonnegativity. This is why the factorial term needs no Stirling approximation in the crude lemma.

The base instances are as follows. Each line names an absolute upper exponent, except where a lower exponent is stated separately.

| Quantity | Upper exponent | Lower exponent and exact source |
|---|---:|---|
| `m` | `X/2 + 2` | `X/2`; `src/New/Data/Magnitudes.lean:131` |
| `k` | `5X + 3` | `5X - 2`; `src/New/Data/Magnitudes.lean:143-144` |
| `f` | `11X + L/5 + C` | `11X`; `Data.hasLogBound_f` at `src/New/Data/Magnitudes.lean:154-156` |
| `a` | `B + X + 1` | `B + X`; `src/New/Data/Magnitudes.lean:177` |
| `nominalWeight σ` | `B + 1` | `B - X₁`; `src/New/Data/Weights.lean:18-19` |
| `w 0 σ` | `B + 2` | `B - X₁`; `src/New/Data/Weights.lean:43-47` |
| `gProd` | `22B` | `20B`; `src/New/Data/Magnitudes.lean:165` |
| `bigOmega` | `0` | `-13X`; unnamed instance at `src/New/Seesaw/IndexTypes.lean:128-129` |
| `P.c` | `L` | not needed; `src/New/Data/Magnitudes.lean:135` |
| `#D.tops` | `11X + L/5 + C` | not needed; cardinality instance at `src/New/Data/Magnitudes.lean:158-159` |

At `src/New/Endgame/ShortAndEnough.lean:76`, `Data.hasLogUpper_of_abs_le` turns `|chowlaSelbergConst P.d| ≤ P.c` into the upper exponent `L` for the analytic constant.

The logarithm instance now computes, not merely estimates qualitatively:

$$
\begin{aligned}
|\log a| &: \quad \max(99+L)(\max(B+X+1,-B-X)-99B)+1=100+L,\\
|\log(n_{\sigma,\nu})| &: \quad \max(99+L)(\max(B+1,X_1-B)-99B)+1=100+L,\\
|\log(w 0\ σ)| &: \quad \max(99+L)(\max(B+2,X_1-B)-99B)+1=100+L.
\end{aligned}
$$

Here the middle formula uses the same upper and lower exponents for every nominal weight. For the period ratio, the inverse and division instances give upper exponent `-20B` and lower exponent `-13X-22B`. Hence

$$
\left|\log\frac{P.bigOmega\ D.s}{D.gProd}\right|:
\quad \max(99+L)(\max(-20B,13X+22B)-99B)+1=100+L.
$$

The displayed maximum simplifications follow from `Data.scale`: in particular `C ≥ 64`, `L > 0`, `11 < X`, `X ≤ X₁ ≤ B`, and `X₁ < 2B+1`. These implications, and the four raw logarithm maxima, are checked in `CrudeArithmeticChecks.scale_auxiliaries`, `log_a_max`, `log_weight_maxes`, and `log_period_ratio_max` in `checks/CrudeArithmeticChecks.lean:24-71`.

Multiplication by `w 0` adds `B+2` to `100+L`. Therefore

$$
|w 0\ σ\,\log(w 0\ σ)|,\quad |\log((w 0\ σ)!)|,\quad
\left|w 0\ σ\,\log\frac{P.bigOmega\ D.s}{D.gProd}\right|
$$

all have upper exponent `B + L + 102`. The subtraction rule then gives

$$
|D.jetSize(D.w\ 0\ σ)| ≤ \exp(B+L+103).
$$

No nonnegativity of `jetSize` or of the period logarithm has been used.

## 5.3 The finite monomial expansion before `D.le_of_hasLogBound`

The prime-sum reduction from Part 5.1 gives the following two exact exponents:

$$
\begin{aligned}
|PS_\sigma(nominalWeight\ σ)|&:\ (B+X+1)+(2+(B+1))=2B+X+4,\\
|PS_\tau(a)|&:\ (B+X+1)+(2+(B+X+1))=2B+2X+4.
\end{aligned}
$$

The numeral `2` has upper exponent `2` by the numeral instances at `src/New/Data/Magnitudes.lean:53-57`. Using the rules above, every remaining term is as follows.

| Term | Absolute upper exponent | Calculation |
|---|---:|---|
| `jetSize (w 0 σ) - PSσ(nominalWeight σ)` | `2B + X + 5` | `max(B+L+103, 2B+X+4)+1`. |
| `dirCost` | `2B + 12X + L/5 + C + 5` | Add the `f` exponent to the preceding line: `11X+L/5+C + 2B+X+5`. |
| `|mainHeight|` | `2B + (35/2)X + L/5 + C + 10` | `(X/2+2)+(5X+3)+(2B+12X+L/5+C+5)`. |
| Average `(∑ τ, log nominalWeight τ) / f` | `C + (6/5)L + 100` | Finite sum: `(11X+L/5+C)+(100+L)`; division by `f` adds `-11X`. |
| `log a - 1` | `101 + L` | `max(100+L,0)+1`. |
| `log a - 1 - chowlaSelbergConst` | `102 + L` | `max(101+L,L)+1`. |
| Full parenthesis in `mainAsk` | `C + (6/5)L + 101` | `max(102+L, C+(6/5)L+100)+1`; the right branch wins since `C+L/5 > 2`. |
| `|mainAsk|` | `B + X + C + (6/5)L + 102` | Add the `a` exponent `B+X+1`. |
| `PSτ(a) - mainAsk` | `2B + 2X + 5` | `max(2B+2X+4, B+X+C+(6/5)L+102)+1`. |
| `|remainder|` | `2B + 13X + L/5 + C + 5` | Add the `#D.tops` exponent to the preceding line. |
| `m |remainder|` | `2B + (27/2)X + L/5 + C + 7` | Add `X/2+2`. |

The maxima in the first, seventh, ninth, and next total calculations are checked in `CrudeArithmeticChecks.subsequent_maxes` at `checks/CrudeArithmeticChecks.lean:74-92`. In particular, the main-height exponent exceeds the scaled-remainder exponent by `4X+3` before the final addition. Consequently,

$$
|mainHeight|+m|remainder| ≤ \exp(E_{total}),
\qquad
E_{total}=2B+\frac{35}{2}X+\frac{L}{5}+C+11.
$$

The last `+1` is `max(E_main,E_mrem)+1 = E_main+1`. In scale language, the finite monomial has exponent `2` at `b`, `35/2` at `x`, `1/5` at `log b`, and additive constant `C+11`. This is the explicit finite bound supplied before the final call to `D.le_of_hasLogBound`.

## 5.4 The exact final scale comparison

The power and product instances at `src/New/Data/Magnitudes.lean:63,74` give `b²x⁹⁹` the lower exponent

$$
E_{rhs}=2B+99X,
$$

because `b = exp B` and `x = exp X`. It remains to prove `E_total < E_rhs`. Subtracting `2B` gives the equivalent inequality

$$
C+\frac{L}{5}+11 < \frac{163}{2}X.
$$

From `1e12*C ≤ L` and `C ≥ 64`, we have `C < L` and `11 < X`; also `100L ≤ X`. Therefore

$$
C+\frac{L}{5}+11
<\frac{X}{100}+\frac{X}{500}+X
=\frac{253}{250}X
<\frac{163}{2}X.
$$

`Data.lt_of_hasLogBound` now converts the strict exponent inequality into strict inequality after exponentiation, and `Data.le_of_hasLogBound` weakens it to the required nonstrict bound. This is precisely the final `simpa [mainHeight, dirCost, remainder, mainAsk, jetSize] using D.le_of_hasLogBound` at `src/New/Endgame/ShortAndEnough.lean:82`, with every inferred coefficient now displayed.

The final strict comparison is independently checked as `CrudeArithmeticChecks.final_exponent_comparison` at `checks/CrudeArithmeticChecks.lean:15-21`.

# 6. Worked real-number toy example

This is a toy arithmetic example only. It does not construct `Data`, does not exhibit an actual `lambdaClass`, and does not prove any definition by vacuity.

For the finite-sum mechanism, take toy cutoff `a=3`, toy real `y=6`, constant toy nominal weights `nν=1`, and abstract coefficients `λ₁=2`, `λ₂=4`, `λ₃=6`. They saturate `|λν|=2ν`. The three positive-part terms are

$$
2(6-1)=10,\qquad 4(3-1)=8,\qquad 6(2-1)=6,
$$

so the toy prime sum is `10+8+6=24`, while the derived finite bound is

$$
a|2y|=3|12|=36.
$$

For the exponent arithmetic, take the unrelated toy real values `B=1000`, `X=8`, and `L=C=1`. Then

$$
E_{mrem}=2(1000)+\frac{27}{2}8+\frac15+1+7
=\frac{10581}{5}=2116.2,
$$

$$
E_{total}=2(1000)+\frac{35}{2}8+\frac15+1+11
=\frac{10761}{5}=2152.2,
\qquad E_{rhs}=2(1000)+99(8)=2792.
$$

Thus the toy main-height-plus-remainder exponent is strictly below the toy right exponent. These values are deliberately not claimed to satisfy `Data.scale`; the actual scale comparison was proved separately in Part 5.4. Both calculations are checked by `CrudeArithmeticChecks.toy_prime_sum` and `toy_exponents` at `checks/CrudeArithmeticChecks.lean:95-106`.

# 7. What breaks if a hypothesis is removed

- **The class-weight bound.** Replace the bound `2ν` in an abstract countermodel by `λν=ν²`, and take `a=y=4`, zero nominal weights, and four indices. The finite sum becomes `∑ ν²(4/ν) = 4(1+2+3+4)=40`, but `a|2y|=32`. The displayed ask bound genuinely uses the coefficient `2ν`. This countermodel is not an assertion about the actual `lambdaClass`, whose bound is proved at `PrimeError.lean:41-43`.

- **Nonnegativity of nominal weights.** Take one index, `a=y=ν=1`, toy `λ=2`, and nominal weight `n=-100`. The positive-part term is `2(1-(-100))=202`, whereas `a|2y|=2`. Thus `Data.nominalWeight_nonneg` is necessary for the displayed inequality bounding the positive part by `|y|/ν`. The stronger lower logarithmic exponent is separately used to control `log nominalWeight`.

- **Scale separation.** The final exponent comparison can fail for positive quantities without the scale chain. At `B=L=C=1` and `X=1/10`,

$$
E_{total}=\frac{319}{20}>\frac{238}{20}=E_{rhs}.
$$

This exact failure is checked by `CrudeArithmeticChecks.toy_no_scale_separation` at `checks/CrudeArithmeticChecks.lean:109-112`. It is an exponent counterexample, not a fabricated `Data` witness. The displayed final comparison uses the first four inequalities in `Data.scale` and `C ≥ 64`; this observation does not reprove every earlier instance after removing the fifth scale inequality.

- **Period-ratio or factorial bounds.** Without upper and lower logarithmic bounds for `bigOmega / gProd`, the jet term has no finite uniform exponent. In the abstract toy formula with `j=1`, `jetSize 1=-log R` for `R=bigOmega/gProd`; taking `R=exp(-T)` makes it equal to arbitrary `T`. Without `Nat.factorial_le_pow`, the specific factorial-instance proof is unavailable. Neither issue is repaired by taking absolute values: absolute values control signs, not magnitude.

- **The fixed-constant or cardinality bounds.** Omitting the `P.c` estimate leaves the `chowlaSelbergConst` branch without a `HasLogUpper` instance. Omitting the finite-place cardinality bound prevents the two finite sums from acquiring their cardinality exponents, and omitting the lower bound for `f` prevents the displayed cancellation of `11X` in the average. These are local proof failures at exactly the indicated instance steps.

Two sign subtleties should not be overstated. Nonnegativity of `lambdaClass` alone is not needed for the absolute-value derivation in Part 5.1, since `|λ q⁺|=|λ|q⁺`; the packaged source lemma supplies both nonnegativity and the absolute bound. Likewise, no positivity hypothesis on `mainHeight`, `mainAsk`, `jetSize`, or `remainder` is needed, because every subtraction is bounded through `abs_sub` and every final quantity is bounded in absolute value.

# 8. Remaining deep inputs and background

There is no remaining algebraic gap in `Data.abs_mainHeight_add_remainder_le` at the dependency level used here: the finite prime-sum estimate, every coefficient, the factorial and period terms, the main-ask maximum, and the final exponent inequality have all been derived from named earlier local declarations.

The following are the exact deeper inputs if one chooses to expand below that dependency level:

1. `lambdaClass_nonneg_and_abs_le` at `src/New/Endgame/PrimeError.lean:41-43`, whose proof uses nonnegativity and logarithmic bounds for the von Mangoldt function together with the quadratic-character cases. No external analytic prime-number theorem is used by the crude lemma.
2. `Data.hasLogBound_f` at `src/New/Data/Magnitudes.lean:154-156`, together with `Parameters.card_infinitePlace_E` at `src/New/Data/Different.lean:168-175`. Expanding these would enter the cyclotomic place-count calculation.
3. `Data.hasLogBound_rootDisc` and `Data.hasLogBound_varpi` at `src/New/Seesaw/IndexTypes.lean:19-33`, and the unnamed `bigOmega` logarithmic instance at `src/New/Seesaw/IndexTypes.lean:128-129`. These package the different-generator, root-discriminant, and fixed-constant estimates behind the period term.
4. The `Data` fields themselves are hypotheses. Constructing such data is the separate root-level declaration `exists_data` at `src/New/Data/DataExist.lean:49-108`; the present conditional crude estimate neither reproves nor replaces that existence theorem.

The proof does not call `Data.remainder_eq` at `src/New/Endgame/ShortAndEnough.lean:86-112`, `primeError_eq_sum` at `src/New/Endgame/PrimeError.lean:60-64`, polar Landau theory, or an analytic zero-free statement. Those belong to other parts of the spine and are not hidden inputs to this declaration. The Chowla-Selberg expression enters only through its fixed absolute bound by `P.c`, so no additional analytic Chowla-Selberg estimate is needed for this crude inequality.

The focused checks are module-independent and compiled under Lean 4.33.1. They verify arithmetic only and do not import or replay the pinned Lean 4.35 compact development. The final successful log is `checks/CrudeArithmeticChecks.log`; the three earlier failed check logs are retained separately.

## Local self-review

The eight required parts appear in order, with exact declarations and source lines, source-comment credit, a full local calculation, two explicitly toy calculations, exact failure counterexamples, and named deeper dependencies. This is a local self-review, not independent referee approval, not a compact Lean 4.35 replay, and not a grade promotion by an external outline or theorem name. Coordinator review and any promotion remain separate.
