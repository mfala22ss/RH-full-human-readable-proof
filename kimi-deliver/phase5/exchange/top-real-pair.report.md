# Phase 5, Step 4c — `ch3-exchange`, member m2

## 1. Assigned component and exact range

**Component.** Top standard exchange B: the local Witt-frame and cutoff construction, the verification of the period hypothesis `hc`, and the support alternative `hz` in

- `src/New/Exchange/RealPair.lean:56-131`, `exists_stdExchange_top`. The declaration's terminal `field` discharger is on line 132, which I also read and expand below; this resolves the off-by-one between the assigned range and the physical end of the proof.

To make that argument self-contained at the level of its two custom real-analysis inputs, I also expand

- `RealPair.lean:19-35`, `exists_rapid_with_realSlice`, especially its zero-term and measure computation;
- `RealPair.lean:40-54`, `exists_contDiff_witt`, its smooth local Witt-frame construction.

The target period hypothesis is `src/New/Exchange/LowRankIdentity.lean:111-122` (in particular `113-121`). I do not reprove `stdExchange_of_periods` itself; that is the separate m1 component. I also do not replace any custom argument by a literature exchange theorem.

**Provenance.** All paths below are relative to the pinned compact root. I verified its HEAD as

```text
72fead102f663d5c7a407964a13dc0cf9d977207
```

No shared source was edited, and no remote submission was made.

## 2. Corrected plain statement

### 2.1 Statement and quantifier order

Let `D : X.Splitting W₁ b` be adapted, let `D₁ : W₁.Splitting W Unit` be adapted, and assume that $N:=\#n$ is even. Write $V=V'\oplus W_1$. Let $v$ be a rapid real datum for $(W_1,V')$, and let $v_1$ be a rapid real datum for $(W_1,W_1)$. Then `exists_stdExchange_top` constructs two real data $x,x'$, with types respectively appropriate to $(X,V)$ and $(X,V')$, such that

1. the opposite zero slice is exactly the prescribed datum:
   $$\operatorname{realSlice}(D^{\mathrm{symm}},V',0,x')=v;$$
2. `StdExchange X (V'.sum W₁) V' μ σ' x x' (equalRankThetaRatio W₁ · v₁)` holds.

There is no intermediate choice depending on a tame character before the choice of $x,x'$. Expanding `StdExchange` (`LowRankIdentity.lean:96-99`), the conclusions after $x,x'$ are rapidity of both data, followed by
$$\exists C\in\mathbb R,\ \forall\mathfrak c:\mathrm{SplitTameChar}(E,\mu),\
\exists c_{\mathfrak c}\in\mathbb C,$$
with the scalar norm identity and standard-datum theta identity stated there, universally quantified afterward over the integral matrix `z`. In particular, this declaration does **not** assert $C\ne0$ or $c_{\mathfrak c}\ne0$. The nonzero cutoff normalization $\kappa$ constructed below is not the exchange scalar $c_{\mathfrak c}$, and nothing here identifies or proves nonzero the possibly zero sequential scalar in `one_square`.

For the period calculation put
$$\mathcal L_{\mathfrak c}:=
 \operatorname{thetaLarge}(W_1,W_1,\mathfrak c,v_1,
   \operatorname{stdColDatum}(\mathfrak c.\chi,1),1).$$
By `LowRankIdentity.lean:88-91`, the normalization in the conclusion is exactly
$$\operatorname{equalRankThetaRatio}(W_1,\mathfrak c,v_1)=
 \frac{\|\mathcal L_{\mathfrak c}\|^2}
 {\operatorname{lValueProdInt}(\mathfrak c,N/2)}.$$
The proof of `hc` takes $\mathcal L_{\mathfrak c}$ as its function `l`; `stdExchange_of_periods` then supplies the stated norm-squared normalization.

### 2.2 The period identity to be verified

Let
$$\gamma_{\mathfrak c}=\operatorname{rankTwist}(\nu_{\mathfrak c}^{-1},n)
 =\nu_{\mathfrak c}^{-1}\upsilon^{N/2},$$
as in `Lib/Weil/Construction/PairDefs.lean:276-287`. For each $\mathfrak c$ and each archimedean unitary element $h$, one must find an adelic pair $p$ such that, after the subsequent universal quantification over $B$, the infinite unit $z$ with $\det(B_v)=z_v$, and over $\beta,f,x,g,y$, the integral over $[U(W_1)]$ in `LowRankIdentity.lean:113-120` has the form
$$\rho(h)\frac{\mathcal L_{\mathfrak c}}
 {\nu_{\mathfrak c,\mathrm{BC}}(z_\infty)\,\vert z_\infty\vert_{\mathbb A}^{N/2}}
 \times(\text{the small `thetaOnRealData` value}).$$
Here $z_\infty=z.\mathrm{map}(\mathrm{inl})$ is the infinite-only idele and
$\vert z_\infty\vert_{\mathbb A}^{N/2}$ abbreviates the source expression
$(\sqrt{\operatorname{ideleAbs}(z_\infty)})^N$. The outer real representation
$$\operatorname{realPairWeil}(N/2-\mu,0)(1,p_\infty h)$$
around the large real slice is essential (`LowRankIdentity.lean:117-118`). It is not optional notation: it cancels the opposite Witt-frame operator in the constructed slice.

The large finite datum is the box product of $f$ and the standard `stdColDatum`; the small datum is $f$. The pair twists on the large side are $(\gamma_{\mathfrak c},\gamma_{\mathfrak c}\beta)$; after box-product separation they are $(\gamma_{\mathfrak c},\beta)$ on the small side and $(\gamma_{\mathfrak c},\gamma_{\mathfrak c})$ on the equal-rank side (`LowRankIdentity.lean:63-71`).

## 3. Full derivation

### 3.1 Real formulas used throughout

For real data, `realSlice D V x` is the slice at the real part of $x$ in the adapted mixed model (`Lib/Weil/DualPair/ThetaIntegralLaws.lean:14-20`). On a pair of real unitary points $(a,b)$, `realPairWeil γ γ' (a,b)` is
$$\left(\prod_w\det(b_w)^{\gamma_w}\det(a_w)^{-\gamma'_w}\right)
 \operatorname{realWeil}(\operatorname{pairHomInf}(a,b)),$$
where $\operatorname{pairHomInf}$ applies $Z\mapsto b_wZ a_w^{-1}$ at every infinite place (`Lib/Weil/DualPair/PairReal.lean:23-37`). In this component $\gamma'=0$, so only the target determinant power occurs. The representation law
$\Omega(a)\Omega(b)=\Omega(ab)$ is the `rep_apply_apply` identity from `Lib/General/Analysis/OstrowskiTaussky.lean:63-67`.

The real external product `realBoxProd` is tensor product after the coordinate splitting induced by `realSigns_comp_split homSigns_sum_target` (`Lib/Weil/Fock/FockTensor.lean:144-155`). The mixed-model section criterion is exact (`Lib/Weil/MixedModel/RapidSections.lean:15-18`): if $\tau$ is smooth and compactly supported, $u$ has smoothly varying unitary matrices, and $\xi$ is rapid, then there is a rapid $\Phi$ satisfying
$$\Phi[a]=\tau(a)\,\operatorname{realWeil}(u(a))\xi\qquad(a\in\text{slice coordinates}).$$
The source's proof of this criterion constructs $\Phi$ by a Fourier integral and proves all weighted moment bounds (`RapidSections.lean:19-75`). Below I will only use this exact conclusion, with two checks for $\tau,u,\xi$ whose proofs are part of `RealPair.lean`.

### 3.2 Smooth local Witt frames (`RealPair.lean:40-54`)

Let $J^*=J$, let $X$ have $b$ columns, and assume $H=X^*JX$ has nonzero determinant. Define
$$W=H^{-1}X^*,\qquad L(a)=(aXW-XWa^*)J,\qquad p(Y)=I-(X-Y)WJ.$$
Two basic identities are
$$WJX=H^{-1}X^*JX=I,\qquad p(Y)X=Y.$$
Because $J$ and $H$ are hermitian, $XW=XH^{-1}X^*$ is hermitian. It follows that
$$L(a)^*=-L(a),$$
and hence $L(a)^*J+JL(a)=0$. Thus $e^{L(a)}$ belongs to $U(J)$ (`Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:21-29`). The map $L$ is real-linear and smooth, and $p$ is affine.

To obtain a frame mapping $X$ to a varying $Y$, invert not merely the exponential but
$$F(a)=e^{L(a)}(a-L(a)).$$
Since $L(I)=0$, one has $F(I)=I$. If $L'$ is the derivative of $L$ at $I$, then
$$DF_I=(e^{L})'(I)\cdot I+e^{L(I)}(I-L')=L'+I-L'=I.$$
These are precisely the two derivative factors assembled at `RealPair.lean:46-50`. The inverse function theorem gives a local inverse $A$ near $I$; `exists_contDiff_eventuallyEq` replaces it by a globally smooth function, still a local inverse near $I$ (`Lib/General/LinearAlgebra/SmoothMatrices.lean:127-135`). Set
$$K(Y)=\exp L(A(p(Y))).$$
For $Y$ sufficiently near $X$, $p(Y)$ is near $I$ and therefore
$$K(Y)\,[A(p(Y))-L(A(p(Y)))]=p(Y).$$
Right-multiply by $X$ and put
$$c_Y=[A(p(Y))-L(A(p(Y)))]X.$$
The result is $K(Y)Xc_Y=Y$. The map $Y\mapsto K(Y)$ is globally smooth with values in $U(J)$; the frame relation is only asserted in the specified neighbourhood of $X$. This is exactly the conclusion at `RealPair.lean:40-42`, with $K(Y)$ written there as $(kY).1.1$; `51-54` is this inverse-function and right-multiplication argument.

### 3.3 The prescribed opposite slice (`RealPair.lean:19-35`)

This supporting lemma uses real weighted moments
$$\operatorname{mom}_N(v)=
 \int (1+\|y\|)^N\|v(y)\|\,dy,$$
with $dy$ equal to Lebesgue measure divided by $\pi^{\#coordinates}$ (`Lib/Weil/Fock/MixedFockModel.lean:21-40`; `Lib/General/LinearAlgebra/HaarUnique.lean:26-30`). Rapidity says all these moments are finite.

Let $\tau\ge0$ be smooth, compactly supported, and nonzero at $Y_0$. Its integral with respect to this real measure is strictly positive:
$$I_\tau=\int\tau>0$$
(`RealPair.lean:23-24`). Choose $\kappa$ with $\kappa I_\tau=1$; explicitly, $\kappa$ is the complex reciprocal of $I_\tau$. Apply the mixed-model section criterion to $\tau\kappa$, the constant unitary $1$, and the rapid datum $v$ (`25-26`). This gives a rapid $\Lambda$ and all slice formulas
$$\Lambda[a]=(\tau(a)\kappa)\operatorname{realWeil}(1)v.$$

It remains to explain why its opposite zero slice is $v$, rather than $(\tau(0)\kappa)v$. For an arbitrary finite test datum $F$, injectivity of the real vacuum pairing reduces the required equality to an equality after `integrated` and the opposite zero term (`Lib/Weil/DualPair/FourierCoefficient.lean:24-37`). The computation at `RealPair.lean:26-35` is as follows.

1. `zeroTerm_integrated` expresses the zero term of an integrated datum using its real zero slice (`FourierCoefficient.lean:58-67`).
2. For the splitting with the two isotropic frames exchanged, the zero term is the integral of all mixed slices:
   $$(D^{\mathrm{symm}}.\mathrm{homSource}).\mathrm{zeroTerm}(F)
    =\int_a(D.\mathrm{homSource}).\mathrm{mixedTerm}(a,F)\,da$$
   (`Lib/Weil/DualPair/PairSplitting.lean:219-226`). This is the two uses of `symm_homSource_zeroTerm_eq_integral` at `RealPair.lean:27-28`.
3. The continuous linear `integrated` map commutes with the Bochner integral (`28`). No unproved sum-integral interchange is involved.
4. Compare the additive Haar measure with the translate of `vacuumMeasure` by `star (adaptedHomBasis b V')`. Left-invariant Haar measures differ by a scalar, and `integral_domSMul` performs the corresponding change of variables (`29-31`). The definition of `vacuumMeasure` is the image of real times lattice measure under `adelicSum` (`Lib/Weil/Construction/ThetaFunctional.lean:133-139`); `adaptedHomBasis` is the adelic Kronecker frame in `Lib/SiegelWeil/SingularForms/AdaptedHom.lean:153-160`.
5. `adelicSum` is measure preserving, so its integral is the real-finite product integral (`Lib/Weil/Construction/OrthogonalSum.lean:82-90`). Its coordinate formula contains `scaleIdele E` (`Lib/Weil/MixedModel/AdelicSum.lean:252-263`). These are the product-integral and coordinate simplifications at `RealPair.lean:33-34`; they account for the archimedean coordinate convention rather than silently dropping a scale factor.
6. After substituting the slice formula for $\Lambda$, all the finite/test factors are identical. The only remaining numerical comparison is
   $$\kappa\int\tau=1,$$
   established by `integral_mul_const`, `integral_ofReal`, and the chosen reciprocal at `35`.

Therefore `eq_of_integrated_zeroTerm_eq` gives
$$\operatorname{realSlice}(D^{\mathrm{symm}},V',0,\Lambda)=v.$$
No positivity of $v$, no quotient measure, and no nonvanishing of a theta value is used.

### 3.4 The smooth inverse, the cutoff, and the retraction coordinate (`RealPair.lean:63-82`)

Write $N=2j$, as supplied by evenness at `63`. Set $M_w=\operatorname{Int.toNat}(\mu_w)$. When a `SplitTameChar` is present, $\mu_w>0$, so after the lift at `109` one may identify $\mu_w$ with the natural number $M_w$.

Define
$$J=\operatorname{signMatrix}(t'\oplus s),\qquad
 X_0=\binom{I_b}{0},\qquad T=\operatorname{signMatrix}(t').$$
Then $X_0^*JX_0=T$ and $\det T\ne0$. Apply §3.2 at $X_0$ to obtain a smooth $K(Y)\in U(J)$, defined globally but satisfying the Witt-frame relation only near $X_0$. Also extend matrix inversion at $T$ to a globally smooth $\gamma$ with
$$\gamma(H)=H^{-1}$$
for $H$ near $T$ (`RealPair.lean:67-69`). The local smoothness of inversion follows from the adjugate formula and $\det T\ne0$.

Choose a neighbourhood of the constant frame $X_0$ on which, at every infinite place simultaneously,

- $K(Y)X_0C=Y$ for some $C$ (the local Witt conclusion);
- $\gamma(Y^*JY)=(Y^*JY)^{-1}$;
- $\det(Y^*JY)\ne0$.

The bump-function theorem gives a smooth $\sigma$ with compact support whose topological support lies in that neighbourhood, $0\le\sigma\le1$, and $\sigma(X_0)=1$ (`71-73`; `Mathlib/Analysis/Calculus/BumpFunction/FiniteDimension.lean:43-50`). Here and below, $\sigma$ is a bump on frames, not a theta datum and not the parameter `σ'`.

Define the coordinate and inverse-action maps at `74-77`:
$$\mathsf z(X)=X\,\gamma(X^*JX)(X^*JX_0),\qquad
 \mathsf w(Y,X)=K(Y)^{-1}X.$$

The key local property at `78-82` is:

> If $\sigma(\mathsf z(X))\ne0$, then for each infinite place there is $c$ such that
> $$K(\mathsf z(X))X_0c=X,\qquad c^*Tc=X^*JX.$$

For completeness, here is the matrix calculation omitted by the proof's final simplifier. Put $Y=\mathsf z(X)$, $H=X^*JX$, $Q=X^*JX_0$, and $U=\gamma(H)Q$. Then
$$Y=XU,$$
and support at $Y$ supplies a Witt relation and a nondegeneracy statement
$$K(Y)X_0C=Y,\qquad \det(Y^*JY)\ne0.$$
Unitarity of $K(Y)$ gives $Y^*JY=C^*TC$. Since $\det T\ne0$, the determinant of this Gram matrix is a nonzero multiple of $|\det C|^2$; hence $C$ is invertible. Since $X_0$ has a left inverse and $K(Y)$ is invertible, $Y=K(Y)X_0C$ has full column rank. Now $U$ is square and $Y=XU$, so $Y$ having full column rank forces $U$ to be invertible as well (if $Uv=0$, then $Yv=0$, hence $v=0$). Set $c=CU^{-1}$. Then
$$K(Y)X_0c=K(Y)X_0C\,U^{-1}=Y U^{-1}=XUU^{-1}=X.$$
Finally, substitution of $X=K(Y)X_0c$ and unitarity of $K(Y)$ give
$$X^*JX=c^*X_0^*K(Y)^*JK(Y)X_0c=c^*Tc.$$
This proves property `P` in the source. In particular, it does not assume an additional inverse formula for $\gamma(H)$: invertibility of the whole square factor $U=\gamma(H)Q$ follows from full column rank of $Y$. The inverse formula for $\gamma$, when needed later, comes separately from support at the matrix whose Gram matrix is being evaluated.

### 3.5 The datum $x'=\Lambda'$ (`RealPair.lean:83-87`)

Let `cuL` be the continuous linear curry/reindex equivalence of `74-75`; it converts raw mixed-slice coordinates to an infinite-place family of matrices. For a square archimedean matrix family $B$, define the nonnegative cutoff
$$a(B)=\sigma(X_0B)\,
 \left\|\prod_w\det(B_w)^{\,j+M_w}\right\|^2,$$
and then precompose with `cuL` as in `83-85`.

Smoothness follows from smoothness of $\sigma$ and polynomial determinant powers. Compact support is not obtained by treating the determinant factor as compactly supported: if $a(B)\ne0$, then $\sigma(X_0B)\ne0$, so $X_0B$ lies in the compact support of $\sigma$. Since $X_0^*X_0=I$, applying $X_0^*$ recovers $B$ as a continuous image of that compact set. This is exactly the `kσ.image_auto ... closure_of_subset` argument at `85-87`. Nonnegativity and
$$a(I)=\sigma(X_0)=1\ne0$$
complete the hypotheses of §3.3. The resulting $\kappa,\Lambda'$ satisfy
$$\Lambda'\text{ is rapid},\qquad
 \operatorname{realSlice}(D^{\mathrm{symm}},V',0,\Lambda')=v,$$
and, for every square matrix family $B$,
$$\operatorname{realSlice}(D,V',B,\Lambda')
 =\sigma(X_0B)A_{\det}(B)\kappa\,\operatorname{realWeil}(1)v,$$
where
$$A_{\det}(B)=\left\|\prod_w\det(B_w)^{j+M_w}\right\|^2.$$
The `realWeil(1)` action is the identity and can be simplified to $v$ at the final application.

### 3.6 The large datum $x=\Phi$ (`RealPair.lean:88-104`)

Set $V=v\boxtimes v_1:=\operatorname{realBoxProd}(v,v_1)$ and define
$$\begin{aligned}
\tau(Y,X)={}&\sigma(Y)\sigma(\mathsf w(Y,X))\,
 Q(\mathsf w(Y,X))\,\kappa\\
 &\cdot \operatorname{realPairWeil}(j-M,0)(1,K(Y))V,
\end{aligned}$$
where
$$Q(Z)=\prod_w\det((Z_w.\mathrm{toRows}_1)^*)^{2M_w}.$$
The two nested scalar actions in `88-89` are simply the scalar shown here. Expanding `realPairWeil` moves its determinant multiplier into this scalar; the remaining unitary matrix is exactly smooth in $(Y,X)$ (`92-100`). Matrix inversion is smooth on support; in fact the unitary inverse formula $K^{-1}=JK^*J$ expresses it directly by smooth entries, which is what the simplification at `95` uses.

For the section criterion, the support proof must include the possibility that the representation vector vanishes. If $\tau(Y,X)\ne0$, then both $\sigma(Y)$ and $\sigma(\mathsf w(Y,X))$ are nonzero. Hence $Y$ and $Z=\mathsf w(Y,X)$ lie in the compact support of $\sigma$, and
$$X=K(Y)Z.$$
Thus $(Y,X)$ lies in the continuous image of the compact product of the two supports under $(Y,Z)\mapsto K(Y)Z$ (`96-100`). This gives compact support after `cuL.symm` as well.

Finally, $V=v\boxtimes v_1$ is rapid. The source proves the needed weighted-moment estimate by unwrapping its Heisenberg/Fock integral: `weightedNorm_integral_le` bounds moments of an integral by the integral of moments, `lintegral_weightedNorm_smul_le` bounds the output by an input weighted moment, and `weightedNorm_realHeisOp_le` supplies the polynomial factor. The unitary coordinate change has bounded multiplier. Iterating these estimates at `101-104` gives
$$\operatorname{mom}_N(v\boxtimes v_1)\le
 \operatorname{mom}_N(\mathrm{vacVector})\,
 \operatorname{mom}_N(v_1)\,\operatorname{mom}_N(v)<\infty,$$
with the source's fixed ordering of the factors; hence every moment is finite. The exact analytic inequalities are at `Lib/Weil/Fock/MixedFockModel.lean:58-77,120-124`.

The section criterion therefore gives a rapid $\Phi$ with
$$\Phi[\operatorname{cuL}^{-1}(X)]=\tau(\mathsf z(X),X).$$
Set $x=\Phi$, $x'=\Lambda'$. These are the two data used at `105`.

### 3.7 The cutoff $\rho$ and the support alternative (`RealPair.lean:105-108`)

For $h\in G_\infty(t'\oplus s)$, define
$$\rho(h)=\sigma(\mathsf z(h^{-1}X_0)).$$
Then $0\le\rho$ because $0\le\sigma$. At $h=1$, $X_0^*JX_0=T$ and $\gamma(T)=T^{-1}=T$, hence $\mathsf z(X_0)=X_0$. Continuity and $\sigma(X_0)=1$ give a neighbourhood of $1$ on which $\rho(h)\ne0$, exactly `h₁` at `106-107`. Rapidity of $\Phi$ and $\Lambda'$ supplies `R` and `r`.

For `hz`, choose the first alternative. Suppose the large real slice at an adelic frame $X_{\mathbb A}$ is nonzero. By the slice formula in §3.6, its value is $\tau(\mathsf z(X_\infty),X_\infty)$; if $\sigma(\mathsf z(X_\infty))$ were zero, this slice would be zero. Therefore §3.4 applies at every infinite place and yields $c_w$ with
$$c_w^*Tc_w=(X_w)^*JX_w.$$
By `gram_map_real` (`Lib/ClassField/HeckeCharacter/LineParabolic.lean:160-172`), this is precisely
$$\operatorname{RepresentedBy}(t',X_{\mathbb A}^*
 \operatorname{stdForm}(E,t'\oplus s)X_{\mathbb A}).$$
No second, negative-signature alternative and no hidden positivity hypothesis is needed.

### 3.8 Choosing $p$ and trivializing the Witt action (`RealPair.lean:109-124`)

Fix $\mathfrak c$ and $h$. Write
$$A=h^{-1}X_0,\qquad Y=\mathsf z(A).$$
The existential $p$ is chosen before $B,z,\beta,f,x,g,y$. If $\sigma(Y)=0$, the eventual identity is zero on both sides; the source handles arbitrary choices uniformly by `choose!` and splits on $\sigma(Y)=0$ at `125`. In the nonzero case, §3.4 supplies $u_w$ (first called `c_w` there) such that
$$K(Y_w)X_0u_w=A_w,\qquad u_w^*Tu_w=A_w^*JA_w.$$
But $h_w$ is unitary and $A_w=h_w^{-1}X_0$, so $A_w^*JA_w=T$. Hence $u_w\in U(T)$ (`111-112`). Thus
$$K(Y)X_0u=A.$$

The first block of columns of $hK(Y)\operatorname{diag}(u,1)$ is
$$hK(Y)X_0u=hA=X_0.$$
`U.mem_range_sum` therefore supplies $q_w$ with
$$\operatorname{diag}(1,q_w)=h_wK(Y_w)\operatorname{diag}(u_w,1)$$
(`113-115`; `Lib/Adelic/Unitary/SpaceBasic.lean:18-28`). Choose, as at `116`,
$$p=((u,1),(q^{-1},1)).$$
Its relevant archimedean matrix is $\mathcal A=\operatorname{diag}(u,q^{-1})h$. The block identity yields
$$\mathcal A K(Y)=1,\qquad\text{equivalently}\qquad K(Y)=\mathcal A^{-1}.$$
This is the `hq` identity used at `130-131`.

Now let $B_w$ be the archimedean part of $B$, and define the frame
$$X_w=A_wu_w^{-1}B_w,$$
which is `x` at `117`. Since $A=K(Y)X_0u$,
$$X=K(Y)X_0B.$$
On the other hand, $\mathcal A^{-1}X_0B$ has the same value, so this is exactly the archimedean matrix in the real slice in `hc` (`118-120`). Consequently
$$\mathsf w(Y,X)=K(Y)^{-1}X=X_0B.$$

I also need $\mathsf z(X)=Y$. The two cases at `120-124` are important:

- If $\sigma(\mathsf w(Y',X))=0$ for every auxiliary $Y'$, then both second cutoffs vanish, so $\tau(\mathsf z(X),X)=0=\tau(Y,X)$.
- Otherwise, choose one auxiliary $Y'$ with $\sigma(\mathsf w(Y',X))\ne0$. Its support gives, at every infinite place,
  $$\gamma(H_X)=H_X^{-1},\qquad H_X=X^*JX,$$
  because $\mathsf w(Y',X)^*J\mathsf w(Y',X)=X^*JX$ by unitarity of $K(Y')$. This is why an auxiliary $Y'$ suffices; it need not equal $Y$.

To compute $\mathsf z(X)$, set
$$R=X_0^*K(Y)^*JX_0.$$
From $A=K(Y)X_0u$ and $A^*JA=T$,
$$Y=\mathsf z(A)=K(Y)X_0u\,T\,u^*R=K(Y)X_0TR,$$
using $uTu^*=T$. From $X=K(Y)X_0B$, with $B$ invertible because it belongs to $GL$,
$$X^*JX=B^*TB=H_X,\qquad X^*JX_0=B^*R,$$
and
$$B H_X^{-1}B^*=T.$$
Substitution gives
$$\mathsf z(X)=K(Y)X_0\,B H_X^{-1}B^*R=K(Y)X_0TR=Y.$$
Therefore in all cases
$$\tau(\mathsf z(X),X)=\tau(Y,X).$$
This proves the two slice rewrites at `118-124`, not just their formal equality.

### 3.9 Cancellation of real Weil actions and box-product separation (`RealPair.lean:124-131`)

After the preceding substitutions, the large real vector in `hc` is
$$\operatorname{realPairWeil}(j-M,0)(1,\mathcal A)
 \left[\tau(Y,X)\right].$$
This uses $N/2=j$ and $\mu=M$ after the weight lift. Unfolding $\tau$ and using the representation law gives
$$\operatorname{realPairWeil}(j-M,0)(1,\mathcal A K(Y))V=V,$$
because $\mathcal A K(Y)=1$. The common remaining scalar is
$$\sigma(Y)\sigma(X_0B)Q(B)\kappa.$$
Moreover $X_0B=\operatorname{fromRows}(B,0)$, so its first row block is $B$ and
$$Q(B)=\prod_w\det(B_w^*)^{2M_w}
 =\prod_w\overline{\det(B_w)}^{\,2M_w}.$$
Thus the large real vector is
$$\sigma(Y)\sigma(X_0B)Q(B)\kappa\;(v\boxtimes v_1).$$

Now `thetaOnRealData_boxProd_eq_mul` applies exactly (`LowRankIdentity.lean:63-71`). For fixed $g,y$ and integration variable $\ell$, it gives
$$\Theta_{\mathrm{big}}(\ell)
 =\sigma(Y)\sigma(X_0B)Q(B)\kappa\ S\cdot
 \Theta^{W_1,W_1}_{\gamma,\gamma}
 (v_1,F)(g,\ell),$$
where $S$ is the small `thetaOnRealData` on $v,f,x,(g,y)$ with twists $(\gamma,\beta)$, and $F$ is the standard finite `stdColDatum`. The determinant and character twists are exactly those in that lemma; no new phase is introduced here.

The small real slice on the right-hand side is, by §3.5,
$$\sigma(X_0B)A_{\det}(B)\kappa\,v.$$
Linearity of `thetaOnRealData` gives the corresponding small theta value as
$$\sigma(X_0B)A_{\det}(B)\kappa\,S.$$

### 3.10 The quotient integral and the remaining scalar identity (`RealPair.lean:126-132`)

By definition, `thetaIntegral` is the integral of `pairTheta` over `T.quotMeasure` (`Lib/ClassField/HeckeCharacter/LineParabolic.lean:87-88`). Here `T.quotMeasure = W₁.Γ.qms`; `qms` is Haar/volume weighted by a chosen orbit cutoff (`Lib/Adelic/Reduction/Defs.lean:30-40`; `Lib/General/Measure/SubgroupIntegral.lean:30-47`). There is no change of measure in `RealPair.lean`.

Pull the $\ell$-independent factor out of the Bochner integral. The remaining integral is
$$\operatorname{thetaLarge}(W_1,W_1,\mathfrak c,v_1,
 \operatorname{stdColDatum}(\mathfrak c.\chi,1),g).$$
Evenness of $N$, rapidity of $v_1$, and the adapted line splitting $D_1$ make `thetaLarge_eq_apply_one_of_even_rank` applicable (`LowRankIdentity.lean:73-86`). It identifies this with $\mathcal L_{\mathfrak c}$. This is the only invocation of equal-rank constancy; there is no Fubini step and no additional integral interchange in the final calculation.

Thus the required period equality reduces, after rearranging complex scalars, to
$$Q(B)=\frac{A_{\det}(B)}
 {\nu_{\mathrm{BC}}(z_\infty)\operatorname{ideleAbs}(z_\infty)^{N/2}},$$
where the last expression means the source's $(\sqrt{\operatorname{ideleAbs}})^N$. Set $d_w=\det(B_w)=z_w$. Since $B_w$ is invertible, every $d_w$ is nonzero. The finite-place components of $z_\infty$ are all one. The exact normalizations are:

1. By `AutChar.HasWeight.baseChange_apply_inf` (`Lib/ClassField/HeckeL/AutCharLFunction.lean:53-64`),
   $$\nu_{\mathrm{BC}}(z_\infty)=
    \prod_w\left(\frac{d_w}{\|d_w\|}\right)^{2M_w}.$$
   The factor $2$ in the exponent is part of base change; $\nu$ itself has weight $\mu$.
2. By `ideleAbs_eq_prod_of_v_eq_one` (`Lib/Adelic/Adeles/AdelicAbs.lean:13-26`),
   $$\operatorname{ideleAbs}(z_\infty)=\prod_w\|d_w\|^2.$$
   All these real numbers are positive, so
   $$(\sqrt{\operatorname{ideleAbs}(z_\infty)})^N
    =\left(\prod_w\|d_w\|\right)^N
    =\prod_w\|d_w\|^{2j}.$$
3. Multiplicativity of the complex norm gives
   $$A_{\det}(B)=\prod_w\|d_w\|^{2(j+M_w)}.$$

Consequently the denominator is
$$\left[\prod_w(d_w/\|d_w\|)^{2M_w}\right]
 \left[\prod_w\|d_w\|^{2j}\right],$$
and the asserted scalar equality is
$$\prod_w\overline{d_w}^{\,2M_w}
 =\frac{\prod_w\|d_w\|^{2(j+M_w)}}
 {\left[\prod_w(d_w/\|d_w\|)^{2M_w}\right]
  \left[\prod_w\|d_w\|^{2j}\right]}.$$
It suffices to check it at each $w$, then multiply the nonzero factors. With $r=\|d_w\|$ and $r^2=d_w\overline{d_w}$,
$$\begin{aligned}
\frac{r^{2(j+M)}}{(d_w/r)^{2M}r^{2j}}
&=\frac{r^{2j+2M}}{d_w^{2M}r^{-2M}r^{2j}}
=\frac{r^{4M}}{d_w^{2M}}\\
&=\frac{(d_w\overline{d_w})^{2M}}{d_w^{2M}}
=\overline{d_w}^{\,2M}.
\end{aligned}$$
This is the content of the final `field` calculation at `132`. The division is legitimate because $d_w\ne0$ and $r\ne0$; finite products of these factors are likewise nonzero. Crucially, one does **not** divide by $\kappa$, $\sigma(X_0B)$, $S$, or $\mathcal L_{\mathfrak c}$: these occur as equal factors on both sides and may be zero. Hence no unproved nonvanishing is hidden in the period verification.

Combining the scalar identity with §3.9 gives exactly `hc`, including its denominator and its small real slice. The function `l` in `stdExchange_of_periods` is $\mathfrak c\mapsto\mathcal L_{\mathfrak c}$. Therefore `LowRankIdentity.lean:122` returns standard exchange with
$$\frac{\|\mathcal L_{\mathfrak c}\|^2}
 {\operatorname{lValueProdInt}(\mathfrak c,N/2)}
 =\operatorname{equalRankThetaRatio}(W_1,\mathfrak c,v_1),$$
which is the required conclusion of `exists_stdExchange_top`.

## 4. Exact source map

| Step in this report | Source declaration and exact lines |
|---|---|
| Top statement and output | `New/Exchange/RealPair.lean:56-62`, `exists_stdExchange_top` |
| Smooth Witt-frame input | `RealPair.lean:37-54`, `exists_contDiff_witt`; expanded in §3.2 |
| Prescribed opposite slice | `RealPair.lean:15-35`, `exists_rapid_with_realSlice`; expanded in §3.3 |
| Even rank, base frame and Gram calculation | `RealPair.lean:63-66` |
| Smooth local matrix inverse and Witt map | `RealPair.lean:67-70` |
| Compactly supported bump | `RealPair.lean:71-73`; statement used from `Mathlib/Analysis/Calculus/BumpFunction/FiniteDimension.lean:43-50` |
| `cuL`, $\mathsf z,\mathsf w$ and local representation `P` | `RealPair.lean:74-82`; expanded in §3.4 |
| Cutoff for $\Lambda'$ | `RealPair.lean:83-87`; expanded in §3.5 |
| Definition of $\tau$ | `RealPair.lean:88-89` |
| Smooth compact section and rapidity of $\Phi$ | `RealPair.lean:90-104`; expanded in §3.6 |
| Invocation of `stdExchange_of_periods`, $\rho$, support proof | `RealPair.lean:105-108`; expanded in §3.7 |
| Weight lift and local choice $c,u,q$ | `RealPair.lean:109-115`; expanded in §3.8 |
| Choice of $p$ and transformed frame | `RealPair.lean:116-120` |
| Identification $\mathsf z(X)=Y$ | `RealPair.lean:120-124`; expanded in §3.8 |
| Zero case and final period calculation | `RealPair.lean:125-132`; expanded in §§3.9-3.10 |
| Exact `hc`, including outer real Weil action | `New/Exchange/LowRankIdentity.lean:111-122`, especially `113-120` |
| `StdExchange` quantifier order | `LowRankIdentity.lean:93-99` |
| Equal-rank ratio | `LowRankIdentity.lean:88-91` |
| Box-product theta identity | `LowRankIdentity.lean:63-71`, `thetaOnRealData_boxProd_eq_mul` |
| Equal-rank constancy | `LowRankIdentity.lean:73-86`, `thetaLarge_eq_apply_one_of_even_rank` |
| `thetaOnRealData` | `LowRankIdentity.lean:19-22` |
| Real slice | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:14-20` |
| `realPairWeil`, determinant weight and pair action | `Lib/Weil/DualPair/PairReal.lean:23-37` |
| Integrated real-pair formula | `Lib/Weil/DualPair/PairReal.lean:94-110` |
| `realBoxProd` | `Lib/Weil/Fock/FockTensor.lean:144-155` |
| Mixed-model section criterion | `Lib/Weil/MixedModel/RapidSections.lean:13-18`; proof at `19-75` |
| Weighted moments, rapidity and estimates | `Lib/Weil/Fock/MixedFockModel.lean:21-40,58-77,120-124` |
| Smooth global extension near a point | `Lib/General/LinearAlgebra/SmoothMatrices.lean:127-135` |
| Representation composition law | `Lib/General/Analysis/OstrowskiTaussky.lean:63-67` |
| Rank twist, pair character, pair Weil and pair theta | `Lib/Weil/Construction/PairDefs.lean:276-301` |
| Tame character and its local character | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:27-35,104-129` |
| Theta integral | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:83-88` |
| Real sign representation and `gram_map_real` | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:160-172` |
| Base-change character at infinity | `Lib/ClassField/HeckeL/AutCharLFunction.lean:53-64` |
| Idele absolute value and infinite product formula | `Lib/Adelic/Adeles/AdelicAbs.lean:13-26` |
| Block decomposition and `U.mem_range_sum` | `Lib/Adelic/Unitary/SpaceBasic.lean:18-28`; `Lib/Adelic/Witt/SpaceOperations.lean:125-153` |
| Splitting and exchange of isotropic frames | `Lib/Weil/MixedModel/ZeroTerm.lean:54-66,103-107` |
| Opposite zero term as an integral | `Lib/Weil/DualPair/PairSplitting.lean:219-226` |
| Zero term of integrated data | `Lib/Weil/DualPair/FourierCoefficient.lean:24-37,58-67` |
| `vacuumMeasure` and `adelicSum` normalization | `Lib/Weil/Construction/ThetaFunctional.lean:133-139`; `Lib/Weil/Construction/OrthogonalSum.lean:82-90`; `Lib/Weil/MixedModel/AdelicSum.lean:252-263` |
| Real measure | `Lib/General/LinearAlgebra/HaarUnique.lean:26-30` |
| Quotient measure | `Lib/Adelic/Reduction/Defs.lean:30-40`; `Lib/General/Measure/SubgroupIntegral.lean:30-47` |

## 5. Checks run and outputs

The working directory contains `Checks.lean` and `Checks.log`. The Lean file checks two independent pieces of active-Mathlib algebra:

- the per-place power identity with a nonzero complex $d$, a nonzero $r$ satisfying $r^2=d\overline d$;
- the specialization $(\|d\|:{\mathbb C})^2=d\overline d$.

Commands and outputs:

```text
$ git -C ../../../.scratch/grh-lean/grh-compact status --short
<no output>
```

```text
$ lean Checks.lean 2>&1 | tee Checks.log
<no diagnostics; exit code 0>
```

The log is empty and `Checks.lean` contains no `sorry` or `admit`. These checks use only the algebra in §3.10; they do not prove any analytic theorem and do not elaborate `RealPair.lean`.

No compact Lean 4.35.0 replay was performed or claimed.

## 6. Verdict

**CLOSED for the assigned component `RealPair.lean:56-131` (with its terminal calculation on line 132).** The local Witt frame is derived from the inverse function theorem; both cutoffs have their smoothness, support, value and rapidity hypotheses checked; the prescribed opposite slice and its reciprocal integral normalization are accounted for; the first support alternative is proved; and every branch leading to `hc` is expanded, including Weil-action cancellation, box-product separation, quotient-measure integration, equal-rank constancy, and the determinant/base-change/modulus identity.

There is no residual line range within this assigned component. This verdict is only about human readability of the assigned source argument. It does not close m1's derivation of `stdExchange_of_periods`, the other `ch3-exchange` residuals, or the separate `one_square` nonvanishing issue, and it is not a new kernel verification of compact Lean.

