# `spine-crude-rows`: crude auxiliary forms span

**Proposed grade: EXPLAINED at the declared named-input dependency level, by m5 self-review only.** The source is `.scratch/grh-lean/grh-compact`, pinned at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The target is `Data.crude_rows` at `src/New/Exchange/CrudeRows.lean:191-247`. This report expands that declaration and the exact earlier interfaces it consumes. It is not independent referee approval, not a new Lean proof of the compact module, and not a compact Lean 4.35.0 replay.

## 1. Plain statement

One can choose a common family of nonzero twist scalars, with a prescribed height cost, so that a collection of principal-level forms spans the whole space, with every rescaled twisted lift integral away from the twist conductor and every complex conjugate of the untwisted lift uniformly bounded.

More precisely, the theorem produces $c:D.MFoldTwist\to\mathbb C^\times$ satisfying `D.CostsSquares (2 * D.m * D.m) (c ·)`. By `Data.CostsSquares` at `src/New/Exchange/CostOfSquares.lean:14-18`, this says that for every `D.IsFitFamily θ`,

$$
\operatorname{HeightLe}\!\left(2m^2(2t x^{999})\right)
 \left(\iota\longmapsto
 \left(\left\|\frac{c(\theta\iota)}{c(1)}\right\|^2\right)^{-1}\right).
$$

The remaining conclusion is `span ℂ S = ⊤` in `D.principalForms (D.spaceY 0)`, where $S$ consists of the forms $y$ satisfying both of the following conditions.

1. For every $\vartheta$, prime $\ell$, and chosen $\ell$-adic embedding, `Nat.Coprime ℓ ϑ.levelNorm` implies
 $$
 \frac{c_\vartheta}{c_1}\,D.\operatorname{iotaAtLevel}_\vartheta(y)
 \in `LevelPlaces.LevelForm.integralForms`.
 $$
2. For every $\sigma\in\operatorname{Aut}(\mathbb C)$ and every point $g$,
 $$
 \operatorname{weylNormSq}\!\left(\sigma\circ(D.\iota_1y).1\,g\right)
 \le \exp(x_1^2b^2).
 $$

The top space here is the full `principalForms` space, not just the later good-row subspace `Data.rows`.

## 2. Objects, exact declarations, and notation

### 2.1 The statement and its spaces

- `Data` and its scale fields are declared at `src/New/Data/AdmissibleData.lean:22-35`. The real scales `Data.x`, `Data.x₁`, and `Data.b` are `exp logX`, `exp logX₁`, and `exp logB` at that file's lines 51-58. The scale inequalities used at the end are fields at lines 29-30.
- `Data.MFoldTwist` is the twist structure at `src/New/Exchange/LValueRatio.lean:27-32`; its trivial element and twist specialization are at lines 34-43. A generic $\vartheta$ below always ranges over this type.
- `Data.principalForms` is at `src/New/Trace/GoodIdempotent.lean:103-106`. `Data.goodForms` and `Data.rows` are the smaller image and row space at lines 113-121.
- `Data.liftChainY` and `Data.ι` are at `src/New/Seesaw/GradingsOfY.lean:101-107`. `Data.iotaAtLevel`, the same lift with its level target made explicit, is at lines 139-145. `Data.levelY` is at lines 28-33.
- `LevelPlaces.LevelForm.integralForms` is the valuation-ring submodule at `src/Lib/Adelic/CuspForms/LevelForms.lean:184-188`. Its underlying ring `embValRing` is at `src/Lib/Adelic/CuspForms/ClassReps.lean:56-64`.
- `HeightLe` has the explicit archimedean and finite-prime sum definition at `src/New/Heights/Heights.lean:19-23`. The `CostsSquares` output above is not an assertion that a ratio has modulus one.
- `weylNormSq` is the real squared Gram norm at `src/Lib/GLn/Branching/BranchingVector.lean:21-26`; `PolyRep.coe_weylNormSq` at lines 54-55 identifies its complex cast with the Gram pairing.

### 2.2 The common witnesses chosen in the proof

All choices below are made once, before the quantified twist, place, vector, and automorphism variables.

- `Data.exists_isTidy_integral_eq_gridPeriod`, `CrudeRows.lean:19-40`, supplies $\Lambda,q,g,\alpha,r,R,J$ at line 195 of the proof. Here $\Lambda_\vartheta$ is tidy of order $4m$ on `D.path 0`, $R:r.range=\top$, and $J$ is
 $$
 I_\vartheta\int\Xi\,\operatorname{liftChainY}_\vartheta(r\varphi)
 =\alpha\,\operatorname{gridPeriod}\Lambda(\vartheta,\Xi,\varphi),
 \qquad I_\vartheta=\operatorname{stdLevelIndex}(\operatorname{levelY}_\vartheta m).
 $$
- `Data.HasRoute`, at `CrudeRows.lean:44-47`, packages a unit-valued family $d$ and an inverse ratio $T/d$. `Data.hasRoute_succ` is at lines 49-104 and `Data.gridPeriod_climb` at lines 106-114. At $j=m$, the latter gives the unit family $c$, its cost $2m^2$, and a route from path zero to path $m$.
- Applying that route gives $\Phi,h_\Phi$ and the route period equation at `CrudeRows.lean:197`. Thus $\Phi_\vartheta$ is tidy of exactly $4m+2m^2$ on `D.path D.m`. `Data.gridPeriod_eq_endPeriod`, at `src/New/Exchange/GridFirstColumns.lean:108-134`, converts the new grid period to an end period. The route converts the old grid period to the end period divided by $c_\vartheta$.
- `Data.exists_mul_endPeriod_mem_embValRing`, `CrudeRows.lean:118-151`, gives one natural number $N$, proofs `n : N ≠ 0`, `C : N ≤ exp(x^99 b^2)`, and the common integrality theorem `B` for every tidy endpoint datum, fixed-level pair, prime coprime to the twist level norm, and satisfaction of its gauge hypothesis.
- `Data.endPeriod_le`, `CrudeRows.lean:153-184`, is the untwisted archimedean input. For a tidy $\Phi_1$ of the same order, a `FixedByEndLevels` pair $y$, and pointwise bounds $B_{\rm false},B_{\rm true}$, it gives
 $$
 \|\sigma(\operatorname{endPeriod}\Phi_1(y))\|
 \le \exp(x^{200}b^2)\sqrt{B_{\rm false}}\sqrt{B_{\rm true}}.
 $$
- `Data.GridDatum` and `Data.IsTidy`, including the equivariance and short-sum fields, are at `src/New/Exchange/GridMove.lean:24-26,71-76`. `Data.path` is at lines 97-99 and `Data.gridPeriod` at lines 123-127.
- `Data.gridLevelForms` is at `src/New/Seesaw/PairTensorData.lean:110-113`. The surjection $r$ maps `D.gridLevelForms D.m` to the target principal space. `Data.endToAlgForm` is at `src/New/Exchange/GridMove.lean:217-220`, and `FixedByEndLevels` is at lines 221-223. The actual class-integral definition of `endPeriod` is at lines 232-235.
- The proof's `e` at `CrudeRows.lean:204-205` is `Space.algFormEquiv`, declared at `src/Lib/Adelic/CuspForms/AlgebraicForms.lean:95-100`, for the true endpoint weight and the principal grid level. It identifies short algebraic forms with forms in `D.gridLevelForms D.m`.
- `exists_dual_pairing_of_isHCParam`, at `src/Lib/GLn/Dual/DualWeights.lean:11-40`, is instantiated at `CrudeRows.lean:198-200` with `D.isHCParam_Y` for $(\kappa,e,l)$ and the false endpoint parameter for $(\kappa',e',-l)$. Its common outputs, named `A,L,l,m,o` in the source, are an integer matrix $A$ and four results with the following exact order and normalization. For every characteristic-zero field $R$, $g,v',v$,
 $$
 \rho_{\kappa',e'}(g)v'\,{}^{\mathsf T}A\,\rho_{\kappa,e}(g)v
 =v'{}^{\mathsf T}Av.
 $$
 For every $s$, algebraic form $\eta$ of weight $(\kappa',e')$, and $x,g$,
 $$
 \operatorname{ofAlgForm}(-l)s\eta(x,g)
 =\eta(g)^{\mathsf T}A\,
 \operatorname{conjWeylRep}_{\kappa,e}(x)(v^+_{\kappa,l}).
 $$
 There is one integer matrix $C$ such that for every complex vector $v$, $CAv=hv$, where $h$ is the positive `hookNumber` of $\kappa'$. Finally, for every $v$ there is a $w$ with $\operatorname{weylNormSq}w=\operatorname{weylNormSq}v$ and, for every $u$, $u^{\mathsf T}Av=\operatorname{gramForm}(w,u)$. These are respectively the representation invariance used by `L`, the evaluation formula `l`, the hook identity `m`, and the isometry `o`.
- `Associated β (β / β)` supplies a complex unit whose value is written $t$ below and an equation $t\beta=\beta/\beta$. This is the local choice at `CrudeRows.lean:202`, using the root `Associated` definition `∃ u, x * u = y` at installed `Mathlib/Algebra/GroupWithZero/Associated.lean:27-30`. No modulus statement about $t$ follows or is used.
- `deltaForm` is at `src/Lib/Adelic/CuspForms/DeltaForms.lean:95-105`. The local $\xi$ and $\Xi$ at `CrudeRows.lean:206-209` put such a delta form and its inverse `endToAlgForm` image in the false coordinate. `E` at lines 215-218 proves `FixedByEndLevels` for the pair with this false coordinate and $\varphi$ in the true coordinate. The local identity `δ` is at lines 219-228.

For the last calculation I use report notation $G=\exp(x^{99}b^2)$, $E=\exp(x^{200}b^2)$, $L=D.b_1D.r^4$, $\bar h=(L^L)^3$, and $K=\bar hEG\sqrt G$. These abbreviate expressions already present in the proof, not new assumptions.

### 2.3 The named general lemmas used at these witnesses

- `IsShort` and `span_isShort_eq_top` are at `src/New/Columns/ChainValuation.lean:89-108`. `shortBasisConst` is exactly $6N(fn)^2$ at `src/Lib/Adelic/Transference/MassBasic.lean:70-73`.
- `Data.classAut_eq_bot_of_le_chosenLevel` and `Data.principalLevel_le_chosenLevel` are at `src/New/Data/ChosenPlaceLevels.lean:62-70`; `piGBar_dvd_gridLevelGen` is at `src/New/Exchange/GridModuli.lean:142`.
- `boxes_endWeightData_le`, including both the rank and box bounds, is at `src/New/Exchange/GridMove.lean:195-200`. `boxes` itself is the displayed sum at `src/Lib/Weil/Construction/DataProduct.lean:41-43`.
- `Space.ofAlgForm_toAlgForm` and `Space.integral_mul_eq_classIntegral` are at `AlgebraicForms.lean:53-62,87`. `classIntegral_eq_classSum` is at `src/Lib/Adelic/Hecke/ClassMean.lean:85-87`, and `classSum_deltaForm` is at `DeltaForms.lean:119-127`.
- `weylGauge_le_one_of_integralAbove`, `weylGauge_deltaForm_le`, and `weylNormSq_deltaForm_le` are at `ClassReps.lean:68-71,104-126`.
- `hookNumber_pos`, `hookNumber_ne_zero`, and `hookNumber_le` are at `src/Lib/GLn/SchurModule/Hook.lean:103-119`.

## 3. Role: what comes before and what uses the result

Alpöge's file header at `CrudeRows.lean:4-13` states exactly the role: forms of principal level are spanned by forms whose untwisted lifts have bounded conjugates and whose twisted lifts become integral after one scalar per twist. The earlier four declarations in this file supply the initial grid identity, route denominator, common finite-place denominator, and untwisted end-period bound. The local proof combines them rather than deriving those four deeper estimates again.

Downstream, `Data.heightLe_volume_rows` at `src/New/Endgame/LongForms.lean:36-58` destructures `D.crude_rows` at line 41. It applies `exists_extend_basis_of_span_eq_top` at lines 42-45 after good projection to obtain the auxiliary basis completion. The finite-place condition is fed to `one_determinant` at lines 47-53, while the archimedean condition bounds the added covolume factors. The cost hypothesis is used in the final height monotonicity at lines 53-55. The main-file comment at `src/New/Main.lean:56-61` describes the same completion role. No conclusion here is used as evidence for separate fit data or for nonvanishing of a sequential `one_square` scalar.

## 4. Motivating idea before the algebra

Following Alpöge's comment at `CrudeRows.lean:186-190`, allow individually crude forms as long as one common scalar controls every twist and one common exponential controls every conjugate. First transport the original tidy functionals to the last grid path. This introduces one inverse scalar $c_\vartheta$, not a new scalar for each vector or place.

Next, use dual coordinates instead of expanding all theta chains. An integral dual matrix turns the archimedean integral into a finite class integral. A delta form supported on one double coset turns that class integral into a single dual pairing. Consequently, the only analytic quantity left is an end period. One common integer $N$ clears its finite-place denominators. A second integer matrix $C$ with $CA=hI$ removes $A$ from coordinate tests, and the positive integer $h$ is explicitly included in the selected scalar so that cancellation is honest.

For the archimedean estimate, duality expresses the squared norm as the norm of the same rescaled end period. The period estimate returns one factor $\sqrt{\operatorname{norm}}$ itself. Division turns this into a bound on the square root, and only then is the inequality squared. All crude hook, denominator, and period losses are collected in one positive factor $K$ before taking logarithms.

## 5. Complete calculation at the named-input level

### 5.1 Common route and period normalizations

The induction in `Data.gridPeriod_climb` is worth recording because it determines the side on which $c$ occurs. At $j=0$ it chooses $c=1$. If the route to stage $j$ uses $c_j$ and `hasRoute_succ` uses $d_j$, the successor uses $c_{j+1}=d_jc_j$. Costs add, and

$$
2j^2+(4j+2)=2(j+1)^2.
$$

The proof's `div_div` rewrite gives the old period as a multiple of $T/(d_jc_j)$. Hence the selected $c$ is a unit for every twist and has exactly the claimed cost $2m^2$. This argument uses the named square-law and seesaw route input inside `hasRoute_succ`; it does not assert that any unproved sequential square-law scalar is nonzero.

After `gridPeriod_eq_endPeriod` and the route equation, put $\beta=\alpha\beta_{\rm route}$. For an endpoint pair $y=(\operatorname{Bool.rec}\Xi\varphi)$, define $P_\vartheta=\operatorname{endPeriod}\Phi_\vartheta(y)$. Substituting the route equation into $J$ gives the common normalization

$$
I_\vartheta\int\Xi\,\operatorname{liftChainY}_\vartheta(r\varphi)
 =\beta\,P_\vartheta/c_\vartheta.\tag{1}
$$

The same $\Lambda,\Phi,g,\alpha,\beta,N,c$ serve all subsequent $\vartheta,x,v,\varphi,\ell,\sigma$. This is the required common-witness normalization.

### 5.2 Reduction to the short spanning set

Apply `span_isShort_eq_top` with the true endpoint rank and weight, $N_{\rm diff}=D.cycloConductor$, and archimedean bound $G$. Its exact instantiated hypotheses are:

1. The rank is nonempty and every class stabilizer is trivial. The latter follows from `principalLevel_le_chosenLevel piGBar_dvd_gridLevelGen` and `classAut_eq_bot_of_le_chosenLevel`, using the rank bound in `boxes_endWeightData_le`.
2. `P.cycloConductor_mem_different` proves $N_{\rm diff}\in\operatorname{differentIdeal}\mathbb Z(\mathcal O_E)$, with its `NeZero` instance.
3. A common $M$ satisfies
 $$
 |\mathrm{EndIndex}_{\rm true}|\,f
 +\operatorname{boxes}(\kappa_{\rm true},|\mathrm{EndIndex}_{\rm true}|)\le M.
 $$
 The source proves this from `boxes_endWeightData_le` at `CrudeRows.lean:211-213`.
4. With $R_{\rm sb}=6N_{\rm diff}(f|\mathrm{EndIndex}_{\rm true}|)^2$,
 $$
 R_{\rm sb}^{6M}\le G.
 $$
 This is the explicit `shortBasisConst` comparison proved at lines 213-214 by the earlier logarithmic scale bounds.

Thus the algebraic endpoint forms satisfying `IsShort G` span their level space. Apply $e$, then $r$, and use $r.range=\top$. The rewrites `map_span`, `e.image_eq_preimage_symm`, and `map_span_le` at `CrudeRows.lean:210-214` reduce top-spanning to the following assertion for every short algebraic form $\psi$: if $\varphi=e\psi$, then $r\varphi$ lies in the span of $S$.

We will exhibit a nonzero scalar $s$ such that $y=s\,r\varphi$ itself lies in $S$. Since a span is closed under division by the nonzero $s$, this proves the required assertion. The scalar is made explicit in the next two subsections.

### 5.3 The delta identity and finite-place integrality

Let

$$
d=\operatorname{card}(\operatorname{WeylIndex}(D.Y_m,D.columnsY)),
\qquad q=\beta/\beta.
$$

The finite Weyl index type is nonempty, and the level index $I_\vartheta$ is a nonzero natural index cast to $\mathbb C$. Both denominators are therefore genuine. By `Associated`, a unit value $t$ satisfies $t\beta=q$. This choice is made by cases on $\beta=0$: if $\beta\ne0$, then $q=1$ and $t=\beta^{-1}$; if $\beta=0$, then $q=0$ and $t$ may be $1$.

For fixed $\vartheta,x,v,\varphi$, write

$$
\mathcal Q_\vartheta
 =v^{\mathsf T}A\,(D.\iota_\vartheta(r\varphi)).1(x),
$$

with $A$ cast from $\mathbb Z$ to $\mathbb C$. The local `ofAlgForm_toAlgForm` rewrite replaces the lift chain by the algebraic lift. Then `Space.integral_mul_eq_classIntegral` gives

$$
\int\Xi\,\operatorname{liftChainY}_\vartheta(r\varphi)
 =(dI_\vartheta)^{-1}\mathcal Q_\vartheta.
$$

More explicitly, the dual formula identifies the integral first with $(dI_\vartheta)^{-1}$ times a class integral; `classIntegral_eq_classSum` applies using right-level invariance; and `classSum_deltaForm` evaluates it at the selected $x,v$. Its invariance hypothesis is exactly the conjunction established at `CrudeRows.lean:227-228` from `levelSpace_smoothFormRep_apply`, `L`, and the level-fixed algebraic form. Substituting into (1) and cancelling the nonzero $I_\vartheta$ yields

$$
\mathcal Q_\vartheta=d\,\beta\,P_\vartheta/c_\vartheta.\tag{2}
$$

For any integer $\eta$, now insert the scalar used by source line 219:

$$
\begin{aligned}
&v^{\mathsf T}A\left(\frac{c_\vartheta}{c_1}\,(D.\iota_\vartheta)
 \left[\frac{t c_1\eta N}{d}\,r\varphi\right]\right)(x)\\
&\qquad=\frac{c_\vartheta}{c_1}\frac{t c_1\eta N}{d}
 \mathcal Q_\vartheta\\
&\qquad=\eta N(t\beta)P_\vartheta
 =\eta\left(q(NP_\vartheta)\right).\tag{3}
\end{aligned}
$$

This is the complete local `δ` formula. It uses only linearity, (2), $t\beta=q$, and nonvanishing of $d,c_1,c_\vartheta$. In particular, no cancellation by $\beta$ and no unit-modulus assertion for $t,c_1,c_\vartheta$ occurs.

Take $\eta=h$, the positive `hookNumber`, and define the selected vector and nonzero scalar by

$$
y=s\,r\varphi,\qquad s=t c_1hN/d.
$$

Nonvanishing of $s$ follows from the unit values $t,c_1$, `hookNumber_ne_zero`, `n : N ≠ 0`, and positivity of $d$. This is exactly the final nonzero side goal discharged at `CrudeRows.lean:236`.

To prove finite-place integrality, fix $\ell$, an $\ell$-adic embedding, the coprimality hypothesis, an integral adelic point $x$, and a coordinate. Write $Z=(c_\vartheta/c_1)(D.\iotaAtLevel_\vartheta y)$. Equation (3) computes the $A$-dual coordinates of $Z$ as $hqNP_\vartheta$. The matrix relation $CA=hI$ converts this to $h$ times the raw coordinate. Since $h\ne0$ in $\mathbb C$, cancelling $h$ shows that the raw coordinate equals $qNP_\vartheta$. This is the `m.choose_spec` and `mul_left_cancel₀` step at lines 229-232. There is no illegitimate inference from $h z$ integral to $z$ integral: $h$ is cancelled over $\mathbb C$ before the valuation-ring test.

It remains to show $qNP_\vartheta\in embValRing$. Either $q=0$ or $q=1$, so $q\in embValRing$, which is the `div_self_le_one` simplification. For $NP_\vartheta$, apply the common output `B` of `exists_mul_endPeriod_mem_embValRing` with these exact inputs:

- `hΦ ϑ`: $\Phi_\vartheta$ is tidy of order $4m+2m^2$ on the last path;
- `E ϑ x v φ`: the pair is `FixedByEndLevels`;
- the assumed `ℓ.Coprime ϑ.levelNorm`;
- the required end-form gauge bound. In the false coordinate, `weylGauge_deltaForm_le` and finite-order level characters reduce it to the input vector, whose bound comes from shortness. In the true coordinate it is the finite-place half of `IsShort G ψ`.

Products in a valuation ring therefore make $qNP_\vartheta$ integral. `weylGauge_le_one_of_integralAbove` turns the resulting coordinatewise statement at integral adeles into the desired gauge bound on the whole form, exactly the membership condition for `LevelForm.integralForms`. This proves the first condition defining $S$ for $y$.

### 5.4 Dual archimedean period estimate

Fix $\sigma$ and $x$, and let

$$
w_y=\operatorname{weylNormSq}(\sigma\circ(D.\iota_1y).1(x))\ge0.
$$

The fourth output `o` of `exists_dual_pairing_of_isHCParam` supplies a vector $w$ with the same squared norm and, for every test vector $u$,

$$
u^{\mathsf T}A\,(\sigma\circ(D.\iota_1y).1(x))
 =\operatorname{gramForm}(w,u).
$$

Taking $u=w$ and using `PolyRep.coe_weylNormSq` identifies the complex-squared norm with this dual value. Apply $\sigma$ to (3) at $\vartheta=1$, $\eta=h$, and input vector $\sigma^{-1}\circ w$. The trivial-twist ratio $c_1/c_1$ is one. Taking norms therefore gives

$$
w_y\le h\,|q|\,N\,\|\sigma P_1\|.\tag{4}
$$

Use `Data.endPeriod_le` on the same endpoint pair as in (3), with $B_{\rm false}=w_y$ and $B_{\rm true}=G$. Its `FixedByEndLevels` hypothesis is again `E`. The false coordinate of its norm hypothesis follows from `weylNormSq_deltaForm_le`: the character has finite order, the stabilizer is trivial by `classAut_eq_bot_of_le_chosenLevel`, so its squared cardinality is one, and $\sigma\circ(\sigma^{-1}\circ w)=w$ has squared norm $w_y$. The true coordinate is exactly the archimedean half of `IsShort G ψ` under $\sigma$. Consequently,

$$
\|\sigma P_1\|\le E\sqrt{w_y}\sqrt G.\tag{5}
$$

The box bound from `boxes_endWeightData_le` and `hookNumber_le` give $h\le\bar h=(L^L)^3$, where $L=D.b_1D.r^4$. Also $N\le G$ and $|q|\le1$. Substitution in (4), using nonnegativity of every real factor, gives

$$
w_y\le \bar h\,G\,E\sqrt{w_y}\sqrt G
 =K\sqrt{w_y},\qquad K=\bar hEG\sqrt G>0.\tag{6}
$$

This is exactly the sequence `hookNumber_le`, `div_self_le_one`, `s`, and `C` at `CrudeRows.lean:244-245`. No norm cancellation involving $t$ or $c_\vartheta$ is used.

### 5.5 Square-root cancellation and the exact final budget

From (6), `div_le_of_le_mul₀` gives $w_y/\sqrt{w_y}\le K$, with nonnegative denominator and nonnegative $K$. `Real.div_sqrt` rewrites the left side as $\sqrt{w_y}$. Thus $\sqrt{w_y}\le K$, and `Real.sqrt_le_iff` gives

$$
w_y\le K^2.
$$

At $w_y=0$, `Real.div_sqrt` is the identity $0/0=0$ in Lean's field convention, so there is no hidden positive-norm hypothesis. At positive $w_y$ this is ordinary division by $\sqrt{w_y}$.

Finally,

$$
\begin{aligned}
\log K
 &=3L\log L+x^{200}b^2+x^{99}b^2+\tfrac12x^{99}b^2,\\
\log(K^2)
 &=6L\log L+2x^{200}b^2+3x^{99}b^2.
\end{aligned}
$$

The instance-backed `D.le_of_hasLogBound` comparison used at `CrudeRows.lean:246-247`, after `log_mul`, `← exp_half`, and nonzero simplifications, is exactly

$$
6L\log L+2x^{200}b^2+3x^{99}b^2\le x_1^2b^2.
$$

`Real.le_exp_of_log_le` therefore gives $K^2\le\exp(x_1^2b^2)$, completing $w_y\le\exp(x_1^2b^2)$. This is the second condition defining $S$. Together with the nonzero scalar argument in Section 5.2 and $r.range=\top$, it proves `span ℂ S = ⊤`. The first conjunct `D.CostsSquares (2m^2) c` is already the common route output `hc`, so the entire conclusion is established.

## 6. Computed real-number toy examples

**Scalar delta toy, not admissible data.** Take $d=2$, $c_1=3$, $c_\vartheta=5$, $\beta=2$, $t=1/2$, $N=7$, $\eta=4$, and $P=11$. Then $t\beta=1=\beta/\beta$ and (2) says

$$
\mathcal Q_\vartheta=\frac{d\beta P}{c_\vartheta}=\frac{44}{5}.
$$

The left side of (3) is

$$
\frac53\left(\frac{(1/2)\cdot3\cdot4\cdot7}{2}\right)\frac{44}{5}
 =308,
$$

and the right side is $4(7\cdot11)=308$. This checks the locations of $d,c_\vartheta,c_1,t,N,\eta$ without setting the period to zero.

**Square-root toy, not admissible data.** Take $L=2$, $u=x^{99}b^2=2$, and $v=x^{200}b^2=3$. Then $\bar h=(2^2)^3=64$, and the positive coefficient in (6) is

$$
K=64e^{v+u+u/2}=64e^6\approx25819.442783535047.
$$

Choose $w=K^2$. The inequality (6) is saturated:

$$
K\sqrt w=K^2=w\approx666643625.65224.
$$

Moreover,

$$
\log w=2(3L\log L+v+u+u/2)=12\log2+12
 \approx20.317766166719345.
$$

Numerically $e^{22}\approx3584912846.131592$ and $e^{24}\approx26489122129.84347$, so in fact $w<e^{22}<e^{24}$. The independent Lean toy proves the weaker logarithmic bound $\log(K^2)\le24$ using only $\log2\le1$; the decimal value and the stronger comparison with $22$ are Python evaluations, not claimed Lean transcendental computations. This example uses a nonzero norm and is never offered as a nonvacuity proof for the full automorphic theorem.

The computations and assertions are in `crude_numeric.py` and `crude_numeric.json`. The generic scalar identity, zero-safe square-root division, exponent identity, and weaker numerical inequality are in `CrudeRowsChecks.lean`.

## 7. What breaks when a hypothesis is removed

- **Surjectivity or short spanning.** If $r.range\ne\top$, the argument spans only its image. If `span_isShort_eq_top` loses its different, box, numerical-bound, or trivial-stabilizer assumption, there is no supplied short spanning set on which to run the scalar construction. Nontrivial stabilizers also spoil both the free-level evaluation and the factor-one delta norm estimate.
- **The opposite Harish-Chandra parameters.** Without the two `IsHCParam` inputs, `exists_dual_pairing_of_isHCParam` does not supply $A$, the integral-period conversion, $CA=hI$, or the norm-preserving dual vector. Both the delta identity and the norm comparison then fail at their first step.
- **Level invariance or finite-order characters.** `classSum_deltaForm` needs its exact invariance display, and the delta gauge and norm estimates use norm one for finite-order character values. Dropping either condition leaves an uncontrolled class sum and conjugate norm.
- **Coprimality to `levelNorm`.** The common denominator theorem `B` is applied only with `Nat.Coprime ℓ ϑ.levelNorm`. Without it, $NP_\vartheta$ is not certified integral, so the target finite-place statement cannot be extended to those primes by this proof.
- **Nonzero $N$, $d$, or the level index.** If $N=0$, the constructed vector is zero and cannot witness spanning. A zero Weyl dimension or zero level index would invalidate the integral-to-class-sum algebra in Section 5.3. These indices are positive here; they are not informal denominators.
- **Zero or nonunit route scalars.** The ratios use that every $c_\vartheta$ and $c_1$ is a unit supplied by `HasRoute`. If they could be zero, (2) could not be multiplied through and the final spanning scalar need not be invertible. Their moduli need not be one, and none is asserted to be one.
- **Vanishing $h$.** If `hookNumber` could vanish, cancellation after $CA=hI$ would be invalid. Positivity also supplies its use in the nonzero spanning scalar. The bound $h\le(L^L)^3$ requires the actual box inequality.
- **The zero period constant.** The case $\beta=0$ does not break the proof: $q=\beta/\beta=0$, and `Associated β 0` is handled separately. Replacing that case split by $q=1$ would be false. The explicit $q$ factor is therefore essential even though no division by $\beta$ is used as a field cancellation.
- **Tidiness or fixed levels.** `exists_mul_endPeriod_mem_embValRing` and `endPeriod_le` require the exact tidy order and a `FixedByEndLevels` pair. Removing either invalidates their respective outputs; `E` is not decorative.
- **The two norm hypotheses.** If the false delta norm is not bounded by $w_y$, or the true short form is not bounded by $G$ after applying $\sigma$, (5) has no inputs $B_{\rm false},B_{\rm true}$ of the required form. Without a trivial class stabilizer, the false estimate instead has an unremoved squared stabilizer cardinality.
- **The square-root step and scales.** Replacing `Real.div_sqrt` by an assertion that $\sqrt{w_y}$ is nonzero would fail at $w_y=0$. Finally, without the `Data.scale` inequalities behind `D.le_of_hasLogBound`, the accumulated exponent $6L\log L+2x^{200}b^2+3x^{99}b^2$ need not fit under $x_1^2b^2$.

No argument in this entry infers a nonzero `one_square` sequential scalar, and no argument infers unit modulus for the chosen family $c$ or for $t$.

## 8. Remaining deep inputs, precisely delimited

There is no remaining local delta, rescaling, integrality, or square-root gap at the declared dependency level. The following earlier results remain named deep inputs rather than being re-proved in this report. Their quantifier order and outputs actually consumed are stated in Sections 2 and 5.

1. **Grid restriction and period identity.** `Data.exists_isTidy_integral_eq_gridPeriod`, `CrudeRows.lean:23-40`, supplies the surjection $r$, the initial tidy $\Lambda$, and $J$. Its proof depends on `Data.eq_zero_of_orthogonal_gridLevelForms` at `RowsReached.lean:142-162`, `Data.gridLevelForms_eq_map_iotaPlus` at lines 39-56, and `exists_restrict_bordered` in `GridFirstColumns.lean:47-70`.
2. **Square-law and seesaw route.** `Data.hasRoute_succ` and `Data.gridPeriod_climb`, `CrudeRows.lean:52-114`, supply the common unit family and its $2m^2$ cost. The local induction and `T/d` normalization were checked here, but the deep square-law and seesaw period identities inside `hasRoute_succ` were not expanded again.
3. **Common finite-place denominator.** `Data.exists_mul_endPeriod_mem_embValRing`, `CrudeRows.lean:120-151`, supplies $N\ne0$, the bound by $G$, and the coprime-prime integrality statement. Its underlying `endPeriod_mem` is at `GridFirstColumns.lean:138-180`.
4. **Archimedean end-period bound.** `Data.endPeriod_le`, `CrudeRows.lean:156-184`, supplies exactly (5)'s norm output with the two square roots. Its proof of the class-size and chain estimates was not replaced by an external period citation.
5. **Short integral basis.** `span_isShort_eq_top`, `ChainValuation.lean:105-147`, combines the displayed `IsShort` definition with the lattice transference basis `exists_short_basis_stdSpace` at `MassBasic.lean:98-107`, whose output is an integral `GL` matrix with every conjugate entry bounded by `shortBasisConst`, and subsequent estimates. This report verified every instantiated hypothesis but did not reprove that transference theorem.
6. **Integral dual Weyl pairing.** `exists_dual_pairing_of_isHCParam`, `DualWeights.lean:14-40`, supplies all four outputs used above. The representation-theoretic construction of $A,C$ and the isometry remains a named input, with $CA=hI$ and output normalization stated explicitly.
7. **Local algebraic-form calculations.** `Space.integral_mul_eq_classIntegral`, `classSum_deltaForm`, the delta gauge and norm lemmas, and `hookNumber_le` are earlier Lean declarations at the exact locations in Section 2. Their applications and hypotheses are expanded above, but their own longer proofs are outside this residual's scope.

The outline `work/phase7/reports/OUTLINE-V1.5.15.md` was read. Its general discussion of Rallis inner products, one-lift identities, and auxiliary basis completion does not instantiate these compact declarations and was not used as substitute evidence for any item above. The eight-part standard and Phase 6 residual reports were also read as required.

## Validation and attempt record

`attempts.md` records the two failed independent-check repairs and the successful third run. Their exact diagnostics are retained in `CrudeRowsChecks-attempt1.log` and `CrudeRowsChecks-attempt2.log`; the successful run is `CrudeRowsChecks-attempt3.log`. A final warning-cleanup run has empty output in `CrudeRowsChecks-final2.log` and exits zero. `lean-version.log` records installed Lean 4.33.1.

The check file imports only `Mathlib`, is labelled module-independent, and uses only ordinary Lean proofs with no added axioms or incomplete proof terms. It checks only scalar and real algebra. No compact module was compiled. In particular, there was no global compact build: its `README.md:25` asks for Lean 4.35.0 and 24 GB memory, while `free -h` reports approximately 15 GiB total memory here.

No compact source, previous phase record, other member file, or deliverable was edited. No Prove2Me write or authentication import occurred.
