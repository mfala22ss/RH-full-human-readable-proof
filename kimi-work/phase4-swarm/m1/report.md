# Phase 4 report: `ch3-one-square`

## 1. Chosen label and exact blocker

**Label:** `ch3-one-square` (`one_square`).

**Source:** pinned compact project at commit
`72fead102f663d5c7a407964a13dc0cf9d977207`, principally
`src/New/Exchange/OneSquare.lean:22-134`.

The two blockers recorded in `GAPS.md` are:

1. the sequential construction of the common scalar at `OneSquare.lean:79-86`; and
2. the integral/finite-sum identification leading to the partner identity at
   `OneSquare.lean:112-134`.

The second part necessarily includes the two equivariance fields at lines 104-111.
The important caveat is that the sequentially constructed scalar $\kappa$ is **not proved
nonzero**.  Nothing below divides by $\kappa$ or turns its existence into a nonzero
proportionality theorem.

This report derives the compact argument.  It does not prove RH/GRH, does not reprove the
exchange theorem, and does not claim a literature match for the custom normalizations.

## 2. Corrected plain statement and quantifier order

Put $W=U_1\oplus U_2$ (`U₁.sum U₂`), and let
$\gamma_i=\operatorname{rankTwist}(\nu_i^{-1})(n_1\oplus n_2)$.
The type of $\sigma$, inferred from the declaration, is
$$\sigma:n\oplus n'\simeq n_1\oplus n_2.$$
For each $i$, write $R_i=(\mathfrak m_i).\mathrm{ResRing}$ and
$$X_i=\operatorname{Matrix}\ n'\ (n_1\oplus n_2)\ R_i,\qquad
Y_i=\operatorname{Matrix}\ (n_1\oplus n_2)\ n\ R_i.$$
Both are finite types: $R_i$ is finite and a matrix over a finite ring has finitely many
entries.  Thus every unqualified matrix sum below is a finite `Finset.univ` sum.

The four `IsEdgeFamily` hypotheses supply the archimedean kernels, fixed polynomials, character
weights, and both lift/descent arrows.  The remaining hypotheses have exactly the following
roles:

* `hs`: the negative signatures satisfy
  $\operatorname{negCount}(s_1\oplus s_2)=\operatorname{negCount}s'+
  \operatorname{negCount}s$;
* `he`: $\operatorname{card}n'=\operatorname{card}n+2e$;
* `hn`: $2\operatorname{negCount}(s_1\oplus s_2)+2\le
  \operatorname{card}(n_1\oplus n_2)$;
* `hμ`: at every archimedean place $v$,
  $\operatorname{card}(n_1\oplus n_2)\le 2\mu(v)+
  2\operatorname{negCount}(s_1\oplus s_2)$;
* `ht`: for every $i$, $\nu_i$ is tame for $(\mathfrak m_i,\chi_i)$ of weight $\mu$.
  In particular, by `LevelModulus.lean:78-80`, $(\mathfrak m_i).\mathrm{places}$ is nonempty;
* `hE`: for every $i$ and finite $p,q$ with
  $\operatorname{card}p+\operatorname{card}q=\operatorname{card}n_1+
  \operatorname{card}n_2$,
  $$a_i(p)b_i(q)=\gamma_i.$$
  The primed path uses the same hypothesis after commuting factors and ranks, exactly as at
  lines 101-103.

For $x\in X_i$, let $u_i(x)$ be the composition of the lift $U_1\to A$ using
$(a_i,\Phi_1,\delta_{x.\mathrm{toCols}_1})$ followed by descent $A\to U_2$ using
$(b_i,\Phi_2,\delta_{x.\mathrm{toCols}_2})$.  Here $\delta_z=$
`Pi.single z 1`.  For $y\in Y_i$, let $v_i(y)$ be descent $U_1\to A'$ using
$(b_i,\Phi'_1,\delta_{y.\mathrm{toRows}_1})$, followed by lift $A'\to U_2$ using
$(a_i,\Phi'_2,\delta_{y.\mathrm{toRows}_2})$.  These are literally the `let u` and `let v`
at lines 65-68; lift and descent are `formLift` for a kernel and its swap
(`SharpData.lean:362-370`).

Then `one_square` asserts, in this order,

$$\exists\,C\in\mathbb R\ \exists\,\kappa\in\mathbb C\quad
\forall i\ \exists\,c_i\in\mathbb C\setminus\{0\},\qquad
\|c_i\|^2=C\,\operatorname{lValueProd}((\mathfrak m_i).\mathrm{places},\nu_i,e),$$

and, after choosing $c_i$, for **every** input form $f$ and **every** linear functional $\ell$,
the two scalar functions
$$L_i(x)=\ell(u_i(x)f),\qquad L'_i(y)=\ell(v_i(y)f)$$
satisfy `SquareLaw` with scalar $\kappa/c_i$.  In expanded form
(`SquareLawFourier.lean:67-72`), this means

1. $L_i(gx)=\chi_i(\det g)L_i(x)$ for $g\in GL_{n'}(R_i)$;
2. $L'_i(yg)=\chi_i(\det g)L'_i(y)$ for $g\in GL_n(R_i)$;
3. for every $\Phi:X_i\to\mathbb C$ and $\Psi:Y_i\to\mathbb C$ satisfying
   `IsPartner ⊤ σ χ_i Φ Ψ`,
   $$\sum_{y\in Y_i}\Psi(y)L'_i(y)=
   \frac{\kappa}{c_i}\sum_{x\in X_i}\Phi(x)L_i(x). \tag{SL}$$

The quantifier order matters: $C$ and $\kappa$ are uniform in $i,f,\ell,\Phi,\Psi$; $c_i$ may
depend on $i$ but not on $f,\ell,\Phi,\Psi$.  The compact declaration does **not** state
$C>0$, does not state $\kappa\ne0$, and does not state a quotient-measure comparison with any
paper.  Nonvanishing is asserted only for $c_i$.

### The definitions needed in the proof

For $v$ in a Fock space, `weightedNorm N v` is
$$\operatorname{mom}_N(v)=\int_z(1+\|z\|)^N\|v(z)\|\,dz
\quad\text{in }[0,\infty],$$
with the source's normalized real measure (`MixedFockModel.lean:21-24`).  `IsRapidDatum v`
means $\operatorname{mom}_N(v)\ne\infty$ for every $N$ (lines 39-40).  Polynomial Fock vectors
have finite moments of every order (lines 49-56).

For a matrix function $\Phi$ and real datum $v$, `modDatum S T 𝔪 Φ v` is
$$v\otimes\operatorname{name}_{\mathfrak m.\mathrm{places}}
 (\mathfrak m.\mathrm{liftFn}(\Phi\circ\mathrm{vecToMat}))\otimes\mathrm{vac},$$
as defined at `NameModulus.lean:57-67`.  The lift function evaluates at the finite places in
the modulus and is zero off the required integral locus.  `modKernel` is the corresponding
`pairTheta`; `pairTheta` is $\theta(\omega_{a,b}(g,h)f)$
(`PairDefs.lean:289-301`).  `thetaIntegral` integrates this over the second quotient
(`LineParabolic.lean:87-88`).  All quotient integrals below use the source's `quotMeasure`
without rescaling.

Finally, `IsPartner ⊤ σ χ Φ Ψ` says precisely
(`PartnerAlgebra.lean:25-30`):

* if $\Phi(x)\ne0$, then $x=\operatorname{invLastRows}(\sigma,k)$ for some integral
  invertible $k$;
* if $\Psi(y)\ne0$, then $y=\operatorname{firstCols}(\sigma,k)$ for some integral
  invertible $k$;
* on matching blocks of one such $k$,
  $\Phi(x_k)=\chi(\det k)\Psi(y_k)$.

These support statements, not an informal full-rank assumption, are what legitimizes the
integral manipulations below.

## 3. Step-by-step derivation

### 3.1 Fix the exchange data and define the family of test periods

Apply `exchange_theorem` to $W,A,A'$ (`OneSquare.lean:71-72`, using
`ExchangeTheorem.lean:16-21`).  This fixes, before $i$,

* the real datum $w$ on $(W,A)$ returned by exchange, with every moment finite;
* the polynomial real datum $v_*$ on $(A',W)$ used in the invocation, whose moments are also
  finite; and
* $C$ and the family of exchange constants $c_i$ and partner identities.

For $j$, take a pair $(y_1,y_2)$ of forms of the types used at line 73, an index $i$, and a
matrix $x\in X_i$ with `HasLeftInv xᵀ`.  Let $J$ be the type of all such tuples.  It is crucial
that $J$ is not a single fixed choice of forms: the scalar-line relation will be
proved simultaneously for every $j\in J$, which is what makes $\kappa$ independent of $i$ and
the forms.

For $r$ a real datum on $(W,A)$, let $F_{j,r}$ be the exact integrand selected at lines 73-78:
at $q=((g_1,g_2),h)$ it is
$$y_1(g_1)y_2(g_2)\,(\beta_{j,1}(\det g_1)\beta_{j,2}(\det g_2))^{-1}\,
K_{j,x}(r)(g_1\oplus g_2,h),$$
where $K_{j,x}$ is the doubled `pairTheta` for the point datum $\delta_x$, and
$\beta_{j,1},\beta_{j,2}$ are the two edge characters supplied to
`exists_integrable_kernel_bound` at lines 37-38.  Naming these two characters does not alter
them or identify them with a literature convention.  Define
$$\Lambda_j(r)=\int_{((g_1,g_2),h)}F_{j,r}\,
 d((\mu_1\times\mu_2)\times\mu_A).$$
Also define the fixed reference period
$$A_j=\int_{g\in[U_2]}y_2(g)\,(u_i(x)y_1)(g)\,d\mu_2(g).$$
This is exactly the vector appearing in `LinearMap.toSpanSingleton` at lines 81-82.

### 3.2 The kernel estimate, including all constants and the measure mass

First expand `exists_integrable_kernel_bound` (lines 33-44).  Rapid decay of $y_1,y_2$ gives,
after choosing a sufficiently large common moment order, nonnegative constants $a_1,a_2$ with
$$\|y_1(g_1)\|H_1(g_1)^B\le |a_1|,\qquad
\|y_2(g_2)\|H_2(g_2)^B\le a_2.$$
The chosen kernel-decay theorem supplies $B,N,C_0$ such that, whenever
$\operatorname{mom}_N(r)$ is finite,
$$\|K(r)(g_1\oplus g_2,h)\|\le
 C_0\,\operatorname{mom}_N(r)_{\mathrm{toReal}}\,H_W(g_1\oplus g_2)^B.$$
Here the factor $H_A(h)^0$ in the source is $1$; no estimate in $h$ has been discarded.
Use `Space.height_sum_le` (`ModularDataDecay.lean:49-50`) and the fact that the character
factors have modulus one.  Consequently, pointwise,
$$\begin{aligned}
\|F_{j,r}(q)\|
&\le |C_0|\,\operatorname{mom}_N(r)_{\mathrm{toReal}}
 (H_1(g_1)H_2(g_2))^B\|y_1(g_1)\|\|y_2(g_2)\|\\
&\le D_j\,\operatorname{mom}_N(r)_{\mathrm{toReal}},
\qquad D_j=|C_0|\,|a_1|\,a_2.
\end{aligned} \tag{B}$$
Continuity of the forms and kernel, this constant bound, and finiteness of the quotient measure
prove integrability by `Integrable.of_bound`.  This is why lines 40-44 return both integrability
and the pointwise estimate, not merely a formal norm inequality.

Write $\lambda_A=(\mu_1\times\mu_2)\times\mu_A$ and
$\mathscr V=\lambda_A.\mathrm{real}(\mathrm{univ})$.  The source has a finite-measure instance
(`Reduction/Defs.lean:129-131`), not a blanket probability-measure assumption.  If
$r,r',r'-r$ have finite $N_j$-moments, linearity in $r$ and (B) give
$$\begin{aligned}
\|\Lambda_j(r')-\Lambda_j(r)\|
&=\left\|\int (F_{j,r'}-F_{j,r})\,d\lambda_A\right\|\\
&\le D_j\,\operatorname{mom}_{N_j}(r'-r)_{\mathrm{toReal}}\,\mathscr V.
\end{aligned} \tag{L}$$
The two integrals in the subtraction are integrable by the preceding paragraph.  The total mass
$\mathscr V$ is exactly the final constant in the chained `zero_smul_const` at line 86.  It is
not silently set to $1$ and is not absorbed into $c_i$.

### 3.3 Approximate $w$ by polynomial vectors

By `exists_tendsto_weightedNorm` (`MixedFockModel.lean:87-113`), there are polynomials $P_m$
such that, for every $N$,
$$\operatorname{mom}_N(w-\operatorname{polyVector}(P_m))
 \longrightarrow 0\quad\text{in }[0,\infty].$$
Every polynomial vector has finite moments.  Along a cofinal set of $m$, the moment of the
difference is finite, and (L) yields
$$\|\Lambda_j(\operatorname{polyVector}(P_m))-\Lambda_j(w)\|
\le D_j\,\operatorname{mom}_{N_j}(w-\operatorname{polyVector}(P_m))_{\mathrm{toReal}}
 \mathscr V\longrightarrow0.$$
`ENNReal.tendsto_toReal` is applied at $0$, where finiteness is valid.  Hence, for each fixed
$j$,
$$\Lambda_j(\operatorname{polyVector}(P_m))\longrightarrow\Lambda_j(w).
\tag{T}$$
This is a norm estimate for Bochner integrals, not an assertion of pointwise dominated
convergence for the entire triple integral.

### 3.4 Why every polynomial approximation lies on one complex line

The variables coming from the two column blocks cover all variables of a polynomial on the
doubled space.  Thus `mem_rename_range_mul` (`SmoothMatrices.lean:86-93`) expresses every
polynomial as a finite sum of products $PQ$, with $P$ depending only on the first block and $Q$
only on the second.  `Submodule.mul_induction_on` at lines 87-100 reduces the required claim to
one such product; additivity of `polyVector`, of the integrand, and of the integral handles the
finite sum.  The zero polynomial gives the zero multiple, so there is no unhandled base case.

For a product $PQ$, the calculation is as follows.

1. **Separate the doubled kernel.**  `integral_prod_symm` is justified by the integrability
   obtained in §3.2.  The identity
   $\delta_x(z)=\delta_{x_1}(z_1)\delta_{x_2}(z_2)$ follows by extensionality and
   `fromCols_toCols`.  `modKernel_sum_left` (`TwoLineTerms.lean:91-97`) then factors the doubled
   kernel into the $(U_1,A)$ and $(U_2,A)$ kernels.  The character rewrites use `hE`; character
   values are units, so the `field` simplifications cancel only nonzero character scalars.  No
   quotient-measure factor appears in this seesaw identity.
2. **Identify the two lifts.**  After `lift` and `integral_prod_mul` are expanded, Fubini turns
   the triple integral into the $A$-period of the lift with real polynomial $P$ times the lift
   with real polynomial $Q$.  The additive branch uses `integral_add` with both summands known
   integrable; this is why no polynomial summand disappears.
3. **Reduce variable polynomials to the fixed edge polynomials.**  The two applications of
   `IsEdgeFamily.exists_lift_eq_realConv` (`SharpData.lean:423-428`) choose compactly supported
   smooth $\alpha_P,\beta_Q$, independent of $i,x,y_1,y_2$, such that the variable-polynomial
   lifts are real convolutions of the lifts for the fixed $\Phi_1,\Phi_2$.
4. **Extract one scalar.**  For a cusp kernel $e$, `petersson_realConv_realConv`
   (`Petersson.lean:184-191`) states
   $$\langle R(\alpha)F,R(\beta)F'\rangle
   =\mathcal I_e(\alpha,\beta)\langle F,F'\rangle,$$
   where
   $$\mathcal I_e(\alpha,\beta)=\int_x\int_y
   \overline{\alpha(x)}\,\beta(y)\,
   \frac{\overline{e(x^{-1}y)}}{e(1)}\,dy\,dx.$$
   Lines 91-95 apply this with the displayed `star`/conjugate-form modifications; call the
   resulting scalar $\rho_{P,Q}$.  It depends on $P,Q$ and the fixed kernels, but not on
   $i,x,y_1,y_2$.
5. **Use adjointness.**  `IsArrow.integral_mul_formLift_swap`
   (`Arrow.lean:78-82`) converts the resulting fixed-data period on $A$ to $A_j$.  Therefore
   $$\Lambda_j(\operatorname{polyVector}(PQ))=\rho_{P,Q}A_j
   \qquad\text{for every }j\in J.$$

Summing the products proves that for every $m$ there is one $r_m\in\mathbb C$ such that
$$\Lambda_j(\operatorname{polyVector}(P_m))=r_mA_j\qquad(\forall j).$$
In geometric terms, the vector $\Lambda(\operatorname{polyVector}(P_m)):J\to\mathbb C$ lies in
$\mathbb C A$.  This is the precise content of the membership proof at lines 87-100.

### 3.5 Closedness gives $\kappa$, but gives no nonvanishing

The range of
$$z\in\mathbb C\longmapsto zA\in\mathbb C^J$$
is `LinearMap.toSpanSingleton ... .range` at lines 81-82.  It is one-dimensional (or zero), hence
closed in the product topology; completeness of the source space is not needed.  The source uses
`closed_of_finiteDimensional.isSeqClosed`.  By (T), the vectors converge componentwise to
$\Lambda(w)$.  Closedness therefore gives some $\kappa\in\mathbb C$ with
$$\boxed{\Lambda_j(w)=\kappa A_j\qquad\text{for every }j\in J.} \tag{K}$$
This is the relation `hκ` used at lines 119-120.

If $A=0$, the line is $\{0\}$, the conclusion is $0=0$, and any $\kappa$ is a possible
witness.  If $A\ne0$, a nonzero coordinate would determine $\kappa$, but the theorem proves no
such coordinate.  Thus (K) provides no argument for $\kappa\ne0$.  This is not a gap in the
limit proof; it is a genuine limitation of the statement.

### 3.6 The nonzero exchange constant and the two transformation laws

For each $i$, specialize the exchange output using `ht i` (lines 101-103).  It gives
$c=c_i\ne0$, the stated squared-norm formula, and, for every partner pair and every group point,
the identity `H` displayed in `ExchangeTheorem.lean:20-21`.  There is no division by $\kappa$.

For equivariance, lines 104-111 use the elementary helper at lines 29-31.  In expanded language,
if a form is $a$ times a lift of the translate of $f$, and the translated second form is $b$
times a descent/lift of that form, then the final functional value is $ab$ times the value on
the composite lift/descent.  The scalar $ab$ is computed as follows:

* `pairWeil_modDatum_single` (`SharpData.lean:375-381`) transforms each point datum under the
  chosen finite integral lift of $g$ and produces the determinant/character factor;
* `IsArrow.formRep_formLift_of_eq_smul` (`Arrow.lean:66-74`) pulls that factor through a lift or
  descent;
* `hE`, its commuted version `e`, the rank equality `o` from `card_congr σ`, and
  `t.apply_det` identify the product with $\chi_i(\det g)$.

The first path uses $h_1,h_2$ and the second uses $h_4,h_3$, in exactly the order at lines
104-111.  Applying $\ell$ and using linearity proves the first two fields of `SquareLaw`.
The matrix block identities $(gx)_j=g(x_j)$ and $(yg)_j=(y_j)g$ are the same block calculations
used here; no extra normalizing determinant is introduced.

### 3.7 Expand the exchange identity into finite point-data sums

It remains to prove (SL).  Fix $i,f,\ell$ and a partner pair $(\Phi,\Psi)$.  To prove an equality
of forms, it suffices to pair with an arbitrary $z$ (`ext_inner_left`).  Set
$$f'=\operatorname{conjForm}z,\qquad
\langle z,F\rangle=\int_{[U_2]}f'(g)F(g)\,d\mu_2(g),$$
where the last equality is the source's Petersson/inner-product convention.  The conjugate form
has the required rapid decay by $h_2$, using
`IsConjKernelPair.form_mem_rapidFunctions` (`SharpData.lean:409-411`).

For $x\in X_i$, put $\mathcal U_x=\Lambda_{(f,f',i,x)}(w)$ whenever $x$ has the required support
property.  By (K),
$$\mathcal U_x=\kappa\,B_x,\qquad
B_x=\langle z,u_i(x)f\rangle. \tag{U}$$
For $y\in Y_i$, let $\mathcal D_y$ be the analogous triple integral over $U_1\times U_2\times A'$
for the point datum $\delta_y$ and fixed polynomial datum $v_*$, and let
$$D_y=\langle z,v_i(y)f\rangle.$$
The descent analogue of steps 1-5 of §3.4 gives
$$\mathcal D_y=D_y \tag{D}$$
whenever $\Psi(y)\ne0$.  More explicitly, `integral_prod_symm` and
`modKernel_sum_right` (`TwoLineTerms.lean:82-89`) separate the two row blocks; `fromRows_toRows`
proves the point-indicator factorization; `hE` in its commuted form handles the character twist;
and lines 127-130 use `h₃.coe_formLift`, `h₄.coe_formLift`, rapid decay, and
`ThetaKernel.integral_lift_eq_integral_descent` (`DualPair/Lift.lean:114-120`) to convert the
$A'$-period into $D_y$.

Write $K^U_x$ and $K^D_y$ for the point-data integrands whose triple integrals
are $\mathcal U_x$ and $\mathcal D_y$; in particular, $K^U_x$ is the integrand
$F_{(f,f',i,x),w}$ from §3.1, and $K^D_y$ is its $A'$-side analogue.

The exchange identity `H`, expanded by `modDatum_eq_sum`
(`ModularDataDecay.lean:52-54`) on both data, gives at every fixed $(g_1,g_2)$
$$\int_h\sum_x\Phi(x)K^U_x((g_1,g_2),h)\,d\mu_A(h)
=c_i\int_{h'}\sum_y\Psi(y)K^D_y((g_1,g_2),h')\,d\mu_{A'}(h').
\tag{E}$$
Here `thetaIntegral`, `pairTheta`, `map_sum`, and `map_smul` are unfolded exactly as at lines
121-122.  Both sums are finite.  The coefficients and characters are left in the same order as
in `H`; this is the equation called `K` in the compact proof.

### 3.8 Integrate the finite sums: every nonzero-coefficient term is covered

The helper at `OneSquare.lean:22-27` has hypothesis that $F_t$ is integrable **only when its
coefficient is nonzero**.  A zero-coefficient term is identically zero after scalar
multiplication and needs no regularity.  Integrability of the finite sum follows from
integrability of the remaining terms, and two applications of product integration give
$$\int_g\int_h\sum_t a_tF_t(g,h)
=\sum_t a_t\int_{(g,h)}F_t. \tag{FI}$$
This is ordinary finite additivity plus Fubini, not an interchange of an infinite sum and an
integral.

For the $A$-side, if $\Phi(x)\ne0$, partner support gives
$x=\operatorname{invLastRows}(\sigma,k)$.  Then
`hasLeftInv_invLastRows_transpose` (`PartnerAlgebra.lean:44-45`) supplies exactly the hypothesis
in the test set $J$.  When the bound was selected at lines 73-78,
`isPrimitiveMatrix_of_liftFn_ne_zero` (`ModularDataDecay.lean:36-47`) converted this residue-ring
left inverse into local primitivity on the support of the adelic lift; the same lines supply the
Schwartz--Bruhat lift, the nonempty modulus places, and the disjointness of the star places.
Thus the previously selected kernel bound applies and gives integrability, and (U) evaluates its
integral.  Applying (FI) yields
$$\int_{g_1,g_2}\int_h\sum_x\Phi(x)K^U_x
=\sum_x\Phi(x)\mathcal U_x
=\kappa\sum_x\Phi(x)B_x. \tag{I-U}$$

For the $A'$-side, if $\Psi(y)\ne0$, partner support gives
$y=\operatorname{firstCols}(\sigma,k)$.  The identity
`invFirstRows_mul_firstCols` (`PartnerAlgebra.lean:38-41`) supplies a left inverse.  Now
`pairTheta_modDatum_decay` (`ModularDataDecay.lean:56-67`), with nonempty modulus places from
`ht`, plus the same rapid-decay argument as §3.2, proves integrability.  The hypothesis
`weightedNorm_polyVector_ne_top` handles $v_*$.  `integral_prod_symm` and (D) evaluate every
such term, so
$$\int_{g_1,g_2}\int_{h'}\sum_y\Psi(y)K^D_y
=\sum_y\Psi(y)D_y. \tag{I-D}$$

Integrate (E) in $(g_1,g_2)$, use (I-U) and (I-D), and pull the constant $c_i$ out of the
integral.  The result is
$$\kappa\sum_{x\in X_i}\Phi(x)\langle z,u_i(x)f\rangle
=c_i\sum_{y\in Y_i}\Psi(y)\langle z,v_i(y)f\rangle. \tag{S}$$
These are lines 123-126: the rewrites `mul_smul_comm`, `Finset.mul_sum`,
`integral_const_mul`, and `mul_left_comm _ c` only rearrange finite scalar products.  No term of
the exchange product has been dropped: off-support terms contribute zero, and every on-support
term receives exactly the integrability and evaluation argument above.

Since $c_i\ne0$, (S) is equivalent to
$$\sum_y\Psi(y)\langle z,v_i(y)f\rangle=
\frac{\kappa}{c_i}\sum_x\Phi(x)\langle z,u_i(x)f\rangle.$$
The only division here is by $c_i$.  As $z$ is arbitrary, `ext_inner_left` proves
$$\sum_y\Psi(y)\,v_i(y)f=
\frac{\kappa}{c_i}\sum_x\Phi(x)\,u_i(x)f.$$
The final lines 127-134 are the descent/inner-product expansion described after (D), together
with the row-block and character simplifications.  Applying $\ell$ and
`map_sum`/`map_smul` gives (SL), completing `SquareLaw`.

If $\kappa=0$, (S) says only that the right-hand partner period vanishes (using $c_i\ne0$), and
(SL) has zero on its right.  It yields no nonzero comparison of the two paths and no statement
that $u_i$ or $v_i$ is injective or nonzero.

## 4. Exact source map

| Mathematical step | Exact compact source |
|---|---|
| Finite-sum Fubini, zero coefficients included | `OneSquare.lean:22-27` |
| Two-edge scalar multiplication helper | `OneSquare.lean:29-31`; `SharpData.lean:375-381`; `Arrow.lean:66-74` |
| Rapid-decay integrability and pointwise bound | `OneSquare.lean:33-44`; `Definite.lean:57-63`; `ModularDataDecay.lean:49-50`; `Reduction/Defs.lean:129-131` |
| Statement and quantifier order | `OneSquare.lean:59-70`; `SquareLawFourier.lean:67-72` |
| Exchange input | `OneSquare.lean:71-72`; `ExchangeTheorem.lean:16-21` |
| Choice of $N_j,D_j$ and all test indices | `OneSquare.lean:73-78` |
| Polynomial approximation | `OneSquare.lean:79-80`; `MixedFockModel.lean:87-113` |
| Error estimate, mass factor, componentwise limit, closed scalar line | `OneSquare.lean:81-86`; `MixedFockModel.lean:21-24,39-40` |
| Polynomial separation and real-convolution/Petersson proof of line membership | `OneSquare.lean:87-100`; `SmoothMatrices.lean:86-93`; `SharpData.lean:423-428`; `Petersson.lean:184-191`; `Arrow.lean:78-82`; `TwoLineTerms.lean:91-97` |
| Exchange $c_i\ne0$, norm formula, character/rank data | `OneSquare.lean:101-103`; `ExchangeTheorem.lean:18-21` |
| Left/right equivariance | `OneSquare.lean:104-111`; `Arrow.lean:66-74`; `SharpData.lean:375-381` |
| Pairing with $z$ and conjugate rapid form | `OneSquare.lean:112-113`; `Reduction/Defs.lean:166-176` |
| $A'$-side integrability and Fubini | `OneSquare.lean:114-118`; `ModularDataDecay.lean:56-67`; `PartnerAlgebra.lean:38-45` |
| $A$-side limit relation and partner support | `OneSquare.lean:118-120`; `PartnerAlgebra.lean:25-30,44-45` |
| Pointwise exchange expansion | `OneSquare.lean:121-122`; `ModularDataDecay.lean:52-54`; `LineParabolic.lean:87-88` |
| Finite sums to the scalar identity (S) | `OneSquare.lean:123-126` |
| Descent/adjoint identification and final character/block normalizations | `OneSquare.lean:127-134`; `TwoLineTerms.lean:82-89`; `Arrow.lean:61-82`; `DualPair/Lift.lean:114-120` |
| Operator and datum definitions | `SharpData.lean:362-370`; `NameModulus.lean:57-71`; `PairDefs.lean:289-301`; `Arrow.lean:17-25` |

The saved accepted Lean 4.33.1 snapshot is
`.scratch/rh-grh-readable/selected-proofs/5ef8d20c-26aa-5aa9-a29e-7966fc157397.solution.lean`.
I extracted its `OneSquare` declarations from `integral_integral_sum_eq` through the end of the
proof, renamed `one_square_oai` back to `one_square`, removed whitespace, and compared with the
pinned compact segment.  They were identical (normalized SHA-256
`90ab83df8e9e3e3a57fece95677ae308bce0c912dbfda533a995ba4a087608ae`).
Thus the accepted snapshot does not contain a different argument that needs reconciliation.

## 5. Checks performed and remaining inputs

### Verified directly in this analysis

* The statement, matrix types, and quantifier order were read from the pinned source, not from
  the article's earlier prose.
* The limit estimate includes $\mathscr V$, and the error tends to zero by the displayed chains.
* Every use of Fubini in the final partner identity is supported either by the already chosen
  bound or by partner support plus `pairTheta_modDatum_decay`.
* The finite partner expansion was checked term by term, including zero coefficients and both
  left-invertibility constructions.
* The final scalar equation and its division were checked algebraically.  In particular,
  nonvanishing of $c_i$ suffices and nonvanishing of $\kappa$ is never used.
* The accepted snapshot and compact proof have the textual identity described in §4.
* `Checks.lean` was compiled locally with Lean 4.33.1 (`Checks.log`, exit 0).  It checks abstract
  versions of (FI), closed-line passage to the limit, and division by $c_i\ne0$.  Its three named
  results depend only on `propext`, `Classical.choice`, and `Quot.sound`.

These small checks are checks of the exposition's mechanisms, not a replay of `one_square`.

### Inputs not reproved here

The derivation starts with `exchange_theorem`; its own exposition remains the separate
`ch3-exchange` blocker.  It also uses the source's earlier kernel-decay, polynomial-density,
real-convolution/Petersson, seesaw, and lift/descent-adjunction lemmas at the exact locations in
§4.  Their statements and roles are expanded above, but their own proofs are outside this entry.

The proof does not need a Gan--Qiu--Takeda numerical comparison.  No quotient measure is
identified with a Tamagawa measure, and no positive literature constant is substituted for
$\kappa$.  The unresolved literature-normalization comparison recorded in `GAPS.md` therefore
remains untouched, not silently resolved.

I did not replay the whole compact Lean 4.35.0 project locally.  The saved accepted snapshot's
compilation is external provenance; the local Lean check covers only `Checks.lean`.

## 6. Recommendation

**Recommend `CHECKED` for `ch3-one-square`, with the dependency status of `ch3-exchange`
unchanged and with the $\kappa$-zero caveat retained verbatim.**

The reason is that both blockers named in `GAPS.md`—the sequential limit and the integral-sum
identification—now have complete derivations: the constants and measure mass in the limit are
explicit, polynomial line membership is derived, all support/integrability hypotheses are
accounted for, and the final finite-sum and character calculations end at the exact `SquareLaw`
statement.  There is no residual mathematical gap within `OneSquare.lean:79-86,112-134`.

This recommendation does **not** promote `ch3-exchange`, any downstream chain-volume entry, or
the whole readable proof.  It also does not assert $\kappa\ne0$.  If the coordinator requires
every transitive source dependency to be expanded before an entry can be called CHECKED, then
the smallest precise residual is instead: “keep INFERRED pending the independently tracked
`ch3-exchange` exposition”; no additional `OneSquare`-local residual has been identified.
