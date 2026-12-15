# Phase 5, Step 4c — Top standard exchange A (`hc`)

## 1. Component, scope, and provenance

**Assigned component:** the period hypothesis `hc` in
`src/New/Exchange/LowRankIdentity.lean:107-122`, inside
`stdExchange_of_periods`. More precisely, the declaration begins at line 111;
`hc` is lines 113-120, the auxiliary support/sign hypothesis `hz` is lines
120-121, and the conclusion is line 122. To explain how `hc` is used, this
report also derives the proof at lines 123-205.

The pinned source was checked at commit
`72fead102f663d5c7a407964a13dc0cf9d977207`. Paths below are relative to
`.scratch/grh-lean/grh-compact/src/` unless otherwise stated. The source was
read only. This is an exposition of the compact argument, not a proof of RH or
GRH and not a replay of compact Lean 4.35.0.

**Logical boundary.** `hc` is a *hypothesis* of `stdExchange_of_periods`; it is
not proved from the other hypotheses of that lemma. The work in this component
is to state it correctly and derive the standard exchange package from it. The
construction of the particular real data, cutoff, and Witt frame that verifies
`hc` in `RealPair.lean:56-131` is the separate m2 component and is not claimed
here.

## 2. Corrected plain statement

### 2.1 Ranks, groups, measures, and characters

Write

$$
N=\operatorname{card}n=\operatorname{rk}W_1,\qquad
B=\operatorname{card}b=\operatorname{rk}V',\qquad
M=\operatorname{rk}X.
$$

The splitting `D : X.Splitting W₁ b` gives

$$M=N+2B$$

(`Lib/Weil/MixedModel/ZeroTerm.lean:56-66`). Both `D` and the line splitting
`D₁ : W₁.Splitting W Unit` are adapted
(`LowRankIdentity.lean:14-17,105,111`; the definition of adaptedness is
`Lib/Weil/MixedModel/AdaptedSplitting.lean:86-90`). The parity hypothesis `hn`
is $2\mid N$, not parity of $N+B$ (`LowRankIdentity.lean:111`). It and
$M=N+2B$ imply $2\mid M$, which is the parity needed at line 134.

For a hermitian space $V$, $[V]$ means the left rational-point quotient
$\Gamma_V\backslash G(V)$, and $G(V)=G_\infty(V)\times G_f(V)$
(`Lib/Adelic/Unitary/SpaceDefs.lean:82-119,277-290`). The measure
`V.quotMeasure` is `V.Γ.qms volume`
(`Lib/Adelic/Reduction/Defs.lean:30-40`). Thus the integral in `hc` is over
$[W_1]$, with no Tamagawa-measure substitution. The finite Haar measure assigns
mass one to `Kf`; the infinite part is the development's fixed compact-dual
product measure (`SpaceDefs.lean:248-256`; `Reduction/Defs.lean:30-40`).

For $\mathfrak c$ of weight $\mu$, put

$$
\nu=\mathfrak c.\nu,\qquad \nu_{\rm bc}=\nu.\mathrm{baseChange},\qquad
\gamma=\operatorname{rankTwist}(\nu^{-1},n)
       =\nu^{-1}\upsilon^{N/2}.
$$

Here $\upsilon=$`upsilonU1`, and `rankTwist` is exactly multiplication by
$\upsilon^{\lfloor N/2\rfloor}$
(`Lib/Weil/Construction/PairDefs.lean:276-287`). The splitting identity

$$
\operatorname{rankTwist}(\nu^{-1},m)=\gamma\,\upsilon^B
\tag{2.1}
$$

is `rankTwist_eq_mul_of_splitting D`
(`Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:39-40`). The character
$\mathfrak c.\chi$ is $\nu(t/\bar t)$ at the selected places, extended by zero
off local units (`Lib/ClassField/HeckeCharacter/LineParabolic.lean:104-129`).
Both $\nu_{\rm bc}$ and the values of $\epsilon$ introduced below are unit
modulus: base change is a circle-valued Hecke character
(`Lib/ClassField/HeckeCharacter/CharacterDefs.lean:21-27,48-52`), and the
standard-frame conversion proves $\|\epsilon\|=1$
(`New/Exchange/StableSpaces.lean:15-21`).

### 2.2 The real theta functional

For a real vector $w$ and a finite vector $\mathsf f$, abbreviate the definition
at `LowRankIdentity.lean:19-22` by

$$
\mathcal T_{D,V}^{\alpha,\beta}(\mathsf f,w;x;(g,y))
 =\theta\!\left(\varrho(\operatorname{matToVec}x)
   \left(\omega^{\alpha,\beta}_{W_1,V}(g,y)
       (\operatorname{integrated}(w,\mathsf f))\right)\right).
\tag{2.2}
$$

Thus $x$ is an adelic translation matrix, not an unspecified complex scalar;
`thetaOnRealData` applies the pair representation first and then the real
Heisenberg translation. In the particular period formula, $x$ is a $B\times B$
adelic matrix and `fromRows x 0` pads it to the target $V'\oplus W_1$. The
standard equal-rank finite vector is

$$
e_{\mathfrak c}=\operatorname{namedVector}_{W_1,W_1}
  (\operatorname{stdColDatum}(\mathfrak c.\chi,1))_{\mathfrak c.\mathrm{readsAt}},
$$

where $\operatorname{stdColDatum}(\chi,1)(y)$ is zero off integral matrices
and is `invOnUnits χ (det y)` on integral matrices
(`Lib/Weil/GaussSum/ShearInvariance.lean:44-50`;
`LineParabolic.lean:79-85`). The finite input in the large term is the box
product $\mathsf f\boxtimes e_{\mathfrak c}$, with no extra normalization.

The real representation is also literal. For
$\omega_v=N/2-\mu_v$ and an archimedean element $H$ of the target pair,

$$
\operatorname{realPairWeil}(\omega,0,(1,H))w
 =\left(\prod_{v\mid\infty}\det(H_v)^{N/2-\mu_v}\right)
   \operatorname{realWeil}(\operatorname{pairHomInf}(1,H))w.
\tag{2.3}
$$

This is `Lib/Weil/DualPair/PairReal.lean:28-37`; the integer exponents are
`zpow` exponents, not positive powers assumed after the fact.

### 2.3 The period identity, with its exact quantifier order

The hypothesis says the following.

1. First fix $\mathfrak c:\mathrm{SplitTameChar}(E,\mu)$. Define $\gamma$ as
   above.
2. Then fix $h\in G_\infty(V'\oplus W_1)$.
3. There is a correction $p\in G(V')\times G(W_1)$. Only its archimedean part
   enters the displayed formula; its finite components are quantifier
   redundancy, not additional period data.
4. After this choice, quantify **for all**
   - adelic $B_0\in GL_B$;
   - an archimedean unit $z$ satisfying
     $\det(\operatorname{atRealPlace}(B_0)\,\cdot)=z.1$;
   - every automorphic character $\beta$, finite vector $\mathsf f$,
     translation $x$, $g\in G(W_1)$, and $y\in G(V')$.

Set $H_{p,h}=(G.\mathrm{sum}\,p)_\infty h$ and

$$
w_{p,h,B_0}=\operatorname{realPairWeil}(\omega,0,(1,H_{p,h}))
 \left(\operatorname{realSlice}_{D,V'\oplus W_1}
   \left(G.\mathrm{mat}(H_{p,h},1)^{-1}
      \operatorname{fromRows}(B_0,0)\right)v\right).
\tag{2.4}
$$

If $\iota_\infty z$ is the idele unit obtained by `z.map (.inl ..)`, then `hc`
is the equality

$$
\begin{aligned}
&\int_{r\in[W_1]}
 \mathcal T_{D,V'\oplus W_1}^{\gamma,\gamma\beta}
 (\mathsf f\boxtimes e_{\mathfrak c},w_{p,h,B_0};
   \operatorname{fromRows}(x,0);(g,y\boxplus r))\,dr \\
&\qquad =\frac{\rho(h)\,\lambda(\mathfrak c)}
 {\nu_{\rm bc}(\iota_\infty z)\,
       \sqrt{|\iota_\infty z|_{\mathbb A}}^{\,N}}\;
 \mathcal T_{D,V'}^{\gamma,\beta}
 (\mathsf f,\operatorname{realSlice}_{D,V'}(B_0)v';
   x;(g,y)).
\end{aligned}
\tag{2.5}
$$

Here $\lambda$ is the source function named `l`, and $y\boxplus r$ denotes
`G.sum (y,r)`. Equation (2.5) is only a notation-for-notation expansion of
lines 113-120. In particular:

* $\rho(h)$ and $\lambda(\mathfrak c)$ are outside the integral;
* the denominator contains both the base-change character and
  $\sqrt{|\iota_\infty z|}_{\mathbb A}^{\,N}$, exactly in that normalization;
* the real vector has the translated slice (2.4), not merely a slice at $B_0$;
* `realSlice` is the mixed-model slice defined at
  `Lib/Weil/DualPair/ThetaIntegralLaws.lean:14-20`;
* no nonvanishing of $\lambda(\mathfrak c)$ is assumed or returned.

In the application to standard exchange, $\beta=\upsilon^B$, so (2.1) makes the
second large-space twist $\gamma\beta$ equal to the source-rank twist on $X$.
The helper `thetaOnRealData_boxProd_eq_mul` further explains the intended
period: for an actual real box product, the large functional factors as the
small functional times `pairTheta W₁ W₁ α α`
(`LowRankIdentity.lean:63-71`). That factorization is used in the m2
construction; it is not silently applied to an arbitrary slice in the proof of
`stdExchange_of_periods`.

### 2.4 Auxiliary hypotheses and conclusion

The cutoff satisfies pointwise $\rho\ge0$ and **eventually in a neighbourhood
of $1$**, $\rho(h)\ne0$ (`LowRankIdentity.lean:111-113`). Both $v,v'$ are rapid:
for every polynomial weight $N_0$, the weighted norm
$\int(1+\|x\|)^{N_0}\|v(x)\|\,dx$ is finite, with `realMeasure` equal to
Lebesgue measure divided by the source's fixed power of $\pi$
(`Lib/Weil/Fock/MixedFockModel.lean:21-40`).

The separate disjunction `hz` is:

1. either every $x$ with
   $\operatorname{realSlice}_{D,V'\oplus W_1}(x)v\ne0$ has its Gram form
   $x^*\operatorname{stdForm}(t'\oplus s)x$ represented by $t'$ at every
   infinite place; or
2. $t'=-1$, some $s_i=1$, and $2\operatorname{negCount}(s)\le N$.

`RepresentedBy t' T` literally means $\forall v\mid\infty$, there is $c$ with
$c^*\operatorname{signMatrix}(t')c=T_v$
(`LineParabolic.lean:160-172`). It is not a positivity assumption invented for
this report.

The conclusion is `StdExchange X (V'.sum W₁) V' μ σ' v v' ℓ`
(`LowRankIdentity.lean:96-99,122`) with

$$
\ell(\mathfrak c)=\frac{\|\lambda(\mathfrak c)\|^2}
 {\Lambda_{\mathfrak c}(N/2)},\qquad
 \Lambda_{\mathfrak c}(z)=\texttt{lValueProdInt}\;\mathfrak c\;z.
$$

Explicitly, for an arbitrary finite $\Phi$ and $\Psi$, the two sides in
`StdExchange` are

$$
I_{\mathfrak c}(v,\Phi)(g)=
 \int_{h\in[V'\oplus W_1]}
 \operatorname{pairTheta}_{X,V'\oplus W_1}^{T,T}
 (\operatorname{localDatum}(v,\Phi)_{\mathfrak c.\mathrm{readsAt}})(g,h)\,dh,
 \qquad T=\operatorname{rankTwist}(\nu^{-1},m),
$$

and

$$
I'_{\mathfrak c}(v',\Psi)(g)=
 \int_{h\in[V']}
 \operatorname{pairTheta}_{X,V'}^{
   \operatorname{rankTwist}(\nu,m),\,\upsilon^B}
 (\operatorname{localDatum}(v',\Psi^{\mathsf T})_{
   \mathfrak c.\mathrm{readsAt}.\mathrm{star}})(g,h)\,dh.
$$

These are just `thetaLarge` and `thetaSmall` unfolded using
`ThetaIntegralLaws.lean:47-50`, `ExchangeDifference.lean:14-18`, and
`LineParabolic.lean:83-89`. The positive source twist $\operatorname{rankTwist}
(\nu,m)$ on the small side and the conjugate-place transpose are essential;
they must not be replaced by the large-side inverse twist. For an integral
standard $z$, `StdExchange` uses $\Phi=\operatorname{stdRowDatum}
(\sigma',\chi,z)$ and $\Psi=\operatorname{stdColDatum}(\chi,z)$, as defined
at `ShearInvariance.lean:40-50`.

The proof supplies one $C$ independent of $\mathfrak c$, then for each
$\mathfrak c$ a scalar $c_{\mathfrak c}$, and only after those choices
quantifies over integral standard data $z$. It proves
$I_{\mathfrak c}=c_{\mathfrak c}\bullet I'_{\mathfrak c}$ as functions on
standard row/column partners, together with the stated scalar normalization.
It does not assert arbitrary-partner exchange and does not assert
$c_{\mathfrak c}\ne0$ without a nonvanishing statement for
$\lambda(\mathfrak c)$.

## 3. Step-by-step derivation of `stdExchange_of_periods`

### Step 1: Extend the cutoff and obtain the nonzero unfolding constant $R$

On $G(V'\oplus W_1)$ define the complex-valued extension

$$
\widehat\rho(g_\infty,g_f)=
 \begin{cases}
 \rho(g_\infty),&\exists u,\;U.\mathrm{blockSumOne}(u)g_f\in K_f,\\
 0,&\text{otherwise}.
 \end{cases}
\tag{3.1}
$$

This is exactly the function at lines 124-126. Let
$\Gamma_0=W_1.\Gamma$ embedded in the second block by
`G.sum.comp (.inr ..)`. The stage-unfolding lemma
`exists_integral_stages_eq_mul`
(`Lib/Adelic/QuotientMeasure/CocompactIntegrable.lean:51-76`) yields $R\ne0$
with the following property. For every continuous, left
$\Gamma_0$-invariant, $\Gamma_0\backslash G(V'\oplus W_1)$-integrable $F$, if
there is a number $c$ such that for every base point $g$ some $k$ gives

$$
\int_{a\in G(V')}\int_{r\in[W_1]}
 F(G.\mathrm{sum}(a,r)(G.\mathrm{sum}(k)g))\,dr\,da
 =\widehat\rho(g)c,
\tag{3.2}
$$

then

$$
\int_{\Gamma_0\backslash G(V'\oplus W_1)}F=R\,c.
\tag{3.3}
$$

The source proof uses Haar-stage integration and Fubini at
`CocompactIntegrable.lean:64-76`; no new measure factor is inserted in (3.3).
The real part of $\widehat\rho$ is nonnegative by `h₀`. Near $(1,1)$, the
neighbourhood supplied by `h₁`, openness of `Kf`, and the witness $u=1$ make
$\widehat\rho$ nonzero (`LowRankIdentity.lean:125-126`). These are precisely the
hypotheses that imply $R\ne0$. In particular, $R$ is not defined as a ratio of
possibly zero theta values.

### Step 2: Define the constants and the equivariant difference

Define

$$
 a=\det(\mathrm{scaleIdele}(E)\bullet V'.x),\qquad
 \kappa=\frac{\operatorname{vacuumFactor}(D,V'\oplus W_1)}
              {\operatorname{vacuumFactor}(D,V')}
        \sqrt{|a|_{\mathbb A}}^{\,N},
\tag{3.4}
$$

exactly as at lines 127-129. Each vacuum factor is nonzero by definition as a
unit (`Lib/Weil/DualPair/FourierCoefficient.lean:24-28`), and
$|a|_{\mathbb A}>0$ (`Lib/Adelic/Adeles/AdelicAbs.lean:20-23`). Hence
$\kappa\ne0$, and $R\kappa\ne0$.

For each $\mathfrak c$, the adapted integral frame converts the standard row
datum to its `stdDatum` form with a unit-modulus scalar $\epsilon$
(`StableSpaces.lean:15-21`; invocation at `LowRankIdentity.lean:131-132`).
Choose

$$
 \boxed{C=\|R\kappa\|^{-2}},\qquad
 \boxed{c_{\mathfrak c}=R\kappa\epsilon\,\nu_{\rm bc}(a)\,
                          \lambda(\mathfrak c)}.
\tag{3.5}
$$

The norm is the source's `‖R*κ‖⁻¹ ^ 2`; $C$ is positive because
$R\kappa\ne0$. The source packages $C$ and $c_{\mathfrak c}$ at lines 130 and
137.

`exists_isEquivariantLift`
(`New/Exchange/ExchangeDifference.lean:23-29`) now gives a linear difference
functional $\mathcal D_{\mathfrak c}$ which, on locally constant integral
partners $(\Phi,\Psi)$, equals

$$
 \mathcal D_{\mathfrak c}(\Psi)
 =\Theta^{\rm large}_{v}(\Phi)
   -c_{\mathfrak c}\Theta^{\rm small}_{v'}(\Psi).
\tag{3.6}
$$

The call at lines 133-136 uses rapidity of $v,v'$, parity $2\mid M$, and (3.5).
The standard row and column data are locally constant Schwartz--Bruhat
partners, so it is enough to show that $\mathcal D_{\mathfrak c}$ kills every
integral standard column datum. This is the reduction at lines 135-142.

`IsEquivariantLift.apply_stdColDatum_eq_zero`
(`New/Exchange/StandardCoefficients.lean:14-29`) reduces that vanishing to the
relevant parabolic Fourier coefficients. Its dichotomy, exactly as used at
lines 143-147, is:

* the unimodular/frame case: there are $Y$ and
  $k\in\operatorname{intGL}_B(\widehat O)$ with
  $\mathrm{scaleIdele}\bullet V'.x\,Y=q$,
  $Y_fk\in U(1)$, and $V'.J=T$;
* or $T$ is invertible and is not represented by $t'$.

These cases are handled in Steps 4-6 and Step 7 respectively.

### Step 3: Expand the standard orbit terms and their support

For either target $V$, `thetaTerm_stdDatum_spec`
(`LowRankIdentity.lean:24-61`) first proves `HasIntegrableTerms`, then writes a
standard orbit term as

$$
 \psi_E\!\left(2^{-1}\operatorname{tr}(z(x^*J_Vx))\right)
 \left((\gamma.\mathrm{spaceChar}(\operatorname{rk}V))(\det q)\right)^{-1}
 \sqrt{|\det q|_{\mathbb A}}^{\,\operatorname{rk}V}
 \;\mathbf 1_{\{\text{finite integrality}\}}
 \;\operatorname{vacuumFactor}(D,V)\;\mathcal T_{D,V}(\cdots).
\tag{3.7}
$$

All arguments of $\mathcal T$, including the additive phase, determinant
powers, finite named vector, translated real slice, and support predicate, are
the explicit expressions at lines 31-38. If the finite matrix is not integral,
the term is zero. The same lemma also gives the non-representation vanishing
criterion at lines 38-40. The large and small versions are obtained
respectively at lines 143-148. The large standard conversion carries the
scalar $\epsilon$; the small one has scalar $1$.

The significance of `HasIntegrableTerms` is not cosmetic: it is the input to
`centreCoeff_integral_eq_tsum` and then to the stabilizer unfolding below
(`Lib/Weil/DualPair/FourierCoefficient.lean:142-170`). Rapid data also supply
the target bounds used for continuity/automorphy at lines 140-142 through
`ReadsAt.isTargetBounded`
(`Lib/Weil/DualPair/ThetaIntegralLaws.lean:75-84`).

### Step 4: Unfold the nondegenerate coefficient over its stabilizer

At the isotropic index $x_0=\operatorname{fromRows}(1,0)$, the large Gram
matrix is $V'.J$ and the rational stabilizer is $\Gamma_0$. The small index is
$x_0=1$, with trivial rational stabilizer. Consequently
`centreCoeff_eq_integral_stabilizer` gives:

* left $\Gamma_0$-invariance and integrability for the large unfolded term,
  and an equality of its coefficient with the integral over
  $\Gamma_0\backslash G(V'\oplus W_1)$;
* the small coefficient as an integral over the full $[V']$ quotient, after
  `quotMeasure_bot` is simplified.

See `LowRankIdentity.lean:149-155` and the exact implication at
`FourierCoefficient.lean:160-174`. These invariant/integrable conclusions are
also exactly the hypotheses $v,I$ passed to the stage-unfolding equation (3.3)
at line 155. Thus the quotient-integral change here is justified, rather than
being an interchange inferred from formal equality of integrals.

Let $\mathscr L$ and $\mathscr S$ denote the large and small coefficients in
the unimodular/frame case. After applying these two integral expressions and
the associativity of multiplication by $R$, the required identity becomes

$$
 \mathscr L
 =R\bigl(\kappa\epsilon\nu_{\rm bc}(a)\lambda(\mathfrak c)\bigr)
   \mathscr S
 =c_{\mathfrak c}\mathscr S.
\tag{3.8}
$$

This is the content of the first rewrite chain at line 155. It remains to
verify the premise (3.2) with
$c=(\kappa\epsilon\nu_{\rm bc}(a)\lambda)\mathscr S$.

### Step 5: The nontrivial finite-support case is exactly `hc`

Fix a base point $(h,l)$ of $G(V'\oplus W_1)$ and split on the condition in
(3.1), called `hl` at line 156. Assume it holds. The witness supplied by `hl`
and the correction $p$ supplied by `hc` at $h$ choose the group element $k$ at
line 157. On the true branch, $\widehat\rho(h,l)=\rho(h)$.

After pulling constants out of the outer integral (line 158), fix the outer
variable $y\in G(V')$ and put

$$
 B=y^{-1}.\mathrm{toUnitary}\,Y,\qquad
 x=y_f^{-1}Y_f.
\tag{3.9}
$$

These are exactly lines 159-160. The following transformations are then made
in order.

1. **Finite standard-datum invariance.** Lines 161-164 combine the product
   decomposition of the group element with
   `pairWeil_stdRowDatum_eq_self`
   (`LargeSideConstantTerm.lean:42-50`). They rewrite the large translated
   matrix to `fromRows x 0` and reduce its finite integrality predicate to the
   integrality of $x$.
2. **Small orbit term.** Line 165 applies the previously specialized small
   formula $O'$ at $1,Y$ and pulls the resulting constant out of the inner
   integral. The finite matrix on the small side is the same $x$.
3. **Global integrality.** If the finite standard-datum predicate holds, lines
   167-169 prove that $\det x$ lies in the global integral-idele unit subgroup
   `idelesUnitOff ∅`. The proof uses both the standard-datum integrality and
   the `Kf`/`intGL` relation involving $Y,k$; it is not an assumption that all
   finite matrices have unit determinant.
4. **The two standard finite vectors.** Lines 170-171 compute their scalar
   multiples as
   $\epsilon\,\operatorname{invOnUnits}\chi(\det x)$ on the large side and
   $\operatorname{invOnUnits}\chi(\det\bar x)$ on the small side. Simultaneously
   (2.1) identifies the large twist.
5. **Real pair action.** Lines 172-173 apply
   `pairWeil_integrated_right`
   (`Lib/Weil/DualPair/PairReal.lean:94-107`) to turn the adelic pair action on
   the integrated real datum into the `realPairWeil` action in (2.4).
6. **Application of `hc`.** Line 174 applies (2.5) to $B$ and
   $z=B.\det.map(.fst ..)`. The determinant compatibility is proved by
   functoriality of `det` under evaluation at each infinite place; line 182
   closes the corresponding matrix-identity subgoal. At this point the inner
   $[W_1]$ period has been replaced by the small functional times the explicit
   denominator and $\rho(h)\lambda(\mathfrak c)$.

The remaining lines 175-193 show that the factors already present in the two
orbit terms cancel the denominator in `hc` and leave exactly
$\kappa\epsilon\nu_{\rm bc}(a)$. The algebraic content is as follows.

* The determinant decomposition at line 175 writes $\det B$ as the product of
  its archimedean inclusion and `finIdeleIncl (det x)`. This identifies the
  $z$ used by `hc` with the archimedean part of $\det B$.
* On the large side, let $T=\operatorname{rankTwist}(\nu^{-1},m)$. Expanding
  `rankTwist`, `AutChar.spaceChar`, and `baseChange_upsilonU1` gives
  $T.\mathrm{baseChange}=\nu_{\rm bc}^{-1}\upsilon^M$, since $M$ is even,
  and therefore

  $$
  T.\mathrm{spaceChar}(N+B)
   =\nu_{\rm bc}^{-1}\upsilon^{M-N-B}
   =\nu_{\rm bc}^{-1}\upsilon^B.
  \tag{3.9a}
  $$

  These are the definitions at `PairDefs.lean:281-287` and
  `SplittingCharOnU1.lean:60-62`, expanded by the `simp` call at line 176.
  Hence the inverse of the large `spaceChar` value in (3.7) contributes
  $\nu_{\rm bc}(\det q)\upsilon(\det q)^{-B}$: the base-change character
  occurs positively, with exactly the compensating $\upsilon^{-B}$ power.
  No power of $\upsilon$ is dropped in this cancellation.
* The global-unit fact from item 3 allows
  `SplitTameChar.invOnUnits_mul_div_star`
  (`Lib/Weil/MixedModel/EquivariantCoefficients.lean:151-158`), which states

  $$
  \frac{\operatorname{invOnUnits}\chi(\det x)\,
        \nu_{\rm bc,fin}(\det x)}
       {\operatorname{invOnUnits}\chi(\det\bar x)}=1.
  \tag{3.10}
  $$

  Thus the finite standard-datum quotient in item 4 is exactly the finite
  base-change contribution, with no unsupported unit-modulus division.
* Unitarity gives `ideleAbs_eq_one_of_mem_unitary`; on the finite global-unit
  part, `ideleAbs_eq_prod_of_v_eq_one` computes the remaining modulus from the
  archimedean product (`Lib/Adelic/Adeles/AdelicAbs.lean:25-26,42-43`). These
  identities, together with the scale relation defining $Y$, account for both
  $a$ and $\sqrt{|a|_{\mathbb A}}^{\,N}$.
* The two `vacuumFactor`s combine into their ratio in $\kappa$. The remaining
  named-vector equalities identify the box product with the named standard
  datum via `boxProd_name`, `name_boxIndicator`, and `projOn_vacElem`
  (`LowRankIdentity.lean:183-188`). Lines 189-193 prove the last support and
  determinant identities using `fromBlocks_toBlocks`,
  `det_fromBlocks_zero₂₁'`, and `invOnUnits_mul`, whose multiplicativity is
  available only with the established integral hypotheses
  (`Lib/Weil/GaussSum/ShearInvariance.lean:35-38`).

After these calculations and the final `field`/`ring` normalization at lines
181 and 193, the inner integral has been shown to equal

$$
 \rho(h)\,\kappa\epsilon\nu_{\rm bc}(a)\lambda(\mathfrak c)
 \times(\text{the corresponding small orbit integrand}).
\tag{3.11}
$$

Only `integral_const_mul` is used to extract these constants (lines 158,165,
174). Integrating over $y$ gives the premise (3.2) with the constant displayed
before (3.8), and the unfolding lemma supplies the additional factor $R$.
This proves (3.8).

There is no limit or infinite-sum interchange in lines 156-193. The only
sum/integral expansion needed by the larger argument is
`centreCoeff_integral_eq_tsum`, licensed by `HasIntegrableTerms` as described
in Step 3; the only product-integral rearrangement is inside the proved stage
lemma in Step 1. Thus no additional compactness, dominated-convergence, or
trace-class hypothesis has been omitted from this component.

### Step 6: The complementary finite-support case is identically zero

Now suppose `hl` is false. Then $\widehat\rho(h,l)=0$, so the required right
side of (3.2) is zero. Line 194 chooses $k=1$. Lines 194-201 show that every
large orbit integrand whose standard-datum integrality predicate held would
construct a finite block witness contradicting `hl`:

* `witt_Ohat_of_orthonormal`
  (`Lib/Adelic/Witt/SpaceOperations.lean:56-66`) turns the established finite
  orthonormal/integral frame into an integral block matrix;
* `U.mem_range_sum` and the explicitly constructed element `(1,m)/w` identify
  its rational/block-sum form;
* this is exactly the existential condition forbidden by `hl`.

Consequently the outer inner-period integrand is zero for every $y$, hence its
integral is zero. There is no appeal to $\rho\ge0$ or to vanishing of $v$ here;
this is a finite-support contradiction.

### Step 7: Invertible non-represented forms vanish in both alternatives

For the second StandardCoefficients branch, $T$ is invertible and
$\neg\operatorname{RepresentedBy}(t',T)$. The small orbit term vanishes by the
last part of `thetaTerm_stdDatum_spec`: the real Gram transformation at
`LineParabolic.lean:171-172` would otherwise represent $T$ by $t'$. This is
$Z'$ at line 204. For the large term there are two cases.

* If the first alternative of `hz` holds, every nonzero large real slice has
  Gram form represented by $t'$. The large non-representation conclusion $Z$
  therefore makes the coefficient zero.
* If the second alternative holds, apply `centreCoeff_eq_zero_of_not_negative`
  (`New/Exchange/NonnegativeVanishing.lean:21-29`) at lines 202-204. Its twist
  condition is exactly (2.1). Since $t'=-1$, a positive sign $s_i=1$ supplies
  the required positive sign in $t'\oplus s$, and the negative-count equality
  is immediate from $\operatorname{negCount}(t')=B$.

For the remaining strict weight inequality, put $K=N/2$ and
$q=\operatorname{negCount}(s)$. The character $\gamma$ has weight
$K-\mu_v$, because $\nu$ has weight $\mu_v$ and `rankTwist` adds $N/2$
(`Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:43-58`). Since
$\mu_v>0$ and $2q\le N$,

$$
 K-\mu_v<K\le N-q=\operatorname{negCount}(-s),
\tag{3.12}
$$

using `negCount_neg_add`
(`Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:126-133`). This is
strict even when $q=K$; it is not the weaker non-strict weight bound. The
nonnegative-vanishing hypotheses, including invertibility and
non-representation, are therefore all met. Both sides of the coefficient
identity vanish, which is the final `erw` at lines 202-205.

### Step 8: Reassemble `StdExchange` and normalize its scalar

The coefficient dichotomy in Steps 5-7 discharges
`apply_stdColDatum_eq_zero`. Equation (3.6) then proves the required equality
of theta-integral functions for every integral standard $z$. The quantifier
order is the one in `StdExchange`: $C$ was fixed before $\mathfrak c$;
$c_{\mathfrak c}$ is chosen afterward; the standard datum is last.

For the scalar equation, the $L$-value exponent in `StdExchange` is

$$
 (N+B)-M/2=(N+B)-(N+2B)/2=N/2.
\qquad
\tag{3.13}
$$

All subtraction/division here is integer arithmetic, as required by
`lValueProdInt`; parity of $N$ makes the half-rank identities unambiguous. Also
$\Lambda_{\mathfrak c}(N/2)>0$ by `lValueProdInt_pos`
(`LargeSideConstantTerm.lean:31-33`). By (3.5), unit modulus of $\epsilon$ and
$\nu_{\rm bc}(a)$, and commutativity of multiplication,

$$
\begin{aligned}
C\|c_{\mathfrak c}\|^2
&=\|R\kappa\|^{-2}\bigl(\|R\kappa\|\,
       \|\lambda(\mathfrak c)\|\bigr)^2\\
&=\|\lambda(\mathfrak c)\|^2\\
&=\Lambda_{\mathfrak c}(N/2)
  \left(\frac{\|\lambda(\mathfrak c)\|^2}
        {\Lambda_{\mathfrak c}(N/2)}\right).
\end{aligned}
\tag{3.14}
$$

The source performs these final simplifications at line 137 using
`D.card_eq` and positivity of `lValueProdInt`. Together with $v,v'$ rapid, the
standard-data identity and (3.14) are exactly line 122.

**Nonvanishing distinction.** The unfolding factor $R$ and the fixed product
$R\kappa\epsilon\nu_{\rm bc}(a)$ are nonzero. The source expression
$c_{\mathfrak c}=R\kappa\epsilon\nu_{\rm bc}(a)\lambda(\mathfrak c)$ is nonzero
if $\lambda(\mathfrak c)\ne0$, but `stdExchange_of_periods` does not assume the
latter. No positivity of a Tamagawa constant and no nonzero sequential scalar
in `one_square` is inferred from (3.14). Those are different scalars and
require their own arguments.

## 4. Source map

All ranges refer to the pinned compact source.

| Item | Exact source | Role above |
|---|---|---|
| `thetaOnRealData` | `New/Exchange/LowRankIdentity.lean:19-22` | Definition (2.2) |
| Standard orbit terms, integrability, support, non-representation criterion | `LowRankIdentity.lean:24-61`, especially `31-40` | (3.7), Steps 3 and 7 |
| Box-product factorization | `LowRankIdentity.lean:63-71` | Interpretation after (2.5); used by m2 |
| Equal-rank constancy in the group variable | `LowRankIdentity.lean:73-86` | Background for the m2 period, not assumed here |
| `equalRankThetaRatio` | `LowRankIdentity.lean:88-91` | Related later instantiation, not silently inserted into `hc` |
| `StdExchange` quantifier order and target twists | `LowRankIdentity.lean:96-99` | §2.4 and Step 8 |
| Assigned statement, `hc`, `hz`, conclusion | `LowRankIdentity.lean:107-122` | §2 |
| Cutoff extension and $R$ | `LowRankIdentity.lean:123-126` | Step 1 |
| $a,\kappa,C,c_{\mathfrak c}$ | `LowRankIdentity.lean:127-137` | Steps 2 and 8 |
| Equivariant-difference reduction | `LowRankIdentity.lean:133-142` | Step 2 |
| Large/small standard orbit data | `LowRankIdentity.lean:143-148` | Step 3 |
| Stabilizer and full-quotient unfoldings | `LowRankIdentity.lean:149-155` | Step 4 |
| True finite-support branch | `LowRankIdentity.lean:156-193` | Step 5 |
| False finite-support branch | `LowRankIdentity.lean:194-201` | Step 6 |
| Non-represented/sign branch | `LowRankIdentity.lean:202-205` | Step 7 |
| Splitting rank identity | `Lib/Weil/MixedModel/ZeroTerm.lean:56-66` | $M=N+2B$, (3.13) |
| Adapted splitting | `Lib/Weil/MixedModel/AdaptedSplitting.lean:86-90` | Orthonormal/integral frame input |
| `realSlice` | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:14-20` | (2.4)-(2.5) |
| Theta integral/target bounds | `ThetaIntegralLaws.lean:47-50,52-84` | Measures and continuity inputs |
| `rankTwist`, `pairWeil`, `pairTheta` | `Lib/Weil/Construction/PairDefs.lean:276-301` | Character normalization |
| Splitting of the rank twist | `Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:39-40` | (2.1) |
| Standard-row invariance | `LargeSideConstantTerm.lean:42-50` | Step 5, item 1 |
| $L$-value product and positivity | `LargeSideConstantTerm.lean:21-33` | (3.14) |
| Real pair action | `Lib/Weil/DualPair/PairReal.lean:28-43,94-107` | (2.3), Step 5, item 5 |
| `stdRowDatum`, `stdColDatum` | `Lib/Weil/GaussSum/ShearInvariance.lean:40-57` | Standard data and integral determinants |
| Unit-modulus standard-frame conversion | `New/Exchange/StableSpaces.lean:15-21` | $\epsilon$ in (3.5) |
| Difference functional | `New/Exchange/ExchangeDifference.lean:14-29` | (3.6) |
| Standard coefficient reduction | `New/Exchange/StandardCoefficients.lean:14-29` | Step 2 dichotomy |
| Stage-unfolding theorem | `Lib/Adelic/QuotientMeasure/CocompactIntegrable.lean:38-59,60-76` | (3.2)-(3.3), $R\ne0$ |
| Stabilizer unfolding | `Lib/Weil/DualPair/FourierCoefficient.lean:142-174` | Step 4 |
| Vacuum scalar nonzero | `FourierCoefficient.lean:24-28` | $\kappa\ne0$ |
| Quotient measure | `Lib/Adelic/Reduction/Defs.lean:30-40` | Measure normalization |
| Finite Haar normalization | `Lib/Adelic/Unitary/SpaceDefs.lean:107-119,248-256` | `Kf` mass one |
| Block-sum closed embedding | `Lib/Adelic/Unitary/SpaceBasic.lean:30-35` | Input to stage unfolding |
| Split tame character/readings/named data | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:27-35,41-49,67-88,104-129` | Character/datum conventions |
| `RepresentedBy` and real Gram compatibility | `LineParabolic.lean:160-172` | `hz`, Step 7 |
| Circle-valued base change | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:21-27,48-52` | Modulus-one character factor |
| `spaceChar` expansion and `baseChange_upsilonU1` | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:48-52`; `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:60-62` | (3.9a), base-change cancellation |
| Global finite-character quotient | `Lib/Weil/MixedModel/EquivariantCoefficients.lean:151-158` | (3.10) |
| Idele modulus | `Lib/Adelic/Adeles/AdelicAbs.lean:13-26,39-43` | Step 5 modulus calculation |
| Nonnegative vanishing statement | `New/Exchange/NonnegativeVanishing.lean:17-29` | Step 7 |
| Weight of `rankTwist` | `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:43-58` | (3.12) |
| Negative-sign count | `Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:126-133` | (3.12) |
| Rapid-datum definition | `Lib/Weil/Fock/MixedFockModel.lean:21-40` | §2.4 |

## 5. Checks run and outputs

1. Source commit:

   ```text
   git -C .scratch/grh-lean/grh-compact rev-parse HEAD
   72fead102f663d5c7a407964a13dc0cf9d977207
   ```

2. Active toolchain:

   ```text
   lean --version
   Lean (version 4.33.1, x86_64-unknown-linux-gnu,
     commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
   ```

3. Independent file `PeriodScalarCheck.lean`, in this member directory, checks
   four mathematical calculations:

   * (3.13), directly over `ℕ`/`ℤ` with natural-number casts and `2 ∣ N`;
   * (3.14) before inserting $\Lambda$, including the need for
     $R\kappa\ne0$;
   * $\|l\|^2=\Lambda(\|l\|^2/\Lambda)$ for $\Lambda\ne0$;
   * the strict inequality (3.12) over the integers.

   Final command and result:

   ```text
   lean PeriodScalarCheck.lean
   # exit code 0; no diagnostics; PeriodScalarCheck.log is empty (0 bytes)
   ```

   SHA-256 of the checked file:
   `c74b0e41d48ec5d11339079b43141d24adb54348a5696ac82d45d645362fb497`.

These are small standalone active-Lean checks of arithmetic and scalar algebra.
They do **not** import the pinned compact project, elaborate
`stdExchange_of_periods`, or claim compatibility with compact Lean 4.35.0. No
compact build, remote submission, or write to shared project/Prove2Me files
was performed.

## 6. Verdict

**CLOSED for the assigned m1 component.** The exact period hypothesis,
including its quantifier order, support condition, quotient measure, real pair
weights, determinant normalization, and auxiliary sign disjunction, has been
expanded. Its use in `stdExchange_of_periods` is derived through the two
stabilizer unfoldings, the true/false finite-support branches, the explicit
character and vacuum-factor cancellation, the non-represented vanishing
argument, and the final rank/scalar normalization. The nonzero roles of $R$ and
$\kappa$ are separated from the possible vanishing of
$\lambda(\mathfrak c)$ and from `one_square`.

This verdict does not close the separate m2 analytic component: producing the
particular Witt frame, real data, and cutoff that satisfy (2.5) in
`RealPair.lean:56-131` remains that component's task. There is no additional
m1 residual hidden behind a literature citation or an unexpanded positivity
claim.
