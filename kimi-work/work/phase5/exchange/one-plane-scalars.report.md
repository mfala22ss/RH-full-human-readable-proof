# One-plane descent B: determinant vectors, scalar package, and induction

## 1. Scope and component

This report resolves **m4**, the determinant-vector `SurjOn`, the scalar package, and the induction in `src/New/Exchange/EqualRankValue.lean:54-87` of the pinned compact project. The statement being proved is at lines 44-48; line 49 starts strong induction; lines 50-53 isolate the one-plane base case; lines 54-82 prove that case; lines 83-87 prove the composite case. I also used `DeterminantVectors.lean:27-144`, whose lemma is applied at `EqualRankValue.lean:57`.

All paths below are relative to `.scratch/grh-lean/grh-compact/src`. I verified commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The constant-term formula itself, `exists_constant_term_thetaLarge`, is used with its exact conclusion and hypotheses; its internal analytic proof is the separate m3 assignment, not silently reproved here.

## 2. Corrected plain statement

### 2.1 Notation and quantifier order

Let $W,W'$ have ranks $N,N'$ and signs $s,s'$, let $V,V'$ have ranks $R,R'$ and signs $t,t'$, and let $U$ have rank $B$ and signs $u$. Let $A:W'\to W$ be a base-adapted splitting with $P=|p|$ hyperbolic planes, $P\geq1$. The equivalences are
$$\sigma:b\oplus r\simeq n,\qquad \sigma':b\oplus r'\simeq n'.$$
Hence
$$B+R=N,\qquad B+R'=N',\qquad N'=N+2P. \tag{2.1}$$
The remaining hypotheses are
$$\operatorname{negCount}t'=P+\operatorname{negCount}t,\qquad 2\mid N.$$
In particular $R'=R+2P$. These are the cardinal identities obtained at `EqualRankValue.lean:50`, not extra analytic assumptions.

Write $\Lambda_{\mathfrak c}(e)=\texttt{lValueProdInt}\ \mathfrak c\ e$. `StdExchange W V U μ σ x y ℓ`, expanded from `LowRankIdentity.lean:96-99`, says that $x,y$ are rapid and that there is one **real** $D$, uniform in $\mathfrak c$, such that for every $\mathfrak c$ there is $c_{\mathfrak c}:\mathbb C$ satisfying
$$D\|c_{\mathfrak c}\|^2=\Lambda_{\mathfrak c}(R-N/2)\ell(\mathfrak c) \tag{2.2}$$
and, for every integral $s_0$,
$$\Theta^{W,V}_{\mathfrak c}(x,s_0)=c_{\mathfrak c}\,S^{W,U}_{\mathfrak c}(y,s_0). \tag{2.3}$$
Here $\Theta=\texttt{thetaLarge}$ has both twists $\operatorname{rankTwist}(\nu^{-1},n)$ (`ThetaIntegralLaws.lean:47-50`), while $S=\texttt{thetaSmall}$ has twists $\operatorname{rankTwist}(\nu,n)$ and $\upsilon^B$, transposes the finite column datum, and reads it at $\mathfrak c.\texttt{readsAt}.\texttt{star}$ (`ExchangeDifference.lean:14-18`). Equality (2.3) is an equality of functions in the group variable $g$.

The theorem at `EqualRankValue.lean:44-48` asserts that there is a function $f$ on real Fock data such that:

1. for **all** $x,y$, top exchange for $(W',V',U,\sigma',x,y,\ell)$ implies exchange for $(W,V,U,\sigma,f(x),\operatorname{realSlice}(A,U,0,y),\ell)$, with the **same** $\ell$ and $\mu$;
2. after assuming, in the source's order,
 $$N=2(k+\operatorname{negCount}s),\qquad N'=2(k+\operatorname{negCount}s'),\qquad \mu(w)=k+j(w),$$
 one has
 $$(\operatorname{detVectors}\ k\ j).\operatorname{SurjOn}f(\operatorname{detVectors}\ k\ j). \tag{2.4}$$

`SurjOn` means exactly inclusion of the target in the image (`Set.Operations`, definition `SurjOn`): for every lower determinant vector $v$ there is an upper determinant vector $w$ with $f(w)=v$. It does **not** assert injectivity, that $f$ is linear, or a separate `MapsTo` conclusion outside this image property.

### 2.2 Determinant vectors and the two integrals

For $F:n\times r$ over the adeles, let $M_w(F,u)$ be `posCoordMatrix s t F u w` (`DeterminantVectors.lean:27-28`): form the matrix of the positive holomorphic coordinates of $u$, multiply by $F$, and evaluate at the real place $w$. Write $\Delta_\sigma(M)$ for the principal minor on $\{i:t_i=\sigma\}$. Then `detVectorFn` is exactly (`DeterminantVectors.lean:30-33`)
$$\mathfrak D_{s,t,k,j}(c,F)(u)=c\,e^{-\langle u,u\rangle/2}\,
\overline{\prod_w\Delta_{+}(M_w)^{j_w}\Delta_{-}(M_w)^{j_w+2k}}. \tag{2.5}$$
`detVectors k j` consists of rapid vectors having this form for some $c,F$ (`DeterminantVectors.lean:39-42`). Polynomial vectors have finite weighted moments (`MixedFockModel.lean:39-53`), and $e^{-\langle u,u\rangle/2}$ is the source's `realVac` (`HuaIntegral.lean:29-30`).

Two unrelated measures occur in the proof and must not be conflated:

* The map $f$ is a **cone integral** against `Measure.haar.prod Measure.haar` on the maximal compact/unit-cone product appearing in `coneIntegrand` (`EquivariantCoefficients.lean:27-40`). Its character/modulus factor is
 $$\prod_w(\lambda_w/|\lambda_w|)^{2\mu_w}\;|\lambda|^{2\zeta},$$
 followed by `lineTermReal` of the real Weil translate. Here `lineTermReal` is the mixed-model slice fixed by `tsum_lineTerm` (`ThetaIntegralLaws.lean:21-28`).
* The scalar descent uses integration over `radicalMeasure`, the product of the **invariant probability measures** on the two rational-matrix quotients (`ConstantTerm.lean:18-25`). The ordinary theta integrals retain their existing `quotMeasure`; no new quotient-measure normalization is introduced at lines 54-82.

### 2.3 Nonvanishing: exactly what is and is not asserted

In the one-plane case, the constant-term package supplies $\gamma\ne0$, `vacuumFactor` is a unit by definition (`FourierCoefficient.lean:26-28`), and `thetaLarge_move` supplies $a$ with $\|a\|=1$. These are the factors that make the displayed divisions legitimate. `StdExchange` itself does not assume $c\ne0$. Consequently the descended coefficient constructed below is nonzero **if** the old $c$ is nonzero, and its nonzero multiplicative factor is $a\omega/\gamma$, but descent alone gives no unconditional $c\ne0$. This has no bearing on the possibly zero sequential scalar in `one_square`, and neither scalar should be identified with it.

## 3. Full derivation

### 3.1 Reduction to a single plane

Strong induction is on $P=|p|$ (`EqualRankValue.lean:49`). Nonemptiness rules out $P=0$. If $P=1$, lines 52-53 perform two constructions:

1. Reindex the isotropic line by $Unit\simeq p$, replacing $A$ by an adapted $A:W'\to W$ with parameter `Unit`. Only $A.k$ is reindexed; $A.i$ is unchanged. This is `exists_isBaseAdapted_reindex` (`SingularForms.lean:33-36`). The equality called `hk` below is precisely this frame comparison.
2. From $R'=R+2$ and $\operatorname{negCount}t'=1+\operatorname{negCount}t$, choose a space $V_1$ of the same rank/sign type as $V'$ and a base-adapted $X:V_1\to V$ with one plane (`exists_isBaseAdapted`, `EqualRankValue.lean:21-29`). In general $V_1$ is not definitionally $V'$; this is why `thetaLarge_move` is needed at line 58.

Lines 52-53 use only these rank/sign calculations. `slice_zero_congr` (`EqualRankValue.lean:31-33`) later identifies the zero slice before and after the reindexing because the isotropic frame differs only by that reindexing and the embedded base is identical.

### 3.2 The one-plane map and the packages it uses

Apply `exists_constant_term_thetaLarge A X σ' σ hn μ` (`LargeSideConstantTerm.lean:63-68`). It returns, uniformly in the character, a Boolean model parameter $\beta$, a cone parameter $\zeta\geq1$, and a real constant $C$; then for every $\mathfrak c$ it chooses $\gamma_{\mathfrak c}\ne0$ such that, with $e=R-N/2$,
$$\|\gamma_{\mathfrak c}\|^2\Lambda_{\mathfrak c}(e)=C\Lambda_{\mathfrak c}(e+1) \tag{3.1}$$
The source proves $\Lambda_{\mathfrak c}(d)>0$ for every integer $d$ (`lValueProdInt_pos`, `LargeSideConstantTerm.lean:31-33`), so (3.1) and $\gamma_{\mathfrak c}\ne0$ also imply $C>0$. This positivity is uniform in $\mathfrak c$, although the scalar calculations below do not need to assume positivity of $D$ or $\ell$.
and, for every rapid $v'$, integral $s_0$, and $u,g$ with $u=1$ or $R=N$,
$$\begin{aligned}
&\int_q\Theta^{W',V_1}_{\mathfrak c}\bigl(v',s_0\mathcal N.I'\bigr)
   (\operatorname{lineRadical}(A,q)A.\operatorname{levi}(u,g))\,dq\\
&\qquad=\gamma_{\mathfrak c}\,
 \Theta^{W,V}_{\mathfrak c}\bigl(\mathcal C(v'),s_0\bigr)(g).
\end{aligned}\tag{3.2}$$
Here $\mathcal N=(\texttt{adaptedFrame}\ \mathfrak c.\texttt{readsAt}\ A)$, $\mathcal N.I'$ is integral by `IntegralFrame.blocks_spec` (`ShearInvariance.lean:147-150`), and
$$\mathcal C_{\beta,\zeta}(v)=\int_p\texttt{coneIntegrand}\ A\ X\ \mu\ \beta\ \zeta\ v\ p\;d(\mathrm{haar}\times\mathrm{haar}). \tag{3.3}$$
The theorem's map is $f=\mathcal C_{\beta,\zeta}$ (`EqualRankValue.lean:54-57`). Since $\zeta\geq1$, `integrable_coneIntegrand` gives Bochner integrability, rapidity of $\mathcal C(v)$ for rapid $v$, and integrable majorants for all its moments (`EquivariantCoefficients.lean:33-40`). Also $\operatorname{realSlice}(A,U,0,y)$ is rapid for rapid $y$ (`ThetaIntegralLaws.lean:16-19`, `MixedFockModel.lean:158-162`). These prove the two rapidity fields constructed at lines 55-56.

### 3.3 The determinant-vector `SurjOn`

This subsection expands `surjOn_cone_integral_detVectors` (`DeterminantVectors.lean:88-144`), specialized with cone weights $k+j$ and the standing $N'=2(k+\operatorname{negCount}s')$. It proves (2.4) in the base case.

#### Step 1: construct a polynomial upper datum

Start with a lower determinant vector $v$ represented by $(c,F)$ as in (2.5). Fix the matrix (`DeterminantVectors.lean:92-95`)
$$G=\alpha\bigl(A.k_{\mathbb A}X.k_{\mathbb A}^{H}+A.l_{\mathbb A}X.l_{\mathbb A}^{H}\bigr)
 +A.i_{\mathbb A}F X.i_{\mathbb A}^{H},\qquad
 \alpha=(-(\texttt{scaleIdele}\ E)_{\infty}^{-1},0). \tag{3.4}$$
For each infinite place $w$ and sign $\sigma$, let $d_w^\sigma$ be the polynomial determinant in (96-97), with $(\ell,i)$-entry
$$\sum_j\mathbf C\!\left(\overline{(\texttt{scaleIdele}\ E\;G)_{j\ell,w}}\right)
 \mathbf 1_{\{\varepsilon'_{w,i,j}=1\}}X_{(w,i,j)}.$$
Here $i,\ell$ range over $\{i:t'_i=\sigma\}$, $j$ ranges over $n'$, and $\varepsilon'=\texttt{realSigns}\ E(\texttt{homSigns}\ s'\ t')$. The coefficient is zero when the corresponding Hom-sign is not $+1$. Define (`DeterminantVectors.lean:96-97`)
$$R(x)=\operatorname{polyVector}\left[\mathbf C(x)
 \prod_w(d_w^+)^{j_w}(d_w^-)^{j_w+2k}\right]. \tag{3.5}$$

For $g_w$ block-diagonal with respect to the $t'$-signs, multilinearity of the determinant and `principalMinor_mul` (`HuaIntegral.lean:156-160`) give the evaluation formula (`DeterminantVectors.lean:105-111`)
$$\operatorname{eval}(d_w^\sigma)=\Delta_\sigma(M_w(G,u)^H)\,\Delta_\sigma(g_w).$$
Substitution into `realPairWeil_polyVector` (`PairReal.lean:51-75`) then yields, at every $u$ (`DeterminantVectors.lean:98-112`),
$$\operatorname{realPairWeil}\bigl(N'/2-(k+j_w)\bigr)_w,0\;(1,g)\,R(x)(u)
 =\mathfrak D_{s',t',k,j}(x,G)(u). \tag{3.6}$$
The exponent simplification uses exactly
$$N'=2(k+\operatorname{negCount}s'),\qquad
 \operatorname{negCount}(-s')+\operatorname{negCount}s'=N',$$
not an unstated positivity or parity argument. Taking $g=1$ shows $R(x)(u)=\mathfrak D(x,G)(u)$. Hence $R(x)$ belongs to `detVectors k j`: rapidity follows from `weightedNorm_polyVector_ne_top`, and $G$ is the representing matrix (`DeterminantVectors.lean:112-116`). This also explains why every candidate preimage used below really is in the source set of `SurjOn`.

#### Step 2: evaluate the cone integrand

Let $q=(\kappa,\lambda)$ be a cone variable. Use the adapted model supplied by `tsum_lineTerm` (`TwoLineTerms.lean:191-201`) and `PositivePart.exists_slice_eq` (`DeterminantVectors.lean:56-83`). For each lower coordinate $u$ there is an upper coordinate $Y(u)$ such that:

* evaluation of the chosen mixed-model slice on every polynomial vector $R$ is ordinary evaluation $R(Y(u))$;
* its positive part has the explicit $L(-a)+IP_+(u)+K(-a)$ form of lines 59-61, where $a$ is the line-slice coordinate determined by $\lambda$.

The first property, applied to the constant polynomial $1$, preserves the Gaussian exactly (`DeterminantVectors.lean:123-129`). The second, together with the frame formula in `tsum_lineTerm`, gives the minor comparison below.

More precisely, if $P_w$ is the real matrix of $X.\texttt{frameAt}(1,1)$, then `frameAt_real_unitary` (`DeterminantVectors.lean:45-50`) gives $P_w^*P_w=P_wP_w^*=1$ and the stated sign-matrix intertwining relation. Lines 130-143 rewrite the positive-coordinate matrix as
$$M_w(G,Y(u))=P_w\begin{pmatrix}\lambda_w I_2&0\\0&M_w(F,u)\end{pmatrix}P_w^*. \tag{3.7}$$
This uses the $G$ formula (3.4), the positive-part formula, `kronecker_mulVec_eq_matToVec`, and both frame identities; $\beta$ selects which of the two line frames appears. Reducing principal sign minors to determinants, conjugating by the unitary $P_w$, and checking the two sign cases gives the key scalar identity (`DeterminantVectors.lean:125-138`):
$$\Delta_\sigma(M_w(G,Y(u)))=\lambda_w\,\Delta_\sigma(M_w(F,u)),
 \qquad \sigma\in\{+1,-1\}. \tag{3.8}$$
No absolute value appears on the right of (3.8): $\lambda_w$ is complex.

By (3.6) (with $\kappa\in\mathrm{maxCompact}$, hence in `blockDiagAlg`) and the slice property, real Weil transport followed by `lineTermReal` simply evaluates $R$ at $Y(u)$. For real $d$, substitution of (2.5), (3.8), and Gaussian preservation therefore gives (`DeterminantVectors.lean:113-129`)
$$\texttt{coneIntegrand}(R(dc))(q)=\exp(\varphi(q))\,(d\mathbin{\bullet}v), \tag{3.9}$$
where
$$\varphi(q)=-\sum_w|\lambda_w|^2+
 \log\!\left(|\lambda|^{2\zeta}\prod_w|\lambda_w|^{2(k+j_w)}\right). \tag{3.10}$$
The logarithm is well-defined because every $\lambda_w$ is a unit and $|\lambda|>0$. The non-Gaussian per-place calculation is precisely
$$\left(\frac{\lambda_w}{|\lambda_w|}\right)^{2(k+j_w)}
 \overline{\lambda_w^{2(k+j_w)}}
 =|\lambda_w|^{2(k+j_w)}. \tag{3.11}$$
Multiplication by the cone modulus $|\lambda|^{2\zeta}$ gives (3.10). Equation (3.11), including the zero case, is kernel-checked in `DescentChecks.lean`.

#### Step 3: normalize by a positive integral and integrate

Let
$$I=\int_q\exp(\varphi(q))\,dq\quad\in\mathbb R.$$
Linearity of the Bochner integral in (3.9) gives
$$\mathcal C(R(dc))=I\,(d\mathbin{\bullet}v). \tag{3.12}$$
The interchange here is only pulling constants out of one already-defined Bochner integral, not a sum/integral interchange. Integrability of $q\mapsto\mathcal C(R(c))(q)$ follows from $\zeta\geq1$ and rapidity of the polynomial vector $R(c)$ (`EquivariantCoefficients.lean:37-40`). If $v\ne0$, (3.9) at $d=1$ identifies integrability of $\exp\varphi$ with that vector integrability, so `integral_exp_pos` gives $I>0$ (`DeterminantVectors.lean:117-118`). The Haar product is nonzero; positivity of the exponential pointwise is not by itself a substitute for this integrability.

Choose
$$w=R(I^{-1}c).$$
By Step 1, $w$ is an upper determinant vector. If $v\ne0$, then $I\ne0$ and (3.12) gives
$$\mathcal C(w)=I\,(I^{-1}\mathbin{\bullet}v)=v.$$
If $v=0$, the same conclusion follows directly because the integrand is zero; no division by $I$ is used in that branch (`DeterminantVectors.lean:115-118`). This proves the required target inclusion and hence `SurjOn`.

Back at `EqualRankValue.lean:57`, the lower rank hypothesis is not needed by the determinant lemma, the upper rank hypothesis supplies its `hn`, and the final hypothesis $\mu=k+j$ rewrites the cone weights. This explains the otherwise terse `fun _ m a ↦ a ▸ ...` without changing quantifier order.

### 3.4 Small-side radical integral and the vacuum factor

For the exchange statement I also need the identity proved at `EqualRankValue.lean:64-82`. Write $S^{W',U}_{s_0\mathcal N.I'}(y)$ for the top small theta integral and $S^{W,U}_{s_0}(\operatorname{realSlice}(A,U,0,y))$ for the descended one. The claim is
$$\int_q S^{W',U}_{s_0\mathcal N.I'}(y)
 (\operatorname{lineRadical}(A,q)A.\operatorname{levi}(1,g))\,dq
 =\omega\,S^{W,U}_{s_0}(\operatorname{realSlice}(A,U,0,y))(g), \tag{3.13}$$
where $\omega=\texttt{vacuumFactor}(\texttt{isAdapted\_homSource}\ A\ U)$.

Indeed, $s_0\mathcal N.I'$ is integral by line 61. The standard column datum and its transpose have the required Schwartz–Bruhat support (`ShearInvariance.lean:90-99`; the transposes are lines 65-67 of `EqualRankValue.lean`). `ReadsAt.sourceTerm_localDatum` gives the exact slice formula (`EquivariantCoefficients.lean:127-149`): off integral support the source term is zero, and on integral support it is $\omega$ times the real slice, with the finite function obtained from the adapted-frame `stdDatum`. At the zero orbit, lines 68-70 instantiate its character function as
$$G(w)=\operatorname{invOnUnits}\chi\bigl(\det(s_0\,w.\texttt{toCols}_2^T)\bigr).$$
The frame identities identify the resulting finite function with the transposed standard column datum for $s_0$; this is the simplification at lines 81-82.

The integral interchange at lines 71-72 is exactly `integral_thetaIntegral_lineRadical` (`ConstantTerm.lean:61-70`). Its hypothesis is supplied by `r.isTargetBounded` from rapidity and the transposed standard datum. Thus, after pulling out complex constants,
$$\int_q\Theta^{\mathrm{small}}_{\mathrm{top}}(q,h)\,dq
 =\int_{[U]}\sum_x\operatorname{constTermAt}(A,x)(\varpi(g,h)f)\,dh. \tag{3.14}$$
The compact proof then uses `tsum_eq_single 0` (lines 73-82):

* For $x\ne0$, nonvanishing of its constant term forces $x^*J_Ux=0$. `exists_splitting U` supplies a splitting on that nonzero isotropic direction. `constTermAt_smul_k` converts the orbit to the true line model (`ConstantTerm.lean:47-59`). The functional to which `name_eq_zero_of_invariant` is applied is invariant under the translations described at `KernelDecay.lean:57-62`. Its other hypothesis is not vacuous: if the standard column datum is nonzero, `m.2.2` supplies the relevant left inverse, and `U.coordMatrix_mul_ne_zero` proves the finite-support product nonzero (line 80). Hence every nonzero orbit vanishes.
* At $x=0$, `constTermAt_zero` is $\theta(A.\texttt{sourceTerm}\ 0\ f)$ (`ConstantTerm.lean:47`). Evaluating the slice formula above and using `A.sourceTerm_levi` gives exactly the right side of (3.13). `rankTwist_eq_mul_of_splitting` (`LargeSideConstantTerm.lean:39-40`) matches the extra $\upsilon$ on the top small side, including its use in `sourceTerm_levi`; no further scalar is hidden.

This completes all support conditions and interchanges used at lines 64-82. Equation (3.13) contains one copy of $\omega$, not $\|\omega\|^2$; the squared norm enters only in the real scalar normalization below.

### 3.5 Descended exchange and its normalization

Fix $\mathfrak c$. Since $V_1$ and $V'$ differ only by a rational/unitary motion of identical sign type, `thetaLarge_move W' W' V₁ V' 1 1` supplies $a$ with $\|a\|=1$ and, for every datum and $g$ (`SquareLawFourier.lean:42-59`),
$$\Theta^{W',V_1}=a\,\Theta^{W',V'}. \tag{3.15}$$
The top `StdExchange` supplies $D,c$ with (2.2) at the top and (2.3). Evaluating it at the integral matrix $s_0\mathcal N.I'$ and combining (3.2), (3.13), and (3.15) gives
$$\gamma\,\Theta^{W,V}_{s_0}(\mathcal Cx)(g)
 =ac\,\omega\,S^{W,U}_{s_0}(\operatorname{realSlice}y)(g). \tag{3.16}$$
The source cancels $\gamma$ on the left, using $\gamma\ne0$ (`EqualRankValue.lean:58-60`). Therefore the descended exchange coefficient is
$$\boxed{c_\downarrow=\frac{c\,\omega\,a}{\gamma}} \tag{3.17}$$
and (2.3) holds for $\mathcal Cx$ and the zero slice. The order of complex scalars in (3.17) is immaterial multiplicatively, but the formula preserves the exact source order.

For the real normalization, set
$$\boxed{D_\downarrow=\frac{DC}{\|\omega\|^2}}. \tag{3.18}$$
Since $R'=R+2$ and $N'=N+2$, integer arithmetic gives
$$R'-N'/2=R-N/2+1=e+1.$$
So top exchange reads $D\|c\|^2=\Lambda(e+1)\ell$. Using $\|a\|=1$, (3.1), and (3.17)-(3.18),
$$\begin{aligned}
D_\downarrow\|c_\downarrow\|^2
&=\frac{DC}{\|\omega\|^2}
   \frac{\|c\|^2\|\omega\|^2}{\|\gamma\|^2}\\
&=\frac{C\Lambda(e+1)\ell}{\|\gamma\|^2}\\
&=\Lambda(e)\ell.
\end{aligned}\tag{3.19}$$
Every division is by $\|\omega\|$ or $\|\gamma\|$, both nonzero. There is no division by $c$ and no appeal to positivity of $D$ or $\ell$. This is the algebra at `EqualRankValue.lean:59`, followed by the function equality at lines 60-63. Rapidities from §3.2 and equations (3.17)-(3.19) are precisely the new `StdExchange` package at lines 55-63.

### 3.6 Strong induction: two smaller descents and slice comparison

Now consider $P=d+2$. `exists_isBaseAdapted_stage` (`SingularForms.lean:38-47`) factors the original $A$ into a splitting $B$ with $d+1$ planes followed by a one-plane `removePlanes` splitting. The intermediate large space is $\mathbb H\oplus W$; define the intermediate small target $Y=\mathbb H\oplus V$. The stage lemma supplies the fact that the composite frame has the same embedding as $A$ and its isotropic frame is $A.k$ after the chosen reindexing (the proof called `k` at line 83).

Both recursive plane counts are strictly smaller: $d+1<d+2$ and $1<d+2$. Apply the induction hypothesis first with $(B,V',Y)$ and then with `(removePlanes Unit W,Y,V)`. The appropriate index equivalence $\tau$ is obtained from the stage cardinal equality. Sign additivity gives
$$\operatorname{negCount}t'=(d+1)+(1+\operatorname{negCount}t),$$
which is the first step's sign hypothesis; the second is the hyperbolic-plane identity for $Y$. Likewise, if $Z=\mathbb H\oplus W$ has signs $s_Z$, then
$$\operatorname{negCount}s_Z=1+\operatorname{negCount}s,\qquad |Z|=N+2,$$
so $N=2(k+\operatorname{negCount}s)$ implies $|Z|=2(k+\operatorname{negCount}s_Z)$. Thus both determinant-vector rank hypotheses and evenness propagate; $\mu$ and $k,j$ are unchanged. These are the arithmetic side conditions discharged at line 87.

Let $f_1$ and $f_2$ be the two resulting maps. Set $f=f_2\circ f_1$. Standard exchange transports successively
$$(x,y)\longmapsto(f_1x,\operatorname{realSlice}(B,0,y))
 \longmapsto(f_2f_1x,\operatorname{realSlice}(\texttt{removePlanes},0,
                 \operatorname{realSlice}(B,0,y))).$$
`slice_zero_comp` (`EqualRankValue.lean:35-39`) identifies the second zero slice with the zero slice for $B\circ\texttt{removePlanes}$; `slice_zero_congr` with `k` identifies that with the zero slice for $A$. Hence the composite exchange is exactly the claimed one for $A$.

For determinant vectors, `Set.SurjOn.comp` yields
$$\operatorname{SurjOn}(f_2)\ \operatorname{SurjOn}(f_1)
 \Longrightarrow\operatorname{SurjOn}(f_2\circ f_1)$$
on the same named `detVectors k j` sets at successive ranks. This is the `.comp (c.2 ..) (a.2 ..)` at lines 86-87, not an appeal to ordinary surjectivity. With the slice identification and the arithmetic above, lines 83-87 finish the induction.

## 4. Source map

| Mathematical step | Exact source |
|---|---|
| The full descent statement and quantifier order | `New/Exchange/EqualRankValue.lean:41-48` |
| Strong induction and base preparation | `EqualRankValue.lean:49-53` |
| Construction of $f$, rapidity, real scalar, `SurjOn` | `EqualRankValue.lean:54-57` |
| Moved top integral, descended coefficient and normalization | `EqualRankValue.lean:58-63` |
| Small-side integral, zero-orbit and support argument | `EqualRankValue.lean:64-82` |
| Two-stage induction, composition and slice arithmetic | `EqualRankValue.lean:83-87` |
| Zero-slice independence and composition | `EqualRankValue.lean:31-39` |
| `StdExchange` definition and characters | `New/Exchange/LowRankIdentity.lean:93-99`; `Lib/Weil/DualPair/ThetaIntegralLaws.lean:47-50`; `New/Exchange/ExchangeDifference.lean:14-18` |
| Exact constant-term package (3.1)-(3.2) | `Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:58-68` |
| Rank-twist change under a splitting | `LargeSideConstantTerm.lean:39-40` |
| Cone integrand and product Haar measure | `Lib/Weil/MixedModel/EquivariantCoefficients.lean:27-40` |
| `realSlice` and `lineTermReal` | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:14-28` |
| `detVectorFn`, `detVectors` | `New/Exchange/DeterminantVectors.lean:25-42` |
| `SurjOn` statement and upper polynomial construction | `DeterminantVectors.lean:85-112` |
| Cone scalar, normalization, positivity | `DeterminantVectors.lean:113-129` |
| Unitary frame and block-minor computation | `DeterminantVectors.lean:45-83,130-144` |
| Real compact action on polynomial vectors | `Lib/Weil/DualPair/PairReal.lean:28-37,51-75` |
| Gaussian and principal-minor definitions/laws | `Lib/General/LinearAlgebra/HuaIntegral.lean:29-41,110-111,151-160`; `Lib/Weil/Fock/FockVacuum.lean:20-24` |
| Polynomial vector rapidity and real-slice rapidity | `Lib/Weil/Fock/FockTensor.lean:75-94`; `Lib/Weil/Fock/MixedFockModel.lean:39-56,158-162` |
| Poisson/model choice for `lineTermReal` | `Lib/Weil/DualPair/TwoLineTerms.lean:191-224` |
| Vacuum factor is a unit | `Lib/Weil/DualPair/FourierCoefficient.lean:26-37` |
| Finite slice with one vacuum factor | `Lib/Weil/MixedModel/EquivariantCoefficients.lean:123-149` |
| Radical probability measures, zero term, integral interchange | `Lib/SiegelWeil/Tower/ConstantTerm.lean:18-25,47-70` |
| Invariance/support criterion for nonzero orbits | `Lib/Weil/DualPair/KernelDecay.lean:57-72` |
| Standard data, Schwartz–Bruhat support, frame integrality | `Lib/Weil/GaussSum/ShearInvariance.lean:44-50,90-99,147-150` |
| Modulus-one motion from $V_1$ to $V'$ | `New/Exchange/SquareLawFourier.lean:42-59` |
| One-plane reindexing and staged adapted splittings | `Lib/SiegelWeil/SingularForms/SingularForms.lean:33-47`; `Lib/Weil/MixedModel/AdaptedSplitting.lean:86-98` |
| `SurjOn` definition and composition (active-library check) | `/opt/mathlib/Mathlib/Data/Set/Operations.lean:318-320`; `/opt/mathlib/Mathlib/Data/Set/Function.lean:517-520` |

## 5. Checks run and outputs

The file `DescentChecks.lean` contains independent, abstract Lean checks for:

* $R'-N'/2=e+1$ after adding two ranks to each side;
* intermediate rank/signature arithmetic;
* equation (3.11), including $\lambda=0$;
* equations (3.17)-(3.19) with arbitrary real $D,C,P,Q,\ell$;
* positivity of the constant-term constant $C$ from (3.1), $\gamma\ne0$, and positive $\Lambda$-values;
* preservation of coefficient nonvanishing under the nonzero multiplier;
* cancellation $I(I^{-1}v)=v$ for $I\ne0$ and generic `Set.SurjOn.comp`.

Command run in this member directory:

```text
lean DescentChecks.lean 2>&1 | tee DescentChecks.log
```

Result: **exit code 0**, with `DescentChecks.log` empty. `lean --version` reported Lean 4.33.1, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. These checks elaborate small arithmetic/algebra statements only. They do **not** elaborate the compact source and are not a replay of compact Lean 4.35.0. No shared project file was modified and no remote submission was made.

## 6. Verdict

**CLOSED for the assigned m4 component, `EqualRankValue.lean:54-87`.** The one-plane map, its determinant-vector preimage construction and positive normalization, the vacuum/scalar package, every division and support condition used there, and the strong induction are derived above. There is no residual mathematical gap within the assigned determinant/scalar/induction component.

This verdict is deliberately limited. It uses `exists_constant_term_thetaLarge` with its exact hypotheses and conclusion; the human expansion of that theorem's own analytic proof is m3's component. It neither expands the top standard-exchange construction nor asserts unconditional nonvanishing of an exchange coefficient, and it says nothing about the sequential scalar in `one_square`.
