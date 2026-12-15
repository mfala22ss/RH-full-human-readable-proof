# Equal-rank value A: the two `exchange_of_partners` applications

## 1. Scope, assigned component, and exact range

**Assigned component:** member m5, “Equal-rank value A, both `exchange_of_partners` applications,” in
`src/New/Exchange/EqualRankValue.lean:160-209` of the pinned compact project. The two applications
are exactly lines **193–194**. Their standard-partner specializations and the way their outputs are
combined occupy lines **195–209**, especially **201–209**.

The pinned checkout is `.scratch/grh-lean/grh-compact`, with
`git rev-parse HEAD = 72fead102f663d5c7a407964a13dc0cf9d977207`. All paths below are relative to
`src/` in that checkout unless stated otherwise. This is source exposition, not a new proof of RH or
GRH, and not a compact Lean replay.

I cover the construction needed to type the two calls, their exact scalar and partner conclusions,
the zero-rank and quotient-measure simplifications, the adjoint-lift integral interchange, and the
resulting identity at lines 195–196. The transport from the newly framed space back to the original
space and the final common-nonzero-constant presentation at lines 197–200 are the separately
assigned Equal-rank value B component; I identify their role but do not use them as hypotheses in
the derivation of the two applications.

## 2. Corrected plain statement

### 2.1 Fixed spaces and the nonzero branch

Put
\[
q=\operatorname{negCount}s,\qquad N=\operatorname{card}n=2k+2q,
\]
the last equality being hypothesis `hk` at `EqualRankValue.lean:160`. Let
\[
J=\operatorname{stdSpace}E(\operatorname{Fin}(2k)),\qquad
Z=\operatorname{stdSpace}E\operatorname{Empty}.
\]
The construction at lines 163–168 chooses a framed space $X$ of the same rank and sign vector as
the input $W$, an adapted splitting
\[
A:X\leadsto J\quad\hbox{with $q$ hyperbolic planes},
\]
and sets
\[
Y=\mathbb H\oplus X=\operatorname{hypSum}\operatorname{Unit}X,
\]
\[
P=\operatorname{removePlanes}\operatorname{Unit}X:Y\leadsto X,
\qquad Q=P\circ A:Y\leadsto J
\quad\hbox{with $\operatorname{Unit}\sqcup\operatorname{Fin}q$ planes}.
\]
In splitting notation, the total space is on the left of $\leadsto$ and its complement on the right
(`ZeroTerm.lean:56-70,192-196`; `AdaptedSplitting.lean:86-98`). In particular, **the base $W$ in
both applications of `exchange_of_partners` is $J$, not $Y$**. The total adapted space required by
its argument $Q$ is $\mathbb H\oplus X=Y$.

Lines 169–170 split on whether every rapid equal-rank ratio on $Y$ vanishes. The two applications
occur only in the second branch. That branch supplies $\mathfrak c_0$, a rapid datum $v_1$, and
\[
h:\ \mathcal R_{\mathfrak c_0}\ne0,
\qquad
\mathcal R_{\mathfrak c}:=
\operatorname{equalRankThetaRatio}Y\mathfrak c v_1 .
\]
The hypothesis `hm` at line 160 is used elsewhere in the theorem; `exchange_of_partners` itself has
no `hm` hypothesis. The applications instead consume rapidity of $v_1$ and the rapidity produced by
the first call. Here `IsRapidDatum v` means that for every natural $N$,
\[
\operatorname{weightedNorm}(N,v)=
 \int^{-}_y(1+\lVert y\rVert_e)^N\lVert v(y)\rVert_e\,dy\ne\infty,
\]
with `realMeasure`: Lebesgue measure divided by $\pi^{|\iota|}$. These are the definitions at
`MixedFockModel.lean:21-40`; no different or asymptotic notion of rapidity is inserted at the two
calls.

Expanding `equalRankThetaRatio` (`LowRankIdentity.lean:88-91`) gives
\[
\mathcal R_{\mathfrak c}=
\frac{\left\lVert\operatorname{thetaLarge}(Y,Y,\mathfrak c,v_1,
  \operatorname{stdColDatum}(\chi_{\mathfrak c},1),1)\right\rVert^2}
 {\Lambda_{\mathfrak c}(\operatorname{card}Y/2)},
\qquad \operatorname{card}Y/2=k+q+1 .
\]
Here and below $\Lambda_{\mathfrak c}(e)=\operatorname{lValueProdInt}\mathfrak c e$. This
normalizing $\Lambda(k+q+1)$ is inside $\mathcal R$ and is distinct from the additional factors
$\Lambda(\pm k)$ supplied by the two exchange calls.

### 2.2 What the two calls actually produce

The first call (`EqualRankValue.lean:193`) has
\[
(U,V)=(Z,J),\qquad \sigma=\operatorname{emptySum}:
 \operatorname{Empty}\sqcup\operatorname{Fin}(2k)\simeq\operatorname{Fin}(2k),
\]
and small input datum `vacVector`. It chooses $B\in\mathbb R$, a rapid datum $y$ on $(J,J)$, and
then, **after** fixing $\mathfrak c$, a complex scalar $\beta_{\mathfrak c}$ (called `b` in the
source). The second call (line 194) has
\[
(U,V)=(J,Z),\qquad \sigma=\operatorname{sumEmpty}:
 \operatorname{Fin}(2k)\sqcup\operatorname{Empty}\simeq\operatorname{Fin}(2k),
\]
and uses precisely the first call's $y$ as its small input rapid datum. It chooses $C\in\mathbb R$,
a datum $x$, and then, after fixing $\mathfrak c$, a complex scalar $a_{\mathfrak c}$ (called `c`
in the source). The second call's result also contains rapidity of $x$, although that proof is
discarded by the underscore at line 194.

For every $\mathfrak c$, define
\[
\gamma_{\mathfrak c}=\operatorname{rankTwist}(\nu_{\mathfrak c}^{-1},\operatorname{Fin}(2k))
 =\nu_{\mathfrak c}^{-1}\upsilon^k .
\]
Then the scalar conclusions specialize to
\[
\boxed{B\lVert\beta_{\mathfrak c}\rVert^2
 =\Lambda_{\mathfrak c}(k)\,\mathcal R_{\mathfrak c}},
 \tag{1}
\]
\[
\boxed{C\lVert a_{\mathfrak c}\rVert^2
 =\Lambda_{\mathfrak c}(-k)\,\mathcal R_{\mathfrak c}
 =\Lambda_{\mathfrak c}(k)^{-1}\mathcal R_{\mathfrak c}} .
 \tag{2}
\]
In particular the first exponent is $2k-(2k)/2=k$, **not $0$**. The second is $0-(2k)/2=-k$.
Integer subtraction and integer division are used here, exactly as in the general statement at
lines 102–103.

Write
\[
\xi:=\big(\operatorname{integrated}(J\hom Z)x\ (J\hom Z).\operatorname{vacElem}\big)(0)
 =\theta_{J\hom Z}(\operatorname{integrated}(x,\operatorname{vacElem})).
\]
The second equality is `θ_apply` (`PairDefs.lean:159-161`). The standard-partner exchange
identities, followed by the adjoint-lift identity at lines 201–208, yield
\[
\boxed{\lVert\xi\rVert^2
 =\lVert\beta_{\mathfrak c}\rVert^2\,\lVert a_{\mathfrak c}\rVert^2}.
 \tag{3}
\]
Hence, for every $\mathfrak c$,
\[
\boxed{\mathcal R_{\mathfrak c}^2=B\,C\,\lVert\xi\rVert^2}.
 \tag{4}
\]
The right side is independent of $\mathfrak c$. This is the formula introduced as `F` at lines
195–196.

There is no assertion in either application that $B,C,\beta_{\mathfrak c},a_{\mathfrak c}$ are
nonzero. The nonzero input $h$ belongs to the separate branch choice at lines 169–170. Nor is there
any sequential limit in the two applications or in (1)–(4).

## 3. Full step-by-step derivation

### Step 1: The common splitting satisfies every side condition

`exists_isBaseAdapted` (`EqualRankValue.lean:21-29`) asks for
\[
\operatorname{card}X=\operatorname{card}J+2q,
\qquad \operatorname{negCount}s=q+\operatorname{negCount}(1:\operatorname{Fin}(2k)\to\mathbb Z^\times).
\]
The first equation is $N=2k+2q$, i.e. `hk`; the second is $q=q+0$ because $J$ is standard definite
(`SpaceDefs.lean:307-310`; `RepresentationDefs.lean:127-136`). This justifies the choices of
$X,A$ at lines 163–164, including the explicit sign vector $s$ rather than merely an isometry class
inferred from ranks.

Composition at `ZeroTerm.lean:192-196` gives
$Q:Y\leadsto J$ over $\operatorname{Unit}\sqcup\operatorname{Fin}q$, and adaptedness is inherited
from $P,A$. The plane index is nonempty because it contains `Unit`. The parity condition is
$2\mid\operatorname{card}(\operatorname{Fin}(2k))$, immediately from `hk`-independent arithmetic on
$J$.

For both choices of $(U,V)$, the signature obligation in `exchange_of_partners` is the same:
$J,Z$ have zero negative signs, $X$ has $q$ negative signs, and the splitting has $q+1$ planes.
Thus
\[
1+\operatorname{negCount}s=1+q=(q+1)+0+0
 =\operatorname{card}(\operatorname{Unit}\sqcup\operatorname{Fin}q)
 +\operatorname{negCount}t+\operatorname{negCount}u.
\]
These are the default proofs `by simp` at `EqualRankValue.lean:100-101`. The two index equivalences
and the two rapidity inputs were listed in §2.2. This completes the hypotheses of both calls; no
additional positivity, determinant-vector surjectivity, or external second-term identity is used
at lines 193–194.

### Step 2: Unfold the general quantifier and character order

The general conclusion at `EqualRankValue.lean:101-105` has the order
\[
\exists C\ \exists v,\quad \operatorname{IsRapidDatum}(v)\ \wedge\
\forall\mathfrak c\ \exists a_{\mathfrak c},\qquad
\text{scalar identity}\ \wedge\
\forall\Phi\,\Psi\,g,\ \text{partner hypotheses}\Rightarrow\text{theta identity}.
\]
Thus $\Phi,\Psi,g$ are selected after $\mathfrak c$ and $a_{\mathfrak c}$. For a pair $(S,T)$ and
local datum $D$, `thetaIntegral` is (`LineParabolic.lean:79-88`)
\[
\mathscr T^{S,T}_{\alpha,\beta}(D)(g)
 :=\int_{[T]}\Theta^{S,T}_{\alpha,\beta}(D)(g,h)\,dh,
\]
where $\Theta=$`pairTheta` and $[T]$ has measure `T.quotMeasure`. Below $v\otimes\Phi$ abbreviates
`localDatum S T v Φ 𝔠.readsAt`: it has real part $v$, names $\Phi$ through `vecToMat` and
`evalPlaces` at $\mathfrak c.S$, and uses the finite vacuum elsewhere
(`LineParabolic.lean:79-85`). The left exchange integral has twists $(\gamma,1)$; the right
`pairTheta` has $(\gamma,\gamma)$ (`EqualRankValue.lean:101-105`).
Here
\[
\operatorname{rankTwist}(a,n)=a\upsilon^{\operatorname{card}n/2},\qquad
\Theta=\theta\circ\operatorname{pairWeil},\qquad
\operatorname{pairChar}(a,b)(g,h)=a(\det h)b(\det g)^{-1}
\]
(`PairDefs.lean:276-301`). The measure is the source's `Space.quotMeasure = V.Γ.qms`, not a newly
introduced Tamagawa measure (`Reduction/Defs.lean:30-40`).

### Step 3: First application, $(U,V)=(Z,J)$

Unfolding line 193 gives (1), since
\[
\operatorname{card}V-\operatorname{card}W/2=2k-(2k)/2=k .
\]
Its partner conclusion, before specializing the finite functions, is
\[
\mathscr T^{J,J}_{\gamma,1}(y\otimes\Phi)(g)
 =\beta_{\mathfrak c}\int_{[Z]}
 \Theta^{Z,J}_{\gamma,\gamma}(\operatorname{vac}\otimes\Psi)(z,g)\,dz ,
 \tag{5}
\]
for every locally constant $\Psi$ and every `IsPartner` pair $(\Phi,\Psi)$ for `emptySum`.
On the right, $\operatorname{vac}$ means the real input `vacVector`, not the separately named
finite vector `vacElem`. At lines 202–203 the proof uses parameter matrix $0$ on the empty block. Expanding
`stdRowDatum` and `stdColDatum` (`ShearInvariance.lean:40-50`), this gives
\[
\Phi_J=\operatorname{stdRowDatum}(\operatorname{emptySum},\chi,0)
       =\operatorname{stdColDatum}(\chi,1),
\qquad
\Psi_0=\operatorname{stdColDatum}(\chi,0).
\]
The standard-pair theorem supplies both support inclusions and the unit-determinant identity of
`IsPartner` (`ShearInvariance.lean:80-86`; the definition itself is
`PartnerAlgebra.lean:19-30`). Local constancy on the empty-column matrix space is supplied by
`.of_discrete`. No arbitrary-partner stability argument is repeated here.

Specializing (5) to this pair produces the source's `K`.

### Step 4: Second application, $(U,V)=(J,Z)$

Unfolding line 194 gives (2), since now
\[
\operatorname{card}V-\operatorname{card}W/2=0-(2k)/2=-k .
\]
The partner identity is
\[
\mathscr T^{J,Z}_{\gamma,1}(x\otimes\Phi)(g)
 =a_{\mathfrak c}\int_{[J]}
 \Theta^{J,J}_{\gamma,\gamma}(y\otimes\Psi)(h,g)\,dh .
 \tag{6}
\]
Lines 204–205 use the standard pair whose row block is empty and whose column parameter is $1$.
The small datum is consequently $\Psi=\Phi_J$, the same standard self-datum as on the large side
of (5). On the unique empty-row matrix, the large datum is the constant function with value
`stdColDatum χ 1 1`, exactly as written at line 204. Local constancy of $\Phi_J$ follows from
`stdColDatum_mem_schwartzBruhat ... .one` (`ShearInvariance.lean:88-93`), and partnership again
comes from `isPartner_stdRowDatum_stdColDatum`. Integrality is `IsIntMatrix.one`.

The real input on the right of (6) is the $y$ output by the first application, with its rapidity
proof `r`. This is why the second call can use `r₁ r` at line 194.

### Step 5: Reciprocal $L$-value normalization

For a natural $d$, define $\Pi_{\mathfrak c}(d)=\operatorname{lValueProd}$ evaluated at $d$.
`LargeSideConstantTerm.lean:21-33` defines
\[
\Lambda_{\mathfrak c}(e)=
 \frac{\Pi_{\mathfrak c}(e.\operatorname{toNat})}
      {\Pi_{\mathfrak c}((-e).\operatorname{toNat})},
\qquad \Lambda_{\mathfrak c}(e)>0.
\]
Since $\Pi(0)=1$ (the zeroth power and empty product in `lValueProd`),
\[
L_{\mathfrak c}:=\Lambda_{\mathfrak c}(k)=\Pi_{\mathfrak c}(k)>0,
\qquad
\Lambda_{\mathfrak c}(-k)=L_{\mathfrak c}^{-1}.
\]
No nonzero division by $B,C,\beta_{\mathfrak c},a_{\mathfrak c}$ occurs. Positivity of
$L_{\mathfrak c}$ is from `lValueProdInt_pos`, including its $L$-value-norm and weight hypotheses;
it is not an additional analytic assumption invented for this exposition.

### Step 6: Zero-rank data and singleton quotient measures

Both hom-spaces involving $Z$ have empty matrix index. For such a space, the named vacuum rule at
`EqualRankValue.lean:146-149` is
\[
W.\operatorname{name}(\mathfrak c.S,\Phi,W.\operatorname{vacElem})
 =\Phi(0)\bullet W.\operatorname{vacElem}.
\]
At the standard data used above, $\Phi(0)=1$: the matrices are integral, the empty determinant is
$1$, and `invOnUnits` preserves $1$ (`ShearInvariance.lean:31-38,44-50`). At all unselected finite
places the datum is already the vacuum. Hence there is no hidden finite-function scalar in either
zero-rank theta term. On the first call's zero-rank side, the real input is also `vacVector`; its
archimedean theta value at zero is $1$ by the local simp rule `vacElem_apply_eq_prod_lineTheta`,
installed at `EqualRankValue.lean:151-153`, because the product has empty index
(`PairDefs.lean:59-69`). On the second call's zero-rank side the real input is instead $x$, so its
real contribution is retained as $\xi$ and is **not** set to $1$.

The zero-rank group is a singleton. Its finite factor has mass $1$ because its unique maximal
compact subgroup is all of it and `volume_Kf = 1` (`SpaceDefs.lean:89-90,248-256`). Its rank-zero
archimedean factors have mass $1$ by the compact-unitary Haar normalization, including the explicit
rank-zero induction case (`HaarMass.lean:14-27`). The product measure therefore has mass $1$
(`Reduction/Defs.lean:30-40`), and the rational-point subgroup is trivial, so `quotMeasure_bot`
leaves this mass unchanged (`QuotientMeasure/Unimodular.lean:84-85`). Consequently an integral over
$[Z]$ of a constant is that constant, without a leftover quotient-volume factor.

This conclusion is specific to the zero-rank quotient. I do **not** assign mass $1$ to $[J]$.

### Step 7: The first exchange makes the equal-rank lift on $J$ constant

Let $D_y$ be the local datum with real part $y$ and finite part $\Phi_J$, and define
\[
I_y(g):=\mathscr T^{J,J}_{\gamma,\gamma}(D_y)(g)
 =\operatorname{thetaLarge}(J,J,\mathfrak c,y,\Phi_J)(g).
\]
The determinant formula in Step 2 gives, since the underlying Weil representation is unchanged by
the two character twists,
\[
\Theta^{J,J}_{\gamma,1}(D_y)(g,\ell)
 =\gamma(\det g)\,\Theta^{J,J}_{\gamma,\gamma}(D_y)(g,\ell).
\]
Therefore the left side of (5) is $\gamma(\det g)I_y(g)$. On the right, the unique $z\in[Z]$ has
$\det z=1$, so `pairChar` contributes $\gamma(\det g)$; Step 6 collapses the remaining vacuum
value and zero-rank integral to $1$. Thus (5) becomes
\[
\gamma(\det g)I_y(g)=\beta_{\mathfrak c}\gamma(\det g).
\]
Automorphic-character values are nonzero (they lie in the unit circle), so
\[
\boxed{I_y(g)=\beta_{\mathfrak c}\quad\text{for every }g\in G(J)}.
 \tag{7}
\]
This equality follows from the first exchange identity itself. It does not require assuming that
$\beta_{\mathfrak c}\ne0$, and no division by $\beta_{\mathfrak c}$ is used.

### Step 8: The second exchange and the unique integral interchange

The second zero-rank hom-space has trivial underlying Weil action. For `(gamma,1)`, its pair
character is also $1$: the $Z$-determinant in the first factor is $1$ and the second character is
$1$. Step 6 therefore turns the left side of (6) into the constant $\xi$, independently of $g$.
Set
\[
\mathcal D_{\mathfrak c}
 :=\int_{g\in[J]}\int_{h\in[J]}
 \Theta^{J,J}_{\gamma,\gamma}(D_y)(h,g)\,dh\,dg .
\]
Integrating (6) over $g\in[J]$ and pulling out constants gives
\[
 m\,\xi=a_{\mathfrak c}\mathcal D_{\mathfrak c},
 \qquad
 m:=J.\operatorname{quotMeasure}.\operatorname{real}(\operatorname{univ}),
 \tag{8}
\]
where the real mass $m$ is coerced to $\mathbb C$ in the complex equality.

At line 201, `T` is `pairThetaKer J J γ γ` with datum $D_y$ in
`ThetaKernel.integral_lift_eq_integral_descent`
(`Lib/Weil/DualPair/Lift.lean:104-120`). Both automorphic test functions are the constant $1$;
their rapid-decay membership is the same `o` obtained at line 169 from
`J.isAutomorphic_const 1` on the definite group (`Definite.lean:69-76`). Expanding `Space.lift`
and the swapped kernel (`Lift.lean:20-22,39-42`) turns that theorem into
\[
\int_{h\in[J]} I_y(h)\,dh=\mathcal D_{\mathfrak c}.
 \tag{9}
\]
This is the **only** nontrivial double-integral interchange needed here. The lemma's proof uses
`integral_integral_swap` and its product-integrability theorem at `Lift.lean:117-120`; the latter is
precisely `integrable_prod_weightFn` at `Lift.lean:104-112`, with trivial moderate weight and the
two copies of `o`. There is no sum–integral interchange and no limiting argument in lines 193–209.

Substituting (7) into (9) gives $\mathcal D_{\mathfrak c}=m\beta_{\mathfrak c}$, and then (8)
yields
\[
 m\,\xi=m\,a_{\mathfrak c}\beta_{\mathfrak c}.
\]
The quotient is finite (`Reduction/Defs.lean:129-131`), and the quotient-measure construction
provides `NeZero (Γ.qms μ)` (`QuotientMeasure/Unimodular.lean:173-174`).
`measureReal_univ_ne_zero`, installed in the source's local simp set at
`EqualRankValue.lean:151-153`, therefore applies; its positive version gives $m>0$, rather than
just nonzeroness, from these same two hypotheses. Hence $m\ne0$ and
\[
 \xi=a_{\mathfrak c}\beta_{\mathfrak c}.
\]
Taking squared norms proves (3). Taking the norm first, exactly as the source does with `congr` at
lines 204–205, gives the same conclusion without needing to name or estimate any extra phase.

### Step 9: Cancel the reciprocal normalizations and obtain `F`

By (1)–(3),
\[
\begin{aligned}
(B\lVert\beta_{\mathfrak c}\rVert^2)
 (C\lVert a_{\mathfrak c}\rVert^2)
 &= (L_{\mathfrak c}\mathcal R_{\mathfrak c})
    (L_{\mathfrak c}^{-1}\mathcal R_{\mathfrak c})\\
 &=\mathcal R_{\mathfrak c}^2 .
\end{aligned}
\]
The left side is
$BC\lVert a_{\mathfrak c}\beta_{\mathfrak c}\rVert^2=BC\lVert\xi\rVert^2$.
This proves (4). It accounts for `simp [*, field] at *`, `rw [this]`, and the final `grind` over
`hc hb` at lines 208–209. No sign or positivity of $B$ or $C$ is needed for this algebraic step,
and the argument also works when $k=0$, in which case $L_{\mathfrak c}=1$.

The later code at lines 197–200 uses (4) to compare nonnegative ratios and transports the theta
value from $Y=\mathbb H\oplus X$ to $\mathbb H\oplus W$ by `thetaLarge_move`; it also uses the
constant-in-$g$ theorem `thetaLarge_eq_apply_one_of_even_rank` (`SquareLawFourier.lean:42-59`;
`LowRankIdentity.lean:73-86`). Those operations are not hidden steps in either exchange call. The
nonzero branch hypothesis $h$ is what permits a common **nonzero** value; (4) by itself would be
satisfied by the identically zero ratio.

Finally, this scalar situation is distinct from `one_square`. There, lines 79–86 of
`OneSquare.lean` obtain $\kappa$ by sequential closure in a finite-dimensional span, and the
statement at lines 59–70 does not assert $\kappa\ne0$. The exchange scalars $\beta_{\mathfrak c}$
and $a_{\mathfrak c}$ here, and the common nonzero constant eventually inferred using $h$, do not
prove nonvanishing of that sequential $\kappa$.

## 4. Source map

| Step / item | Exact source |
|---|---|
| Rank and weight statement; branch on a nonzero rapid ratio | `New/Exchange/EqualRankValue.lean:157-170` |
| Construction of $X,A,Y,P,Q,Z$ | `EqualRankValue.lean:163-168` |
| Adapted splitting existence used at line 164 | `EqualRankValue.lean:21-29` |
| Splitting rank equation and composition | `Lib/Weil/MixedModel/ZeroTerm.lean:56-70,192-196` |
| Adaptedness and canonical plane removal | `Lib/Weil/MixedModel/AdaptedSplitting.lean:86-98` |
| General `exchange_of_partners` statement and quantifier order | `EqualRankValue.lean:97-105` |
| **First application** | `EqualRankValue.lean:193` |
| **Second application** | `EqualRankValue.lean:194` |
| Formula `F` and subsequent framed-space transport | `EqualRankValue.lean:195-200` |
| Adjoint-lift term `T` | `EqualRankValue.lean:169,201`; `Lib/Weil/DualPair/Lift.lean:20-22,39-42,104-120` |
| First standard-partner specialization `K` | `EqualRankValue.lean:202-203` |
| Integrated second specialization, norm, and simplification | `EqualRankValue.lean:204-209` |
| Equal-rank ratio definition | `New/Exchange/LowRankIdentity.lean:88-91` |
| Rapid-datum weighted norms and real-measure normalization | `Lib/Weil/Fock/MixedFockModel.lean:21-40` |
| `thetaLarge` and its two equal twists | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:47-50` |
| `localDatum` and `thetaIntegral` | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:79-88` |
| Rank twist, pair character, Weil pair, `pairTheta` | `Lib/Weil/Construction/PairDefs.lean:276-301` |
| Theta evaluation at zero | `Lib/Weil/Construction/PairDefs.lean:159-161` |
| Standard row/column functions and their supports | `Lib/Weil/GaussSum/ShearInvariance.lean:40-50` |
| Standard partnership and local constancy/Schwartz–Bruhat input | `ShearInvariance.lean:80-93`; `Lib/General/LinearAlgebra/PartnerAlgebra.lean:19-30` |
| Zero-index named-vacuum simplification | `EqualRankValue.lean:146-149`; local simp installation at `151-155` |
| $L$-value ratio and strict positivity | `Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:21-33` |
| Quotient Haar measure and finite covolume | `Lib/Adelic/Reduction/Defs.lean:30-40,129-131` |
| Finite-place `Kf` normalization and zero-index subsingleton | `Lib/Adelic/Unitary/SpaceDefs.lean:89-90,248-256` |
| Rank-zero/zero-index archimedean mass | `Lib/DiscreteSeries/Haar/HaarMass.lean:14-27` |
| Trivial-subgroup quotient measure; quotient `NeZero` instance | `Lib/Adelic/QuotientMeasure/Unimodular.lean:84-85,173-174` |
| Nonzero/positive finite real mass (active Mathlib statement) | `Mathlib/MeasureTheory/Measure/Real.lean:57-62` |
| Definite constant automorphic function is rapid | `Lib/Adelic/CuspForms/Definite.lean:69-76` |
| Norm comparison/scalar move used only after `F` | `New/Exchange/SquareLawFourier.lean:42-59`; `New/Exchange/LowRankIdentity.lean:73-86` |
| Possibly zero sequential scalar in `one_square` | `New/Exchange/OneSquare.lean:59-70,79-86` |

## 5. Checks run and outputs

1. Verified the checkout commit:

   ```text
   git -C ../../../.scratch/grh-lean/grh-compact rev-parse HEAD
   72fead102f663d5c7a407964a13dc0cf9d977207
   ```

2. Created `normalization_check.lean` in this member directory. It checks the two integer exponent
   identities, the abstract reciprocal-factor calculation (1)–(4), and the nonnegative
   square-comparison shape. It intentionally uses elementary abstract real variables rather than
   pretending to import the compact 4.35.0 development.

   ```text
   lean --version | tee lean-version.log
   Lean (version 4.33.1, x86_64-unknown-linux-gnu,
     commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)

   lean normalization_check.lean 2>&1 | tee normalization_check.log
   exit status 0
   normalization_check.log: 0 bytes
   ```

   `normalization_check.status` contains `normalization_check exit status: 0`. SHA-256:

   ```text
   96a1d2ad1240f74ccc57efe514d132313575860b676e59f6cfde259900fd7f3a  normalization_check.lean
   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  normalization_check.log
   ```

3. Read the proofs/statements of the named inputs at their source lines, especially
   `integral_lift_eq_integral_descent` and its `integrable_prod_weightFn` justification, the standard
   partner construction, the $L$-value definition and positivity proof, and the quotient-measure
   definitions. The closed source argument below those inputs was expanded manually above.

**Not run:** a build of the pinned compact project, or any claim that the local 4.33.1 checks replay
compact Lean 4.35.0. No shared project file or Prove2Me content was modified, and nothing was
submitted remotely.

## 6. Verdict

**CLOSED — Equal-rank value A (both applications and their combination through `F`).**

The smallest previously easy-to-misstate points are fixed explicitly: $W=J$ in both calls; the first
exponent is $k$ and the second $-k$; the first output datum is the second input datum; the first
constant-lift identity and the adjoint-lift identity imply the vacuum norm relation; and the two
positive factors $\Lambda(k),\Lambda(-k)$ cancel without any nonvanishing assumption on the exchange
scalars. There is no unresolved equality, measure normalization, support condition, or integral
interchange in this assigned component.

This verdict does not by itself close Equal-rank value B's separate transport/nonzero-common-value
presentation, the analytic inputs to `exchange_of_partners`, or the global `ch3-exchange` entry. It
also says nothing about nonvanishing of the sequential scalar in `one_square`.
