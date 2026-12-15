# Equal-rank value B: terminal norm comparison and nonzero common constant

## 1. Assigned component and scope

**Assignment.** Equal-rank value B in `src/New/Exchange/EqualRankValue.lean:160-209`, specifically the terminal norm comparison at lines **193-209** and the closing common-constant argument at lines **195-200**. The two `exchange_of_partners` applications at lines 193-194 are separately assigned to m5. I use their conclusions below with their quantifier order and specializations explicit; I do not re-derive the general partner theorem here.

The pinned checkout was verified as `72fead102f663d5c7a407964a13dc0cf9d977207`. All source paths below are relative to that checkout's `src/` directory unless otherwise stated.

The earlier case split at lines 169-192 is a boundary of this component. I work in its nondegenerate branch, where lines 169-170 supply a rapid datum and a character for which the equal-rank ratio is nonzero. This report closes the terminal comparison; it does not claim to close the earlier branch, either `exchange_of_partners` application, or the whole `ch3-exchange` entry.

## 2. Corrected plain statement

### 2.1 Objects, normalizations, and quantifier order

Let $q=\operatorname{negCount}s$. The hypothesis at `EqualRankValue.lean:160` is
$$\#n=2k+2q.$$
Following lines 163-168, put
$$J=\operatorname{stdSpace}_E(\operatorname{Fin}(2k)),\qquad Z=\operatorname{stdSpace}_E(\operatorname{Empty}),$$
and let $X$ be the space produced by `exists_isBaseAdapted` at line 164, with
$$Y=\mathbb H\oplus X,\qquad P=\operatorname{removePlanes}(\operatorname{Unit},X),\qquad Q=P\circ A.$$
Thus $\#J=2k$, $\#Z=0$, $X$ has the same index type and signs as the original $W$, and $\#Y=2(k+q+1)$.

For a fixed $\mathfrak c:\operatorname{SplitTameChar}(E,\mu)$, write
$$\gamma=\operatorname{rankTwist}(\nu^{-1},\operatorname{Fin}(2k))
 =\nu^{-1}\upsilon^k,\qquad \nu=\mathfrak c.\nu.$$
This uses `PairDefs.lean:285-287` and $\#J/2=k$. It is the character on the $J,J$ periods below, not the rank twist on $Y$ occurring inside the equal-rank ratio.

Define
$$R_{\mathfrak c}=\operatorname{equalRankThetaRatio}(Y,\mathfrak c,v_1).$$
By `LowRankIdentity.lean:88-91`,
$$R_{\mathfrak c}=
\frac{\left\|\operatorname{thetaLarge}_{Y,Y}(v_1,\operatorname{stdColDatum}(\chi,1))(1)\right\|^2}
 {\Lambda_{\mathfrak c}(\#Y/2)},$$
where $\chi=\mathfrak c.\chi$ and $\Lambda_{\mathfrak c}=\operatorname{lValueProdInt}_{\mathfrak c}$. The theta-large twists are both $\operatorname{rankTwist}(\nu^{-1},Y)$ (`ThetaIntegralLaws.lean:47-50`). With $L_{\mathfrak c}(d)=\operatorname{lValueProd}(\mathfrak c.S,\mathfrak c.\nu,d)$ for $d\in\mathbb N$, `LargeSideConstantTerm.lean:21-33` says
$$\Lambda_{\mathfrak c}(z)=
\frac{L_{\mathfrak c}(z.\mathrm{toNat})}{L_{\mathfrak c}((-z).\mathrm{toNat})},
\qquad \Lambda_{\mathfrak c}(z)>0\quad(z\in\mathbb Z).$$
Consequently $R_{\mathfrak c}\ge0$.

In the nondegenerate branch, fix the baseline character $\mathfrak c_*$ from lines 169-170 and abbreviate $R_*=R_{\mathfrak c_*}$. Its defining property is
$$R_*\ne0,$$
and hence actually $R_*>0$. The datum $v_1$ is fixed and rapid.

The first exchange application at line 193 chooses **before** $\mathfrak c$ a real $B$ and a real datum $y$ (rapid), then chooses $\beta_{\mathfrak c}\in\mathbb C$ **after** $\mathfrak c$. The second at line 194 similarly chooses real $C$ and a real datum $x$ uniformly, then $\eta_{\mathfrak c}\in\mathbb C$. (The source calls these scalars $b$ and $c$.) Their normalization identities are
$$B\,\|\beta_{\mathfrak c}\|^2=\Lambda_{\mathfrak c}(k)R_{\mathfrak c},
\tag{2.1}$$
$$C\,\|\eta_{\mathfrak c}\|^2=\Lambda_{\mathfrak c}(-k)R_{\mathfrak c}.
\tag{2.2}$$
The exponents are respectively
$$2k-(2k)/2=k,\qquad 0-(2k)/2=-k,$$
because the first application has $(U,V)=(Z,J)$ and the second has $(U,V)=(J,Z)$; both have base $W=J$ and splitting $Q$.

Finally define the fixed complex number
$$a_x=\big(\operatorname{integrated}_{J\hom Z}x\ (J\hom Z).\mathrm{vacElem}\big)(0)$$
and the real number
$$D=BC\,\|a_x\|^2.$$
Neither $D$ nor $a_x$ depends on $\mathfrak c$.

### 2.2 Terminal statement proved here

The source establishes, for every $\mathfrak c$, the norm comparison
$$\boxed{\ \|a_x\|=\|\eta_{\mathfrak c}\beta_{\mathfrak c}}\ \tag{2.3}$$
and then
$$\boxed{\ R_{\mathfrak c}^2=BC\,\|a_x\|^2=D.}\ \tag{2.4}$$

At the baseline character this gives $D=R_*^2\ne0$. It does **not** follow that the theorem's returned common constant is $D$. Rather, nonnegativity and the isometry between $X$ and $W$ give
$$\operatorname{equalRankThetaRatio}(\mathbb H\oplus W,\mathfrak c,v_1)=R_*$$
for every $\mathfrak c$. The returned common constant is the already witnessed nonzero ratio $R_*$. This distinction is exactly what the rewrites `F` and `← F 𝔠` at line 197 accomplish.

## 3. Full derivation

### 3.1 Pair-theta notation and the two standard specializations

For a Schwartz datum $F$, write
$$\vartheta^{S,T}_{a,b}F(g,h)=\operatorname{pairTheta}(S,T,a,b,F)(g,h),$$
$$\Theta^{S,T}_{a,b}F(g)=\int_{[T]}\vartheta^{S,T}_{a,b}F(g,h)\,dh.$$
The second formula is `thetaIntegral` at `LineParabolic.lean:83-88`. The pair character is
$$\operatorname{pairChar}_{a,b}(g,h)=a(\det h)\,b(\det g)^{-1},$$
and multiplies the Weil action in `pairWeil`; see `PairDefs.lean:289-301`. The local datum is the integrated real part with the named finite Schwartz–Bruhat function (`LineParabolic.lean:79-85`).

Let $\Phi_J=\operatorname{stdColDatum}(\chi,1)$ and
$$D_y=\operatorname{localDatum}(J,J,y,\Phi_J,\mathfrak c.\mathrm{readsAt}).$$
By `ShearInvariance.lean:44-50`,
$$\operatorname{stdColDatum}(\chi,s)(u)=
\begin{cases}
\chi^{-1}(\det(su)),&u\text{ integral and }\det(su)\text{ is a unit},\\
0,&\text{otherwise}.
\end{cases}$$
Here the unit formula is the source's `invOnUnits`; off the support it returns zero. At the identity the value is $1$. The standard column function is locally constant and Schwartz–Bruhat with left-inverse support (`ShearInvariance.lean:80-99`). The standard row/column partner lemmas used at lines 202-205 therefore require no extra support or positivity assumption.

After the specialization at lines 202-203, the first partner equality has the form
$$\Theta^{J,J}_{\gamma,1}(D_y)(g)
 =\beta_{\mathfrak c}\int_{[Z]}
   \vartheta^{Z,J}_{\gamma,\gamma}(D_0)(z,g)\,dz,
\tag{3.1}$$
where $D_0$ is the local datum with real vacuum and the unique standard finite datum on $Z\hom J$. More precisely, the first row datum is identified with $\operatorname{stdColDatum}(\chi,1)$, while its partner is the standard function supplied by `(s := 0)` and `nofun` at line 203. Its domain has empty columns, so it is locally constant by `.of_discrete`.

The second partner equality, specialized at lines 204-205, is
$$\Theta^{J,Z}_{\gamma,1}(D_x)(g)
 =\eta_{\mathfrak c}\int_{[J]}
   \vartheta^{J,J}_{\gamma,\gamma}(D_y)(h,g)\,dh,
\tag{3.2}$$
with
$$D_x=\operatorname{localDatum}
 (J,Z,x,\big(u\mapsto\operatorname{stdColDatum}(\chi,1)(1)\big),
 \mathfrak c.\mathrm{readsAt}).$$
The displayed finite function is the standard row datum in this empty-row case. Its partner is exactly $\Phi_J$, so the $D_y$ in (3.2) is definitionally the same datum as in (3.1). Local constancy is supplied by `stdColDatum_mem_schwartzBruhat` at line 204.

### 3.2 Quotient masses; no hidden probability normalization

For $S\in\{J,Z\}$, put
$$m_S=S.\mathrm{quotMeasure}.\mathrm{real}(\mathrm{univ})\in\mathbb R_{\ge0}.$$
The quotient measure is $S.\Gamma.\mathrm{qms}$ (`Reduction/Defs.lean:37-40`). It is finite by `Reduction/Defs.lean:129-131` and nonzero by the general quotient-measure instance at `QuotientMeasure/Unimodular.lean:173-174`. Hence $m_S>0$. Integration of a constant $a\in\mathbb C$ therefore satisfies
$$\int_{[S]}a=(m_S:\mathbb C)\,a.$$
The local simp configuration at `EqualRankValue.lean:151-155` retains `measureReal_univ_ne_zero` and disables `probReal_univ`; the following calculation does not replace either $m_J$ or $m_Z$ by an unexplained $1$.

For this particular zero-rank $Z$, one can in fact identify $m_Z=1$. Its finite group is a subsingleton (`SpaceDefs.lean:89-90`) and `volume_Kf=1` (`SpaceDefs.lean:248-256`); its compact archimedean unitary factors have probability Haar measure, including the rank-zero induction case (`HaarMass.lean:14-27`). The product Haar measure therefore has mass $1$. The rational-point subgroup is trivial, so `quotMeasure_bot` (`QuotientMeasure/Unimodular.lean:84-85`) preserves that mass. I nevertheless retain $m_Z$ symbolically through (3.9): this makes clear that the terminal argument uses only its nonvanishing and never assigns mass $1$ to $[J]$.

Because $Z$ has rank zero, every element of its adelic unitary group equals $1$; this is the `@eq_one (G ..)` simplification at lines 190 and 206. Both $Z\hom J$ and $J\hom Z$ are zero-dimensional Hom-spaces. On such a space, `name_vacElem_of_isEmpty` (`EqualRankValue.lean:146-149`) reduces the named finite datum to its value at the unique zero matrix times the vacuum. The standard value is $1$. The remaining vacuum reduction uses `integrated_vacElem` (`Construction/Model.lean:192-199`), and the vacuum theta value is
$$\mathrm{vacElem}(0)=\prod_{i\in\varnothing}\operatorname{lineTheta}(\cdots)=1$$
by `PairDefs.lean:131-137,159-161` and `PairSumNegation.lean:133-146`. The frame compatibility hypothesis of the latter is discharged by the standard-space instances for `stdSpace` and for a Hom of two standard spaces (`Construction/DataProduct.lean:21-28`). There is no sum over rational points left in these rank-zero evaluations.

For the small side of (3.1), $z=1$ and the Weil action on the zero-dimensional Hom-space is trivial. Its pair character is
$$\gamma(\det g)\gamma(\det z)^{-1}=\gamma(\det g).$$
Thus
$$\int_{[Z]}\vartheta^{Z,J}_{\gamma,\gamma}(D_0)(z,g)\,dz
 =m_Z\gamma(\det g).
\tag{3.3}$$
Similarly, on the left of (3.2), the pair character at $(g,z)$ is $\gamma(\det z)1(\det g)^{-1}=1$, so
$$\Theta^{J,Z}_{\gamma,1}(D_x)(g)=m_Za_x.
\tag{3.4}$$
Equation (3.4) is the definition of $a_x$, not a claim that this generally nonzero number equals $1$.

### 3.3 The first exchange makes the large $J,J$ value constant

Comparing characters in `pairWeil` gives the pointwise identity
$$\vartheta^{J,J}_{\gamma,\gamma}(D_y)(g,h)
 =\gamma(\det g)^{-1}\vartheta^{J,J}_{\gamma,1}(D_y)(g,h).$$
Only linearity of the Bochner integral is needed to obtain
$$\Theta^{J,J}_{\gamma,\gamma}(D_y)(g)
 =\gamma(\det g)^{-1}\Theta^{J,J}_{\gamma,1}(D_y)(g).
\tag{3.5}$$
Substitution of (3.3) into (3.1), followed by (3.5), yields
$$\lambda_y(g):=\Theta^{J,J}_{\gamma,\gamma}(D_y)(g)
 =m_Z\beta_{\mathfrak c}.
\tag{3.6}$$
This holds for every $g$. No division by $\beta_{\mathfrak c}$ and no assumption $\beta_{\mathfrak c}\ne0$ is used. In particular, the constancy needed below comes directly from the first exchange and the rank-zero computation; it is not an additional appeal to positivity.

### 3.4 Adjointness is the only integral interchange

Define the descent appearing on the right of (3.2):
$$\mathcal D_y(g)=\int_{[J]}\vartheta^{J,J}_{\gamma,\gamma}(D_y)(h,g)\,dh.$$
Line 201 sets
$$T_{\alpha,\varphi}=(\operatorname{pairThetaKer}(J,J,\alpha,\alpha)).
  \mathrm{integral\_lift\_eq\_integral\_descent}(o,o),$$
where $o=1\in J.\mathrm{rapidFunctions}$ was obtained at line 169. By `Lift.lean:20-22,39-42,117-120`, with $\alpha=\gamma$ and $\varphi=D_y$, this says exactly
$$\int_{[J]}\mathcal D_y(g)\,dg
 =\int_{[J]}\lambda_y(h)\,dh.
\tag{3.7}$$
Indeed, `lift` of the original kernel integrates $\vartheta(h,g)$ over $h$, while `lift` of the swapped kernel integrates $\vartheta(h,g)$ over $g$.

This is not an unjustified Fubini assertion. The proof at `Lift.lean:104-120` first obtains product integrability from `integrable_prod_weightFn`, using the constant rapidly decaying functions $o$ on both factors and the kernel's moderate-growth bound; it then applies `integral_integral_swap`. Pulling $\beta_{\mathfrak c}$, $\eta_{\mathfrak c}$, and real quotient masses through integrals uses only linearity of the Bochner integral. There is no infinite-sum interchange and no limit in lines 193-209.

Using (3.6), the right side of (3.7) is
$$\int_{[J]}\lambda_y(h)\,dh=m_Jm_Z\beta_{\mathfrak c}.
\tag{3.8}$$

### 3.5 The terminal norm comparison

By (3.2) and (3.4),
$$m_Za_x=\eta_{\mathfrak c}\mathcal D_y(g).$$
Integrate over $g\in[J]$ and substitute (3.7)-(3.8):
$$\boxed{\ m_Jm_Za_x=\eta_{\mathfrak c}\,m_Jm_Z\,\beta_{\mathfrak c}.}\ \tag{3.9}$$
The source takes norms immediately before the simplification at lines 204-208, obtaining the same displayed equality inside $\|\cdot\|$. Since $m_J,m_Z>0$, (3.9) already gives the scalar cancellation
$$a_x=\eta_{\mathfrak c}\beta_{\mathfrak c},$$
and in particular the source's `this` used at line 209:
$$\|a_x\|=\|\eta_{\mathfrak c}\beta_{\mathfrak c}\|.$$
Consequently
$$\|a_x\|^2=\|\beta_{\mathfrak c}\|^2\,\|\eta_{\mathfrak c}\|^2.
\tag{3.10}$$
No information about args or phases is needed. Also no quotient measure is silently discarded: both occur on both sides of (3.9) and are cancelled because they are finite and nonzero.

### 3.6 Product of the two exchange normalizations

For every natural $k$, positivity of the $L$-value products in `LargeSideConstantTerm.lean:21-33` gives
$$\Lambda_{\mathfrak c}(k)\Lambda_{\mathfrak c}(-k)
 =\frac{L_{\mathfrak c}(k)}{L_{\mathfrak c}(0)}
  \frac{L_{\mathfrak c}(0)}{L_{\mathfrak c}(k)}=1.
\tag{3.11}$$
This also covers $k=0$. Now multiply (2.1) and (2.2), use (3.10), and rearrange only by commutative real algebra:
$$\begin{aligned}
BC\,\|a_x\|^2
 &=(B\|\beta_{\mathfrak c}\|^2)(C\|\eta_{\mathfrak c}\|^2)\\
 &=\Lambda_{\mathfrak c}(k)R_{\mathfrak c}\,
   \Lambda_{\mathfrak c}(-k)R_{\mathfrak c}\\
 &=R_{\mathfrak c}^2.
\end{aligned}$$
This is precisely `F` at lines 195-196:
$$R_{\mathfrak c}^2=D=BC\,\|a_x\|^2.$$
The calculation divides neither by $B,C$ nor by either exchange scalar. Nonvanishing is not an input to `exchange_of_partners`; the terminal algebra does not presume it.

At the baseline character, $R_*>0$ and $\Lambda_{\mathfrak c_*}(\pm k)>0$. Equations (2.1)-(2.2) therefore force $\beta_{\mathfrak c_*}\ne0$ and $\eta_{\mathfrak c_*}\ne0$, while `F` gives
$$D=R_*^2\ne0.$$
In fact $B,C$ and $a_x$ are nonzero as well. Once constancy below is proved, the same normalization argument applies at every character. These are consequences of the nondegenerate branch, not assumptions inserted into the exchange statement.

### 3.7 From squared ratios to the nonzero common constant

Let
$$R^W_{\mathfrak c}=\operatorname{equalRankThetaRatio}
 (\mathbb H\oplus W,\mathfrak c,v_1).$$
The source constructed $X$ with the same signs and rank as $W$. `Space.exists_eq_move` (`Landherr.lean:88-95`) supplies the rational change of coordinates and adelic movement. Applying `thetaLarge_move` (`SquareLawFourier.lean:42-59`) at $g=1$ produces a phase $u$ with $\|u\|=1$ and an adelic $k$ such that
$$\Theta_{\mathbb H\oplus W}(1)=u\,\Theta_Y(k).$$
The even-rank invariance theorem `thetaLarge_eq_apply_one_of_even_rank` (`LowRankIdentity.lean:73-86`), applied with $P$ as at `EqualRankValue.lean:199`, gives $\Theta_Y(k)=\Theta_Y(1)$. Its parity side condition is immediate from $\#Y=2(k+q+1)$; rapidity is $r_1$. Hence the two squared theta norms agree. Their denominators also agree because the two spaces have the same rank. Therefore
$$R^W_{\mathfrak c}=R_{\mathfrak c}.
\tag{3.12}$$

For an arbitrary $\mathfrak c$, `F` at $\mathfrak c$ and at the baseline $\mathfrak c_*$ now gives
$$(R^W_{\mathfrak c})^2=R_{\mathfrak c}^2=D=R_*^2.$$
Both $R^W_{\mathfrak c}$ and $R_*$ are nonnegative, by the definition of the ratio and positivity of $\Lambda$. Thus `sq_eq_sq₀`, invoked at line 197 with the positivity side goals discharged at line 200, yields
$$R^W_{\mathfrak c}=R_*.$$
The existential conclusion at lines 160-162 is witnessed by $v_1$, its rapidity proof $r_1$, and the common real constant $R_*$; the supplied $h$ proves $R_*\ne0$. The auxiliary number $D=BC\|a_x\|^2$ is instead the common value of the **squares**. Keeping these two constants distinct removes the apparent sign or squaring gap in a prose paraphrase.

### 3.8 No sequential-limit or `one_square` consequence

No sequential limit occurs in this component. In particular, the nonzero common ratio and the exchange scalars whose nonvanishing follows in the nondegenerate branch are not the sequential scalar $\kappa$ constructed in `one_square`.

`OneSquare.lean:49-55,59-70` states only that the square law has scalar $\kappa/c$, with $c\ne0$ and $\kappa$ allowed to be zero. The present calculation gives no identification of $\kappa$ with $R_*$, $D$, $\beta_{\mathfrak c}$, or $\eta_{\mathfrak c}$, and hence no proof that $\kappa\ne0$.

## 4. Source map

| Step | Exact source location | What is used |
|---|---|---|
| The theorem and nondegenerate witness | `New/Exchange/EqualRankValue.lean:160-170` | Rank/weight hypotheses; fixed rapid $v_1$ and $R_*\ne0$ in the second branch |
| Exchange conclusion and quantifier order | `EqualRankValue.lean:97-105` | Uniform real constant/datum, then character-wise scalar, then partners and $g$ |
| The two instantiations | `EqualRankValue.lean:193-194` | $B,y,\beta$ and $C,x,\eta$, with exponents $k$ and $-k$ |
| Statement of `F`; final assembly | `EqualRankValue.lean:195-200` | $R_{\mathfrak c}^2=D$, isometry/norm transport, square-to-value comparison |
| Adjointness declaration | `EqualRankValue.lean:201` | `T` with $o=o=1$ |
| First standard partner specialization | `EqualRankValue.lean:202-203` | Equation (3.1) and its locally constant standard partner |
| Second specialization and norm | `EqualRankValue.lean:204-205` | Equation (3.2), then integration over $[J]$ and taking norm |
| Character/rank-zero/mass simplification | `EqualRankValue.lean:206-208` | Equations (3.3)-(3.10) |
| Final real algebra | `EqualRankValue.lean:209` | `rw [this]`; $\Lambda(k)\Lambda(-k)=1$ and `F` |
| Vacuum naming and local simp choices | `EqualRankValue.lean:146-155` | Rank-zero named vacuum; nonzero real quotient masses; no probability normalization |
| Equal-rank invariance and ratio | `New/Exchange/LowRankIdentity.lean:73-91` | Constancy in $g$ and definition/denominator of $R$ |
| Theta-large twists | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:47-50` | Both twists equal the rank twist |
| Local datum and theta integral | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:79-88` | Integrated real/named finite datum and $[T]$-integral |
| Standard data and partners | `Lib/Weil/GaussSum/ShearInvariance.lean:40-50,80-99` | Inverse-determinant-on-units formula, zero off support, local constancy and Schwartz support |
| Rank twist, pair character, pair theta | `Lib/Weil/Construction/PairDefs.lean:276-301` | $\gamma=\nu^{-1}\upsilon^k$, determinant factor, Weil action and theta |
| Theta evaluation as evaluation at zero | `PairDefs.lean:131-137,159-161` | Datum function evaluation and $\theta(f)=f(0)$ |
| Integrated real vacuum | `Lib/Weil/Construction/Model.lean:192-204` | Vacuum reduction used in rank-zero evaluation |
| Empty-product vacuum value | `Lib/Weil/DualPair/PairSumNegation.lean:133-146`; `Lib/Weil/Construction/DataProduct.lean:21-28` | `vacElem_apply_eq_prod_lineTheta` and its standard-frame hypothesis |
| Adjointness and its product integrability | `Lib/Weil/DualPair/Lift.lean:20-22,39-42,104-120` | Exact lift/swap equality and the sole integral interchange |
| Pair theta as a `ThetaKernel` | `Lib/Weil/DualPair/PairReal.lean:86-89` | Kernel to which line 201 applies |
| Quotient measure and finiteness | `Lib/Adelic/Reduction/Defs.lean:30-40,129-131` | Definition of $[S]$-measure and finite mass |
| Quotient measure nonvanishing and zero-rank mass | `Lib/Adelic/QuotientMeasure/Unimodular.lean:84-85,173-174`; `Lib/Adelic/Unitary/SpaceDefs.lean:89-90,248-256`; `Lib/DiscreteSeries/Haar/HaarMass.lean:14-27` | $m_S\ne0$ generally and $m_Z=1$ by the zero-rank Haar normalization |
| Isometry and unit-modulus phase | `New/Exchange/SquareLawFourier.lean:42-59` | `thetaLarge_move`; norm preservation at the last step |
| Existence of the movement | `Lib/Adelic/Landherr/Landherr.lean:77-95` | Rational isometry/adelic movement between same-sign spaces |
| $L$-value product and positivity | `Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:21-33` | Definition of $\Lambda$, reciprocal identity (3.11), ratio nonnegativity |
| Distinct sequential scalar | `New/Exchange/OneSquare.lean:49-55,59-70` | $\kappa/c$ with $c\ne0$, but no $\kappa\ne0$ conclusion |

## 5. Checks run and outputs

1. **Pinned source and read-only audit.**

   ```text
   git -C .scratch/grh-lean/grh-compact rev-parse HEAD
   72fead102f663d5c7a407964a13dc0cf9d977207

   git -C .scratch/grh-lean/grh-compact status --short
   # no output

   git -C .scratch/grh-lean/grh-compact diff --exit-code -- src/New/Exchange/EqualRankValue.lean
   # exit 0, no output
   ```

2. **Local Lean abstraction.** `FinalScalarCheck.lean` checks:
   * the exact `toNat`/negation identity $\Lambda(k)\Lambda(-k)=1$ for a positive abstract product;
   * the algebra from (2.1), (2.2), and (3.10) to (2.4);
   * nonvanishing of $D$ from $R_*\ne0$;
   * recovery of equality from equality of squares against a common $D$ and nonnegativity;
   * cancellation of nonzero $m_Jm_Z$ and the squared norm product (3.10).

   Final command and output:

   ```text
   lean FinalScalarCheck.lean
   # exit 0; no diagnostics
   lean --version
   Lean (version 4.33.1, x86_64-unknown-linux-gnu,
     commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
   ```

   `FinalScalarCheck.log` has size zero. SHA-256 values at the final run were:

   ```text
   91e6e46e8a8c8b0ce8a905873bd680e85be49788e1740d0f787b92d8db819a27  FinalScalarCheck.lean
   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  FinalScalarCheck.log
   ```

   An initial run did fail at the first reciprocal-factor lemma because simplification had not reduced $(-(k:\mathbb Z)).\mathrm{toNat}$ to $0$. I added the explicit nonpositivity rewrite `hneg`; the final run above then passed. No other diagnostic remained.

3. **Scope of verification.** These are small Lean 4.33.1 checks of abstract algebra only. I did **not** elaborate or replay the pinned compact Lean 4.35.0 declaration and do not claim kernel verification of it. No external exchange theorem was substituted for the custom compact argument.

## 6. Verdict

**CLOSED for the assigned Equal-rank value B component.** The terminal norm comparison is (3.9)-(3.10), the product normalization is (3.11) followed by `F`, and the nonzero returned common constant is $R_*$, obtained from the baseline nonzero ratio after the isometry and nonnegative-square comparison. All quotient masses, character twists, standard support conditions, and the sole integral interchange are accounted for.

There is no residual gap within lines 201-209 or the closing argument at lines 195-200 as scoped here. This verdict does not close the separately assigned derivations of the two applications at lines 193-194, the earlier degenerate branch at lines 172-192, or the upstream analytic exchange inputs.
