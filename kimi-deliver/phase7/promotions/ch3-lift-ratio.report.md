# `ch3-lift-ratio`: compressed Gram determinants and the lift-volume ratio

**Self-review status: candidate EXPLAINED at the named-prior-input dependency level.** This report expands the pinned local proof at `src/New/Rows/LiftVolumeHeight.lean:26-38,41-127`. It does not claim a compact Lean 4.35 replay or independent referee approval. The read self-review baseline is 17 EXPLAINED, 21 CHECKED, 7 INFERRED; no ledger is edited here.

## 1. Plain statement

The determinant estimates at finite and infinite places combine to bound the height of the ratio between untwisted and twisted lift volumes.

More precisely, for a fit family $\theta$ and a lift index $j$, `Data.heightLe_liftVolume_ratio` (`LiftVolumeHeight.lean:103-127`) proves

$$
\operatorname{HeightLe}\left(dk(\log b\,B_0-\mathsf U)\right)
 \left(\iota\longmapsto\frac{\lambda_j(1)}{\lambda_j(\theta\iota)}\right),
$$

where $d=\dim(\mathrm{rows})$, $\lambda_j(\xi)=\operatorname{normDet}(\mathrm{goodLift}(\xi.pow(j),j))^2$, $B_0=\mathcal B/(mk)$, and $\mathsf U$ is the cost of one direction. The two essential local estimates are

$$
\|\iota_\ell\det C_\iota\|\le e^{d r\beta_\ell},
\qquad
\|\sigma\det C_1\|\le e^{2drB_0}.
$$

The first is instantiated at the twisted lift and the second only at the trivial twist. The common height witness is the nonzero untwisted determinant $\Delta_1$.

## 2. Objects, exact declarations, and roles

All file paths in this section are relative to the pinned `grh-compact` source at commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

### 2.1 Spaces, maps, determinants, and numerical constants

| Object | Exact meaning and declaration | What uses it |
|---|---|---|
| $D$ and its $r,m$ | `Data P`, `src/New/Data/AdmissibleData.lean:22-49`; $r$ and $m$ are fields at lines 24-25. | Supplies all spaces, scales, and bounds. |
| $j$ | `D.LiftIndex = Set.Icc 1 D.m`, `src/New/Seesaw/IndexTypes.lean:228`. | Selects one lift. |
| $k$ | `D.k = D.r + 1 - D.m`, `src/New/Data/AdmissibleData.lean:82`. | Occurs in the final height budget. |
| $B_0$ | `D.B₀ = D.budget / (D.m * D.k)`, `src/New/Selmer/FitTwists.lean:250`; `budget` is at `AdmissibleData.lean:143`. | Normalizes comparison, denominator, and Hecke heights. |
| $\mathsf U$ | `D.dirCost`, `src/New/Data/AdmissibleData.lean:151`. | The direction cost repaid by the ratio. |
| $d$ | `D.rowDim = finrank ℂ D.rows`, `src/New/Trace/GoodIdempotent.lean:118-121`; it equals `finrank ℂ (D.goodForms (D.spaceW j))` by `D.finrank_rows_eq_finrank_goodForms`, `src/New/Trace/GoodFormTransfer.lean:116-118`. | Common exponent in every determinant product. |
| $\vartheta$ and $\theta\iota$ | `D.Twist`, `src/New/Seesaw/IndexTypes.lean:199`; `D.MFoldTwist`, `src/New/Exchange/LValueRatio.lean:27-29`; `PrimePadicIso`, `src/New/Heights/Heights.lean:17`. | $\vartheta$ indexes comparison maps, while $\iota$ indexes the fit family. |
| $\vartheta_\iota$ | $(\theta\iota).powTwist(j)$, `Data.MFoldTwist.powTwist`, `src/New/Exchange/LValueRatio.lean:39-40`; underlying character powers use `Data.TameChar.pow`, lines 22-24. | The actual twist in the $j$-th lift. |
| $\mathcal U_\vartheta$ | `D.goodLift ϑ j`, `src/New/Selmer/FitTwists.lean:237`, the restriction of `D.auxLift` to `D.goodForms`; `D.auxLift` is at line 226. | The map whose range carries the compressed operator. |
| $L_\vartheta$ | $\mathcal U_\vartheta.range$. | The subspace $L$ in both determinant estimates. |
| $\Gamma(\vartheta)$ | `D.heckeValueProd j ϑ`, `src/New/Rows/Separation.lean:63-66`. | Its ratio records the comparison scalar. |
| $\lambda_j(\xi)$ | `D.liftVolume ξ j`, `src/New/Rows/RowVolume.lean:23`, equal to $\nu_{\xi.pow(j)}$, where $\nu_\vartheta=\operatorname{normDet}(\mathcal U_\vartheta)^2$ after coercion to $\mathbb C$. | The numerator and denominator of the target ratio. |
| $\mathfrak h$ | `smallHookNumber j`, `src/New/Rows/ComparisonForms.lean:17`; positivity is `hookNumber_pos` and nonvanishing is `hookNumber_ne_zero`, `src/Lib/GLn/SchurModule/Hook.lean:105-109`. | The scalar in the compressed operator and its determinant. |
| $C$ | `Data.compressedGramOp k L gl`, `src/New/Rows/LiftVolumeHeight.lean:26-27`: $C=kP_Lgl\,gl^*|_L$. | Its determinant is compared at all places. |
| $\Delta_\vartheta$ | $\det C_\vartheta$, where $C_\vartheta$ uses $k=\mathfrak h$, $L=L_\vartheta$, and $gl=gl_\vartheta$; the local name `u` is introduced at `LiftVolumeHeight.lean:112`. | $\Delta_1$ is the common height witness. |
| $\gamma,A,gl$ | `Data.exists_comparison_forms j`, `src/New/Rows/ComparisonForms.lean:200-227`. | $\gamma_\vartheta$ sees the twist, $A$ detects all good forms, and $gl_\vartheta$ is the comparison map. |
| $r$ in the denominator exponent | `Fintype.card D.RowIndex = D.r`, `card_rowIndex`, `src/New/Seesaw/IndexTypes.lean:274`; `RowIndex` is at line 267. | Converts `DenominatorLe` to $dr\beta$. |

`LinearMap.normDet` is the real nonnegative Gram-determinant normalization used by `liftVolume`. In the installed module-independent library its declaration is `Mathlib/Analysis/InnerProductSpace/NormDet.lean:70`, and `normDet_comp` is at line 325. These installed-library locations are not presented as a compact 4.35 replay.

### 2.2 Tables, local norms, tests, and heights

| Object | Exact meaning and declaration | What uses it |
|---|---|---|
| `SmallFormValues j` | Functions on the Weyl indices for the untwisted negative columns, `src/New/Rows/ComparisonForms.lean:21-22`, with the Weyl Gram inner product at lines 24-28. | Coordinates of one table entry. |
| `D.Tables j` | `PiLp 2` tables indexed by `MemberIndex j × D.SmallClasses`, `src/New/Rows/ComparisonForms.lean:32`. | Domain of every $gl_\vartheta$. |
| $\operatorname{weylNormSq}$ | Real squared Weyl Gram norm, `src/Lib/GLn/Branching/BranchingVector.lean:23`; nonnegativity is at line 25 and its complex form is `coe_weylNormSq` at line 54. | Positivity and the common factor $Q$ in the archimedean proof. |
| $N_\sigma(F)$ | `LevelForm.normSqAt σ F`, `src/Lib/Adelic/CuspForms/LevelForms.lean:164`, the class sum of `weylNormSq` after $\sigma$. | The archimedean testing inequalities. |
| `AuxPair.IsTested` | Orthogonality to the stated group-algebra, Hecke-kernel, and subspace intersection for every split place off the level, `src/New/Selmer/FitTwists.lean:39-41`. | Lets projection decrease $N_\sigma$. |
| `DenominatorLe` | The projected Gram determinant bound, universally quantified over the dimension and two families, `src/New/Selmer/FitTwists.lean:50-55`. | The complete $p$-adic estimate. |
| `HeightLe` | A nonzero $H$, real $\alpha$, and $e_\ell$ with archimedean, $p$-adic, and finite-prime-sum bounds, `src/New/Heights/Heights.lean:20-24`. | Output normalization for the final theorem. |
| `D.IsFitFamily` | `src/New/Selmer/FitTwists.lean:256-263`: coprimality, a common finite-prime denominator sum, and the ramified-ratio height field. | Supplies $\beta$, `DenominatorLe`, coprimality, and the inverse-Hecke input. |
| $\beta,g,g'$ | After `O.denominator_le j`, no separate nonnegativity of $\beta_\ell$ is assumed, $g$ says $\sum_{\ell\in T}\beta_\ell\le B_0$ for every finite set of primes, and $(g'\iota).1$ is `DenominatorLe` on $L_{\vartheta_\iota}$ with parameter $\beta_{\ell(\iota)}$. | Gives the common $p$-adic height and its finite sum. |
| $q_\iota$ | $(\Gamma(\vartheta_\iota)/\Gamma(1))^{-1}$. | `heightLe_inv_heckeValueProd_div O j` bounds its height before the $d$-th power. |

### 2.3 Working objects introduced inside the two local norm proofs

For the $p$-adic proof at `LiftVolumeHeight.lean:47-72`, $\delta_c$ comes from weak approximation at each small class. The explicitly supported table $f_a$ and its pairing identity `Y` are at lines 51-59. The functionals are $\ell_a(v)=\langle f_a,gl^*v\rangle$. Auerbach selection returns an index map $c$, basis $z$, coordinate identity $e$, and bounds `hz` at lines 60-63. The two denominator families are $y_a=gl(f_{c_a})$ and $y'_b=gl(gl^*(\mathfrak h z_b))$.

For the archimedean proof at lines 76-101, $\alpha$ is an eigenvalue with nonzero eigenvector $z$, $\zeta=gl^*z$, and

$$
\eta=\operatorname{toLp}\left(\operatorname{star}\circ\sigma^{-1}\circ\operatorname{star}\circ\sigma\circ\zeta\right),\qquad
\bar\sigma=\operatorname{star}\circ\sigma\circ\operatorname{star}.
$$

These are the table and field automorphism at lines 84-95. Also define

$$
Q=\sum_a\operatorname{weylNormSq}(\sigma\circ\zeta_a).
$$

The split place $w$ comes from `frequently_isSplit_notMem_places`, `src/New/Selmer/AptTuples.lean:79-81`. The source names its split proof `hw` and its exclusion from the conjugate-closed level set `t`.

## 3. Why this step is needed

`Data.volume_iota_eq_prod_liftVolume` (`src/New/Rows/RowVolume.lean:37-58`) factors the full row volume into single-lift volumes, but it does not bound the height of the individual untwisted-to-twisted ratios. `heightLe_liftVolume_ratio` supplies exactly those bounds. `Data.heightLe_volume_ratio_sq` (`src/New/Endgame/LongForms.lean:19-32`) takes their finite product, uses $mkB_0=\mathcal B$ and $mk\mathsf U=h_{main}$, and then combines the result with the chain constants. Thus this is the local step that repays the idle directions before the family and integral-form estimates are compared.

Alpöge's opening comment in `LiftVolumeHeight.lean` states this role directly: the rows repay the cost of the idle directions. The comment on `ComparisonForms.lean:194-198` supplies the other key role: the comparison forms see the twist through one scalar made from Hecke values.

## 4. Idea before algebra

A lift volume and a compressed Gram determinant measure the same comparison map in two bases. Their ratio is therefore a scalar power, not an unrelated normalizing constant. The task is to bound that determinant and then identify the scalar ratio.

At an infinite place, bound every eigenvalue rather than estimating the determinant as a matrix entry. An eigenvector turns the eigenvalue into a pairing. The adjoint and a conjugate-twisted table turn that pairing into the same positive table norm on both sides. Two applications of the comparison-size estimate cancel this norm, leaving one exponential per eigenvalue.

At a finite place, use Auerbach duality to choose coordinates that are simultaneously a basis and $p$-adically bounded. In those coordinates the compressed operator's matrix is a projected Gram matrix of two integral tested families. `DenominatorLe` applies to that matrix directly, so there is no loss from changing bases.

Finally, take the untwisted determinant as the common `HeightLe` witness. Only its archimedean bound is needed. At each finite place its product with the twisted-to-untwisted determinant ratio is exactly the twisted determinant. Surjectivity of the common comparison map makes its adjoint determinant nonzero, so this determinant and the hook-number power cancel between the twisted and untwisted volume identities. What remains is the inverse Hecke-value ratio to the common dimension power.

## 5. Complete calculation at the declared dependency level

### 5.1 The adjoint and determinant identity

For finite-dimensional complex inner-product spaces, put $L=\operatorname{range}u$ and

$$
B=gl^*|_L:L\to T,\qquad P_Lgl:B^*,\qquad C=kB^*B.
$$

The adjoint relation $P_Lgl=B^*$ is the `eq_adjoint_iff` rewrite at `LiftVolumeHeight.lean:36-38`: orthogonal projection is self-adjoint on $L$. Since $u$ maps into its own range, $Bu=gl^*u$. Hence

$$
\det C=k^{\dim L}\det(B^*B)
      =k^{\dim L}\operatorname{normDet}(B)^2.
$$

`normDet_comp` and the range lift of $u$ give

$$
\operatorname{normDet}(u)^2\operatorname{normDet}(B)^2
 =\operatorname{normDet}(gl^*u)^2.
$$

After multiplying by the first equation and cancelling no term, this is exactly `det_compressedGramOp`:

$$
\boxed{\operatorname{normDet}(u)^2\det C
 =k^{\dim L}\operatorname{normDet}(gl^*u)^2.}
$$

The proof at lines 35-38 uses `compressedGramOp`, `eq_adjoint_iff`, `normDet_comp`, `adjoint_inner_right`, and `normDet_sq`. The identity also covers degenerate maps because it is proved by multiplicativity, not by dividing by a determinant.

Separately, applying `adjoint` to $u^*gl=\gamma A$ and using `map_smulₛₗ` proves `adjoint_comp_eq_conj_smul` at lines 31-32:

$$
gl^*u=\overline\gamma A^*.
$$

### 5.2 The $p$-adic determinant bound

Fix $\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell$. The hypotheses of `norm_det_compressedGramOp_padic_le` are, in their actual order,

1. for every $z\in L$, $gl^*z=0\Rightarrow z=0$ (`sep`);
2. for every $z\in L$, $gl(gl^*z)$ satisfies `IsTested` for $D.e_0$ and $L^\perp$ (`tst`);
3. for every table $\zeta$ and $p$-adic place $\varphi$ over $\ell$, the stated conjugate-gauge inequalities at all class representatives imply $gl(\zeta)$ is integral at $\varphi$ (`int`);
4. `DenominatorLe` holds on $L$ with parameter $\beta$ (`h`).

Write $n=\dim L$ temporarily, so that its value is not confused with the final common $d$.

#### Weak approximation and the dual coordinate table

For each class $c$, `exists_mul_mem_integralAbove` (`src/Lib/Adelic/CuspForms/ClassReps.lean:20-24`) returns $\delta_c$ such that $V.embFin(\delta_c)c.out$ and its conjugate by $1$ are integral above $\ell$. The second conjunct is the same integrality in this case. The source retains the first as `hγ`.

Let $a=(i,c,q)$ range over a member index, small class, and Weyl coordinate. The explicit `f a` at `LiftVolumeHeight.lean:52-54` is supported at $(i,c)$. Its vector is the conjugate weight-transform of the $q$-column of the integer Fock-pairing matrix of the two `nablaBasis` families. Equivalently, it is the Riesz representative of the coordinate functional appearing on the right of `Y`. The calculation at lines 55-59 gives, with $\rho_{\delta_c}$ denoting `weightRep` at $\delta_c$,

$$
\boxed{\langle f_a,\zeta\rangle
 =\mathfrak h\overline{(\rho_{\delta_c}(\operatorname{star}\zeta_{i,c}))_q}.}
$$

The steps are: `PiLp.inner_apply` and `Fintype.sum_eq_single` isolate the support; `dotProduct_comm` and `conj_gramForm` move conjugation; `gramForm_map_weightRep` moves the representation; and `weylGram_mul_fockPairing` computes the nabla-coordinate pairing. This is the only property of `f` needed below.

Put $\ell_a(v)=\langle f_a,gl^*v\rangle$. If every $\ell_a(v)$ vanishes, $\mathfrak h\ne0$, `Y`, invertibility of the weight representation, star injectivity, and the varying $i,c,q$ imply $gl^*v=0$. Then `sep` gives $v=0$. This is precisely the common-zero proof supplied to Auerbach at lines 60-62.

#### Auerbach selection

`exists_auerbach` (`src/Lib/General/LinearAlgebra/CommonEigenvectors.lean:19-27`) has the following exact quantifier structure. Given a finite basis $b$ of a finite-dimensional $K$-space $U$, forms $\ell_a$ indexed by a compact space $A$, the implication

$$
\forall v,\quad(\forall a,\ell_a(v)=0)\longrightarrow v=0,
$$

a map $\varphi:K\to L$ to a normed field, and continuity of $a\mapsto\varphi(\ell_a(v))$ for every $v$, it returns indices $c_k$, a basis $z$, and

$$
\forall k,\quad z.coord(k)=\ell_{c_k},
\qquad
\forall a,k,\quad\|\varphi(\ell_a(z_k))\|\le1.
$$

Here $K=\mathbb C$, $U=L$, the initial basis is `finBasis`, $A$ is the finite type of triples $(i,c,q)$ with its compact topology, and $\varphi$ is `complexToCp ι.2`. The output is the source's $c,z,e,hz$. The same $z$ is used for the matrix, the integrality test, and the coordinate identification.

#### Integral tested families and the matrix

Define

$$
y_a=gl(f_{c_a}),\qquad y'_b=gl(gl^*(\mathfrak h z_b)).
$$

For the first family, the explicit integer Fock-pairing entries, `hγ`, `weylGauge_embFin` (`ClassReps.lean:29-32`), `weylGauge_le_one_iff` (lines 44-46), and `IsUltrametricDist.norm_intCast_le_one` discharge the gauge premise of `int` at every $\varphi$. For the second family, `Y` turns the required coordinates into $\ell_a(z_b)$ up to the natural scalar $\mathfrak h$. Auerbach's `hz`, multiplicativity of the norm, and $|\iota(\mathfrak h)|\le1$ discharge the same premise. Thus `int` proves all required integrality statements. The original `tst`, applied to $\mathfrak h z_b$, gives exactly the required test for $y'_b$.

Now recall the full output of `DenominatorLe` (`FitTwists.lean:50-55`): for every $n$ with $\dim Z=n$, for every $y,y':\operatorname{Fin}n\to FormV$, integrality of every $y_a$ at every place over $\ell$, and integrality plus `IsTested` of every $y'_b$ at $\iota$ imply

$$
\left\|\iota\det\left(\langle y_a,P_Zy'_b\rangle\right)_{a,b}\right\|
 \le\exp(n(\operatorname{card}r\,\beta)).
$$

Apply it with $Z=L$ and the two families above. Since $z_b\in L$,

$$
P_Ly'_b=\mathfrak h P_Lgl(gl^*z_b)=Cz_b.
$$

Therefore

$$
\langle y_a,P_Ly'_b\rangle
 =\langle gl(f_{c_a}),Cz_b\rangle
 =\langle f_{c_a},gl^*(Cz_b)\rangle
 =\ell_{c_a}(Cz_b).
$$

By Auerbach's coordinate identity, the right side is the $(a,b)$ entry of `toMatrix z z C`. Hence the determinant in `DenominatorLe` is exactly $\det C$, with determinant normalization `← det_toMatrix z`, `toMatrix_apply`, and `← z.coord_apply` at `LiftVolumeHeight.lean:67-68`. Finally `card_rowIndex D` replaces `Fintype.card D.RowIndex` by $D.r$, yielding

$$
\boxed{\|\iota\det C\|\le\exp(n(D.r\,\beta)).}
$$

There is no change-of-basis determinant factor and no division by $\beta$, $\delta_c$, or $\mathfrak h$.

### 5.3 The archimedean determinant bound

Assume `sep` and `tst` as above, $L=L_\vartheta$, and, for every table $\xi$ and automorphism $\tau$,

$$S(\xi,\tau):\qquad
 \mathfrak h N_\tau(gl\xi)
 \le e^\beta\sum_a\operatorname{weylNormSq}(\tau\circ\xi_a).
$$

Let $C$ be the compressed operator and put $n=\dim L$. Over $\mathbb C$, `End.det_eq_prod_roots_charpoly_of_splits`, `charpoly_natDegree`, and `card_roots_eq_natDegree` give

$$
\det C=\prod_{\alpha\in\operatorname{roots}(C.charpoly)}\alpha,
\qquad \#\operatorname{roots}(C.charpoly)=n.
$$

After applying $\sigma$ and `map_multiset_prod`, the desired statement becomes

$$
\prod_\alpha\|\sigma\alpha\|
 \le\prod_\alpha e^\beta=e^{n\beta}.
$$

`Multiset.prod_map_le_pow_card` reduces this to $\|\sigma\alpha\|\le e^\beta$ for every characteristic root $\alpha$ with multiplicity retained. `End.hasEigenvalue_iff_isRoot_charpoly` and `Polynomial.mem_roots'` supply a nonzero eigenvector $z$ with $Cz=\alpha z$.

#### Tested projection

Choose $w$ split and outside $O.places.conjClosure$ using `frequently_isSplit_notMem_places`. The inclusion needed by `AuxPair.normSqAt_starProjection_le` (`FitTwists.lean:96-111`) is

$$
L_\vartheta\le
 \operatorname{range}(O.groupAlgAction(D.e_0))
 \cap\ker O.heckePolyOnForms(w,O.testValue(w)).
$$

It follows from `D.range_goodLift_le` (`RowVolume.lean:75-82`): `D.range_tupleIdem_le` gives the group-algebra inclusion, while `D.lifts_auxLift` (`CharacterLiftNorm.lean:137-143`) and `AuxPair.heckePolyOnForms_testValue_eq_zero` (`GridModuli.lean:24-29`) give the Hecke-kernel inclusion. The central-projection input is `D.isCentralProj_e₀` (`GoodIdempotent.lean:166`).

The named projection result says that under this central-projection and range inclusion, if $y$ is `IsTested` for $D.e_0$ and $L^\perp$, then

$$
N_\sigma(P_Ly)\le N_\sigma(y).
$$

Here `tst z` supplies the test for $y=gl\zeta=gl(gl^*z)$. No test is invented for the conjugate-twisted table.

#### Two size estimates and cancellation

Define $\eta,\bar\sigma,Q$ as in Part 2. By direct expansion of the table inner product and `coe_weylNormSq`, exactly the simplification at `LiftVolumeHeight.lean:88-89`,

$$
Q=\sigma\langle gl\eta,z\rangle
  =\sum_a\operatorname{weylNormSq}(\sigma\circ\zeta_a).
$$

Also $\bar\sigma\circ\eta_a=\sigma\circ\zeta_a$ for every $a$, because the two conjugations and the two inverse automorphisms cancel.

If $\zeta=0$, `sep` gives $z=0$, contrary to the eigenvector hypothesis. Thus some $\zeta_a\ne0$. Positivity of `weylGram_posDef.re_dotProduct_pos` and `Finset.sum_pos'` give $Q>0$. This is the positivity proof at lines 96-101, not an assumption that $\operatorname{star}\sigma\zeta$ has unit modulus.

Using $Cz=\alpha z$ on one side and $Cz=\mathfrak h P_Lgl\zeta$ on the other gives

$$
\|\sigma\alpha\|Q
 =\mathfrak h\,\|\sigma\langle gl\eta,P_Lgl\zeta\rangle\|.
$$

The natural scalar satisfies $\|\sigma\mathfrak h\|=\mathfrak h$. `LevelForm.norm_map_inner_le` (`LevelForms.lean:168-173`) followed by the tested projection estimate gives

$$
\begin{aligned}
\|\sigma\alpha\|Q
&\le \mathfrak h\,N_\sigma(P_Lgl\zeta)^{1/2}
                    N_{\bar\sigma}(gl\eta)^{1/2}\\
&\le \mathfrak h\,N_\sigma(gl\zeta)^{1/2}
                    N_{\bar\sigma}(gl\eta)^{1/2}.
\end{aligned}
$$

Apply $S$ twice, once to $(\zeta,\sigma)$ and once to $(\eta,\bar\sigma)$:

$$
\mathfrak h N_\sigma(gl\zeta)\le e^\beta Q,
\qquad
\mathfrak h N_{\bar\sigma}(gl\eta)\le e^\beta Q.
$$

The second right side is the same $Q$ by $\bar\sigma\circ\eta_a=\sigma\circ\zeta_a$. Since all factors are nonnegative, taking the product of these two inequalities and square roots yields

$$
\|\sigma\alpha\|Q
 \le\sqrt{(e^\beta Q)(e^\beta Q)}=e^\beta Q.
$$

Division by the proved positive $Q$ gives $\|\sigma\alpha\|\le e^\beta$. The root product therefore gives

$$
\boxed{\|\sigma\det C\|\le\exp(n\beta).}
$$

This is the full calculation at `LiftVolumeHeight.lean:79-101`, including both uses of $S$, the correct projection, and the denominator justification.

### 5.4 Comparison forms, common dimensions, and nonvanishing

`exists_comparison_forms j` returns $\gamma,A,gl$ with the following outputs, in this quantifier order (`ComparisonForms.lean:200-206`):

1. for every $\vartheta$, $\gamma_\vartheta\ne0$ and
   $\|\gamma_\vartheta/\gamma_1\|^2=\Gamma(\vartheta)/\Gamma(1)$;
2. for every $\vartheta$, $\mathcal U_\vartheta^*gl_\vartheta=\gamma_\vartheta A$;
3. $A$ is surjective;
4. for every $\vartheta$ and $y$, $gl_\vartheta(A^*y)$ satisfies the stated `IsTested` predicate on $L_\vartheta^\perp$;
5. for every $\vartheta,\zeta,\ell$ with `Fact ℓ.Prime` and every $\varphi$ over $\ell$, coprimality of $\ell$ and $\vartheta.levelNorm$ plus the conjugate gauges implies integrality of $gl_\vartheta(\zeta)$;
6. for every $\zeta$ and $\sigma$, the size hypothesis $S$ holds for $gl_1$ with $\beta=2rB_0$.

`D.auxLift_injective` (`CharacterLiftNorm.lean:147-148`) makes every $\mathcal U_\vartheta$ injective on the good-form subtype. Thus `finrank_range_of_inj`, followed by `D.finrank_rows_eq_finrank_goodForms j`, gives one common natural number

$$
d=\dim L_\vartheta=\dim(D.goodForms(D.spaceW(j)))=D.rowDim.
$$

The adjoint identity in Section 5.1 and `gl_\vartheta^*\mathcal U_\vartheta=\overline{\gamma_\vartheta}A^*$ now specialize to

$$
\boxed{\nu_\vartheta\Delta_\vartheta
 =\mathfrak h^d|\gamma_\vartheta|^{2d}\operatorname{normDet}(A^*)^2.}
$$

The scalar exponent is exactly $d$ because $A^*$ has domain the $d$-dimensional good-form space. The same $A^*$ and the same $\mathfrak h^d$ occur for every $\vartheta$.

Surjectivity of $A$ gives $\operatorname{range}A=\top$, so

$$
\ker A^*=(\operatorname{range}A)^\perp=\bot.
$$

`normDet_eq_zero_iff_ker_ne_bot` therefore gives $\operatorname{normDet}(A^*)\ne0$. Together with $\gamma_\vartheta\ne0$ and $\mathfrak h\ne0$, the boxed identity proves $\Delta_\vartheta\ne0$. This is the source's `T ϑ`, obtained by `right_ne_zero_of_mul` at lines 113-115. It does not use $|\gamma_\vartheta|=1$.

If $gl_\vartheta^*z=0$, then $C_\vartheta z=0$. Since $\Delta_\vartheta\ne0$, `equivOfDetNeZero` makes $C_\vartheta$ an equivalence, hence $z=0$. This proves `sep`. The original test for $gl_\vartheta(A^*y)$ and the adjoint identity, together with closure of the tested orthogonal subspace under scalar multiplication, prove the modified `tst` required by both norm lemmas at line 109-110.

For the numerator of the target, `liftVolume` and the rewrite `TameChar.pow 1 j = 1` identify $\lambda_j(1)$ with $\nu_1$. For the denominator, the definition of `powTwist` identifies $\lambda_j(\theta\iota)$ with $\nu_{\vartheta_\iota}$.

### 5.5 The exact common `HeightLe` witness

Put

$$
w_\iota=\frac{\Delta_{\vartheta_\iota}}{\Delta_1},
\qquad
q_\iota=\left(\frac{\Gamma(\vartheta_\iota)}{\Gamma(1)}\right)^{-1}.
$$

The direct proof of `HeightLe` for $w$ uses the following explicit data, not merely existential bounds:

- $H_w=\Delta_1$, which is nonzero by Section 5.4;
- $\alpha_w=d(2rB_0)$;
- $e_w(\ell)=d(r\beta_\ell)$.

For every automorphism $\sigma$, `norm_det_compressedGramOp_arch_le`, with $gl_1$, $L_1$, `sep 1`, `tst 1`, and $S$ at $\beta=2rB_0$, proves

$$
\|\sigma H_w\|\le e^{d(2rB_0)}.
$$

For each $\iota$, the $p$-adic lemma with $(g'\iota).1$ and the comparison integrality at $\vartheta_\iota$ proves

$$
\|\iota_\ell(\Delta_1w_\iota)\|
 =\|\iota_\ell\Delta_{\vartheta_\iota}\|
 \le e^{d(r\beta_\ell)}.
$$

The equality before the estimate is `mul_div_cancel₀` using $\Delta_1\ne0$. The coprimality needed by comparison integrality is `O.coprime ι`. For every finite set $T$ of primes, the fit-family field $g$ gives

$$
\alpha_w+\sum_{\ell\in T}e_w(\ell)
 \le2drB_0+drB_0=3drB_0.
$$

Thus $HeightLe(3drB_0,w)$ after weakening the constant, or syntactically the source's equivalent sum $d(2rB_0)+d(rB_0)$.

`heightLe_inv_heckeValueProd_div` (`HeckeValueHeight.lean:223-225`) gives

$$
HeightLe(c_H,q),\qquad
c_H=10mx^{999}+k(6B_0-\mathsf U).
$$

`HeightLe.pow` (`Heights.lean:59-61`) gives $HeightLe(dc_H,q^d)$. `HeightLe.mul` (lines 47-51) then gives

$$
HeightLe(3drB_0+dc_H,wq^d).
$$

If the prior witness for $q$ is $(K,\alpha_H,e_H)$, powering supplies $(K^d,d\alpha_H,de_H)$, and multiplication supplies the common final data

$$
(\Delta_1K^d,\ d(2rB_0)+d\alpha_H,\ \ell\mapsto dr\beta_\ell+de_H(\ell)).
$$

This makes the common witnesses and output normalization explicit.

The source's `D.le_of_hasLogBound` proves the exact scale comparison

$$
3rB_0+10mx^{999}+6kB_0\le k\log b\,B_0.
$$

Multiplying by $d\ge0$ and subtracting the common $dk\mathsf U$ gives

$$
3drB_0+d(10mx^{999}+k(6B_0-\mathsf U))
 \le dk(\log b\,B_0-\mathsf U),
$$

which is the second argument to `IsFitFamily.heightLe_of_eq_zpow_mul`.

### 5.6 Cancellation to the lift-volume ratio

First note the nonvanishing of the Hecke factors. Output 1 of `exists_comparison_forms` at $\vartheta=1$, together with $\gamma_1\ne0$, gives $1=\Gamma(1)/\Gamma(1)$, hence $\Gamma(1)\ne0$. Its instance at $\vartheta_\iota$ then has nonzero left side, which also forces $\Gamma(\vartheta_\iota)\ne0$.

Now fix $\iota$ and assume that the target ratio $\nu_1/\nu_{\vartheta_\iota}$ is nonzero. `div_ne_zero_iff` supplies $\nu_1\ne0$ and $\nu_{\vartheta_\iota}\ne0$. The other available nonvanishing facts are $\Delta_1\ne0$, $\Delta_{\vartheta_\iota}\ne0$, $\gamma_1\ne0$, $\mathfrak h\ne0$, and $\operatorname{normDet}(A^*)\ne0$. Under these proved denominator conditions, divide the two determinant identities from Section 5.4 for $\vartheta=\vartheta_\iota$ and $\vartheta=1$. The comparison-scalar identity gives

$$
\frac{\nu_{\vartheta_\iota}\Delta_{\vartheta_\iota}}
      {\nu_1\Delta_1}
 =\left(\frac{|\gamma_{\vartheta_\iota}|^2}{|\gamma_1|^2}\right)^d
 =\left(\frac{\Gamma(\vartheta_\iota)}{\Gamma(1)}\right)^d.
$$

Consequently, in this nonzero-target branch,

$$
\boxed{\frac{\nu_1}{\nu_{\vartheta_\iota}}
 =\frac{\Delta_{\vartheta_\iota}}{\Delta_1}
   \left(\frac{\Gamma(\vartheta_\iota)}{\Gamma(1)}\right)^{-d}
 =w_\iota q_\iota^d.}
$$

No modulus assertion for arbitrary complex numbers is used in these cancellations. The right side equals $(\theta\iota).levelNorm^0(w_\iota q_\iota^d)$, so `IsFitFamily.heightLe_of_eq_zpow_mul` (`TriangleLevelExponent.lean:151-157`) applies with exponent $0$. If the target ratio is zero, its norm comparison is immediate and none of the preceding divisions is needed. If it is nonzero, the boxed identity supplies the required equality. The coprimality field of $O$ makes the $p$-adic norm of the natural level norm equal to one, which is the only unit-norm fact used here. The resulting family is exactly $\lambda_j(1)/\lambda_j(\theta\iota)$ with height at most $dk(\log b\,B_0-\mathsf U)$.

## 6. Computed real-number toy example

**Toy only.** The following one-dimensional complex model checks the determinant and witness normalizations. It is not an admissible `Data` record, not a fit family, and not a nonvacuity proof for the arithmetic theorem.

Take $\mathfrak h=2$, $A=A^*=1$, $\gamma_1=2$, and $\gamma_\vartheta=4$. On $\mathbb C$, define

$$
\mathcal U_1(x)=4x,\qquad
\mathcal U_\vartheta(x)=4\sqrt2\,x,\qquad
 gl_1(x)=x/2,\qquad
 gl_\vartheta(x)=x/\sqrt2.
$$

Then $\mathcal U_1^*gl_1=2A$ and $\mathcal U_\vartheta^*gl_\vartheta=4A$, as required. Since $L=\mathbb C$ in this model,

$$
\Delta_1=2(1/2)^2=1/2,\qquad
\Delta_\vartheta=2(1/\sqrt2)^2=1,
$$

and

$$
\nu_1=4^2=16,\qquad \nu_\vartheta=(4\sqrt2)^2=32.
$$

The two determinant identities are the computed real equations

$$
16(1/2)=8=2\cdot2^2,
\qquad
32\cdot1=32=2\cdot4^2.
$$

The Hecke-ratio shadow is $\Gamma(\vartheta)/\Gamma(1)=|\!4/2\!|^2=4$. Therefore

$$
\frac{\nu_1}{\nu_\vartheta}=\frac{16}{32}=\frac12,
\qquad
\frac{\Delta_\vartheta}{\Delta_1}
 \left(\frac{\Gamma(\vartheta)}{\Gamma(1)}\right)^{-1}
 =2\cdot\frac14=\frac12.
$$

For a separate toy budget, take $d=1$, $r=10$, $m=1$, $k=r+1-m=10$, $B_0=1$, $x^{999}=1/10$, $\log b=12$, and $\mathsf U=2$. Let $\beta_2=1$ and $\beta_\ell=0$ for every other prime. Every finite prime sum is at most $B_0=1$. The archimedean witness constant is $d(2rB_0)=20$, and the only nonzero finite-prime contribution is $dr\beta_2=10$, so the determinant-ratio height is at most $30$. Numerically,

$$
|\Delta_1|=\frac12\le e^{20}\approx485165195.4097903,
\qquad
|\Delta_\vartheta|=1\le e^{10}\approx22026.465794806718.
$$

At $\ell=2$ in the rational toy, $|1/2|_2=2$ and $|\Delta_\vartheta/\Delta_1|_2=|2|_2=1/2$, so the product with $H_w=\Delta_1$ has norm $1$, illustrating the common-witness cancellation rather than a bound for $w$ alone.

The prior Hecke-height toy value is

$$
c_H=10(1)(1/10)+10(6-2)=1+40=41.
$$

Combining the two heights gives $30+41=71$, whereas the target is

$$
dk(\log b\,B_0-\mathsf U)=1\cdot10(12-2)=100.
$$

The underlying scale comparison is also direct:

$$
3rB_0+10mx^{999}+6kB_0=30+1+60=91
 \le120=k\log b\,B_0.
$$

`toy_check.py` computes these values and checks every displayed assertion; its output is in `toy-check.json`. The independently compiled arithmetic shadows are in `Checks.lean`. These computations illustrate constants only and are never used to infer the existence of the arithmetic inputs.

## 7. What breaks when a hypothesis is removed

- **Remove `sep`.** A nonzero common kernel vector defeats Auerbach's common-zero premise. In the archimedean argument $\zeta=gl^*z$ can vanish with $z\ne0$, making $Q=0$ and destroying the cancellation. The final `sep` itself comes from $\Delta_\vartheta\ne0$, so a zero compressed determinant also breaks this route.
- **Remove `tst`.** `normSqAt_starProjection_le` no longer applies to $gl\zeta$, and the second family in `DenominatorLe` lacks its required test. The Cauchy estimate then leaves an uncontrolled projection norm.
- **Remove `int` or weak approximation.** The denominator matrix need not be the Gram matrix of integral families. Auerbach's scalar bounds alone do not prove integrality of either comparison family.
- **Remove `DenominatorLe`.** There is no $p$-adic determinant estimate. Removing the common finite-prime sum $g$ still leaves local estimates but not a `HeightLe` bound, since $\sum_\ell dr\beta_\ell$ can be unbounded.
- **Remove $S$.** The two bounds $\mathfrak h N(gl\zeta)\le e^\beta Q$ and $\mathfrak h N(gl\eta)\le e^\beta Q$ disappear, so the archimedean eigenvalue estimate has no terminal inequality. If an estimate were known only for a non-trivial twist, it would not replace the required untwisted witness bound for $\Delta_1$.
- **Remove $L=\operatorname{range}\mathcal U_\vartheta$.** The lift-range inclusion into the group-algebra image and Hecke kernel is unavailable, so the tested projection step fails. The determinant identity also would no longer have the lift-volume factor.
- **Remove lift injectivity or the good-form dimension equality.** The exponents $\dim L_\vartheta$ need not have the common value $d$, and $\mathfrak h^{\dim L_\vartheta}$ and the Hecke power cannot be cancelled as above.
- **Remove surjectivity of $A$.** $A^*$ may have nonzero kernel and zero `normDet`. For example, the zero map is not surjective onto $\mathbb C$, and $\operatorname{normDet}(A^*)=0$. The determinant identities then give no nonvanishing of $\Delta_\vartheta$ or $\Delta_1$.
- **Remove $\gamma_\vartheta\ne0$ or $\mathfrak h\ne0$.** The right side of the determinant identity can vanish, preventing `T ϑ` and making $\Delta_1$ an invalid `HeightLe` witness. No replacement nonzero `one_square` sequential scalar is assumed anywhere in this proof.
- **Remove a split place $w$ off the level.** The Hecke-polynomial kernel inclusion used by the projection lemma cannot be instantiated at the required test value.
- **Remove coprimality.** Comparison integrality at the twists loses its input, and `heightLe_of_eq_zpow_mul` cannot treat every natural power of the twist level norm as $p$-adic norm one.
- **Remove the prior inverse-Hecke height bound.** The determinant ratio $w$ is still bounded, but its product with $q^d$ has no supplied height bound, so the direction cost $\mathsf U$ is not repaid.
- **Remove the scale inequality.** The accumulated constant need not fit the target. Keeping every other toy value fixed but changing $\log b$ from $12$ to $8$ gives the same left scale $91>80=k\log b\,B_0$, and the combined height $71$ exceeds the target $10(8-2)=60$.
- **Remove the nonzero-target branch.** The final field identity uses actual lift-volume denominators only when the target is nonzero. The height comparison still handles the zero branch separately. Interpreting that branch as proving that all complex scalars are nonzero or have modulus one would be invalid.

## 8. Remaining deep inputs and verification limits

At the declared dependency level, Sections 5.1 through 5.6 close the local deductions in `LiftVolumeHeight.lean`. The following inputs remain named, with their exact scope; none is replaced by the external outline.

1. **`Data.exists_comparison_forms`, `ComparisonForms.lean:200-227`.** Its complete six-part output is reproduced in Section 5.4. Its underlying Rallis pairing, separation, and norm results are not reproved here. In particular, the local declarations `inner_adjoint_comparisonForm` (`ComparisonForms.lean:81-111`), `comparisonForm_mem_integralForms` (lines 116-126), `normSqAt_comparisonForm_le` (lines 131-163), `tableTheta_adjoint_eq_zero` (lines 170-192), and `Data.eq_zero_of_integral_fNatural_tableTheta` (`src/New/Rows/Separation.lean:199-236`) remain the deeper comparison and detection inputs. Rubinstein outline v1.5.15 items 14(c) and 14(d) discuss related background but do not establish these compact declarations.
2. **`Data.heightLe_inv_heckeValueProd_div`, `HeckeValueHeight.lean:223-237`.** For every fit family $\theta$ and lift index $j$, its output is exactly $HeightLe(c_H,q)$ with $c_H=10mx^{999}+k(6B_0-\mathsf U)$ and $q_\iota=(\Gamma(\vartheta_\iota)/\Gamma(1))^{-1}$. Its per-pair precursor is `heightLe_inv_ratio` at lines 154-216. No summary of those proofs is used as a closure of this residual.
3. **The fit-family denominator hypothesis, `FitTwists.lean:256-263`.** `O.denominator_le j` is assumed, not proved. It supplies one $\beta$ with finite prime sums at most $B_0$, and for every $\iota$ a `DenominatorLe` on the twisted good-lift range and on the associated rank-one lines. Only the first conjunct $(g'\iota).1$ is used in the compressed determinant estimate. The separate construction in `FitTwistsExist.lean` is not conflated with this local deduction.
4. **Auerbach and tested-projection inputs.** `exists_auerbach` (`CommonEigenvectors.lean:19-35`) is used with its full common-zero and continuity assumptions and exact coordinate output. `AuxPair.normSqAt_starProjection_le` (`FitTwists.lean:96-111`) is used only after proving its central-projection, range, place, and test assumptions. `frequently_isSplit_notMem_places` (`AptTuples.lean:79-81`) supplies the place. These are explicit earlier declarations, not a citation to unspecified standard theory.
5. **Lift and scale inputs.** Injectivity is `D.auxLift_injective` (`CharacterLiftNorm.lean:147-148`), the dimension is `D.finrank_rows_eq_finrank_goodForms` (`GoodFormTransfer.lean:116-118`), and the last absorption is the displayed instance of `D.le_of_hasLogBound` in Section 5.5. The scale theorem's general monomial mechanism is not replayed here, but the exact inequality consumed is stated.
6. **Verification boundary.** `lean Checks.lean` succeeded under installed Lean 4.33.1 and is labelled module-independent. It imports no compact module and is not a compact 4.35 replay. `python3 toy_check.py` also succeeded. `attempts.md`, `checks-lean.log`, and `toy-check.json` retain the outcomes. No global compact build was attempted; the documented expected 24 GB exceeds the roughly 15 GiB available here. No failed mathematical repair attempt was needed.

The local explanation is therefore complete only with the six named dependency classes above. It is a source cold self-review of the pinned proof, not independent referee approval and not a promotion of any other residual.
