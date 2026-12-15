# `spine-fit`: complete local assembly at the named deep-input level

## 1. Plain statement

The theorem constructs a compatible family of twists whose first permitted powers control both projection denominators and ramified value ratios within the prescribed global budgets.

More precisely, `exists_isFitFamily` proves
$$
\forall D,\ \exists \theta:\mathrm{PrimePadicIso}\to D.\mathrm{MFoldTwist},\qquad D.\mathrm{IsFitFamily}\ \theta.
$$
For each $\kappa=(\ell,\iota)$, one twist $\theta_\kappa$ is used for all the selected rows and all $j:D.LiftIndex$. There is a single budget function
$$
\gamma(\ell)=\operatorname{rowBudget}(D,\ell)\log\ell,
$$
independent of $j$ and shared by the good-lift and rank-one denominator channels. The ratio channel instead uses
$$
e(\ell)=9\,\operatorname{crudeUnit}(\ell,D)\log\ell.
$$
For every finite set $T$ of rational primes, their totals satisfy
$$
\sum_{\ell\in T}\gamma(\ell)\le D.B_0,
\qquad
\sum_{\ell\in T}e(\ell)\le D.x^{999}.
$$

This is a source-matched explanation of `src/New/Selmer/FitTwistsExist.lean:24-65` at the dependency level stated in Part 8. It is not a new proof of the named Selmer, Galois-representation, or odd-class theorems.

## 2. Objects, declarations, and normalization

All source paths and line numbers below are in the pinned compact source at commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

### 2.1 The exported predicate and the families it indexes

| Object | Exact declaration and role |
|---|---|
| $D$ | `Data P`, `src/New/Data/AdmissibleData.lean:22-45`, including the scale hypothesis at lines 29-30. |
| $D.x,D.b,D.logX,D.logB$ | `Data.x` and `Data.b`, `AdmissibleData.lean:51-58`; $D.x=\exp(D.logX)$ and $D.b=\exp(D.logB)$. |
| $D.f,D.k,D.t,D.h_2$ | `AdmissibleData.lean:71-72,80-85,90-92`; $D.k=D.r+1-D.m$, $D.t=5D.r$, $D.h_2=D.r^8$. |
| $D.a,D.b_1,D.gProd,D.budget$ | `AdmissibleData.lean:100-105,123-124,141-143`; $D.budget=D.fD.a(D.logB)^3$. |
| $D.B_0$ | `Data.B₀`, `src/New/Selmer/FitTwists.lean:249-250`; $D.B_0=D.budget/(D.mD.k)$. |
| $\kappa$ | `PrimePadicIso`, `src/New/Heights/Heights.lean:15-17`, a sigma pair of a prime $\ell$ and $\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell$. |
| $j$ | `Data.LiftIndex`, `src/New/Seesaw/IndexTypes.lean:227-228`, the subtype of $1\le j\le D.m$. |
| $\theta_\kappa$ and its powers | `Data.MFoldTwist`, `src/New/Exchange/LValueRatio.lean:25-28`; `Data.MFoldTwist.powTwist`, lines 38-40. A power is a `Twist`, not the inverse avatar. |
| $\vartheta.invAvatar$ | `Data.TameChar.invAvatar`, `src/New/Selmer/LevelPlacesChosen.lean:55-60`, the $\ell$-adic avatar of the inverse character. |
| $\vartheta.levelNorm$ | `Data.TameChar.levelNorm`, `IndexTypes.lean:194-195`, the product of the norms at places in $\vartheta.Q$. |
| `Data.IsFitFamily` | `FitTwists.lean:252-263`, with coprime, denominator, and height fields at lines 257, 258-261, and 262-263 respectively. |
| `Data.Pair` and `Data.Pair.IsRankOne` | `IndexTypes.lean:113-122` and `FitTwists.lean:243-247`. |
| `Data.Pair.IsRamified` and `Data.Pair.ratio` | `FitTwists.lean:239-241` and `LValueRatio.lean:45-48`. |

### 2.2 Forms, rows, and denominator output

| Object | Exact declaration and role |
|---|---|
| $D.spaceW(j),D.goodForms$ | `src/New/Trace/GoodIdempotent.lean:101,115`. |
| $D.auxPair,D.auxLift,D.goodLift$ | `GoodIdempotent.lean:123-130`, `FitTwists.lean:224-227,233-237`; `goodLift` is the adjoint lift restricted to good forms. |
| $D.e_0,D.goodTupleFamilies$ | `IndexTypes.lean:306-314`. |
| $p.lValueData$ and its auxiliary pair | `src/New/Exchange/AlgebraicPartDefs.lean:240-244` and lines 99-103. |
| `LValueData.trivialLift` | `AlgebraicPartDefs.lean:148-150`, the generator of the rank-one line used at `FitTwistsExist.lean:63-65`. This is not a different scaled ratio introduced later in the file. |
| `HasRow` | `src/New/Selmer/AptTupleDefs.lean:106-110`: a fixed row representation plus the trace formula for every twisted lift. |
| `IsRow` and `IsRowType` | `AptTupleDefs.lean:47-59` and `src/New/Selmer/DeterminantBound.lean:62-70`. |
| `RowBlockIndex` | `src/New/Selmer/BlocksAndCocycles.lean:39-50`; on the left summand it is the row index type, on the right it is `Unit`. |
| `SelmerLengthLe` | `AptTupleDefs.lean:29-38`, including the eventual coefficient-ring quantifier and normalized length at lines 34-38. |
| `IsAuxTwist` | `src/New/Selmer/Corepresentable.lean:164-167`; its first component is `IsAuxiliary`, defined at lines 53-55. |
| `DenominatorLe` | `FitTwists.lean:47-53`. If the bound is $\beta$ and $d=\dim_{\mathbb C}Z$, its determinant estimate ends in $\exp(d(\operatorname{card}r\,\beta))$. There is no missing extra rank factor. |
| `HeightLe` and `HeightLe.of_le` | `src/New/Heights/Heights.lean:19-23,39-43`. The latter uses normalizer $H=1$, archimedean exponent $\alpha=0$, and the supplied prime-local exponents $e_\ell$. |

The common exponent is
$$
M_\ell=\left\lfloor D.r\,\operatorname{rowBudget}(D,\ell)\right\rfloor_+ +1.
$$
The successor passed at `FitTwistsExist.lean:37` is definitionally the plus-one form required at `DenominatorBound.lean:51-52`. No truncation to zero is silently replaced by one: the explicit successor is essential.

### 2.3 Budget and class-number objects

| Object | Exact declaration and role |
|---|---|
| `chosenGroupOrder` | `src/New/Data/ChosenPlaceLevels.lean:34-36`, abbreviated $\mathsf M_D$ below. |
| `crudeUnit` | `src/New/Selmer/AptTupleDefs.lean:26-27`, $\operatorname{crudeUnit}(\ell,D)=v_\ell(\mathsf M_D)+2^{-\ell}$ as a nonnegative real after coercion. |
| `rowBudget` | `src/New/Selmer/RibetElement.lean:34-37`; its odd-class integer is exactly the choice from `exists_length_shaOdd_le`. |
| `loss` and `lambdaLoss` | `src/New/Selmer/DeterminantBound.lean:72-79`. |
| `exists_length_shaOdd_le` | `src/Lib/Cyclotomic/OddSha/OddShaBound.lean:63-72`. |
| `classNumber_le` | `src/Lib/General/NumberTheory/ClassNumberBound.lean:9-11`: $h_F\le(2^{[F:\mathbb Q]}|\operatorname{disc}F|)^{[F:\mathbb Q]+1}$. |
| `finrank_eq_two_mul_card_infinitePlace` and `abs_discr_eq_rootDiscr_pow` | `src/Lib/General/Analysis/ZpowSum.lean:34-42`. Thus $[D.E:\mathbb Q]=2D.f$ and $|\operatorname{disc}D.E|=D.rootDisc^{2D.f}$. |
| `D.cycloConductor` and `D.algebraMap_mem_cycloField` | `AdmissibleData.lean:74-75` and `LevelPlacesChosen.lean:16-21`. |
| `Data.le_of_hasLogBound` | `src/New/Data/Magnitudes.lean:108-125`; it compares an upper logarithmic bound with a strictly larger lower one. Its scale inputs are the instances at lines 129-193 and the chosen-group-order instance at `ChosenPlaceLevels.lean:95-98`. |
| `D.rootDisc` logarithmic bounds | `Data.hasLogBound_rootDisc`, `IndexTypes.lean:29-33`, with upper exponent $12D.logX$. |

For the finite calculation, put
$$
V_T(a)=\sum_{\ell\in T}v_\ell(a)\log\ell,
\qquad
G_T=\sum_{\ell\in T}2^{-\ell}\log\ell,
$$
where $v_\ell(a)$ is `padicValNat`. Let $X_D$ denote the exact expression
```lean
(exists_length_shaOdd_le _ D.t _ D.algebraMap_mem_cycloField).choose
```
used in `rowBudget`, and define
$$
\Pi_D=\prod_{q\in\operatorname{Ioc}(D.b_1-30D.h_2^3,\ D.b_1+30D.h_2^3)}q,
\qquad
\Lambda_D=(2D.b_1)!\,\Pi_D^{D.h_2^3}.
$$
The lower endpoint is natural-number truncated subtraction. These names are report notation for the exact Lean expressions, not new axioms or new Lean declarations.

## 3. Role and what uses the result

The fit family is the arithmetic input to the later height comparison. In particular:

* `Data.heightLe_inv_ratio` at `src/New/Rows/HeckeValueHeight.lean:154-156` consumes the coprimality and both denominator channels, together with the ratio height.
* `Data.heightLe_volume_ratio_sq` at `src/New/Endgame/LongForms.lean:19-32` uses these height estimates to control the squared volume ratios.
* `exists_isFitFamily` itself is imported by `LongForms.lean:3` and is the existence step supplying the family used by those downstream arguments.

Alpöge's comment at `FitTwistsExist.lean:6-16` supplies the motivating architecture: projection denominators yield Selmer classes, twisting lowers Selmer ranks, and the denominators and inverse ratios must each sum to an affordable global amount. The comment at `RowsExist.lean:4-17` explains the row side: a twist-free row serves every twist by describing traces as an irreducible block plus a character string. The comment at `DenominatorBound.lean:7-16` explains the output: odd classes cost budget, while the even classes do not enter this denominator bound. Those comments motivate the proof; they do not replace any calculation below.

The local `smallLevelRankEq` name mentioned in the assignment does not occur in this pinned source tree. The actual rank match is the direct `DenominatorLe` normalization above: `Data.card_rowIndex` at `IndexTypes.lean:272-274` gives rank $D.r$ for good lifts, while `Fintype.card Unit` gives rank one for the other channel. No separate global small-level rank assertion is used.

## 4. Motivating idea before the algebra

First choose rows before choosing the twist. This order matters. The left family exhausts every good Hecke eigensystem that can occur in a good lift, and the right family covers every rank-one line. Both families are finite and independent of the later twist. One anticyclotomic twist can then be selected simultaneously for all of them and for every permitted power.

Second, feed exactly the same power and exactly the same Selmer modulus into the two denominator arguments. A separate twist for each denominator would not prove `IsFitFamily`. A Selmer bound at a smaller or unrelated modulus would not match `denominatorLe_rowBudget`. The proof therefore fixes $M_\ell$ once and projects the same output triple into coprimality, both denominator calls, and the ratio-height bound.

Third, make the two global budgets separately. The denominator budget is the sum of a group-order term, an odd-class term, a geometric correction, and a crystalline-loss term. All prime valuations of a fixed integer are controlled by the logarithm of that integer. The geometric correction is controlled by $\sum n2^{-n}=2$. The odd-class integer has one uniform class-number bound. Finally, the data's logarithmic scale hierarchy makes the odd and loss pieces fit in half of $D.B_0$ each, and makes the much smaller ratio sum fit in $D.x^{999}$.

## 5. Complete calculation at the named dependency level

### 5.1 The rank-one rows

The exact input theorem is `exists_row_for_all_twists`, `RowsExist.lean:29-32`. Its file variables first fix $\{P\},\{D:Data(P)\},\{r,n\},[Fintype(r)],[Fintype(n)],\{O:AuxPair(D.E,r,n)\},\{\ell\},[ThePrime(\ell)]$, and $(\iota:PadicIso(\ell))$. The lemma then takes $\{c\}$, $h_O:IsApt(O,c,1)$, $b,J,R$, followed by these three hypotheses in this order:
```lean
(h : IsLabelledColumn (m := r) O (card r) J c ∅ R)
(s : ∀ g, (mostFrobeniiAt _ g).Tendsto (ιℓ <| b ·.w 1)
  (nhds (R g).1.trace))
(hJ : IsRowType D (card r) O.rankDiff fun σ ↦
  (J σ).map (· - ((card r - O.rankDiff) / 2 -
    cmSign σ * O.weight (.mk σ))))
```
It returns $\exists T,\mathrm{HasRow}(O,b,T)$. Its full `HasRow` output is the one at `AptTupleDefs.lean:108-110`, not merely an `IsRow` assertion.

For $q=(p,j)$ with $hp:p.IsRankOne(j)$, `FitTwistsExist.lean:25-32` instantiates
$$
O=(p.lValueData(hp.1,1)).auxPair,\quad
c_i=X-1,\quad b=1,\quad J_\sigma=\{0\},\quad R=1.
$$
The arguments are as follows.

1. `isApt_rank_one`, `HeckeStableSubspaces.lean:32-38`, proves $h_O$.
2. `isFiniteTypeAt_char`, `src/Lib/PadicHodge/Characters/LocalCharacters.lean:25-37`, applied to the constant continuous character, supplies finite type on inertia, jump multiset $\{0\}$, and killing by $X-C(1)$. `C_1` and `aroots_X_sub_C` identify this with the label $X-1$. Continuity, nondegenerate trace in rank one, conjugate self-duality, local goodness, and the label condition are the simplifications shown at `FitTwistsExist.lean:27-30`, using `IsTraceNondeg`, `Matrix.trace`, `IsLabelledAt`, and `isGoodAt_iff`.
3. With $b=R=1$, both sides of the trace limit are constant one, so `s` is proved by simplification at line 30.
4. The rank-one hypothesis `hp.1` gives cardinality $2p.z$ and $2\le p.z$. Hence $O.rankDiff=2p.z-1$ and $O.weight=-p.c$, with no hidden zero-truncation in the shift calculation. The single shifted jump is
   $$
   u_\sigma=p.z-1-s_\sigma p.c_\sigma,
   \qquad s_\sigma=cmSign(\sigma)\in\{\pm1\}.
   $$
   This is exactly
   $$
   0-\left(\frac{1-(2p.z-1)}2-s_\sigma(-p.c_\sigma)\right).
   $$
   The remaining `IsRowType` clauses are:
   * $1\in[1,D.r]$ and $2p.z-1\le D.t$. The latter follows from $p.z\le D.r$ and $D.t=5D.r$.
   * Take the same $j$ in `low_or_high`. Since $p.c_\sigma\le D.w_j(\sigma)$ and $D.w_j(\sigma)+D.r\le p.c_\sigma+D.t$,
     $$
     s_\sigma u_\sigma+D.w_j(\sigma)
     =(D.w_j(\sigma)-p.c_\sigma)+s_\sigma(p.z-1).
     $$
     The first summand lies in $[0,D.t-D.r]$, and the second has absolute value at most $D.r-1$. Hence the sum has absolute value at most $D.t$, which is the required weight-window clause.
   * The second rank-one weight inequality also gives $p.c_\sigma-(p.z-1)\ge D.w_j(\sigma)-D.t+1$. Therefore
     $$
     |u_\sigma|\ge D.w_j(\sigma)-D.t+1>2D.h_2^2,
     $$
     using the explicit `D.nat_lt_of_hasLogBound` comparison $2D.h_2^2+D.t<D.w_j(\sigma)$ at line 32. The low-jump `countP` is zero, so its product with $D.k$ is at most $1\cdot D.m$.
   * `cmSign_star`, `src/New/Rows/Separation.lean:29-30`, reverses $s_\sigma$ at the star embedding. Since $p.c_\sigma\ge p.z$ from `Pair.le_c`, $u_\sigma<0$ forces $s_\sigma=1$, and negativity at the star forces $s_\sigma=-1$. They cannot both occur, so the two negative counts sum to at most one, as required for rank one.

This produces $R'_q$ and $F'_q:\mathrm{HasRow}(O,1,R'_q)$. The row is rank one, and it is fixed at the untwisted auxiliary pair.

### 5.2 The good-eigensystem rows

`Data.finite_eigenPart`, `FitTwists.lean:185-188`, says that the set
$$
\mathcal E_D=\{q\mid D.goodForms(D.spaceW(D.m))\sqcap D.eigenPart(q)\ne\bot\}
$$
is finite. The source uses its `toFinset`.

The named input `exists_hasRow_auxPair`, `RowsExist.lean:61-62`, has exactly the hypothesis
$$
H:D.goodForms(D.spaceW(D.m))\sqcap D.eigenPart(q)\ne\bot
$$
and then takes $j:D.LiftIndex$. It returns
$$
\exists T,\ \mathrm{HasRow}(D.auxPair(1,j),(q\langle\cdot,\cdot\rangle),T).
$$
For $a=(j,q,h_q)$, write the chosen representation as $R_a$ and the proof as $F_a$. This is the `R,F` choice at lines 33-34. Internally, that named theorem obtains a nonzero form, produces the labelled column and spherical compatibility, applies `exists_row_for_all_twists`, and matches the jumps using `isRowType_auxPair` at `Separation.lean:35-41`. Those internal arguments remain at the named dependency level here; the input and output needed by the present theorem are fully matched above.

The total finite index type is the sum of the left type $D.LiftIndex\times\mathcal E_D$ and the right rank-one subtype. The representation index map at lines 35-37 sends the left summand to `D.RowIndex` and the right summand to `Unit`. In either case the first conjunct of `HasRow` supplies exactly the existential $\exists tJ,\mathrm{IsRow}(D,t,J,R)$ required by the twisting theorem.

### 5.3 One twist for both families and all powers

The named input is `exists_mFoldTwist_selmerLengthLe`, `TwistForRows.lean:14-19`. In its quantifier order it takes
$$
D,\ \ell,\ [\mathrm{ThePrime}\ \ell],\ \iota,\ I,\ [\mathrm{Finite}\ I],\
(r:I\to\mathrm{Type}),\ [\forall i,\mathrm{Fintype}(r_i)],\
(R_i),\quad
(\forall i,\exists tJ,\mathrm{IsRow}(D,t,J,R_i)),\quad M.
$$
Here each $R_i$ has type `GalRep ℓ D.E (r i)`, namely `Gal(Ω/D.E) →* GL (r i) (PadicAlgCl ℓ)` by `src/Lib/GaloisRep/Main/LocalEmbedding.lean:13-16`, and $M$ is a natural number.

It returns $\tau:D.MFoldTwist$ such that for every $j:D.LiftIndex$, with $\vartheta=\tau.powTwist(j)$:
$$
\begin{aligned}
&\mathrm{IsAuxTwist}(badPlaces(D,\ell),\vartheta.Q,\vartheta.invAvatar,
  \operatorname{crudeUnit}(\ell,D)),\\
&\forall i,\exists\gamma\,y,\
  \mathrm{SelmerLengthLe}(\vartheta.invAvatar,R_i,\vartheta.Q,M,\gamma,y),\\
&\forall p\,s,\ p.IsRamified\to
  \|\iota((p.ratio(\vartheta,s))^{-1})\|
  \le\exp(9\operatorname{crudeUnit}(\ell,D)\log\ell).
\end{aligned}
$$
Call the three projections of this output $A_{\kappa,j}$, $S_{\kappa,j}$, and $R_{\kappa,j}$.

`FitTwistsExist.lean:35-37` uses the sum family from Parts 5.1 and 5.2 and the common modulus $M_\ell$ from Part 2. Thus the left and right Selmer witnesses are literally the two summand projections of the same $S_{\kappa,j}$. The representation is the fixed untwisted row $R_i$; only the avatar is twisted. The ratio uses the $j$-fold power $\tau.powTwist(j)$, not $\tau.invAvatar$ and not an unrelated power.

### 5.4 The common odd-class integer and its class-number bound

Instantiate `exists_length_shaOdd_le`, `OddShaBound.lean:69-72`, with
$$
N=D.cycloConductor,\qquad t=D.t,\qquad E=D.E,\qquad
h=D.algebraMap_mem_cycloField.
$$
Its exact output is
$$
\exists X\ne0,\quad
X\le 2^{4(N+t+3)^{27}}h_E\quad\wedge\quad
\forall \ell\,[ThePrime\ \ell]\,O\,[CommRing\ O]\,[PadicIntegerRing\ O,\ell],
$$
$$
\mathrm{HasEnoughRootsOfUnity}\ O\ (\mathrm{exponent}\,(\mathbb Z/N\mathbb Z)^\times)
\to
\forall e<t,\ \forall n,\
\operatorname{length}_O(shaOdd(\ell,E,O,e,n))\le addVal(O,X).
$$
The chosen $X_D$ in Part 2 is common to `rowBudget`, the finite-sum proof, and the odd-class input used inside the Ribet denominator development. In particular, `RibetElement.lean:135` uses the `choose_spec` of the same expression. No second unrelated odd-class integer is substituted.

For the finite budget, only $X_D\ne0$ and the displayed upper bound are needed. Write $N_D=D.cycloConductor$. Positivity converts `posLog` to `log`, and logarithmic monotonicity gives
$$
\log X_D\le4(N_D+D.t+3)^{27}\log2+\log h_{D.E}.
$$
Now $[D.E:\mathbb Q]=2D.f$, `classNumber_le`, and $|\operatorname{disc}D.E|=D.rootDisc^{2D.f}$ give
$$
\log h_{D.E}
\le(2D.f+1)(2D.f\log2+2D.f\log D.rootDisc)
=2D.f(2D.f+1)(\log2+\log D.rootDisc).
\tag{C}
$$
The last equality is also checked as `class_log_regrouping` in `FitChecks.lean`. The subsequent scale comparison uses `Data.hasLogBound_rootDisc`, not an assumption that the root discriminant or class number is one.

### 5.5 The two finite-prime estimates

Let $T$ be finite and assume $\forall\ell\in T,\ell.Prime$.

**The valuation estimate.** The calculation at `FitTwistsExist.lean:41-43` proves
$$
V_T(a)\le\log^+a.
\tag{V}
$$
Indeed, `Nat.factorization_def` identifies $v_\ell(a)$ with the prime factorization multiplicity, `log_nat_eq_sum_factorization` writes $\log a$ as its factorization sum, `Finsupp.sum_of_support_subset` includes all support primes, and enlarging $T$ to $T\cup a.factorization.support$ only adds nonnegative terms. Finally `log_of_nat_eq_posLog` converts the natural-number logarithm. This proof is checked independently as `fit_valuation_log_bound`.

**The geometric estimate.** Also,
$$
G_T\le
\sum_{\ell\in T}\ell 2^{-\ell}
\le\frac{1/2}{(1-1/2)^2}=2.
\tag{G}
$$
The first inequality is `Real.log_le_self`, the second is `sum_le_hasSum` with nonnegative omitted terms, and the full sum is `hasSum_coe_mul_geometric_of_norm_lt_one` at $r=1/2$. This is checked independently as `fit_geometric_log_bound`.

**The crystalline product.** Every factor of $\Pi_D$ is at most $D.b_1+30D.h_2^3$. By `Nat.card_Ioc` and truncated-subtraction arithmetic, the interval has at most $60D.h_2^3$ elements. Therefore
$$
\Pi_D\le(D.b_1+30D.h_2^3)^{60D.h_2^3},
\qquad
\Lambda_D\le(2D.b_1)!(D.b_1+30D.h_2^3)^{60D.h_2^6}.
$$
This is the `prod_le_prod'`, `prod_const`, `Nat.card_Ioc`, and truncated-subtraction part of lines 48-49. Taking positive logarithms gives
$$
\log^+\Lambda_D\le
\log((2D.b_1)!)+60D.h_2^6\log^+(D.b_1+30D.h_2^3).
\tag{L}
$$
The factorial, product, and power logarithms are handled by the named instances `Data.hasLogBound` at `Magnitudes.lean:184-193`, including `factorial_le_pow` at lines 192-193.

**Exact expansion.** After casting the nonnegative reals to $\mathbb R$ and distributing the finite sums, the target row-budget sum is exactly
$$
\begin{aligned}
\mathcal R_T
:={}&\sum_{\ell\in T}\operatorname{rowBudget}(D,\ell)\log\ell\\
={}&D.h_2^{27}\bigl(V_T(\mathsf M_D)+G_T+V_T(X_D)\bigr)\\
&+4\cdot10^6D.f\frac{D.m}{D.k}
 \bigl(D.b_1V_T(D.gProd)+V_T(\Lambda_D)\bigr).
\end{aligned}
\tag{E}
$$
The last bracket is the expanded `loss`; $\Lambda_D$ is exactly the integer appearing in `lambdaLoss`. Applying (V) and (G) yields
$$
\mathcal R_T\le U_{\mathrm{odd}}+U_{\mathrm{loss}},
$$
where
$$
U_{\mathrm{odd}}=D.h_2^{27}
 (\log^+\mathsf M_D+2+\log^+X_D),
$$
and
$$
U_{\mathrm{loss}}=4\cdot10^6D.f\frac{D.m}{D.k}
 (D.b_1\log^+D.gProd+\log^+\Lambda_D).
$$
The odd term is expanded further by (C), and the loss term by (L). Then
$$
U_{\mathrm{odd}}\le D.B_0/2,
\qquad
U_{\mathrm{loss}}\le D.B_0/2,
\qquad
\mathcal R_T\le D.B_0.
\tag{B}
$$
The first two inequalities are the two explicit `D.le_of_hasLogBound` applications at lines 53-54, followed by `add_halves D.B₀`. Their assumptions are not external theory: `HasLogUpper` and `HasLogLower` instances unfold multiplication, addition, inverses, powers, logarithms, finite sums, and the listed data scales, while `D.scale` proves the strict exponent comparison required by `Data.le_of_hasLogBound`. This is the same final dependency used by the source, with its exact two inputs displayed here.

**The ratio estimate is separate.** In exactly the same notation,
$$
\sum_{\ell\in T}9\operatorname{crudeUnit}(\ell,D)\log\ell
=9(V_T(\mathsf M_D)+G_T)
\le9(\log^+\mathsf M_D+2)
\le D.x^{999}.
\tag{H}
$$
The last step is the second component of the final pair at lines 53-54, again an explicit `D.le_of_hasLogBound` using the chosen-group-order logarithm bound and `D.scale`. The factor $D.h_2^{27}$ and the loss terms are not inserted into this ratio estimate.

### 5.6 The good-lift denominator

The named theorem `denominatorLe_rowBudget`, `DenominatorBound.lean:47-52`, has the following binder order. It first takes $\{P\},\{D:Data(P)\},\{\ell\},[ThePrime(\ell)]$, $(\iota:PadicIso(\ell))$, $(\vartheta:D.Twist)$, and
$$
hq:IsAuxTwist(badPlaces(D,\ell),\vartheta.Q,\vartheta.invAvatar,
  \operatorname{crudeUnit}(\ell,D)).
$$
It then introduces $\{r,n\},[Fintype(r)],[Fintype(n)],\{O:AuxPair(D.E,r,n)\},\{e,Z\}$, followed by the spanning proof `hw`. Its spanning set consists of $y\in Z$ satisfying both:

* there are labels $c$ with $y$ in the tuple-projection range, `IsApt(O,c,\vartheta)`, and that range contained in the group-algebra-action range for $e$; and
* successively, there are $z$, a lift proof, $R$, $V$, a `HasRow(V,z,R)` proof, the character identity $O.\mu=V.\mu*\vartheta.toAutChar$, and finally $\gamma,s$ with `SelmerLengthLe` for $\vartheta.invAvatar,R,\vartheta.Q,M_\ell,\gamma,s$.

It returns `DenominatorLe ιℓ O e Z` with $\beta=\operatorname{rowBudget}(D,\ell)\log\ell$.

For $Z=(D.goodLift(\vartheta,j)).range$, the source applies `D.range_goodLift_le`, `RowVolume.lean:72-82`. Let $y$ be a good eigenform on $W_j$ with system $q$, let $c$ be a good label family, and assume its adjoint lift lies in the $c$-projection range.

* If $y=0$, its lift is zero and belongs to every span.
* If $y\ne0$, transfer nonoccurrence from $W_j$ to $W_m$ using `D.goodForms_inf_eigenPart_eq_bot`, `GoodFormTransfer.lean:100-110`, with `D.hasRigidLabels_spaceW j` and the maximal index supplied by `D.hasRigidLabels_spaceW` at $D.m$. Contrapositive transfer gives $q\in\mathcal E_D$. This is the exact reason the finite left family covers the required eigensystems.
* The generator is in $Z$ by its good-form witness. Aptness is `isApt_auxPair`, `HeckeStableSubspaces.lean:20-30`; projection containment is `D.range_tupleIdem_le`, `RowVolume.lean:60-65`; the lifting relation is `D.lifts_auxLift`, `CharacterLiftNorm.lean:134-143`.
* Use $R_{(j,q)}$ and $F_{(j,q)}$ from Part 5.2, with $V=D.auxPair(1,j)$.
* Since `Data.liftChar` at `IndexTypes.lean:217-218` is $D.\mu_0(j)*\vartheta.toAutChar$, simplification with `Data.auxPair` and `Data.twist_one_spec` proves the character identity.
* The Selmer witness is $S_{\kappa,j}$ evaluated on the left summand. Its modulus is exactly $M_\ell$.

This proves the spanning hypothesis. `A_{\kappa,j}` proves `hq`, so `denominatorLe_rowBudget` returns the first required denominator bound with $\gamma(\ell)$. Its output exponent is
$$
\exp\bigl(d(D.r\,\gamma(\ell))\bigr)
$$
after `Data.card_rowIndex` identifies the source rank.

### 5.7 The rank-one denominator

For the second channel, $Z$ is the complex span of `LValueData.trivialLift`. It is enough to put that generator in the spanning set.

* Span membership is `mem_span_singleton_self`; projection membership is `trivialLift_mem_range_tupleProj_rank_one`, `HeckeStableSubspaces.lean:40-54`.
* Aptness is again `isApt_rank_one`, and the range containment is reflexive because the group-algebra element is the same tuple idempotent.
* `LValueData.auxPair_lifts_trivialLift`, `CharacterLiftNorm.lean:169-181`, supplies the lift of the constant eigensystem one.
* Use $R'_{(p,j)}$ and $F'_{(p,j)}$ from Part 5.1, with $V$ the untwisted rank-one auxiliary pair.
* The character identity follows from the definition of `p.lValueData` and `Data.twist_one_spec`, exactly as simplified at lines 64-65.
* The Selmer witness is $S_{\kappa,j}$ evaluated on the right summand, again at the same $M_\ell$.

Together with $A_{\kappa,j}$, this gives the second `DenominatorLe` conclusion with the same $\gamma(\ell)$. Here `card Unit = 1`, so the determinant exponent is $\exp(d\gamma(\ell))$.

### 5.8 Coprimality, ratio height, and final assembly

Apply $A_{\kappa,1}$. Its first component is `IsAuxiliary`, and `coprime_q_of_isAuxiliary`, `ValueFamilies.lean:82-85`, gives coprimality of $\ell$ with the product of norms at the twist places. Since the first power has the same place set as $\theta_\kappa$, this is exactly the `IsFitFamily.coprime` field.

For each $j$, the structure permits an existential budget function, but no new choice is needed: use the single function $\gamma(\ell)=\operatorname{rowBudget}(D,\ell)\log\ell$ already fixed. (B) proves its uniform finite-prime sum bound, Parts 5.6 and 5.7 prove its two denominator fields. This completes `IsFitFamily.denominator_le` at lines 56-65.

Finally fix $j,p,s$ with $p.IsRamified$. `HeightLe.of_le` uses the exponents $e(\ell)$ from Part 1. (H) proves every finite-prime partial sum bound, and $R_{\kappa,j}$ proves
$$
\|\iota((p.ratio((\theta_\kappa).powTwist(j),s))^{-1})\|
\le\exp(e(\ell)).
$$
The resulting `HeightLe` witness is $1\ne0$, archimedean exponent zero, and $e$. This is the final term `.of_le s' ...` at line 65. No claim of unit modulus for an arbitrary complex number is made.

## 6. Computed real-number toy examples

These are formula toys with independently chosen small inputs. They are not admissible `Data`, not witnesses for the Galois or odd-class theorems, and not proofs of the global scale comparisons. They perform nonzero integer and real calculations rather than exploiting an empty index set or a zero normalizer.

### 6.1 Valuation and geometric toys

Take $T=\{2,3,5\}$ and $a=60$. The exact valuation sum is
$$
V_T(60)=2\log2+\log3+\log5=\log60=4.0943445622221.
$$
The corresponding geometric sum is
$$
G_T=\frac14\log2+\frac18\log3+\frac1{32}\log5
=0.36090826598706566<2.
$$
Thus both finite estimates are nonvacuously exercised.

### 6.2 A full local budget toy

Take $\ell=2$ and the independent toy parameters
$$
D.h_2=D.f=D.m=D.k=D.b_1=1,
\qquad D.gProd=\mathsf M_D=X_D=2.
$$
With natural-number truncated subtraction, the product interval is $0<q\le31$, so $\Pi_D=31!$ and $\Lambda_D=2!\,31!$. Now
$$
v_2(31!)=15+7+3+1=26,
\qquad v_2(\Lambda_D)=1+26=27.
$$
Consequently
$$
\operatorname{loss}(2)=10^6(1(v_2(2)+27))=28{,}000{,}000,
$$
$$
\operatorname{crudeUnit}(2)=1+\frac14=1.25,
$$
and
$$
\operatorname{rowBudget}(2)
=1^{27}(1.25+v_2(2))+4(28{,}000{,}000)
=112{,}000{,}002.25.
$$
Python computed
$$
\gamma(2)=112{,}000{,}002.25\log2
=77{,}632{,}485.78229503.
$$
For the one-prime toy set $T=\{2\}$, this is below the independent toy denominator cap $10^8$. With toy good-lift dimension $d=2$ and rank $r=1$, the good-lift output exponent is
$$
d(r\gamma(2))=155{,}264{,}971.56459007,
$$
while the rank-one line with $d=1$ has exponent $77{,}632{,}485.78229503$. This exhibits the `DenominatorLe` rank and dimension multiplication exactly.

The different ratio exponent is
$$
e(2)=9(1.25)\log2=7.797905781299384<8,
$$
where $8$ is again only a toy cap. The large denominator budget must not be reused as the ratio exponent.

The script `toy_fit.py` performed the integer valuations, natural-product construction, real computations, and all displayed assertions. Its output is `toy_fit.json`. The Lean toy `toy_ratio_budget` separately proves a finite ratio bound from $\log x<x-1$, without native numerical evaluation.

## 7. What fails when a hypothesis is removed

1. **Finite occurring eigensystems and nonzero transfer.** Without `finite_eigenPart`, the left index need not be finite and the common twisting theorem cannot be applied as stated. Without `goodForms_inf_eigenPart_eq_bot` and label rigidity, a nonzero good form on $W_j$ need not give a member of the chosen $W_m$ family, so the good-lift spanning proof has a gap. The $y=0$ branch is also necessary: nonoccurrence transfer for the nonzero form does not construct a nonzero eigenspace from zero.
2. **Rank-one weights.** Without $p.c_\sigma\le D.w_j(\sigma)$ and $D.w_j(\sigma)+D.r\le p.c_\sigma+D.t$, the weight-window estimate need not hold. Without the large-weight inequality $2D.h_2^2+D.t<D.w_j(\sigma)$, the shifted jump can enter the low-jump multiset and its count can fail the required bound. Without `cmSign_star`, the two negative counts cannot be bounded by one.
3. **One common twist.** Choosing twists separately for the left and right rows, or separately for each $j$, destroys the common `IsFitFamily` witness. Every $A_{\kappa,j}$, $S_{\kappa,j}$, and $R_{\kappa,j}$ must come from the same $H_\kappa(j)$.
4. **Untwisted rows and character compatibility.** If `HasRow` is asserted for the twisted rather than untwisted auxiliary pair, or if the two character identities are omitted, the spanning hypothesis of `denominatorLe_rowBudget` does not match. Twisting $R_i$ itself instead of applying $\vartheta.invAvatar$ in `SelmerLengthLe` is also a different statement.
5. **The exact modulus successor.** Replacing $M_\ell$ by the floor without its successor, or using different moduli in the two denominator calls, leaves the Selmer output and denominator input unmatched. This is not a cosmetic off-by-one issue.
6. **The cyclotomic embedding and odd-class input.** Without `D.algebraMap_mem_cycloField`, the stated `exists_length_shaOdd_le` cannot be instantiated. Without its universal odd-class length assertion, the deep Ribet denominator argument loses its Selmer input. Without $X_D\ne0$ and its uniform class-number bound, the present finite-prime estimate for $V_T(X_D)$ is not obtained.
7. **Primality and finiteness of $T$.** The proof of (V) uses `Nat.factorization_def` specifically at primes, so removing `hT` invalidates that equality step. The proofs of (V) and (G) enlarge finite sets and omit nonnegative terms from finite partial sums; an unrestricted infinite sum requires separate summability and limit arguments not present here.
8. **The product truncation.** Replacing natural truncated subtraction by integer subtraction changes the product itself when $D.b_1<30D.h_2^3$. This is not just a different proof: the first version of the numerical toy accidentally included a zero factor and failed for exactly this reason.
9. **The scale hierarchy.** Without `D.scale`, the two bounds by $D.B_0/2$ and the ratio bound by $D.x^{999}$ cannot be inferred. The finite formulas (E), (C), and (L) remain, but the final global budgets may fail for small or unrelated parameters. The toy caps illustrate only arithmetic, not this scale step.
10. **Output normalization.** Removing the explicit rank match changes `DenominatorLe`: good-lift bounds carry $D.r$, whereas rank-one bounds carry one. Removing the normalizer $H=1$ from `HeightLe.of_le` would require a different height witness and a separate product-formula or archimedean estimate. Neither an arbitrary nonzero sequential `one_square` scalar nor unit modulus for $\mathbb C^\times$ is a hidden substitute here.

## 8. Remaining deep inputs, exactly named

The local assembly is complete at the following declared dependency level. These are precise Lean declarations, not vague appeals to standard theory.

1. **Representation rows.** `exists_row_for_all_twists`, `src/New/Selmer/RowsExist.lean:29-55`, supplies the rank-one `HasRow`; `exists_hasRow_auxPair`, lines 61-89, supplies each good-eigensystem `HasRow`. Their exact required inputs and outputs are instantiated in Parts 5.1 and 5.2. This report does not reprove the labelled-column, characteristic-polynomial derivative, or Galois-trace calculations inside them.
2. **Common anticyclotomic twisting.** `exists_mFoldTwist_selmerLengthLe`, `src/New/Selmer/TwistForRows.lean:14-59`, supplies the common auxiliary twist, all row Selmer bounds, and all inverse-ratio bounds. Its exact family and output quantifiers appear in Part 5.3. Its proof, including its call to `exists_anticyclotomic_twist` at lines 24-27 and the later Selmer-module transition, remains a named input to this report.
3. **Ribet denominator bound.** `denominatorLe_rowBudget`, `src/New/Selmer/DenominatorBound.lean:47-166`, converts the displayed spanning hypothesis and auxiliary twist into `DenominatorLe(rowBudget * log)`. Its internal Ribet and crystalline-loss proof is not recounted as if it had been expanded here. The relevant deeper valuation declaration is `ribet_columns`, `src/New/Selmer/RibetElement.lean:122-223`; this report uses it only through `denominatorLe_rowBudget`.
4. **Odd-class bound.** `exists_length_shaOdd_le`, `src/Lib/Cyclotomic/OddSha/OddShaBound.lean:69-134`, supplies the common nonzero $X_D$, its explicit class-number bound, and the universal odd-Sha length estimate with the roots-of-unity and coefficient-ring hypotheses stated in Part 5.4. This report uses the upper bound in the finite-sum calculation and does not claim a new proof of the odd-class theorem.
5. **Crude number-field bound.** `classNumber_le`, `src/Lib/General/NumberTheory/ClassNumberBound.lean:10-24`, is the exact class-number estimate used before (C). Root-discriminant and degree identities are separately cited in Part 2, so no hidden class-field or unit-modulus assumption remains in that step.

No dependency on `Data.scaledInclusion`, the one-sided normalization `maT`, or the sequential scalar from `one_square` is introduced, because none occurs in this local proof.

## Verification and self-review status

The focused module-independent file `FitChecks.lean` compiles under installed Lean 4.33.1. Its initial version passed on the first run, logged in `FitChecks-attempt1.log`. After the full expansion (E) was added, two repair attempts failed and the finite-set-induction version passed on the third run, logged in `FitChecks-repair3.log`. The exact failures are retained in `FitChecks.log` and `FitChecks-repair2.log`. The final file checks (V), (G), (E), the class logarithm regrouping, the denominator rank-dimension arithmetic, and a nonnative finite ratio toy. This is not a compact Lean 4.35 replay and does not check any of the deep inputs in Part 8.

The compact project was not built. Its documented expected memory is 24 GB, while this VM reports about 15 GiB with no swap. All source inspection was against the fixed commit, and no compact or prior report file was edited.

One numerical toy attempt failed and is retained in `toy_fit-run.log`: integer subtraction incorrectly included zero in the product. The corrected natural-truncation run succeeded and is retained in `toy_fit-run2.log`. Together with the two failed expansion-check repairs, the conservative total is exactly three failed repair attempts. Details are in `attempts.md`.

On the eight-part exposition standard, this report is submitted for **EXPLAINED at the named deep-input level**, as read self-review only. It is not independent referee approval and not a kernel recheck of the compact project. The supplied starting ledger is 17 EXPLAINED, 21 CHECKED, and 7 INFERRED; this report does not itself increment that ledger or claim prior approval.
