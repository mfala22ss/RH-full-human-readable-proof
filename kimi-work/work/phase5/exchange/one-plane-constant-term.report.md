# One-plane descent A: constant term and normalization

## 1. Assigned component, provenance, and result

**Assignment.** `src/New/Exchange/EqualRankValue.lean:44-82`, specifically the one-plane use of `exists_constant_term_thetaLarge` at line 54, the zero-orbit constant-term calculation at lines 61-82, and the constants at lines 56 and 59. The determinant-vector `SurjOn` construction and the induction at lines 83-87 are the separate m4 assignment. They are used below only to identify the map whose rapidity and exchange property are proved here.

The pinned checkout was read at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Paths below are relative to `.scratch/grh-lean/grh-compact/src` unless stated otherwise. This is a source derivation, not a new proof of RH/GRH and not a replay of the compact Lean 4.35.0 project.

**Result.** The assigned component is **CLOSED**. In particular, the nonzero vacuum factor is not being multiplied in twice: one copy appears in the descended complex scalar and its squared modulus is cancelled by the denominator of the descended real constant. The resulting scalar is allowed to be zero when the old scalar is zero; no nonvanishing assertion is smuggled in.

## 2. Corrected plain statement

### 2.1 The descent statement and its quantifier order

Let $A:W'\twoheadrightarrow W$ and $X:V_1\twoheadrightarrow V$ be adapted splittings by one hyperbolic plane. Put
$$N=\operatorname{card}n,\qquad R=\operatorname{card}r,\qquad e=R-N/2\in\mathbb Z,$$
where the subtraction and division are integer operations, and $N$ is even. The target indices satisfy $\operatorname{card}r'=R+2$ and $\operatorname{card}n'=N+2$. Here $\sigma:b\sqcup r\simeq n$ and $\sigma':b\sqcup r'\simeq n'$ order the rows used in the standard finite data.

After the reindexing in `EqualRankValue.lean:52-53`, the one-plane content of `exists_stdExchange_removing_planes` (`44-48`) is the following. There are a Boolean model parameter $\beta$, an integer cone parameter $d=1$ or greater, and a real number $C$, all independent of the tame character, with the following property. Define the real-data map
$$\mathcal F(v')=\int_{(k,t)}\operatorname{coneIntegrand}_{A,X,\mu,\beta,d}(v')(k,t)\,dk\,dt. \tag{2.1}$$
Suppose that a top standard exchange package consists of rapid data $v',y$, a real constant $D$, and, **for every** $\mathfrak c$, a complex scalar $c_{\mathfrak c}$ such that
$$D\lVert c_{\mathfrak c}\rVert^2=\Lambda_{\mathfrak c}(e+1)\,\ell(\mathfrak c) \tag{2.2}$$
and, on every integral standard matrix,
$$I'_{W',V'}(v')=c_{\mathfrak c}J_{W',U}(y). \tag{2.3}$$
Then $\mathcal F(v')$ and $\operatorname{realSlice}_{A,U}(0,y)$ are rapid. Moreover, for each $\mathfrak c$ there are a nonzero $\gamma_{\mathfrak c}$ and a unit-modulus reindexing phase $a_{\mathfrak c}$ such that the descended choices
$$\boxed{\quad D_{\rm new}=\frac{DC}{\lVert\kappa_A\rVert^2},\qquad
 c_{{\rm new},\mathfrak c}=\frac{c_{\mathfrak c}\kappa_Aa_{\mathfrak c}}{\gamma_{\mathfrak c}}\quad} \tag{2.4}$$
satisfy
$$D_{\rm new}\lVert c_{{\rm new},\mathfrak c}\rVert^2
 =\Lambda_{\mathfrak c}(e)\,\ell(\mathfrak c) \tag{2.5}$$
and
$$I_{W,V}(\mathcal F(v'))=c_{{\rm new},\mathfrak c}\,J_{W,U}(\operatorname{realSlice}_{A,U}(0,y)). \tag{2.6}$$
Here $\kappa_A=(\operatorname{vacuumFactor}(\operatorname{isAdapted\_homSource}\ A\ U)).1\in\mathbb C^\times$.

The full source theorem additionally returns the determinant-vector surjectivity, under its separate rank and weight hypotheses. That second conjunct is not being claimed to be proved in this report. The quantifier order above is important: $D,C,\beta,d$ do not depend on $\mathfrak c$; $\gamma,a,c,c_{\rm new}$ are chosen after $\mathfrak c$. Nothing in (2.4) asserts $c_{\rm new}\ne0$.

### 2.2 Exact theta and character conventions

For $S$ of rank $n_S$ and $T$, write $\gamma_S=\operatorname{rankTwist}(\mathfrak c.\nu^{-1},n_S)$. Then
$$I_{S,T}(v,\Phi)(g)=\int_{[U(T)]}\theta\!\left(\omega_{\gamma_S,\gamma_S}(g,h)(v\otimes\Phi\otimes\mathrm{vac})\right)\,dh,$$
which is `thetaLarge` (`ThetaIntegralLaws.lean:47-50`). The small side is
$$J_{S,U}(y,\Psi)=\int_{[U(U)]}\theta\!\left(\omega_{\operatorname{rankTwist}(\mathfrak c.\nu,n_S),\,\upsilon^{\operatorname{card}U}}
 (g,h)(y\otimes(\Psi\circ\mathsf T)\otimes\mathrm{vac})\right)\,dh,$$
read at $\mathfrak c.readsAt.star$, exactly as in `ExchangeDifference.lean:14-18`. Here
$$\operatorname{rankTwist}(a,n)=a\,\upsilon^{\lfloor n_S/2\rfloor},\qquad
 \omega_{\alpha,\beta}(g,h)=\alpha(\det h)\beta(\det g)^{-1}\omega(hxg^{-1}),$$
from `PairDefs.lean:276-301`.

The two quotient measures are the development's own $\Gamma.qms$ measures, not Tamagawa measures supplied from outside the proof. The isotropic-line radical measure is the product of the invariant **probability** measures on $\mathbb A^n/E^n$ and $\mathbb A/E$ (`ConstantTerm.lean:18-20`). No numerical quotient-measure factor is omitted from the formulas below.

For a sign-frame matrix $s$, the exact finite function is
$$\operatorname{stdColDatum}_{\chi,s}(y)=
 \mathbf 1_{\{y\text{ integral}\}}\,
 \operatorname{invOnUnits}(\chi,\det(sy)),$$
where `invOnUnits` is $\chi^{-1}$ on integral units and zero otherwise. The row datum $\operatorname{stdRowDatum}_{\sigma,\chi,s}$ is obtained by completing the rows by $\sigma$ (`ShearInvariance.lean:40-50`). A local datum puts the real vector at infinity, this named function at the selected places, and the finite vacuum elsewhere (`LineParabolic.lean:79-88`).

### 2.3 The $L$-value normalization

For $d\in\mathbb N$, define
$$Q_S=\prod_{w\in S}q_w,\qquad
 \Pi_{\mathfrak c}(d)=Q_S^{d^2}\prod_{j=1}^{d}\lVert L^S(j,\mathfrak c.\nu)\rVert^2.$$
For $e\in\mathbb Z$, the source definition is
$$\Lambda_{\mathfrak c}(e)=
 \frac{\Pi_{\mathfrak c}(e.\mathrm{toNat})}{\Pi_{\mathfrak c}((-e).\mathrm{toNat})},$$
not merely $\Pi(e)$ (`LargeSideConstantTerm.lean:21-33`). Thus $\Lambda(e)=\Pi(e)$ for $e\ge0$, while $\Lambda(e)=\Pi(-e)^{-1}$ for $e<0$. Its positivity, including nonvanishing of the $L$-factors under the positive-weight hypothesis, is proved at lines 31-33.

## 3. The one-plane large-side constant term

This section expands `exists_constant_term_thetaLarge`, `LargeSideConstantTerm.lean:63-165`, because it is the analytic input at `EqualRankValue.lean:54`. It is not replaced by a literature exchange theorem.

### 3.1 The two index branches and the universal real constant

Choose $\beta\in\{\mathrm{true},\mathrm{false}\}$ and $z\in\mathbb N$ with
$$e=\begin{cases}z&\beta=\mathrm{true},\\-z-1&\beta=\mathrm{false}.\end{cases}$$
The source actually integrates with the cone parameter $d=z+1$. Since $N$ is even, write $N=2d_0$, and set
$$\tau_\beta(s)=d_0-R+\begin{cases}s-1&\beta=\mathrm{true},\\-s&\beta=\mathrm{false}.\end{cases}$$
Then $\tau_\beta(d)=d_0-R+e=0$ and $1\le d$, $1<d+1$ (`LargeSideConstantTerm.lean:69-74`). Equivalently,
$$d=\begin{cases}e+1&(e\ge0),\\-e&(e<0).\end{cases}\tag{3.1}$$

Let $c_1\ne0$ be the real constant produced by the orbit/Iwasawa unfolding (`ConstantTerm.lean:77-82,109-134`). Let $l_\beta\in\mathbb C^\times$ be the model unit supplied independently of the tame character by `exists_lineTerm_localDatum` (`LineGaussSum.lean:20-27`). Membership in $\mathbb C^\times$ proves $l_\beta\ne0$, not $\lVert l_\beta\rVert=1$; its norm will remain explicitly inside $C$. Let $\eta_\beta$ be the real volume of the finite idele unit group for the transported Haar measure $\rho_\beta$ defined at `LargeSideConstantTerm.lean:75-82`. Put $\alpha=\operatorname{scaleIdele}(E)$. The source chooses
$$\boxed{\quad C=\left\lVert c_1\eta_\beta l_\beta\,|\alpha|^d\right\rVert^2.\quad}\tag{3.2}$$
All factors in (3.2) are independent of $\mathfrak c$. This is the $C$ returned at line 82.

The positivity of $\eta_\beta$ has an exact source. `IsHeckeOfType.tate_integral` returns, as its first conjunct,
$$\mu.\mathrm{real}(\mathrm{idelesUnitOff}\;\emptyset\cap V)\ne0$$
(`HeckeContinuation.lean:59-65`, with the proof at `70-74`). The application at `LargeSideConstantTerm.lean:92-96` takes $V=\mathrm{univ}$ and $\mu=\rho_\beta$. Its set intersection is precisely the set in the definition $\eta_\beta=(\rho_\beta).\mathrm{real}(\mathrm{idelesUnitOff}\;\emptyset\cap\mathrm{univ})$ at line 81. Since `Measure.real` is nonnegative, the displayed nonvanishing gives $\eta_\beta>0$. Together with $c_1\ne0$, $l_\beta\ne0$, and $|\alpha|>0$, this proves $C>0$. Only existence and independence of $\mathfrak c$ are needed in the statement, and no modulus-one assertion about $l_\beta$ is used.

### 3.2 Fourier constant term and the first two interchanges

For a vector $x$ in the lower target and a datum $f$, the isotropic-line contribution is
$$\operatorname{CT}_A(x;f)=
 \begin{cases}
 \displaystyle\mathbin{\text{avg}}_y\,\theta(A.\operatorname{thetaTerm}(f)(\operatorname{lineRadical}_A(y,0),x,1))&x^*Jx=0,\\
 0&\text{otherwise},
 \end{cases}$$
which is `constTermAt` (`ConstantTerm.lean:22-25`). Its integral over the two radical coordinates is `constTermAt_eq_integral` (`31-36`). The probability-measure average evaluates the additive character orthogonality: non-isotropic $x$ contributes zero.

The theta-series expansion gives
$$\sum'_x\operatorname{CT}_A(x;f)=
 \int_q\operatorname{pairTheta}(f)(\operatorname{lineRadical}_Aq,1)\,dq. \tag{3.3}$$
The interchange is `hasSum_constTermAt` (`38-45`): `summable_norm_mixedTerm` supplies the norm-summable dominating family, and dominated convergence, rather than a formal `tsum` rewrite alone, justifies integration.

For a target-bounded datum, `integral_thetaIntegral_lineRadical` then states
$$\int_q\Theta_{W',V'}(f)(\operatorname{lineRadical}_Aq\,g)\,dq
 =\int_{[U(V')]} \sum'_x
 \operatorname{CT}_A(x;\omega(g,h)f)\,dh. \tag{3.4}$$
The exact target bound is $\lVert\operatorname{pairTheta}(f)(g,h)\rVert\le C\,H(g)^B$, uniform in $h$ (`ThetaIntegralLaws.lean:52-54`). On the compact fundamental domain supplied by `exists_isCompact_rat_mul_radicalElt_mem`, `exists_mul_height_pow_le` turns this into an integrable dominating function. `integral_integral_swap` is applied only after that estimate (`ConstantTerm.lean:61-70`).

At a standard datum, the $x=0$ term on the large side vanishes: `sourceTerm_localDatum` is applied with $G=0$, and a hypothetical nonzero value would produce an integral primitive matrix incompatible with the zero frame constraint. This is the support argument at `LargeSideConstantTerm.lean:99-106`, using `EquivariantCoefficients.lean:127-149` and `isPrimitiveMatrix_of_stdColDatum_ne_zero`. Thus the unfolding hypotheses are genuinely satisfied.

### 3.3 Orbit unfolding, Poisson summation, and the line-term formula

The nonzero isotropic vectors are grouped by the rational $E^\times$-orbit of the split isotropic frame `X.k`. Witt extension identifies the orbit; `constTermAt_smul_k` identifies the contribution of $\xi X.k$ with the corresponding `lineTerm` (`ConstantTerm.lean:51-59,135-158`). The stabilizer is a central scalar. Rational-orbit unfolding and the Iwasawa measure identity consequently give
$$\int_{[U(V')]} \sum'_x\operatorname{CT}_A(x;\omega(g,h)f)\,dh
 =c_1\int_m\Theta_0, \tag{3.5}$$
provided the right side is integrable. Here
$$m=\big((\operatorname{principalAdeleUnits}.qms(\mathrm{haar}))\times[V]\big)\times\mathrm{haar},$$
$$\Theta_0(p)=|p_{1,1}|^{R+1}\sum_{\xi\in E^\times}
 \theta(\operatorname{lineTerm}_{A,X,\mathrm{true}}(\xi,F(\operatorname{lineLevi}_X(p_1)p_2))),$$
and $F(h)=\omega_{a,b}(g,h)f$ (`ConstantTerm.lean:77-82`). The constant $c_1$ is exactly the nonzero real covolume change returned by `integral_orbitMeasure_iwasawa`; no value for it is invented.

The two isotropic models are related by the theta lattice sum, not by an unproved analytic identity:
$$\sum_\xi\theta(\operatorname{lineTerm}_{A,X,\mathrm{true}}(\xi,f))
 =\sum_\xi\theta(\operatorname{lineTerm}_{A,X,\beta}(\xi,f)). \tag{3.6}$$
This is `tsum_lineTerm` (`TwoLineTerms.lean:189-227`), with its explicit adapted mixed-model frames. It also defines $\operatorname{lineTermReal}$, the real slice used in the cone integral (`ThetaIntegralLaws.lean:21-28`).

For a standard row datum, the finite isotropic-line calculation is
$$\operatorname{lineTerm}_{A,X,\beta}(x;v'\otimes\Phi_{sN'})
 =l_\beta\gamma_G H_{\beta,\mathfrak c}(x)\,
   (L_{\beta,x/\alpha}v')\otimes\Phi_s, \tag{3.7}$$
where $N'$ is the adapted $I'$-block and $L_{\beta,a}=\operatorname{lineTermReal}_{A,X,\beta}(a)$. The scalar $H$ is zero unless $a=x/\alpha$ is integral away from $S\cup\bar S$ and the requisite values at $S$ are units; on that support it is an explicit quotient of `invOnUnits` values. The exact formula is `LineGaussSum.lean:20-25,39-59`. The local matrix Gauss sum yields
$$\lVert\gamma_G\rVert^2=(\operatorname{Nat.card}\operatorname{ResidueRing})^{-1}=Q_S^{-1},$$
not an unspecified positive number (`ShearInvariance.lean:118-145`). The real and finite factors in (3.7) are the vacuum projection and finite Fourier integral from `mixedTerm_localDatum` (`EquivariantCoefficients.lean:83-108`), with $\operatorname{vol}(O)=1$ in the local normalization.

On integral finite $K_f$, `pairWeil_stdRowDatum_eq_self` proves that the Weil action fixes the standard local datum: integrality gives the partner law, the determinant character is $\nu^{-1}\upsilon^{\lfloor N/2\rfloor}$, and the $\upsilon$ determinant factor is one (`LargeSideConstantTerm.lean:42-52`). Also,
$$\operatorname{rankTwist}(a,N+2)=\operatorname{rankTwist}(a,N)\upsilon$$
by `rankTwist_eq_mul_of_splitting` (`39-40`), and evenness gives
$$(\operatorname{rankTwist}(\nu,N).\operatorname{spaceChar})(N)=\nu.baseChange$$
(`LocalCharacters.lean:16-18`). These identities account for every character in the Levi calculation `lineTerm_pairWeil_levi`, including the powers $|u|^{R+1}$ and $|x|^{N/2}$ (`TwoLineTerms.lean:171-184`). The descent application later sets $u=1$, satisfying its disjunctive hypothesis.

### 3.4 The cone integrand and integrability on the lower side

For $p=(k,t)$, the cone integrand is exactly
$$\mathcal C_{\beta,\sigma}(v')(k,t)=
 \left(\prod_x(t_x/\lVert t_x\rVert)^{2\mu(x)}\right)|\iota_\infty(t)|^\sigma\;
 L_{\beta,t}\!\left(\omega_{\mathbb R}^{(N'/2-\mu,0)}(1,k)v'\right),$$
from `EquivariantCoefficients.lean:27-31`. The measure is the product of Haar measure on the maximal compact group and Haar measure on the archimedean torus.

For $\sigma\ge1$ and rapid $v'$, `integrable_coneIntegrand` gives all three needed conclusions:
$$\mathcal C_{\beta,\sigma}(v')\in L^1,\qquad \int\mathcal C_{\beta,\sigma}(v')\text{ is rapid},$$
and for every weighted moment $N$ there is an integrable $\phi_N$ with
$$\operatorname{weightedNorm}_N(\mathcal C_{\beta,\sigma}(v')(p))
 \le\lVert\phi_N(p)\rVert_\mathrm{en}. \tag{3.8}$$
The proof is not omitted positivity. `weightedNorm_smul` removes the scalar, the phase product has modulus one, the mixed-slice and real-Weil estimates bound the Fock moments, and compactness handles $k$. Writing $\sigma=1+(\sigma-1)$ and using `rpow_add_one` leaves the standard integrable archimedean factors involving $(1+|\log|t||^2)^{-1}$; the required polynomial-/logarithmic inequalities are proved at `EquivariantCoefficients.lean:41-61`. Rapidity of the Bochner integral follows by `weightedNorm_integral_le` and `isRapidDatum_integral` (`MixedFockModel.lean:60-69`). The same estimates provide the dominating functions for Fubini below.

Fix an integral standard $s$ and $g$, and let $\mathcal L(h)$ be the lower theta functional on the real datum, with the fixed named finite function $\Phi_s$. Define
$$Z_\beta(\sigma)(h,p)=\mathcal L(h)(\mathcal C_{\beta,\sigma}(v')(p)).$$
For $\sigma\ge1$, rapidity, the standard finite support, and `pairTheta_decay_of_onto` make $Z_\beta(\sigma)$ integrable on $[U(V)]\times(K\times T)$ (`LargeSideConstantTerm.lean:120-129`). This uses (3.8) and target boundedness, not merely measurability of each factor.

### 3.5 Tate's integral and the product formula

Let $\psi=\mathfrak c.\nu.baseChange.finPart$. The finite test function at lines 89-96 is
$$f(p,a)=
 \begin{cases}
 \chi^{-1}(\pi a)/\chi^{-1}(\pi(\bar a)p)&
 \text{if }e_{(S\cup\bar S)^c}a\in\widehat O,\\
 0&\text{otherwise}.
 \end{cases}$$
At $p=1$, its nonzero support is integral outside $S\cup\bar S$ and unit at $S$; it depends only on the required $S$-coordinates and satisfies the invariance $f(a)\psi(a)=1$ on the global unit subgroup. These are precisely the three hypotheses checked at `LargeSideConstantTerm.lean:92-96`.

The model change $j_\beta$ is the identity for $\beta=\mathrm{true}$ and $a\mapsto a^{-1}\bar a$ for $\beta=\mathrm{false}$. The measure $\rho_\beta$ is Haar and $\eta_\beta=\rho_\beta(\text{units})$ as a real number (`75-82`). The measure-preserving equivalences involving $\varepsilon_\beta$ are stated at lines 78-80. Tate's finite integral therefore gives, for real $s>1$,
$$\int f(1,a)\psi(a)|a|_f^s\,d\rho_\beta(a)
 =L^S(s,\nu)\,\eta_\beta, \tag{3.9}$$
with absolute integrability (`HeckeContinuation.lean:56-97`). Here $L^S$ is the partial Euler product with $S\cup\bar S$ removed (`AutCharLFunction.lean:49-52`).

The principal-idele change $J_\beta$ is defined at lines 115-118. After substituting (3.6)-(3.7), the orbit sum becomes a sum over principal adele units. The explicit change of variables at lines 140-151 uses:

* the measure-preserving product associators and $\varepsilon_\beta$;
* invariance of the chosen Haar measure under multiplication and inversion;
* $f(\varpi,a)=f(1,ac)$ for the special idele $c$ below;
* $|\iota(\xi)|=1$ for $\xi\in E^\times$ (the product formula `ideleAbs_toAdele`);
* multiplicativity of `finPart`, the star/inverse law of $\nu.baseChange$, and its archimedean weight formula;
* `spaceChar_rankTwist`, which requires the stated evenness of $N$.

Fubini is applied only to the product of the integrable Tate factor and the integrable $Z_\beta$ factor (`LargeSideConstantTerm.lean:130-136`). The result is the central identity, for $s>1$:
$$\boxed{\begin{aligned}
&\Theta(\tau_\beta(s))\text{ is }m\text{-integrable, and}\\
&\int_m\Theta(\tau_\beta(s))
 =R_\beta(s)\big(L^S(s,\nu)\eta_\beta\big)
   \int_{[V]\times(K\times T)}Z_\beta(s),
\end{aligned}}\tag{3.10}$$
where
$$\Theta(\sigma)(p)=\Theta_0(p)|p_{1,1}u|^\sigma,\qquad
 R_\beta(s)=l_\beta\gamma_G\nu.baseChange(K)|K|^s,$$
$$K=\operatorname{finIdeleIncl}(c)^{-1}\alpha.$$
These are exactly `B`, `R`, `K`, `Theta`, and `Z` at `LargeSideConstantTerm.lean:86-90,108-151`.

The idele $c$ is not arbitrary. `exists_idele_star_eq_unif` chooses it with prescribed uniformizer values at $S$ and
$$|c^{-1}|_f=Q_S,$$
while it is trivial away from the required conjugate places (`EquivariantCoefficients.lean:154-165`). This identity is what will turn the Gauss factor $Q_S^{-1}$ into $Q_S^{2d-1}$.

### 3.6 Mellin continuation and evaluation at exponent zero

The same raw parameter $s=d+1$ gives $\tau_{\mathrm{true}}(d+1)=1$ and $\tau_{\mathrm{false}}(d+1)=-1$. Thus (3.10) supplies finite integrals at the two endpoints $-1$ and $1$. `mellin_analytic_on_strip` then yields integrability for every exponent in $[-1,1]$, continuity on that closed interval, and real analyticity on its interior (`HolomorphicIntegral.lean:109-123`). The dominant estimate splits according to $0<N\le1$ or $1\le N$, so this is an actual dominated-integral argument, not an assertion that analytic continuation is automatic.

Now restrict the raw variable to $[d,d+1]$. On $(d,d+1]$ we have $s>1$, so (3.10) holds. On the left, $\tau_\beta(s)$ stays in $[-1,1]$, and the Mellin result gives continuity down to $s=d$. On the right:

* $R_\beta$ is a finite product of a constant and a positive real power;
* $L^S(s,\nu)$ is continuous on $[1,\infty)$ by `exists_hasPrimeDensity.1` (`HeckeContinuation.lean:164-177`). Its nontrivial-character hypothesis is discharged because the nonzero weight makes the character nontrivial (`HeckeContinuation.lean:47-53`), exactly as at `LargeSideConstantTerm.lean:155-156`;
* $\int Z_\beta(s)$ is continuous on the interval by the cone integrability and the same Mellin-strip lemma (`LargeSideConstantTerm.lean:152-159`).

Equality on $(d,d+1]$ therefore extends by closure to $s=d$, including $d=1$. Since $\tau_\beta(d)=0$, no limit of an unproved sequence is being taken: this is equality of continuous functions on $[d,d+1]$ from equality on a dense subset. The output $\gamma_{\mathfrak c}$ is the resulting constant in (3.5), and (3.10) becomes
$$\gamma_{\mathfrak c}=c_1R_\beta(d)L^S(d,\nu)\eta_\beta. \tag{3.11}$$
At the same time, product integration and commutation of the continuous linear theta functional with the Bochner cone integral identify the last factor with the lower `thetaLarge` (`161-162`, using `integral_prod` and `ContinuousLinearMap.integral_comp_comm`). Combining (3.4)-(3.5) gives the required constant-term identity
$$\boxed{\begin{aligned}
&\int_q I_{W',V_1}(v',\Phi_{sN'})
  (\operatorname{lineRadical}_Aq\,\iota_A(u,g))\,dq\\
&\qquad=\gamma_{\mathfrak c}\,
 I_{W,V}(\mathcal F(v'),\Phi_s)(g),
\end{aligned}}\tag{3.12}$$
under the source's condition $u=1$ or $R=N$. Equation (3.12) is exactly `LargeSideConstantTerm.lean:63-68` after (3.10) is evaluated at $d$.

### 3.7 The adjacent $L$-value identity and $\gamma\ne0$

The definition of $\Pi$ gives, for $d\in\mathbb N$,
$$\Pi(d+1)=Q_S^{2d+1}\lVert L^S(d+1,\nu)\rVert^2\Pi(d). \tag{3.13}$$
For $e\ge0$, write $e=z$ and $d=z+1$. Then $\Lambda(e)=\Pi(z)$ and $\Lambda(e+1)=\Pi(z+1)$. For $e<0$, write $e=-z-1$ and $d=z+1$. Then $\Lambda(e)=\Pi(z+1)^{-1}$ and $\Lambda(e+1)=\Pi(z)^{-1}$ (including $z=0$, since $\Pi(0)=1$). In **both** branches,
$$\boxed{\quad\frac{\Lambda(e+1)}{\Lambda(e)}
 =Q_S^{2d-1}\lVert L^S(d,\nu)\rVert^2.\quad}\tag{3.14}$$
There is no sign error in the negative branch: its two inversions also produce $\Pi(d)/\Pi(d-1)$.

Equation (3.11) and $|K|=Q_S|\alpha|$ give
$$\begin{aligned}
\lVert\gamma_{\mathfrak c}\rVert^2
&=\lVert c_1\eta_\beta l_\beta|\alpha|^d\rVert^2
  \lVert\gamma_G\rVert^2Q_S^{2d}\lVert L^S(d,\nu)\rVert^2\\
&=C\,Q_S^{2d-1}\lVert L^S(d,\nu)\rVert^2.
\end{aligned}\tag{3.15}$$
Here the modulus-one fact used is only $\lVert\nu.baseChange(K)\rVert=1$. The factor $\lVert l_\beta\rVert^2$ is **not** simplified: it is retained inside $C$ exactly as in (3.2), so the second equality holds without any modulus-one claim about $l_\beta$. Combining (3.14)-(3.15), and multiplying by the positive $\Lambda(e)$, proves
$$\boxed{\quad\lVert\gamma_{\mathfrak c}\rVert^2\Lambda_{\mathfrak c}(e)
 =C\Lambda_{\mathfrak c}(e+1).\quad}\tag{3.16}$$
This is exactly the normalization in `exists_constant_term_thetaLarge` (`LargeSideConstantTerm.lean:63-65`), and lines 163-165 are the case split and field simplification just expanded.

Finally, $c_1,l_\beta,\alpha,K$ are nonzero, the Tate-unit-volume conclusion cited in §3.1 gives $\eta_\beta>0$, $\lVert\gamma_G\rVert^2=Q_S^{-1}>0$, and $L^S(d,\nu)\ne0$ for $d\ge1$ by the positive-weight nonvanishing input (`AutCharLFunction.lean:66-69`). Hence (3.11) gives $\gamma_{\mathfrak c}\ne0$. Nonzero of $l_\beta$ is sufficient here; its numerical modulus is irrelevant. This proves the source's separately quantified nonvanishing, and it divides only by $\gamma$, never by $c$.

## 4. Descending the standard exchange identity

### 4.1 Data, rapidity, and the top exponent

The map returned in the first conjunct at `EqualRankValue.lean:54-57` is (2.1), with $\sigma=d$ and $\beta$ from §3.1. Applying (3.8) to the top rapid datum proves rapidity of $\mathcal F(v')$. The small datum is rapid by `MixedModel.isRapidDatum_slice` (`MixedFockModel.lean:158-162`); this uses the finite mixed-slice weighted-norm bound. These are the first two fields constructed at lines 55-56.

The top standard exchange has $N'=N+2$ and $R'=R+2$. Since $N$ is even,
$$R'-\frac{N'}2=R+2-\left(\frac N2+1\right)=e+1. \tag{4.1}$$
Thus its scalar equation is (2.2), not $\Lambda(e)\ell$. This is the rank arithmetic compressed into `grind [card_sum]` at line 59.

For the reindexed top target $V_1$, `thetaLarge_move` gives $a_{\mathfrak c}\in\mathrm{Circle}$ such that
$$I_{W',V_1}=a_{\mathfrak c}I_{W',V'}. \tag{4.2}$$
The measure change is conjugation of the rational-point subgroup and left translation of the adelic group, both measure-preserving; the remaining determinant quotient is a unit-modulus phase. See `SquareLawFourier.lean:42-59`. No real factor is hidden in $a$.

### 4.2 Small-side constant term: only the zero vector survives

Write $\mathcal C_A F(g)$ for the left side of (3.12), with $u=1$. Apply (3.4) to the **small** theta integral. The hypotheses hold because the real datum is rapid and the transposed standard column datum is Schwartz–Bruhat (`ThetaIntegralLaws.lean:81-84`, `ShearInvariance.lean:90-99`). Pulling constants out of the Bochner integral gives
$$\mathcal C_AJ_{W',U}(y,\Phi_{zN'})(g)
 =\int_{[U]}\sum'_x\operatorname{CT}_A(x;\omega(g,h)(y\otimes\Phi_{zN'}))\,dh. \tag{4.3}$$

For $x\ne0$, nonvanishing of its constant term first forces $x^*J_Ux=0$. Witt extension produces a splitting with isotropic frame $x$, and `constTermAt_smul_k` turns the term into the theta value of a line term (`EqualRankValue.lean:73-76`, `ConstantTerm.lean:51-59`). That value vanishes by `name_eq_zero_of_invariant`:

1. the zero-term functional is invariant under the Heisenberg translations specified at `EqualRankValue.lean:76-79`, by `zeroTerm_rho_kAdelic`, `varrho_pairWeil`, and the parabolic coordinate identities;
2. whenever the transposed standard datum is nonzero, its `HasLeftInv` support condition and `U.coordMatrix_mul_ne_zero` make the finite matrix product required by `name_eq_zero_of_invariant` nonzero (`KernelDecay.lean:57-72`);
3. the character-integration step inside that lemma therefore forces the functional to vanish on the named finite vector.

This is the proof of the `tsum_eq_single 0` side goal at lines 73-80. It uses local constancy/Schwartz–Bruhat support and invariance; it is not an assertion that a generic theta coefficient vanishes.

At $x=0$, `constTermAt_zero` gives $\theta(A.sourceTerm(0,f))$ (`ConstantTerm.lean:47`). For zero finite coordinate $y=0$, `sourceTerm_localDatum` specializes to
$$A.sourceTerm(0,y\otimes\Phi_{zN'})
 =\kappa_A\,\big(\operatorname{realSlice}_{A,U}(0,y)\big)\otimes\Phi_z, \tag{4.4}$$
with an integral-zero indicator equal to one. The adapted-frame relation needed by this lemma is checked at `EqualRankValue.lean:68-70`; the remaining `stdColDatum`, `iCoord`, `stdForm`, and support simplifications are lines 81-82. In the general source formula the vacuum factor and lower finite function are exactly those at `EquivariantCoefficients.lean:127-149`.

There is also a character bookkeeping step before identifying the zero term with the lower `thetaSmall`. The top small pair has characters $(\operatorname{rankTwist}(\nu,N+2),\upsilon^b)$. At $u=1$, $\iota_A(1,g)$ has unit scalar determinant and all $|u|$ powers are one. The splitting identity $\operatorname{rankTwist}(\nu,N+2)=\operatorname{rankTwist}(\nu,N)\upsilon$, together with `A.sourceTerm_levi` and the `pairTheta` determinant formula, gives the lower characters $(\operatorname{rankTwist}(\nu,N),\upsilon^b)$ with cancelling scalar factors. These are precisely the simplifications `rankTwist_eq_mul_of_splitting A`, `A.sourceTerm_levi`, `pairTheta`, and `field` at `EqualRankValue.lean:62,81-82`.

Consequently,
$$\boxed{\quad\mathcal C_AJ_{W',U}(y,\Phi_{zN'})
 =\kappa_AJ_{W,U}(\operatorname{realSlice}_{A,U}(0,y),\Phi_z).\quad}\tag{4.5}$$
The factor $\kappa_A$ is a unit by definition (`FourierCoefficient.lean:24-37`). There is no quotient-measure scalar in (4.5): the radical and orbit measures were already used in (3.4), and the zero term is an average of a radical-invariant function.

### 4.3 Combining the two constant terms

Fix an integral lower standard matrix $z$. Then $zN'$ is integral by `IntegralFrame.blocks_spec.2.1` and `hz.mul` (`EqualRankValue.lean:61`). Denote by $I_+$ the reindexed top large integral, by $I'_+$ the original top large integral, by $J_+$ the top small integral, and by $I_-,J_-$ their descended counterparts. At $u=1$, equations (3.12), (4.2), the original standard exchange (2.3), and (4.5) say respectively
$$\mathcal C_AI_+=\gamma I_-,\qquad I_+=aI'_+,\qquad I'_+=cJ_+,\qquad \mathcal C_AJ_+=\kappa J_-.$$
Integration is linear, so
$$\gamma I_-=\mathcal C_A(aI'_+)=\mathcal C_A(acJ_+)=ac\kappa J_-. \tag{4.6}$$
Since $\gamma\ne0$, this is equivalent to
$$I_-=\frac{c\kappa a}{\gamma}J_-,$$
which is (2.6). This derivation expands the cancellation `mul_left_cancel₀ o` and the rewrites at `EqualRankValue.lean:59-63`; no division by a theta value is used.

### 4.4 Exact scalar normalization

Because $a$ is a circle value and $\kappa\in\mathbb C^\times$,
$$\lVert c_{\rm new}\rVert^2
 =\frac{\lVert c\rVert^2\lVert\kappa\rVert^2}{\lVert\gamma\rVert^2}. \tag{4.7}$$
Therefore, using $\lVert\kappa\rVert^2\ne0$, $D\lVert c\rVert^2=\Lambda(e+1)\ell$, and (3.16),
$$\begin{aligned}
\frac{DC}{\lVert\kappa\rVert^2}\lVert c_{\rm new}\rVert^2
&=\frac{DC}{\lVert\kappa\rVert^2}
 \frac{\lVert c\rVert^2\lVert\kappa\rVert^2}{\lVert\gamma\rVert^2}\\
&=\big(D\lVert c\rVert^2\big)\frac{C}{\lVert\gamma\rVert^2}\\
&=\Lambda(e+1)\ell\,\frac{C}{\lVert\gamma\rVert^2}\\
&=\Lambda(e)\ell.
\end{aligned}\tag{4.8}$$
This proves (2.5), exactly the first obligation after `use c * vacuumFactor ... * a / γ` at line 59. It also explains why the real constant at line 56 is $DC/\lVert\kappa\rVert^2$, rather than $DC$, $D/C$, or $D\lVert\kappa\rVert^2C$.

Only $\kappa\ne0$ and $\gamma\ne0$ are required. In particular, (4.8) does not prove $c_{\rm new}\ne0$, and it has no bearing on the possibly zero sequential scalar in `one_square`.

## 5. Exact source map

| Mathematical step | Exact source location |
|---|---|
| Full descent statement and quantifier order | `New/Exchange/EqualRankValue.lean:41-48` |
| One-plane reindexing | `EqualRankValue.lean:49-53` |
| Constant-term package, cone map, and real constant | `EqualRankValue.lean:54-57` |
| Reindexing phase, old scalar, new scalar | `EqualRankValue.lean:58-60` |
| Integrality of framed standard matrix and constant-term rewrite | `EqualRankValue.lean:61-63` |
| Small-side finite-data preparation | `EqualRankValue.lean:64-70` |
| Radical integral and nonzero-orbit vanishing | `EqualRankValue.lean:71-80` |
| Zero orbit and vacuum-factor simplification | `EqualRankValue.lean:73,81-82` |
| Standard exchange definition | `New/Exchange/LowRankIdentity.lean:93-99` |
| `thetaLarge`, target bound, rapid target bound | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:47-60,81-84` |
| `thetaSmall` and its transpose/star convention | `New/Exchange/ExchangeDifference.lean:14-18` |
| Standard finite data and support | `Lib/Weil/GaussSum/ShearInvariance.lean:40-50,72-99` |
| Character twists and Weil pair character | `Lib/Weil/Construction/PairDefs.lean:276-301` |
| Adjacent splitting twist | `Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:39-40` |
| Even-rank `spaceChar` simplification | `Lib/ClassField/HeckeCharacter/LocalCharacters.lean:16-18` |
| Cone integrand | `Lib/Weil/MixedModel/EquivariantCoefficients.lean:27-31` |
| Cone integrability, rapidity, moment domination | `EquivariantCoefficients.lean:33-61` |
| Weighted norms and Bochner-integral rapidity | `Lib/Weil/Fock/MixedFockModel.lean:21-40,60-69` |
| Rapidity of a mixed slice | `MixedFockModel.lean:158-162` |
| Vacuum factor and zero-term mixed model | `Lib/Weil/DualPair/FourierCoefficient.lean:24-37,58-67` |
| Real slice and real line term | `ThetaIntegralLaws.lean:14-28` |
| Source-term real/finite factorization | `EquivariantCoefficients.lean:123-149` |
| Radical probability measure and `constTermAt` | `Lib/SiegelWeil/Tower/ConstantTerm.lean:18-36` |
| Theta-series summation and dominated convergence | `ConstantTerm.lean:38-47` |
| Constant-term/quotient integral interchange | `ConstantTerm.lean:61-70` |
| Orbit/Iwasawa unfolding and its real constant | `ConstantTerm.lean:72-158` |
| Nonzero isotropic vector as a line term | `ConstantTerm.lean:51-59,135-158` |
| Poisson relation between the two line models | `Lib/Weil/DualPair/TwoLineTerms.lean:189-227` |
| Levi character and modulus computation | `TwoLineTerms.lean:171-184` |
| Finite matrix Gauss sum and $Q_S^{-1}$ | `ShearInvariance.lean:118-145` |
| Standard line term and model unit $l_\beta$ | `Lib/SiegelWeil/Tower/LineGaussSum.lean:16-59` |
| Finite standard datum fixed by integral $K_f$ | `LargeSideConstantTerm.lean:42-52` |
| Constant-term statement and exact $\Lambda$ normalization | `LargeSideConstantTerm.lean:58-68` |
| Index branch and universal $C$ | `LargeSideConstantTerm.lean:69-82` |
| Tate data, Haar transports, and special idele | `LargeSideConstantTerm.lean:75-96`; `EquivariantCoefficients.lean:154-165` |
| Large-side zero-orbit support condition | `LargeSideConstantTerm.lean:99-106` |
| Standard line terms after Levi/compact invariance | `LargeSideConstantTerm.lean:107-120` |
| Lower product integrability | `LargeSideConstantTerm.lean:120-129` |
| Tate/Fubini identity (3.10) | `LargeSideConstantTerm.lean:130-151` |
| Mellin continuation and evaluation at $d$ | `LargeSideConstantTerm.lean:152-162` |
| Both $L$-product branches | `LargeSideConstantTerm.lean:163-165`; `21-33` |
| Tate integral hypotheses and normalization | `Lib/ClassField/HeckeL/HeckeContinuation.lean:56-97` |
| $L^S$ definition and positive-weight nonvanishing | `Lib/ClassField/HeckeL/AutCharLFunction.lean:49-69` |
| Continuity of $L^S$ on $[1,\infty)$ | `HeckeContinuation.lean:164-177` |
| Mellin-strip integrability and continuity | `Lib/General/Analysis/HolomorphicIntegral.lean:109-123` |
| Unit-modulus reindexing and its measure preservation | `New/Exchange/SquareLawFourier.lean:42-59` |
| Nonzero-orbit vanishing by support and invariance | `Lib/Weil/DualPair/KernelDecay.lean:57-72` |

## 6. Checks run and outputs

### 6.1 Source and version checks

Commands (run from this member directory; the compact checkout was only read):
```text
git -C ../../../.scratch/grh-lean/grh-compact rev-parse HEAD
lean --version
```
Outputs:
```text
72fead102f663d5c7a407964a13dc0cf9d977207
Lean (version 4.33.1, ..., commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
```
The compact file itself declares `leanprover/lean4:v4.35.0`. No compact file was modified or recompiled.

### 6.2 Lean 4.33.1 scalar checks

`NormalizationChecks.lean` checks:

* the exact real algebra (4.8), including separate nonzero hypotheses for the vacuum and $\gamma$;
* the same identity with $\lVert a\rVert^2=1$ made explicit;
* the integer exponent identity (4.1).

Command and final result:
```text
lean NormalizationChecks.lean > normalization-checks.log 2>&1
# exit code 0; log is empty
```
SHA-256:
```text
e8c09af913604d6984f749581a2580d9a0113456c02f7422e8085d53b8be548e  NormalizationChecks.lean
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  normalization-checks.log
```

### 6.3 Lean 4.33.1 $L$-product checks

`LRatioChecks.lean` defines a generic real $\Pi(d)=Q^{d^2}\prod_{j=1}^dL_j^2$ and its integer-signed analogue. It checks (3.13) and both actual adjacent-ratio branches behind (3.14). The negative case is not a numerical sample.

Command and final result:
```text
lean LRatioChecks.lean > lratio-checks.log 2>&1
# exit code 0; log is empty
```
SHA-256:
```text
30f951596047f78a29c92510b90ce7e553aa002e1b574f4050afb2b6668ecc41  LRatioChecks.lean
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  lratio-checks.log
```

Both suites were re-run after removing the unsupported modulus-one assertion about $l_\beta$; each again exited 0 with an empty log. These are independent algebraic checks under the active Lean 4.33.1/Mathlib. They do **not** elaborate the pinned compact declarations under Lean 4.35.0 and are not a compact replay.

## 7. Verdict

**CLOSED for the assigned one-plane constant-term identity and normalization (`EqualRankValue.lean:44-82`).** The source argument supplies, and this report expands, the zero-orbit support calculation, both constant terms, the Tate/Mellin limit and its interchanges, the unit-modulus reindexing, the vacuum cancellation, and both signs of the integer $L$-value convention.

There is no residual within that assigned component. This verdict does not include the determinant-vector `SurjOn` proof or the induction at lines 83-87, and it does not promote the overall `ch3-exchange` exposition or assert any new formal verification. The descended exchange scalar may be zero; only $\gamma$ and the vacuum unit, which are actually used as divisors, are proved nonzero here.
