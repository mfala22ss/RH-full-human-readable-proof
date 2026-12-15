# Phase 4 report — `ch3-exchange`

## Scope and provenance

This is an exposition and source analysis, not a new proof of RH or GRH. I read the pinned compact source at commit `72fead102f663d5c7a407964a13dc0cf9d977207` (verified with `git rev-parse`). The source was not modified and was not recompiled. Statements below were checked against the source itself, not inferred from the existing guide.

## 1. Chosen label and precise blocker

**Label:** `ch3-exchange`.

**Public declaration:** `exchange_theorem`, `src/New/Exchange/ExchangeTheorem.lean:16-46`.

**Assigned blocker:** `exchange_of_partners`, `src/New/Exchange/EqualRankValue.lean:97-141`: expand its exact quantifier order and hypotheses and account for the partner identity, the two quotient measures, the dual-pair flip, and the normalization
\[
C\,\lVert c\rVert^2
 =\operatorname{lValueProdInt}(\mathfrak c,R-N/2)\,
   \operatorname{equalRankThetaRatio}(\mathbb H\oplus X,\mathfrak c,z).
\]
The earlier prose had not expanded these points and had cited Gan–Qiu–Takeda only as related background.

The report resolves the arithmetic, scalar, partner, and measure conversions between `StdExchange` and the public theorem. It does **not** expand the analytic construction of the top standard exchange or the equal-rank nonvanishing theorem. Consequently it does not justify promotion to CHECKED.

## 2. Corrected plain statement

### 2.1 Objects and notation

All paths in this section are relative to `grh-compact/src` unless otherwise stated.

* `Space E n s` is a pointed hermitian space `(J,x)` with
  \(x^*Jx=\operatorname{stdForm}(s)\); `negCount s` is the number of entries equal to \(-1\) (`Lib/Adelic/Unitary/SpaceDefs.lean:266-290`, `Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:127-132`).
* For `exchange_of_partners`, put
  \[
  N=\#n,\quad M=\#m,\quad R=\#r,\quad B=\#b,\quad P=\#p,\qquad
  Y=\mathbb H\oplus X:=\texttt{hypSum Unit X}.
  \]
  Here `hypSum Unit X` adds one hyperbolic plane (`Lib/Weil/MixedModel/ZeroTerm.lean:56-70`). The splitting `A : Y.Splitting W p` includes, as a structure field, \(M+2=N+2P\), and `IsBaseAdapted A` says that its adelic frame is orthonormal at infinity and integral at finite places (`ZeroTerm.lean:58-66`, `AdaptedSplitting.lean:86-97`). The hypotheses also include `Nonempty p`, \(2\mid N\), an equivalence \(\sigma:b\sqcup r\simeq n\), and
  \[
  1+\operatorname{negCount}s'
   =P+\operatorname{negCount}t+\operatorname{negCount}u. \tag{2.1}
  \]
* A rapid datum `v` satisfies `IsRapidDatum v`: for every \(N_0\), the weighted \(L^1\)-norm
  \(\int(1+\lVert x\rVert)^{N_0}\lVert v(x)\rVert\,dx\) is finite, with the source's fixed normalization of real measure (`Lib/Weil/Fock/MixedFockModel.lean:21-40`).
* A `SplitTameChar E μ`, denoted \(\mathfrak c\), consists of \(\nu\), a tame part \(\psi\), a nonempty finite place set \(S\), a weight proof, disjointness from \(\star S\), exact support of \(\psi\), and \(0<\mu_v\) for every infinite place \(v\) (`Lib/ClassField/HeckeCharacter/LineParabolic.lean:27-35`). Its local multiplicative character \(\chi_{\mathfrak c}\) is \(\nu(t/\bar t)\), read at \(S\) and extended by zero off units (`LineParabolic.lean:104-129`).
* Define
  \[
  \gamma_{\mathfrak c}:=\operatorname{rankTwist}(\nu^{-1},n)
   =\nu^{-1}\upsilon^{\lfloor N/2\rfloor},\qquad
  \operatorname{rankTwist}(a,n)=a\,\upsilon^{\lfloor N/2\rfloor}.
  \]
  For a pair \((g,h)\), `pairWeil S T a b` twists the Weil representation by
  \(a(\det h)b(\det g)^{-1}\), and `pairTheta` evaluates the theta functional on the resulting vector (`Lib/Weil/Construction/PairDefs.lean:276-301`).
* For real datum \(v\) and finite function \(\Phi\), `localDatum S T v Φ r` means \(v\) at infinity, \(\Phi\) read through `r` at the selected places, and vacuum elsewhere. The theta integral is
  \[
  \Theta^{S,T}_{a,b}(f)(g)
   =\int_{[T]}\operatorname{pairTheta}^{S,T}_{a,b}(f)(g,h)\,dh.
  \]
  `thetaLarge` uses both twists \(\gamma_{\mathfrak c}\); `thetaSmall W V'` uses twists \(\operatorname{rankTwist}(\nu,n)\) and \(\upsilon^{\#V'}\), and reads the transposed function at \(\star S\) (`LineParabolic.lean:79-88`, `ThetaIntegralLaws.lean:47-50`, `ExchangeDifference.lean:14-18`).
* The measure on `[T]` is `T.quotMeasure = T.Γ.qms`, where `T.Γ` is the embedded rational unitary group. The underlying finite adelic Haar measure gives `Kf` mass one and the infinite part is the development's fixed product measure (`Lib/Adelic/Reduction/Defs.lean:30-40`, `Lib/Adelic/Unitary/SpaceDefs.lean:248-256,275-290`). It is not, merely by notation, the Tamagawa-measure convention of Gan–Qiu–Takeda.
* For an integral matrix \(k\), put \(x_k=(k^{-1})_{r\text{-rows}}\) and \(y_k=k_{b\text{-columns}}\), with blocks selected by \(\sigma\). `IsPartner O σ χ Φ Ψ` says: the supports of \(\Phi,\Psi\) are contained respectively in the sets of \(x_k,y_k\), and for every integral invertible \(k\),
  \[
  \Phi(x_k)=\chi(\det k)\,\Psi(y_k).
  \]
  See `Lib/General/LinearAlgebra/PartnerAlgebra.lean:19-30`. The intermediate lemma explicitly assumes that \(\Psi\) is locally constant.

For a natural number \(d\), define
\[
Q_S=\prod_{w\in S}q_w,\qquad
\Pi_{\mathfrak c}(d)=Q_S^{d^2}\prod_{j=1}^{d}\lVert L^S(j,\nu)\rVert^2.
\]
For \(z\in\mathbb Z\), `lValueProdInt` is
\[
\Lambda_{\mathfrak c}(z)=
 \frac{\Pi_{\mathfrak c}(z.\mathrm{toNat})}
      {\Pi_{\mathfrak c}((-z).\mathrm{toNat})}.
\]
Thus \(\Lambda(z)=\Pi(z)\) for \(z\ge0\) and \(\Lambda(z)=\Pi(-z)^{-1}\) for \(z<0\). The source proves \(\Lambda(z)>0\) (`Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:21-33`). In particular, integer subtraction and division are used in \(R-N/2\) in the statement; this is visible also in the later use of `Int.add_mul_ediv_left`.

Finally, with \(Y\) of even rank,
\[
\operatorname{equalRankThetaRatio}(Y,\mathfrak c,z)
 =\frac{\left\lVert\operatorname{thetaLarge}(Y,Y,\mathfrak c,z,
      \operatorname{stdColDatum}(\chi_{\mathfrak c},1),1)\right\rVert^2}
 {\Lambda_{\mathfrak c}(\#Y/2)}. \tag{2.2}
\]
This is `LowRankIdentity.lean:88-91`, not an unspecified Hecke eigenvalue.

### 2.2 The actual intermediate quantifier order

After the hypotheses above and rapid data \(z,y\), `exchange_of_partners` states
\[
\exists C\in\mathbb R\;\exists v_{\rm rapid},\quad \operatorname{IsRapidDatum}(v_{\rm rapid})
\ \wedge\ \forall\mathfrak c\;\exists c_{\mathfrak c}\in\mathbb C,
\]
such that
\[
C\lVert c_{\mathfrak c}\rVert^2
 =\Lambda_{\mathfrak c}(R-N/2)\,
   \operatorname{equalRankThetaRatio}(Y,\mathfrak c,z), \tag{2.3}
\]
and, for **every** \(\Phi,\Psi\) with \(\Psi\) locally constant and
`IsPartner O σ χ Φ Ψ`, and every \(g\),
\[
\Theta^{W,V}_{\gamma_{\mathfrak c},1}
   (\operatorname{localDatum}(v_{\rm rapid},\Phi))(g)
 =c_{\mathfrak c}\int_{[U]}
   \operatorname{pairTheta}^{U,W}_{\gamma_{\mathfrak c},\gamma_{\mathfrak c}}
   (\operatorname{localDatum}(y,\Psi))(h,g)\,dh. \tag{2.4}
\]
This is the content of `EqualRankValue.lean:97-105`. The constant \(C\) and rapid datum are uniform in \(\mathfrak c\); \(c_{\mathfrak c}\) is chosen after \(\mathfrak c\); \(\Phi,\Psi,g\) come later still.

**Correction to possible overreadings:** this lemma does not assert \(c_{\mathfrak c}\ne0\), does not assert \(C\ne0\), and does not identify \(C\) with a positive Tamagawa-measure constant. Nonvanishing is proved only after specializing to the public theorem.

### 2.3 Public statement and its dependency

For `exchange_theorem`, let \(\sigma:b\sqcup a\simeq n\), \(A=\#a\), \(B=\#b\), \(N=\#n\), \(q=\operatorname{negCount}s\). The hypotheses are
\[
q=\operatorname{negCount}t+\operatorname{negCount}t',\qquad A=B+2e,
\]
\[
2q+2\le N,\qquad N\le2\mu_v+2q\quad(v\mid\infty),
\]
and one rapid datum \(v\) (`ExchangeTheorem.lean:16-18`). The conclusion chooses \(C,x\) uniformly, with \(x\) rapid. For every modulus \(\mathfrak m\), automorphic character \(\nu\), and residue character \(\chi\) satisfying `IsTameFor`, it then chooses \(c\ne0\) such that
\[
\lVert c\rVert^2=C\,\operatorname{lValueProd}(\mathfrak m.\mathrm{places},\nu,e), \tag{2.5}
\]
and (2.4) holds with the residue-ring partner relation and `modDatum` in place of `localDatum` (`ExchangeTheorem.lean:18-21`). No Gan–Qiu–Takeda second-term-range inequality is a hypothesis of this declaration.

## 3. Step-by-step derivation

Steps marked **Input** are exact earlier declarations whose proofs are not re-expanded here. Steps marked **Derived** were checked directly in the present analysis. This distinction is essential to the final INFERRED recommendation.

### 3.1 Rank, parity, signature, and weight arithmetic — Derived

From \(\sigma:b\sqcup a\simeq n\) in the public theorem,
\[
N=A+B.
\]
Together with \(A=B+2e\), this gives, first over \(\mathbb N\) and then after coercion to \(\mathbb Z\),
\[
N=2(B+e),\qquad N/2=B+e,\qquad A-N/2=(B+2e)-(B+e)=e. \tag{3.1}
\]
In particular \(2\mid N\). This is exactly the simplification at `ExchangeTheorem.lean:28`; there is no analytic identification of an exponent here.

Let \(q=\operatorname{negCount}s\) and \(k=N/2-q\), with natural-number subtraction as required by the argument of `exists_equalRankThetaRatio_value`. Since \(2q+2\le N\), \(q+1\le N/2\), so \(k\ge1\) and
\[
N=2k+2q.
\]
The weight hypothesis \(N\le2\mu_v+2q\) rearranges to \(k\le\mu_v\), and hence \(1\le\mu_v\). These are precisely the two side goals at `ExchangeTheorem.lean:22` and the positivity obligation for the later `SplitTameChar`. They were independently checked by the Lean arithmetic examples in `normalization_check.lean`.

For plane descent, write \(q_X=\operatorname{negCount}s'\), \(q_V=\operatorname{negCount}t\), and \(q_U=\operatorname{negCount}u\). Negating a sign vector exchanges its positive and negative entries, so
\(\operatorname{negCount}(-u)=B-q_U\), while a hyperbolic plane adds one negative sign. Thus the top complementary target has negative count
\[
(B-q_U)+(1+q_X)
 =(B-q_U)+(P+q_V+q_U)
 =B+P+q_V. \tag{3.2}
\]
The first equality is (2.1). Therefore the top data satisfy the signature hypothesis of descent for the composite adapted splitting over \(B+P\) planes. Nonemptiness follows from the original `Nonempty p`. Also \(Y=\mathbb H\oplus X\) has even rank: \(M+2=N+2P\) and \(N\) is even. These calculations account for the side conditions discharged at `EqualRankValue.lean:114-118`; (3.2) is also included in `normalization_check.lean`.

### 3.2 The standard exchange package — Input with exact statement

`StdExchange X V V' μ σ v y ℓ` (`LowRankIdentity.lean:96-99`) is not just a proportionality assertion. It consists of:

1. rapidity of \(v\) and \(y\);
2. one uniform real constant \(C\);
3. for every \(\mathfrak c\), a scalar \(c_{\mathfrak c}\) satisfying
   \[
   C\lVert c_{\mathfrak c}\rVert^2
    =\Lambda_{\mathfrak c}(\#V-\#X/2)\,\ell(\mathfrak c);
   \]
4. for every integral matrix \(z\), an equality of functions
   \[
   \operatorname{thetaLarge}(X,V,\mathfrak c,v,
      \operatorname{stdRowDatum}(\sigma,\chi,z))
   =c_{\mathfrak c}\mathbin{\bullet}
    \operatorname{thetaSmall}(X,V',\mathfrak c,y,
      \operatorname{stdColDatum}(\chi,z)). \tag{3.3}
   \]

The standard column datum is supported on integral matrices and is \(\chi^{-1}(\det(sy))\) on units, zero elsewhere; the row datum is obtained by completing a row matrix to a square matrix by \(\sigma\) (`Lib/Weil/GaussSum/ShearInvariance.lean:40-50`). Standard row and column data form partners (`isPartner_stdRowDatum_stdColDatum`).

The normalization used later is exactly
\(\ell(\mathfrak c)=\operatorname{equalRankThetaRatio}(Y,\mathfrak c,z)\), with no additional quotient-measure scalar inserted into its definition.

### 3.3 Rapid flip and prescribed zero slice — Derived from named real-analysis lemmas

Let `f = flipCoords` be the adjoint/flip coordinate map of `Lib/Weil/DualPair/Flip.lean:24-40`. On matrices it is conjugate transpose with sign matrices and the fixed idele `flipIdele`; on Weil representations it exchanges the two members of the dual pair, up to explicit determinant characters (`Flip.lean:42-56`).

At `EqualRankValue.lean:106-111`, the proof shows that `f.realMap y` is rapid. The reason is not a formal simplification alone: `f.realEquiv` preserves the pointwise norm and is measure preserving for the Fock/vacuum model (`Heisenberg.IsVacuum.measurePreserving_equiv`). Hence, for every weight \(N_0\), substitution in the defining integral gives
\[
\operatorname{weightedNorm}(N_0,f.\mathrm{realMap}y)
 =\operatorname{weightedNorm}(N_0,y)<\infty.
\]
Next, `exists_rapid_with_realSlice` (`RealPair.lean:15-35`) is applied with a smooth, nonnegative, compactly supported cutoff nonzero at the base point. It produces a rapid datum \(w\) satisfying
\[
\operatorname{realSlice}(A,\operatorname{flipSpace}U,0,w)
 =f.\mathrm{realMap}y. \tag{3.4}
\]
Only rapidity and (3.4) are used later; the other slice formula returned by the lemma is deliberately discarded at `EqualRankValue.lean:112-113`.

### 3.4 Top exchange and hyperbolic-plane descent — Input, with the bookkeeping checked

**Top input.** `exists_stdExchange_top` (`RealPair.lean:56-131`) takes the adapted splittings, the rapid datum \(w\) from (3.4), and the rapid datum \(z\). It returns real data \(x,x'\) with \(x'\) having prescribed zero slice \(w\), and a `StdExchange` at the top of the tower with
\(\ell(\mathfrak c)=\operatorname{equalRankThetaRatio}(Y,\mathfrak c,z)\). The complementary target is the sum of `flipSpace U` and \(Y\). The signature and parity needed here are exactly those checked in §3.1.

The proof of this input uses `stdExchange_of_periods`, whose hypothesis `hc` is an explicit integral identity over `[W_1]` for `thetaOnRealData`, including determinant and idele-absolute-value factors (`LowRankIdentity.lean:111-122`). Its other hypotheses are: even rank of `W₁`, rapidity of both real data, a nonnegative function `ρ` nonzero in a neighbourhood of `1`, and the following support/sign disjunction: either every nonzero large-space real slice represents the sign class `t'` in the sense of `RepresentedBy`, or `t'=-1`, some sign of `W₁` is positive, and `2*negCount(s)≤card n`. The top construction uses the first alternative and obtains it from its local Witt-frame calculation. That calculation, the cutoff construction, and the verification of `hc` occupy `RealPair.lean:63-131`; I did not expand them.

**Descent input.** `exists_stdExchange_removing_planes` (`EqualRankValue.lean:44-87`) transforms standard exchange for the split space into standard exchange for \((W,V,\operatorname{flipSpace}U)\), preserving the same function \(\ell\). It also transports real data by `realSlice`. Applying it to the top package and using (3.2) gives \(C\), a rapid \(v_{\rm rapid}\), and for every \(\mathfrak c\) a scalar \(c^0_{\mathfrak c}\) such that (3.3) holds with \((X,V,V')=(W,V,\operatorname{flipSpace}U)\), and
\[
C\lVert c^0_{\mathfrak c}\rVert^2
 =\Lambda_{\mathfrak c}(R-N/2)\,
  \operatorname{equalRankThetaRatio}(Y,\mathfrak c,z). \tag{3.5}
\]
The composite-slice identities `slice_zero_congr` and `slice_zero_comp` (`EqualRankValue.lean:31-39`) and (3.4) identify the transported real datum on the small side with \(f.\mathrm{realMap}y\). This is the content of `EqualRankValue.lean:114-119`.

The descent theorem is proved by strong induction on the number of planes. Its one-plane step invokes `exists_constant_term_thetaLarge` and `surjOn_cone_integral_detVectors` (`EqualRankValue.lean:54-82`), and its induction composes two descent maps and the two slice identities (`83-87`). I checked this induction structure, but did not expand the one-plane constant-term identity. No closed formula for the chosen \(C\) should be asserted: the source packages all such factors existentially.

### 3.5 From standard partners to every locally constant partner — Derived

Fix \(\mathfrak c\) and temporarily write \(c^0=c^0_{\mathfrak c}\). `exists_isEquivariantLift` (`ExchangeDifference.lean:23-60`) supplies a complex vector space \(M\), a linear map \(\mathcal D\), and a proof that \(\mathcal D\) is automorphic and equivariant under the selected place-wise `GL` action. The identification of its linear maps with the actual theta integrals uses `ReadsAt.isTargetBounded`: rapid real data and the Schwartz–Bruhat finite functions give the polynomial target bound required by `exists_linear_thetaIntegral` (`ThetaIntegralLaws.lean:52-60,81-84`). For locally constant partners it then gives \(\Psi\in M\) and
\[
\mathcal D\Psi
 =\operatorname{thetaLarge}(W,V,v_{\rm rapid},\Phi)
  -c^0\operatorname{thetaSmall}(W,\operatorname{flipSpace}U,
       f.\mathrm{realMap}y,\Psi). \tag{3.6}
\]
The local character governing equivariance is explicitly the inverse of `localChar _ (υ ^ card b) (card b)`; no unspecified character is used.

For an integral standard \(z\), the standard pair is locally constant and is a partner. Comparing (3.6) with (3.3) yields
\(\mathcal D(\operatorname{stdColDatum}(\chi,z))=0\). Now take the stable subspace
\(P=M\cap\ker\mathcal D\). It lies in the Schwartz–Bruhat space and is stable under the integral `GL` action: stability of \(M\) and the equivariance law of \(\mathcal D\) give stability of the kernel.

`partner_mem_of_stdColDatum` (`StableSpaces.lean:26-46`) then applies. Its hypotheses are exactly: stability of \(P\), containment in Schwartz–Bruhat functions with left inverse, local constancy and partnership of \(\Psi\), a standard generator in \(P\), and a nonzero natural-number coefficient at a primitive integral matrix. The primitive matrix supplied by `isPrimitiveMatrix_firstCols σ (one_mem _)` gives the required integral matrices \(j,s\) with \(sj=1\), and the coefficient is \(1\ne0\). Therefore \(\Psi\in P\), so \(\mathcal D\Psi=0\). By (3.6),
\[
\operatorname{thetaLarge}(W,V,v_{\rm rapid},\Phi)
 =c^0\operatorname{thetaSmall}(W,\operatorname{flipSpace}U,
      f.\mathrm{realMap}y,\Psi). \tag{3.7}
\]
This is the mathematical content of the dense expression at `EqualRankValue.lean:134-138`. It is not a citation of Siegel–Weil: standard exchange is being extended through the equivariant kernel and the finite/local partner lemma.

### 3.6 The finite datum transformation — Derived

Let \(r=\mathfrak c.\mathrm{readsAt}\), \(B=\#b\), and let \(t\) be the image of `normNegOne` under the restricted evaluation at \(S\), as at `EqualRankValue.lean:120`. The identity established at lines 127-133 is
\[
\operatorname{localDatum}(W,\operatorname{flipSpace}U,
  f.\mathrm{realMap}y,(\Psi\circ\mathsf T),r.\mathrm{star})
 =\chi_{\mathfrak c}(t)^B\,
   f.\mathrm{map}(\operatorname{localDatum}(U,W,y,\Psi,r)). \tag{3.8}
\]
Here \(\mathsf T\) is transpose. To see the terms: `map_integrated` moves the real/integrated part through \(f\); `map_name` computes the named finite vector at \(r\) and \(r.\mathrm{star}\), with its Schwartz–Bruhat hypothesis supplied by the membership conclusion of (3.6) and `h.le_schwartzBruhat`; transpose, conjugation, and the `flipCoords` matrix formula match the supports. Finally, `IsPartner.right_mul` (`PartnerAlgebra.lean:116-123`) says
\(\Psi(yg)\chi(\det g)=\Psi(y)\) on integral invertible \(g\). Applying it to the diagonal scalar \(t\) produces the \(B\)-th power \(\chi(t)^B\); the determinant of the scalar is \(t^B\).

Because \(t\) is an integral unit and \(\chi_{\mathfrak c}\) is tame, `TameLocalChar.norm_eq_one` gives
\(\lVert\chi_{\mathfrak c}(t)\rVert=1\) (`ShearInvariance.lean:27-29`). No division by \(\chi(t)\) or by \(c^0\) is needed.

### 3.7 Dual-pair flip and quotient-measure identification — Derived

`exists_pairTheta_flip` (`Flip.lean:68-79`) gives a phase \(d\) with \(\lVert d\rVert=1\) and, for compatible \(g'\), the pointwise identity
\[
\operatorname{pairTheta}^{W,\operatorname{flipSpace}U}_{\nu\upsilon^{N/2},\upsilon^B}
   (f.\mathrm{map}F)(g,h.\mathrm{neg})
 =d\,\operatorname{pairTheta}^{U,W}_{1,\gamma}(F)(h,g)
\]
for the appropriate transformed datum and twists. More precisely, its general statement has twists
\[
(b^{-1}\upsilon^{\#W},\qquad a'^{-1}\upsilon^{\#U})
 \quad\longmapsto\quad (a',b).
\]
Choosing \(b=\gamma_{\mathfrak c}\) and \(a'=1\) gives, on the left,
\[
\gamma_{\mathfrak c}^{-1}\upsilon^N
 =\nu\,\upsilon^{N/2}=\operatorname{rankTwist}(\nu,n),
 \qquad \upsilon^B,
\]
which are exactly the twists in `thetaSmall`. Here the fact that \(N\) is even makes the inverse-twist computation unambiguous.

There are two quotient identifications, not one:

* `G.neg` is the identity on matrices and an isomorphism \(G(E,u)\simeq G(E,-u)\) (`Lib/Adelic/Witt/SpaceOperations.lean:157-170`).
* `isForm_neg_iff_and_integral_neg` proves that rational-point subgroups correspond and that Haar/orbit measure is preserved. Consequently, for every \(F\),
  \[
  \int_{[\operatorname{flipSpace}U]}F
   =\int_{[U]}F\circ G.neg, \tag{3.9}
  \]
  with no numerical scale factor (`SquareLawFourier.lean:24-40`). The proof uses `measurePreserving_haarU` and the corresponding map of `Γ.qms`.

Starting from (3.7), multiply by \(\gamma_{\mathfrak c}(\det g)\). On the large side,
\[
\gamma(\det g)\,
 \Theta^{W,V}_{\gamma,\gamma}(g)
 =\Theta^{W,V}_{\gamma,1}(g), \tag{3.10}
\]
because the integrands' determinant characters satisfy
\(\gamma(\det g)[\gamma(\det h)\gamma(\det g)^{-1}]=\gamma(\det h)\).
On the small side, substitute (3.8), apply the flip identity and (3.9), and pull all constants out of the integral. Multiplication by \(\gamma(\det g)\) changes `pairTheta` twists \((1,\gamma)\) to \((\gamma,\gamma)\), again by the explicit `pairChar` formula. The result is (2.4) with
\[
\boxed{\quad c_{\mathfrak c}
 =c^0_{\mathfrak c}\,\chi_{\mathfrak c}(t)^B\,d.\quad} \tag{3.11}
\]
Only linearity of the Bochner integral is used to extract constants; no unproved Fubini or infinite-sum interchange occurs in `EqualRankValue.lean:126-141`.

Since both extra factors have modulus one, (3.5) immediately gives
\[
C\lVert c_{\mathfrak c}\rVert^2
 =C\lVert c^0_{\mathfrak c}\rVert^2
 =\Lambda_{\mathfrak c}(R-N/2)\,
  \operatorname{equalRankThetaRatio}(Y,\mathfrak c,z),
\]
which is exactly (2.3). This proves the normalization at `EqualRankValue.lean:124` rather than merely describing it as a simplification.

### 3.8 Equal-rank input and the final nonzero scalar — Derived modulo one named analytic input

**Input.** Under \(N=2k+2q\) and \(k\le\mu_v\), `exists_equalRankThetaRatio_value` (`EqualRankValue.lean:160-209`) supplies a rapid \(z\) and \(C_0\ne0\), uniform in \(\mathfrak c\), such that
\[
\operatorname{equalRankThetaRatio}(Y,\mathfrak c,z)=C_0. \tag{3.12}
\]
Here \(Y=\mathbb H\oplus W\) in the public application, so by (2.2) the denominator of the ratio is \(\Lambda_{\mathfrak c}(N/2+1)\). The source proof occupies lines 160-209, not just 160-180 as the earlier call map suggested. I did not expand its two applications of `exchange_of_partners` and final norm comparison.

Apply `exchange_of_partners` with \(X=W\) and the canonical splitting `removePlanes Unit W`. Combining (2.3), (3.1), and (3.12) gives, for the scalar \(c\) constructed in (3.11),
\[
C_{\rm ex}\lVert c\rVert^2
 =\Lambda_{\mathfrak c}(e)\,C_0
 =C_0\,\Pi_{\mathfrak c}(e). \tag{3.13}
\]
The last equality uses \(e\ge0\), hence \(\Lambda(e)=\Pi(e)\) and \(\Pi(0)=1\). This is the source simplification `lValueProdInt, lValueProd.eq_1 _ _ 0` at `ExchangeTheorem.lean:29`.

Set \(C=C_0/C_{\rm ex}\). The following order avoids an invalid division:
1. \(\Pi_{\mathfrak c}(e)>0\) by `lValueProdInt_pos`, and \(C_0\ne0\); hence \(C_0\Pi_{\mathfrak c}(e)\ne0\).
2. By (3.13), \(C_{\rm ex}\lVert c\rVert^2\ne0\). Therefore \(C_{\rm ex}\ne0\) and \(\lVert c\rVert^2\ne0\); in particular \(c\ne0\).
3. Only now divide by \(C_{\rm ex}\) to obtain
   \[
   \lVert c\rVert^2=(C_0/C_{\rm ex})\,\Pi_{\mathfrak c}(e)
    =C\,\Pi_{\mathfrak c}(e).
   \]
This proves (2.5). The argument is independently formalized for real scalars in `normalization_check.lean`. In particular, it does not assume nonvanishing as part of `exchange_of_partners`, and it has no connection to the possibly zero sequential scalar in `one_square`.

### 3.9 From `SplitTameChar` and `localDatum` to modulus data — Derived

For each `IsTameFor 𝔪 ν μ χ`, `ExchangeTheorem.lean:25-27` packages the data as a `SplitTameChar`: the place set is the finite set underlying `𝔪.places`; nonemptiness and exact tame support come from `IsTameFor`; disjointness from the conjugate comes from `Modulus.not_le_star`; positive weight follows from §3.1. The definitions are at `LevelModulus.lean:68-80` and `NameModulus.lean:17-22,38-39`.

The remaining conversion at `ExchangeTheorem.lean:31-45` is local:

1. Choose a section \(\pi\) of evaluation at the selected integral places using `liftOfRightInverse`. The compatibility identity at line 34 says that reduction modulo \(\mathfrak m\) after applying \(\pi\) agrees with `residueAt`.
2. The identity `d` at lines 36-38 expands `𝔪.liftFn` and identifies it with `liftIntegralFn π` on the same matrix coordinates. This uses surjectivity of `𝔪.reduction` and the chosen section, not an analytic approximation.
3. Lifted functions are locally constant: `isSchwartzBruhat_liftFn` gives local constancy/Schwartz–Bruhat properties and composition with the continuous section preserves them.
4. `IsPartner.lift_of_reduction` (`PartnerAlgebra.lean:101-112`) transports the partner relation from the residue ring's top subring to the local integral ring. Its three required facts are local homomorphy, surjectivity, and compatibility of the two characters on units. The last follows by expanding `charOfTamePart`, `localChar_apply_of_isUnit`, and the finite products over the same place set.
5. Applying (2.4) to these lifts and unfolding `modDatum` versus `localDatum` yields the public identity. `modDatum` is exactly the integrated real datum with `𝔪.liftFn` named at `𝔪.places` and vacuum elsewhere (`NameModulus.lean:57-67`).

Thus the earlier prose's “construct a reduction section” can be replaced by the concrete conclusion: the finite functions, their support, the unit character values, and the partner relation all lift through the same surjection. No identification with a literature level normalization is needed at this final step.

## 4. Exact source map

All locations below were read at the pinned commit. Line ranges refer to declaration text, not generated documentation.

| Mathematical item | Exact source declaration and lines | Use in this report |
|---|---|---|
| Public exchange statement | `New/Exchange/ExchangeTheorem.lean:16-21`, `exchange_theorem` | §2.3 |
| Equal-rank and exchange instantiation | `ExchangeTheorem.lean:22-24` | §§3.1, 3.8 |
| Rank index, \(e\ge0\), nonvanishing | `ExchangeTheorem.lean:25-30` | (3.1), (3.13) and following |
| Modulus section and partner lift | `ExchangeTheorem.lean:31-45`; arithmetic side goals at `46` | §3.9 |
| Intermediate partner statement | `New/Exchange/EqualRankValue.lean:97-105`, `exchange_of_partners` | §2.2 |
| Rapidity under flip and prescribed slice | `EqualRankValue.lean:106-113` | §3.3 |
| Top package and descent | `EqualRankValue.lean:114-119` | §3.4 |
| Scalar definition and norm calculation | `EqualRankValue.lean:120-125` | (3.5), (3.11) |
| Flip rewrite and local-datum identity | `EqualRankValue.lean:126-133` | (3.8) |
| Partner extension and final theta equality | `EqualRankValue.lean:134-141` | §§3.5-3.7 |
| Slice congruence/composition | `EqualRankValue.lean:31-39` | §3.4 |
| Plane-descent statement and induction | `EqualRankValue.lean:44-48,49-87` | §3.4 |
| Equal-rank constant, including its actual full proof range | `EqualRankValue.lean:160-209` | Input (3.12) |
| `StdExchange` and equal-rank ratio definitions | `New/Exchange/LowRankIdentity.lean:88-99` | (2.2), §3.2 |
| Period formulation of standard exchange | `LowRankIdentity.lean:107-122`, `stdExchange_of_periods` | Residual analytic input |
| Top real-data construction | `New/Exchange/RealPair.lean:56-62` statement, `63-131` proof | Input in §3.4 |
| Rapid datum with prescribed slice | `RealPair.lean:15-35` | (3.4) |
| Difference functional and equivariance | `New/Exchange/ExchangeDifference.lean:14-29` statement, `30-60` proof | (3.6) |
| Stable-space partner membership | `New/Exchange/StableSpaces.lean:26-46` | §3.5 |
| Flip coordinates and Weil transformation | `Lib/Weil/DualPair/Flip.lean:24-56` | §3.3 |
| Theta-kernel flip and unit-modulus phase | `Flip.lean:65-79`, `exists_pairTheta_flip` | §3.7 |
| `G.neg`, matrix identity | `Lib/Adelic/Witt/SpaceOperations.lean:157-170` | §3.7 |
| Measure invariance on opposite spaces | `New/Exchange/SquareLawFourier.lean:24-40` | (3.9) |
| `thetaLarge` | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:47-50` | §§2.1, 3.2 |
| `thetaSmall` | `New/Exchange/ExchangeDifference.lean:14-18` | §2.1 |
| Split tame character, named/local data, theta integral | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:27-35,67-88,104-129` | §2.1 |
| Partner support/equality and right multiplication | `Lib/General/LinearAlgebra/PartnerAlgebra.lean:19-30,101-123` | §§2.1, 3.6, 3.9 |
| Standard data | `Lib/Weil/GaussSum/ShearInvariance.lean:40-50` | §3.2 |
| Unit-modulus tame character values | `ShearInvariance.lean:27-29` | §3.6 |
| Rank twist, pair character, Weil pair, pair theta | `Lib/Weil/Construction/PairDefs.lean:276-301` | §§2.1, 3.7 |
| Quotient Haar measure | `Lib/Adelic/Reduction/Defs.lean:30-40`; `Lib/Adelic/Unitary/SpaceDefs.lean:248-256,266-290` | §2.1 |
| \(L\)-value products and positivity | `Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:21-33` | §§2.1, 3.8 |
| Modulus and `modDatum` | `Lib/Weil/MixedModel/NameModulus.lean:17-22,38-39,57-67` | §§2.1, 3.9 |
| Tame residue characters | `Lib/ClassField/HeckeCharacter/LevelModulus.lean:68-80` | §3.9 |
| Rapid-datum definition | `Lib/Weil/Fock/MixedFockModel.lean:21-40` | §2.1 |

## 5. Literature comparison and remaining gap

### 5.1 What the saved primary source does and does not prove

I read the locally saved Gan–Qiu–Takeda primary text, `work/phase2/w4/sources/gan-qiu-takeda.txt` (arXiv:1207.4709v3). The following are direct checks of that text:

* Theorem 1.2(ii), arXiv pages 5-6, assumes \(0<r\le n\) and \(n+\epsilon_0<m\le n+\epsilon_0+r\). Its second-term identity is an equality for Laurent coefficients \(A_0^{n,r}\), \(B_{-1}^{n,r}\), and an Ikeda-transformed \(B_0^{n,r'}\), **modulo** \(\operatorname{Im}A_{-1}^{n,r}\). The complementary space satisfies \(\dim V_r+\dim V_{r'}=2(n+\epsilon_0)\), and special zero conventions apply to anisotropic or split binary \(V_{r'}\).
* Section 2.5, page 11, fixes Tamagawa measures and compact groups of volume one. Section 3.4, pages 17-18, defines \(\kappa_{r,r'}\) by a precise quotient/Iwasawa measure identity (3.6), and Theorem 1.2 calls its constant positive.

Those statements do not syntactically or semantically discharge (2.3)-(2.4). The Lean lemma has custom rapid data, standard ramified data extended to partners, no quotient by \(\operatorname{Im}A_{-1}\), and its own `Γ.qms`/Haar normalization. Conversely, the present report verified the exact compact measure conversion (3.9), so it would be equally wrong to claim that an unidentified Tamagawa factor remains in the compact proof. The unresolved issue is the analytic standard-exchange construction, not an algebraically missing factor between (3.7) and (2.4).

The separate `one_square` caveat is untouched: its sequential scalar may vanish. Neither \(c_{\mathfrak c}\) here nor Gan–Qiu–Takeda's positive \(\kappa_{r,r'}\) identifies or proves nonzero that sequential scalar.

### 5.2 Precise residual

The following are still **Inputs**, not derivations completed in this report:

1. **Top standard exchange.** Expand the period identity `hc` in `stdExchange_of_periods` (`LowRankIdentity.lean:111-122`) and the cutoff/archimedean calculation in `exists_stdExchange_top` (`RealPair.lean:83-131`) which verifies it. This is where a human proof must supply the genuine theta-period/Siegel–Weil analysis, with the compact measures and determinant powers, rather than quote Theorem 1.2(ii) as a drop-in theorem.
2. **One-plane descent.** Expand the constant-term and determinant-vector calculations used at `EqualRankValue.lean:54-82`, especially the vacuum-factor and \(D*C/\lVert\mathrm{vacuumFactor}\rVert^2\) normalization. The formal induction at lines 83-87 is structurally clear, but its one-plane analytic input was not expanded here.
3. **Equal-rank nonvanishing for the public theorem.** Expand `exists_equalRankThetaRatio_value`, `EqualRankValue.lean:160-209`. This report used only its exact conclusion (3.12), including uniformity in \(\mathfrak c\) and \(C_0\ne0\).

Everything from the resulting `StdExchange` through scalar normalization, arbitrary locally constant partners, opposite-space measures, and modulus lifting is derived above. In particular, the old residual “rank index unclear,” “two quotient measures unexpanded,” or “nonzero scalar inferred from a squared norm” is no longer an accurate description of the gap.

No compact Lean replay was performed, so this is also not a new kernel verification claim. The saved accepted source for the public theorem imports `exchange_of_partners` as a separate proved node; it does not supply the missing human derivation.

## 6. Recommendation

**Retain INFERRED.**

CHECKED would require, at minimum, human-readable expansions of residual items 1-3 or exact theorem-level replacements whose hypotheses and normalizations are checked against them. The saved Gan–Qiu–Takeda source is relevant background but is not such a replacement.

The smallest precise residual for `exchange_of_partners` itself is items 1-2; item 3 is additionally required for the public `ch3-exchange` entry. The arithmetic index \(A-N/2=e\), the decomposition (3.11), the modulus-one calculation, and the final division proving \(c\ne0\) are resolved in this report.

## 7. Local checks performed

The file `normalization_check.lean` in this member directory contains kernel-checked examples for:

* \(N=A+B\) and \(A=B+2e\) over \(\mathbb Z\), yielding \(N/2=B+e\) and \(A-N/2=e\);
* the real algebra from \(C_{\rm ex}x=C_0L\), \(L>0\), \(C_0\ne0\) to \(C_{\rm ex}\ne0\), \(x\ne0\), and \(x=(C_0/C_{\rm ex})L\);
* the sign identity (3.2);
* the equal-rank equations \(N=2k+2q\) and \(k\le\mu\), with parity and \(2q+2\le N\).

Command run:

```text
lean normalization_check.lean
```

Result with Lean 4.33.1 (`819816b2e0a3bf405af45ae5c7af2491d8f5bee6`): exit code 0 and no diagnostics; `normalization_check.log` is empty. SHA-256 of the checked file:
`ffa7a3530777d80d221a1876829599cde8968e9272392bfc4178eb2ef5f0dda7` (before later report-only edits; the Lean file was not subsequently changed).

These examples check local arithmetic and scalar algebra only. They do not elaborate the pinned compact declaration and do not establish human readability of the residual analytic arguments.
