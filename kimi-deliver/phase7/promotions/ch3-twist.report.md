# One anticyclotomic twist for all rows

**Phase 7 local self-review: EXPLAINED at the declared dependency level.** This explains `exists_mFoldTwist_selmerLengthLe` at `src/New/Selmer/TwistForRows.lean:14-59`, with `exists_anticyclotomic_twist` at `src/New/Selmer/TwistTheorem.lean:103-111` retained as one explicitly instantiated deep input. The source commit is `72fead102f663d5c7a407964a13dc0cf9d977207`. This is read self-review, not independent referee approval, not a compact Lean 4.35 replay, and not a change by itself to the central grade ledger.

## 1. Plain statement

One auxiliary twist can be chosen so that every permitted power has controlled ramification, short twisted Selmer modules, and small inverse Hecke-value ratios.

More precisely, let $D$ be admissible data, let $\ell$ be prime, and fix a finite collection of Galois representations $R_i$ that are rows of $D$. For every modulus exponent $M$, the theorem produces a single m-fold twist $\tau$. For every $n$ with $1\le n\le D.m$, and with $\vartheta_n=\tau.\mathrm{powTwist}(n)$, it proves three conclusions.

1. $\vartheta_n$ is auxiliary away from `badPlaces D ℓ`, and the sum of the local valuations of $\vartheta_n.\mathrm{invAvatar}-1$ is at most $c_\ell=\operatorname{crudeUnit}(\ell,D)$.
2. For each row $R_i$, there are an inertial element $\gamma_i$ and an integral $p$-adic scalar $y_i$ for which `SelmerLengthLe` holds modulo $\ell^M$, with normalized length at most $(10D.f\,\operatorname{card}(r_i)+1)c_\ell$.
3. For every ramified Hecke pair $p$ and sign $s$,
   $$\left\|\iota_\ell((p.\mathrm{ratio}(\vartheta_n,s))^{-1})\right\|
   \le \exp(9c_\ell\log\ell).$$

The same $\tau$ serves all powers, all rows, all ramified pairs, and all signs. The statement is `TwistForRows.lean:14-19`.

## 2. Objects, exact declarations, and local notation

### 2.1 Inputs and output

- `Data P`, at `src/New/Data/AdmissibleData.lean:22-45`, is the admissible-data record. The fields $D.m,D.r$ are introduced at line 25, $D.g$ at line 27, and $D.f$ is the number of infinite places at `AdmissibleData.lean:71-72`. The parameter $\ell$ carries `[ThePrime ℓ]`, defined at `src/Lib/General/Algebra/AdicRingHomExt.lean:74-75`. The explicit `ι : PadicIso ℓ` supplies $\iota_\ell:\mathbb C\simeq\overline{\mathbb Q}_\ell$, at `AdicRingHomExt.lean:81-84`.
- `I` is a finite block index, `r i` is a finite matrix index, and $R_i$ is the corresponding general-linear representation. These are the binders at `TwistForRows.lean:14-16`. The hypothesis `h`, at line 16, says that every $R_i$ has some $t,J$ for which `IsRow D t J (R i)` holds. `IsRow`, at `src/New/Selmer/AptTupleDefs.lean:47-59`, adds to a column the chosen-inertia determinant bounds, eventual spanning and scalar data, and scalar inertia. `M` is the exponent in the modulus $\ell^M$.
- `D.LiftIndex` is $[1,D.m]$, at `src/New/Seesaw/IndexTypes.lean:227-228`. Thus the variable called `n` in the conclusion is not an unrestricted natural number.
- `Data.TameChar`, at `IndexTypes.lean:184-192`, packages an automorphic character, its finite support $Q$, its weight-zero tame part $\psi$, the condition $\psi_w=1$ off $Q$, exclusion of $\bar Q$ from $Q$, and coprimality to $gN$. `Data.Twist`, at lines 197-203, adds $\psi_w\ne1$ on $Q$.
- `Data.MFoldTwist`, at `src/New/Exchange/LValueRatio.lean:25-28`, adds
  $$\psi_w^n\ne1\qquad(n\in D.\mathrm{LiftIndex},\ w\in Q).$$
  `Data.TameChar.pow`, at lines 20-23, raises `toAutChar` and $\psi$ to $n$ while retaining the same $Q$. `Data.MFoldTwist.powTwist`, at lines 38-40, turns the $n$-th power into a `Twist` using precisely this no-zero-powers field. These are different operations: `TameChar.pow` constructs the underlying tame character, `powTwist` retains the m-fold nonvanishing proof, and `invAvatar` is a separate Galois character.
- `Data.TameChar.invAvatar`, at `src/New/Selmer/LevelPlacesChosen.lean:57-60`, is the $\ell$-adic avatar of the inverse base change. `Data.Pair.ratio`, at `LValueRatio.lean:45-48`, is the twisted-to-untwisted ratio of Hecke $L$-values with the displayed Euler factors removed. `Data.Pair`, at `IndexTypes.lean:113-122`, contains $\nu,c,\psi,z$ and their weights and bounds. `Data.Pair.IsRamified`, at `src/New/Selmer/FitTwists.lean:239-241`, says that $\psi_w\ne1$ exactly at chosen places. The sign $s$ ranges over $\mathbb Z^\times$.

### 2.2 Ramification, valuations, and Selmer modules

- `badPlaces D ℓ`, at `src/New/Selmer/LevelPlacesChosen.lean:30-32`, is the finite set dividing $\ell(g_0g_1N)$. `placesDividing_union_subset_badPlaces`, at lines 34-36, proves that places above $\ell$ or $G$ lie in it. `D.IsChosen w`, at `IndexTypes.lean:39-41`, says that $w$ divides $\overline{\pi_G}$.
- `crudeUnit`, at `AptTupleDefs.lean:26-27`, is
  $$c_\ell=v_\ell(D.\mathrm{chosenGroupOrder})+(1/2)^\ell$$
  in `NNReal`. `chosenGroupOrder` is defined at `src/New/Data/ChosenPlaceLevels.lean:36`. The fractional term makes $c_\ell>0$.
- `ellVal`, at `src/Lib/ClassField/Places/SelmerDefs.lean:25-26`, is $-\log_\ell\|x\|$, with value $\top$ at zero. `ellVal_le_iff`, at `src/Lib/General/NumberTheory/Valuation.lean:26-27`, converts $\operatorname{ellVal}(x)\le c$ to $\ell^{-c_{\mathbb R}}\le\|x\|$. `CoeffRing.normLength`, at `Valuation.lean:52-55`, normalizes module length so that length one modulo $\ell$ has normalized value one; monotonicity is at line 65. Integral coefficient-ring elements have norm at most one by `CoeffRing.norm_le_one`, at `src/Lib/General/NumberTheory/StableLattice.lean:46`.
- `IsAuxiliary S Q`, at `src/New/Selmer/Corepresentable.lean:53-55`, says that each $v\in Q$ has prime norm, $v$ and $\bar v$ avoid $S$, and $\bar v$ avoids $Q$. `IsFromU1`, at `SelmerDefs.lean:54-60`, gives the anticyclotomic idele-character formula and local constancy. `IsAuxTwist S Q ψ c`, at `Corepresentable.lean:164-167`, combines these with tame generators $\sigma_v$ and $\sum_{v\in Q}\operatorname{ellVal}(\psi(\sigma_v)-1)\le c$. `IsNewPlaces`, used in the last conjunct, is at lines 140-143.
- `twistRep`, at `SelmerDefs.lean:62-65`, sends $g$ to $\psi(g)e(\rho(g))$. `selmerModule`, at lines 74-76, consists of locally constant cocycles unramified outside the given places and obeying the given relations. `crysRels`, at `src/New/Selmer/DeterminantBound.lean:37-43`, transports crystalline relations at places above $\ell$ to global relations. `mapRel`, at `src/Lib/General/Algebra/FittingDuality.lean:45-47`, base-changes such relations.
- `SelmerLengthLe`, at `AptTupleDefs.lean:29-38`, is eventual in `CoeffRing ℓ`. For each sufficiently large coefficient ring it requires a lattice $u$, a character $\psi'$ with the stated underlying avatar, an integral $y$ with $y-1$ a unit, scalar action at $\gamma$, trivial cyclotomic character at $\gamma$, and normalized length at most $(10D.f\,\operatorname{card}(r_i)+1)c_\ell$ for the twisted crystalline Selmer module intersected with $\ker(\operatorname{proj}\gamma)$.
- `IsBalanced`, at `Corepresentable.lean:222-238`, is the deep theorem's row input: local constancy modulo $\ell^M$, unramifiedness, full matrix span, scalar inertia with $y\pm1$ units, enough residue elements, crystalline coboundaries, and the local-length bound. In particular its fourth field supplies the $\gamma_i,y_i$ used to package `SelmerLengthLe`.

### 2.3 Chosen witnesses used in the proof

At `TwistForRows.lean:20-23`, the proof chooses the following objects in this order.

- `exists_chosen_notMem_placesDividing`, exactly at `src/New/Selmer/AptTuples.lean:33-36`, gives $w,i$ with $w$ chosen, $w\in\operatorname{placesAboveG}(D)\setminus\operatorname{placesDividing}(\ell)$, and $w.q=D.g_i$.
- For $k=(\langle p,hp\rangle,s)$, where $hp:p.\mathrm{IsRamified}$, `exists_isFamily` at `src/New/Selmer/ValueFamilies.lean:108-115` gives $\mu_k,V_k$ and proofs named `f₁`, `f₃`, `f` in the wrapper. Here the family parameter type is $T=\mathrm{Fin}\,2\times\mathbb Z^\times$. `IsFamily`, at `Corepresentable.lean:57-68`, includes continuity, finite integral interpolation, the insertion cost $8c$, and `val_empty_ne_zero`.
- A single coefficient ring $O$ is then chosen, together with $u_i,\gamma_i,\beta_i$. The proof terms `hu`, `hβ`, `hρ` respectively say that $u_i$ is a lattice in $R_i$, the determinant-augmented $\beta_i$ has normalized length at most $10D.f\,\operatorname{card}(r_i)c_\ell$, and $u_i$ is balanced with $L_i=\operatorname{crysRels}(u_i)$. These come from `IsRow.eventually_isBalanced`, exactly at `src/New/Selmer/RowBalanced.lean:120-129`.
- The deep theorem returns $Q,\psi$ and three output proofs called `a`, `j`, `c` at `TwistForRows.lean:24-27`: Hecke-family valuation bounds, auxiliary-twist bounds, and eventual Selmer-length bounds. A tame character $\tau$ is recovered at lines 28-31. Finally `N`, at lines 32-37, is the no-zero-powers proof used to construct the m-fold twist at line 38.

Throughout the proof below, set
$$S=(\operatorname{placesDividing}(D.E,\ell)\cup\operatorname{placesAboveG}(D)).toFinset,$$
$$\kappa=\{p:D.\mathrm{Pair}\mid p.\mathrm{IsRamified}\}\times\mathbb Z^\times,
\qquad B_i=10D.f\,\operatorname{card}(r_i)c_\ell,$$
where $B_i$ is viewed in `ENNReal`. These are only names for the exact terms inferred at `TwistForRows.lean:21-27`.

## 3. Role and downstream use

The row-balanced theorem controls one representation at a time, while the m-fold construction later needs one twist that works simultaneously for all irreducible row blocks and all Hecke ratios. This wrapper is the normalisation and compatibility step between those two formulations. It does not construct the global twisting theorem itself.

The direct consumer is verified locally: `FitTwistsExist.lean:35-37` applies `exists_mFoldTwist_selmerLengthLe` once for each `PrimePadicIso`, with `M` chosen from `rowBudget`. At `FitTwistsExist.lean:38-54`, finite-prime sums are formed separately for the row budget and for $\sum9c_\ell\log\ell$. At lines 55-65, the auxiliary and Selmer conclusions feed `denominatorLe_rowBudget`, while the inverse-ratio conclusion feeds `Data.IsFitFamily.height_le`. These downstream budget claims are not assumptions in the present proof.

Alpöge's file comments supply this role and motivation. `TwistForRows.lean:3,8-13` describes one anticyclotomic twist making all Selmer groups short while keeping Hecke ratios barely divisible by $\ell$. `TwistTheorem.lean:5-16` locates the deeper mechanism in tied conditions at new primes. `RowBalanced.lean:120-123` identifies the balanced bound as $10fn\,c_\ell$, and `ValueFamilies.lean:108-110` states precisely how a family valuation bound becomes a ratio bound. Those comments are credited here rather than presented as new motivation from the external outline.

## 4. Motivating idea before algebra

First put all rows over one coefficient ring and all ramified Hecke ratios into one finite family. The deep theorem then has exactly one balanced representation problem and one finite interpolation problem to solve. Its $8c+\eta$ loss has two different jobs: setting $c=\eta=c_\ell$ makes the Hecke loss $9c_\ell$ and makes the Selmer loss the final $+c_\ell$ after the balanced $10D.f\,\operatorname{card}(r_i)c_\ell$ term.

The returned abstract character $\psi^d$ is not yet in the required `TameChar` and `MFoldTwist` forms. One first identifies $\psi$ with an inverse avatar, then proves that no permitted local power is $1$. If such a power were $1$, the corresponding term in the auxiliary valuation sum would be $\operatorname{ellVal}(0)=\top$, contradicting finiteness of that sum.

For Selmer length, the deep theorem controls a module with base-changed original crystalline relations and an extra relation at $\gamma_i$. The target instead uses crystalline relations of the twisted representation and an intersection with $\ker(\operatorname{proj}\gamma_i)$. Anticyclotomy above $\ell$ identifies these relation conditions, so the target is a submodule of the deep module. Length therefore decreases; no new analytic Selmer estimate is manufactured in the wrapper.

Finally, `exists_isFamily` turns the valuation gain $9c_\ell$ into a lower bound on the norm of the Hecke ratio. Taking logarithms and negating converts this into an upper bound on the norm of its inverse.

## 5. Complete proof at the declared dependency level

### 5.1 A common chosen place and all finite Hecke families

Use `exists_chosen_notMem_placesDividing D ℓ` to obtain
$$D.\mathrm{IsChosen}(w),\qquad
w\in\operatorname{placesAboveG}(D)\setminus\operatorname{placesDividing}(D.E,\ell),
\qquad w.q=D.g_i.$$
The second conjunct gives both membership above $G$ and $w\nmid\ell$. Let $z=w.isPlaceOver\_placeOver.tameGenerator$, the chosen tame generator defined at `src/Lib/ClassField/Local/ArtinMapAtPlace.lean:247-249`.

For each $k=(\langle p,hp\rangle,s)\in\kappa$, instantiate
$$\texttt{exists\_isFamily}\;hw\;h\ell.2\;p\;s\;hp.$$
Its first output is `IsFamily (badPlaces D ℓ) (μ k) (V k)`, denoted `f₁ k`. Its second output, `f₃`, says that for every $t\in T$,
$$\operatorname{ellVal}((\mu_k(t,z)).1-1)
 \le\operatorname{ellVal}(w.q-1).$$
Its last output, `f`, says that for every `Twist` $\vartheta$ with auxiliary $Q$, every $q_0\in\mathrm{NNReal}$, and every inequality
$$\operatorname{ellVal}(V_k(Q,\vartheta.\mathrm{invAvatar}))
 \le q_0+\operatorname{ellVal}(V_k(\varnothing,1)),$$
one obtains
$$\operatorname{ellVal}(\iota_\ell(p.\mathrm{ratio}(\vartheta,s)))\le q_0.$$
The family index $\kappa$ is finite by `Data.finite_pair` at `LValueRatio.lean:13-18`, finiteness of the ramified subtype, and finiteness of $\mathbb Z^\times$. The parameter type $T$ is finite by construction. This is a common finite family indexed by every ramified pair and sign, not merely one family per value separately.

### 5.2 One common balanced coefficient ring

For each $i$, select the $t,J$ supplied by `h` and apply
$$\texttt{IsRow.eventually\_isBalanced}\;(h_i)\;hw\;h\ell\;M.$$
With $S$ as above, its exact eventual conclusion is the existence of $u_i,\gamma_i,\beta_i$ satisfying
$$\operatorname{IsLatticeIn}(R_i,u_i),$$
$$O.\mathrm{normLength}\left(\beta_i+\sum_{b:\mathrm{Bool}}
 \operatorname{addVal}\det(u_i(\operatorname{idOrConjInv}(b,z))-1)\right)\le B_i,$$
and
$$\operatorname{IsBalanced}(\ell,S,u_i,\operatorname{crysRels}(u_i),\gamma_i,\beta_i,M).$$
`eventually_all.2` intersects these finitely many eventual statements and `.exists` chooses one $O$ satisfying all of them. Directedness of `CoeffRing ℓ` and finiteness of `I` are essential. This proves `hu`, `hβ`, and `hρ` with a single $O$ before the deep theorem is called. No later step silently replaces these row-dependent $u_i$ by one global representation.

### 5.3 Exact instantiation of the deep theorem

The theorem boundary is `exists_anticyclotomic_twist`, `TwistTheorem.lean:103-111`, together with the section variables `hS` and `hz` at lines 19-22. In its full quantifier order, it takes finite $\kappa,T$ and the following data:
$$\begin{aligned}
& h\rho_i:\operatorname{IsBalanced}(\ell,S,\rho_i,L_i,\gamma_i,\beta_i,M),\\
& hf_k:\operatorname{IsFamily}(S_0,\mu_k,val_k),\\
& hB_i:B_i\ne\top,\\
& h\beta_i:O.\mathrm{normLength}\left(\beta_i+\sum_b
 \operatorname{addVal}\det(\rho_i(\operatorname{idOrConjInv}(b,z))-1)\right)\le B_i,\\
& hc_{k,t}:\operatorname{ellVal}((\mu_k(t,z)).1-1)\le c,\\
& h\eta:0<\eta.
\end{aligned}$$
It also takes $m$ after these hypotheses. For every $d\in[1,m]$, it then returns, in this conjunction order,
$$\forall k,\quad \operatorname{ellVal}(val_k(I,\psi^d))
 \le \operatorname{ellVal}(val_k(\varnothing,1))+8c+\eta,$$
$$\operatorname{IsAuxTwist}(S_0,I,\psi^d,\eta),$$
and
$$\forall i,\ \forall^\mathrm{ev}O'\ \exists hO:O\le O',\ \exists\psi',\
 (\forall g,(\psi'g).1=\psi^d(g))\ \wedge\ \operatorname{lengthBound}_i(d,O')\le B_i+\eta.$$
Here `lengthBound` is exactly the normalized `O'` length displayed at `TwistTheorem.lean:109-111`, with representation `twistRep (inclusion hO).1 ψ' (ρ i)`, places `unionWithConj S I`, relations `mapRel ... '' (L i ∪ {single (γ i) 1})`, and quotient `QuotSpan (ℓ^M)`. The witnesses $I,\psi$ are outside the quantifier over $d$ and hence common to all powers.

Instantiate it as follows.

| Deep parameter | Exact local value or proof |
|---|---|
| $E,I,n$ | $D.E$, the row-block index `I`, and `r` |
| $S_0,S$ | `badPlaces D ℓ` and the finite union $S$ from Part 2 |
| $z,M,O$ | the tame generator at $w$, the input `M`, and the common ring from Part 5.2 |
| $\rho_i,L_i,\gamma_i,\beta_i$ | $u_i$, `crysRels uᵢ`, and the selected $\gamma_i,\beta_i$ |
| $\kappa,T,\mu,val$ | ramified-pair signs $\kappa$, $\mathrm{Fin}\,2\times\mathbb Z^\times$, $\mu$, and $V$ |
| $B_i$ | $10D.f\,\operatorname{card}(r_i)c_\ell$ in `ENNReal` |
| $c,\eta,m$ | $c_\ell,c_\ell,D.m$ |

The two section hypotheses are exactly discharged as follows.

1. **Bad-place inclusion.** $S\subseteq S_0$ follows from `placesDividing_union_subset_badPlaces D ℓ`, which is the proof term `(by simp; grind)` at `TwistForRows.lean:24`.
2. **Inertial base point.** Since $w$ is above $G$, it lies in $S_0$; since $w\nmid\ell$, it lies in $S_0\setminus\operatorname{placesDividing}(\ell)$. The canonical place over $w$ and `tameGenerator.2` exhibit $z$ in inertia there, giving the membership witness at lines 24-25.

The remaining arguments match in order:

- `hρ` is the common balanced family from Part 5.2.
- `f₁` is exactly the `IsFamily` family from Part 5.1.
- $B_i\ne\top$ follows because it is a finite product of natural-number casts and the finite `NNReal` value $c_\ell$, proved by `(by finiteness)` at line 26.
- `hβ` is literally the determinant-augmented normalized-length bound in `IsRow.eventually_isBalanced`; no additional determinant estimate is inserted at this boundary.
- For `hc`, first apply `f₃`, rewrite $w.q=D.g_i$, and then use `ellVal_le_crudeUnit`, `AptTuples.lean:22-26`, at exponent $d=1$. The interval condition is $1\in[1,D.rD.t]$, with the lower-endpoint fact $1\le1$ proved by `.refl` and $1\le D.rD.t$ supplied by `D.nat_le_of_hasLogBound`. Rewriting `pow_one` yields
  $$\operatorname{ellVal}(D.g_i-1)\le c_\ell.$$
  This is the entire `grw` calculation at `TwistForRows.lean:26-27`.
- $0<c_\ell$ follows from `crudeUnit`: the `NNReal` term $(1/2)^\ell$ is strictly positive, even if the valuation term is zero.

The output names therefore have the following exact meanings for $n\in[1,D.m]$:
$$\begin{aligned}
a_{n,k}:&\quad \operatorname{ellVal}(V_k(Q,\psi^n))
 \le \operatorname{ellVal}(V_k(\varnothing,1))+9c_\ell,\\
j_n:&\quad \operatorname{IsAuxTwist}(S_0,Q,\psi^n,c_\ell),\\
c_{n,i}:&\quad \forall^\mathrm{ev}O'\ \exists hO,\psi',\quad
 \text{the displayed power compatibility and }
 \operatorname{lengthBound}_i(n,O')\le B_i+c_\ell.
\end{aligned}$$
The first line uses $8c_\ell+c_\ell=9c_\ell$. The eventual witnesses in the third line are allowed to depend on $n,i,O'$; the theorem does not claim a single eventual ring witness for all $n,i$.

### 5.4 From abstract powers to a tame character, then to an m-fold twist

At $n=1$, `j₁` supplies auxiliary $Q$ and `IsFromU1` for $\psi^1=\psi$. Apply `exists_tameChar_invAvatar_eq`, `ValueFamilies.lean:97-106`, which takes exactly those two inputs and returns $\tau:D.\mathrm{TameChar}$ with
$$\tau.Q=Q,\qquad \psi=\tau.\mathrm{invAvatar}.$$
This is the `obtain ⟨τ, rfl, rfl⟩` step at lines 28-29.

For every $n$, normalize
$$\tau.\mathrm{invAvatar}^{\,n}=(\tau.\mathrm{pow}\ n).\mathrm{invAvatar}.$$
To check it pointwise, use surjectivity of `artinMap` and `invAvatar_eq_of_artinMap_eq`, `ValueFamilies.lean:92-95`. If $g=\operatorname{artinMap}(x)$, the avatar on either side is computed from the same finite part of `toAutChar.baseChange` at $x$. `Data.TameChar.pow` raises that automorphic character to $n$, and multiplicativity plus the inverse in the avatar formula give the displayed equality. This is the `simp_rw` proof at lines 30-31. After this rewrite, `a`, `j`, and `c` concern $(\tau.\mathrm{pow}\ n).\mathrm{invAvatar}$, not an unrelated power of an avatar left unnormalized.

#### No permitted local power is one

Fix $n\in[1,D.m]$, $w\in\tau.Q$, and suppose $e:\tau.\psi_w^n=1$. Let $k=\langle w,hw\rangle$ as an element of $\tau.Q$. The last component of `j n hn` provides $\sigma$, `IsNewPlaces`, and
$$H:\sum_{v:\tau.Q}\operatorname{ellVal}
 ((\tau.\mathrm{pow}\ n).\mathrm{invAvatar}(\sigma_v)-1)\le c_\ell.$$
For this fixed $k$, `IsNewPlaces` gives a closure place $B$ over $w$ and an identification $b.tameGenerator=\sigma_k$.

Use `IsPlaceOver.exists_localArtin_eq`, `ArtinMapAtPlace.lean:144-159`, at the inverse tame generator and exponent zero. It supplies a local unit $x$, with unit valuation `hx`, whose local Artin symbol represents the inverse tame generator. `IsPlaceOver.artinAt_eq_of_localArtin_eq`, at lines 161-170, and `artinMap_locIdele` identify its global Artin image. Consequently `invAvatar_eq_of_artinMap_eq` evaluates the inverse avatar through `(τ.pow n).toAutChar.baseChange.finPart (locIdele w x)` and its inverse.

That finite part is $1$ for the following exact reason. The assumed equality $e$ makes the powered tame part at $w$ trivial. The `star_notMem` field $\tau.Q$ makes the original tame part at $\bar w$ trivial, and hence its $n$-th power is also trivial. `AutChar.HasWeight.charUnramifiedAt`, at `src/Lib/ClassField/HeckeL/AutCharLFunction.lean:71-74`, therefore applies to the powered character at $w$; its two tame-part inputs are precisely `e` and `(τ.pow n).5 _ (τ.6 w c)` in the source. Applying the resulting `CharUnramifiedAt` property to $x$ and `hx` makes the local Hecke value $1$. The avatar at the inverse tame generator is thus $1$, and so is the avatar at the tame generator itself.

Under the false power hypothesis, the $k$-th summand is therefore
$$\operatorname{ellVal}(1-1)=\operatorname{ellVal}(0)=\top,$$
by the zero branch of `ellVal`. On the other hand, nonnegativity and `single_le_sum`, followed by $H$, give this summand at most $c_\ell<\top$. Contradiction. This proves
$$N:\forall n\in[1,D.m],\ \forall w\in\tau.Q,\quad \tau.\psi_w^n\ne1.$$
No complex unit-modulus assertion or inverse of a possibly zero ratio is used here.

Now `⟨τ, by simpa using N 1 ...⟩` is the underlying `Twist`, and `⟨thatTwist,N⟩` is a `Data.MFoldTwist`. The first field is not inferred from the later `MFoldTwist` construction: it is proved by the $n=1$ case of the same $N$. `powTwist` subsequently uses $N$ at each permitted $n$.

### 5.5 The auxiliary conclusion for every power

After the avatar-power rewrite, `j n hn` is already the desired `IsAuxTwist` statement for the underlying tame power. Its three fields are named `s₁`, `s₂`, and the unnamed third field at line 39:

- `s₁` is `IsAuxiliary (badPlaces D ℓ) τ.Q`;
- `s₂` is `IsFromU1 (placesDividing D.E ℓ) τ.Q ((τ.pow n).invAvatar)`;
- the third field is the tame-generator valuation sum bound.

Since `TameChar.pow` preserves $Q$ and `powTwist` preserves the underlying tame character, `s` proves the first conclusion for $\vartheta_n$. The fields `s₁,s₂` are also used below, rather than recreated from the deep theorem.

### 5.6 Selmer witnesses and the exact module transition

Fix $i$. The fourth field of `hρ i`, namely `IsBalanced.scalar_inertia` at `Corepresentable.lean:231-232`, supplies $\gamma_i\in\operatorname{inertiaAbove}(S\setminus\operatorname{placesDividing}(\ell))$ and $y_i:O$ satisfying
$$u_i((\operatorname{conjGal}\gamma_i)^{-1})=y_i\mathbf1,
\qquad u_i(\gamma_i)=y_i\mathbf1,$$
with both $y_i+1$ and $y_i-1$ units. The output uses $y_i$ regarded as an element of `intQpBar ℓ`; integrality follows from `CoeffRing.norm_le_one y_i`. This is the witness `⟨_, norm_le_one y⟩` at line 41.

Apply `c n hn i`. For every sufficiently large $O'$, it gives $hO:O\le O'$, $\psi'$, the underlying character equality `k`, and the normalized bound `s₇`. Put
$$e=(\operatorname{inclusion}hO).1:O\to O',\qquad u_i'=e.\mathrm{mapMatrix}\circ u_i.$$
The lattice proof `hu i` transports to $u_i'$ because the inclusion preserves the underlying elements of $\overline{\mathbb Q}_\ell$. The character `k` identifies $\psi'$ pointwise with $(\tau.\mathrm{pow}\ n).\mathrm{invAvatar}$.

There are four non-length conditions in `SelmerLengthLe`.

1. **Scalar at $\gamma_i$.** The membership of $\gamma_i$ and auxiliary disjointness imply that $\gamma_i$ lies in inertia above the complement of $Q\cup\bar Q$. Indeed, its supporting place is in $S$, whereas every place of $Q$ or $\bar Q$ is excluded from $S$ by `s₁`. Therefore `s₂.eq_one_of_mem_inertiaAbove`, at `src/Lib/ClassField/Places/Conjugation.lean:88-95`, gives avatar value $1$ at $\gamma_i$, and `k` gives $\psi'(\gamma_i)=1$. Combining this with $u_i(\gamma_i)=y_i\mathbf1$ yields
   $$\operatorname{twistRep}(e,\psi',u_i)(\gamma_i)=e(y_i)\mathbf1.$$
   This is the simplification using `twistRep`, `map_smul'`, `e'`, and `s₂` at lines 45-47.
2. **Unit $y_i-1$.** `hs.map e` proves $\operatorname{IsUnit}(e(y_i-1))$, hence $\operatorname{IsUnit}(e(y_i)-1)$.
3. **Trivial cyclotomic character.** The off-$\ell$ part of the inertial membership and `cycChar_eq_one_of_mem_inertiaAbove`, at `Conjugation.lean:65-68`, give $\operatorname{cycChar}(\gamma_i)=1$.
4. **Correct twisted representation and lattice.** By definition of `twistRep`, base-changing $u_i$ to $u_i'$ and then using the identity on $O'$ is the same representation as the deep theorem's `twistRep e ψ' u_i`.

#### The length comparison

Let $\mathscr D$ be the deep theorem's module over $O'$:
$$\operatorname{selmerModule}\left(\rho',
 \operatorname{unionWithConj}(S,Q),
 \operatorname{mapRel}(e)''\bigl(\operatorname{crysRels}(u_i)\cup
 \{\operatorname{single}(\gamma_i,1)\}\bigr),
 \operatorname{QuotSpan}(\ell^M)\right),$$
where $\rho'=\operatorname{twistRep}(e,\psi',u_i)$. Let $\mathscr C$ be the target module in `SelmerLengthLe`:
$$\operatorname{selmerModule}\left(\rho',
 S\cup\operatorname{conjClosure}(Q),\operatorname{crysRels}(\rho'),
 \operatorname{QuotSpan}(\ell^M)\right)
 \cap\ker(\operatorname{proj}\gamma_i).$$
The source proves $\mathscr C\subseteq\mathscr D$ at lines 49-59, not just an abstract isomorphism. Take $x\in\mathscr C$.

- Its local constancy is unchanged. Its cocycle and unramified relations map to those of $\mathscr D$ after unfolding `unionWithConj`, which is exactly $S\cup(Q\cup\bar Q)$ at `Corepresentable.lean:205-206`.
- The extra relation $\operatorname{mapRel}(e)(\operatorname{single}(\gamma_i,1))$ evaluates to $x(\gamma_i)$. This is zero because $x\in\ker(\operatorname{proj}\gamma_i)$; the final `simpa [mapRel]` at line 59 is this calculation.
- It remains to show that every relation obtained by base-changing an original crystalline relation is already obeyed by $x$. Expand `crysRels u_i`: a relation comes from some $v\mid\ell$ and some $f\in\operatorname{relationsOn}(ZfAt(v,u_i))$, transported by `Finsupp.mapDomain`. Use the same $v$ and base-change $f$ by `mapRel e`. The identity `mapDomain_mapRange` shows that this witness maps to the required global relation.

  To prove that `mapRel e f` lies in `relationsOn (ZfAt (v,ρ'))`, take any crystalline cocycle $z$ for the twisted local representation. For each coordinate and every dual functional $l$, compose $z$ with the scalar-restricted `l.compLeft`. `crysCocycles.map`, at `src/Lib/PadicHodge/Crystalline/Jumps.lean:38-45`, produces a crystalline cocycle for the original local representation. The equivariance hypothesis required by that lemma reduces to $\psi'(g)=1$ on the decomposition group above $v$. Here `s₂.eq_one_of_mem_decompGroup`, at `Conjugation.lean:79-86`, applies because $v\in\operatorname{placesDividing}(\ell)$, and `k` converts the avatar statement to $\psi'$.

  Concretely, if $f_g$ are the matrices in the finite support of $f$, the required evaluation is
  $$\operatorname{relEval}(\operatorname{mapRel}(e)f,z)_i
   =\left(\sum_g e(f_g)\,z(g)\right)_i.$$
  Apply the original relation hypothesis `hf` to this transformed crystalline cocycle. Expanding `mapRel`, `Finsupp.linearCombination`, `sum_mapRange_index`, `twistRep`, `mulVec`, and `dotProduct`, with `smul_toAlgebra` and the O-algebra structure induced by $e$, identifies $l$ of the left side with the original relation evaluation on $l\circ z$, and hence with zero. Since every $l$ kills the required vector, `Module.forall_dual_apply_eq_zero_iff` gives zero. The two typeclass facts at lines 50-51, faithful scalar restriction for the inclusion and finiteness over $\mathbb Z_\ell$, support this base-change and dual calculation. Thus $x$ obeys every base-changed crystalline relation.

This exhausts the three alternatives in the source's `rintro` at line 52: original cocycle or unramified relations, base-changed crystalline relations, and the extra $\gamma_i$ relation. Therefore $\mathscr C\subseteq\mathscr D$.

Apply `length_mono`, `FittingDuality.lean:109`, then `CoeffRing.normLength_mono`, and finally `s₇`:
$$\begin{aligned}
O'.\mathrm{normLength}(\operatorname{length}_{O'}\mathscr C)
&\le O'.\mathrm{normLength}(\operatorname{length}_{O'}\mathscr D)\\
&\le B_i+c_\ell\\
&=10D.f\,\operatorname{card}(r_i)c_\ell+c_\ell\\
&=(10D.f\,\operatorname{card}(r_i)+1)c_\ell.
\end{aligned}$$
The intersection with $\ker(\operatorname{proj}\gamma_i)$ can only decrease length, and the crystalline-relation equivalence above is what makes this comparison legitimate. This completes `SelmerLengthLe` for $\vartheta_n,R_i$.

### 5.7 Inverse Hecke ratios and the exact logarithmic calculation

Fix $p,s,hp$. For $k=(\langle p,hp\rangle,s)$, `a n hn k` and $8c_\ell+c_\ell=9c_\ell$ give
$$\operatorname{ellVal}(V_k(Q,(\tau.\mathrm{pow}\ n).\mathrm{invAvatar}))
 \le\operatorname{ellVal}(V_k(\varnothing,1))+9c_\ell.$$
Commutativity of addition puts this in the order required by the last output of `exists_isFamily`. Apply `f k` to the `Twist` built from `TameChar.pow` and `N`, with auxiliary proof `s₁`; the result is
$$\operatorname{ellVal}(\iota_\ell(p.\mathrm{ratio}(\vartheta_n,s)))\le9c_\ell.$$
The underlying tame character of $\vartheta_n=\tau.\mathrm{powTwist}(n)$ is definitionally the one used by `f`.

Write $X=\iota_\ell(p.\mathrm{ratio}(\vartheta_n,s))$. The ring equivalence maps inverses to inverses, so the norm in the target is $\|X^{-1}\|$. By `ellVal_le_iff`,
$$\ell^{-(9c_\ell)_{\mathbb R}}\le\|X\|.$$
The left side is strictly positive, so this also rules out the problematic zero-norm case without an extra nonvanishing axiom. `Real.le_log_of_rpow_le` gives
$$-(9c_\ell)_{\mathbb R}\log\ell\le\log\|X\|.$$
Negate, and use $\log\|X^{-1}\|=-\log\|X\|$:
$$\log\|X^{-1}\|\le(9c_\ell)_{\mathbb R}\log\ell.$$
`Real.le_exp_of_log_le` now yields
$$\|\iota_\ell((p.\mathrm{ratio}(\vartheta_n,s))^{-1})\|
 \le\exp((9c_\ell)_{\mathbb R}\log\ell)
 =\exp(9c_\ell\log\ell),$$
with the last equality merely coercion normalisation between `NNReal.toReal` and `Real`. This is exactly the `le_exp_of_log_le`, `neg_le_neg`, and `le_log_of_rpow_le` calculation at `TwistForRows.lean:41-43`. The argument derives a lower norm bound rather than dividing by an assumed nonzero Hecke value.

The three conclusions at lines 38-43, together with the module conversion at lines 44-59, prove `exists_mFoldTwist_selmerLengthLe` at the stated boundary.

## 6. Computed real-number toy

**Toy only.** Set $\ell=2$ and suppose the toy value of `crudeUnit` is $c=5/4$. This is compatible with the shape $1+2^{-2}$, but it is not asserted to come from an admissible $D$. Set $D.f=3$ and matrix rank $r_i=2$ in the numerical formulas only.

The balanced base bound and final Selmer bound are
$$B_i=10\cdot3\cdot2\cdot{5\over4}=75,$$
$$B_i+c=(10\cdot3\cdot2+1){5\over4}
 =61\cdot{5\over4}={305\over4}=76.25.$$
The Hecke loss is
$$8c+\eta=8\cdot{5\over4}+{5\over4}
 ={45\over4}=11.25,$$
not $8c$ alone and not $10c$. If the toy norm lower bound is $2^{-45/4}$, Python computes
$$2^{-45/4}\approx0.0004105939527606028,$$
and the inverse-ratio conclusion has bound
$$\exp\!\left({45\over4}\log2\right)=2^{45/4}
 \approx2435.496171525573.$$
The direct `math.exp` evaluation differs from direct `2**11.25` only in the last few floating-point digits, so all decimals here are approximations.

The exact rational calculations and the abstract inverse conversion were checked by `TwistToyChecks.lean` under installed Lean 4.33.1. `twist_toy.py` performed the numerical evaluations and wrote `twist_toy.json`. This example checks the meanings of $B_i+c$ and $8c+\eta$; it does not exhibit $D$, a Galois row, a twist, a nonzero Hecke ratio, or any Selmer group, and it is not a nonvacuity proof.

## 7. What fails when a hypothesis is removed

- **Remove the row hypothesis `h`.** There is no eventual `IsBalanced` family, no determinant-augmented bound `hβ`, and no scalar-inertia data for `SelmerLengthLe`. The deep theorem cannot be instantiated.
- **Remove finiteness of `I`, or the finite matrix types.** One cannot intersect the per-row eventual statements to obtain the common $O$ in Part 5.2, and the deep theorem's finite index and length bounds are not available.
- **Choose a separate $O_i$ for every row.** `exists_anticyclotomic_twist` has one coefficient-ring parameter `{O : CoeffRing ℓ}` outside its row quantifier. Merely having eventually balanced rows separately does not match that quantifier order.
- **Remove the common chosen place $w$ off $\ell$.** The inertial section hypothesis `hz`, the local base-point bound `f₃`, and the comparison with $D.g_i-1$ lose their common witness. Above $\ell$, the tame-local-Artin step cannot be substituted unchanged.
- **Remove `D.nat_le_of_hasLogBound`.** The exponent-one use of `ellVal_le_crudeUnit` requires $1\le D.rD.t$. Without it, the identification $c=c_\ell$ is unjustified, so both the $9c_\ell$ Hecke bound and the final Selmer constant fail.
- **Set $\eta=0$ hypothetically.** The deep theorem explicitly requires $0<\eta$. The present choice is safe because $(1/2)^\ell>0$. Finiteness of the auxiliary sum alone would still contradict a top summand, but that would not repair the missing deep-theorem positivity hypothesis.
- **Discard `val_empty_ne_zero` from `IsFamily`.** The empty-family valuation may become $\top$, so the deep finite-budget preparation and the baseline comparison used by `f` lose content. A nonzero baseline is supplied by the actual `exists_isFamily` conclusion; it is not inferred later.
- **Remove `p.IsRamified`.** The family `exists_isFamily hw hℓ.2 p s hp` is not available. There is then no derived valuation bound for that Hecke ratio.
- **Drop auxiliary disjointness or `IsFromU1`.** The character need not be trivial on inertia outside $Q\cup\bar Q$ or on decomposition groups above $\ell$. Both the scalar-at-$\gamma_i$ calculation and the twisted crystalline-relation inclusion fail.
- **Delete the no-zero-powers proof $N$.** `TameChar.pow` still exists, but one cannot supply `Twist.psi_ne_one`, `MFoldTwist.pow_ne_one`, or `MFoldTwist.powTwist`. Multiplying the statement to all integers would also invalidate the exact `LiftIndex` restriction.
- **Keep only an abstract Selmer bound without base-changed crystalline relations.** There is no reason for it to bound the module using `crysRels` of the twisted representation. The local decomposition-group and dual-functional calculation in Part 5.6 is essential; a generic monotonicity citation would omit the actual inclusion.
- **Remove scalar inertia or $\operatorname{IsUnit}(y_i-1)$.** The module-length inequality could survive, but the existential package `SelmerLengthLe` would still fail.
- **Remove the coefficient-ring eventual quantifier or inclusion $hO$.** One cannot identify `twistRep e ψ' u_i` with the required identity-base-changed representation, transport $y_i-1$ as a unit, or apply `mapRel` compatibility.
- **Try to infer the inverse bound without the `ellVal` estimate.** There is no positive lower bound for $\|X\|$, and logarithmic inversion cannot be applied to produce the stated exponential estimate. The proof does not assume a separate nonzero Hecke ratio to hide this issue.

No step uses a nonzero sequential `one_square` scalar or a unit-modulus assertion for arbitrary elements of $\mathbb C^\times$.

## 8. Remaining deep inputs and verification limits

The local wrapper is completely expanded above relative to explicitly named earlier Lean declarations. One deep theorem remains deliberately unexpanded: `exists_anticyclotomic_twist`, `TwistTheorem.lean:103-111`, whose proof occupies lines 112-195. Part 5.3 states every input and output in order and performs the exact instantiation; it does not replace that theorem by the phrase "standard twisting theory" or by outline v1.5.15.

For a subsequent phase that lowers the dependency boundary, the immediate exact proof components inside that theorem are:

- `exists_isPencil`, `TwistTheorem.lean:31-36`, with balanced representations `hρ`, the section hypotheses `hS,hz`, a neighborhood `W` of $z$, and $a\mid\ell^M$; its conclusion supplies a uniform $J_0$ and, for every $N$, a pencil $P_0,J,x$ with $\#J\le J_0$ and tied Selmer lengths at most $\beta_i$.
- `exists_roots_of_unity_ellVal_le`, `src/New/Selmer/RootsOfUnityPoints.lean:72-77`, requiring $\delta>0$ and returning, eventually in $N$ and $O$, roots of unity whose polynomial valuations satisfy the displayed $\delta+B_k$ and $\delta$ bounds.
- `IsPencil.length_le_of_drop_ties`, `src/New/Selmer/TiltingLemma.lean:50-59`, with the displayed congruence hypotheses $k+M+M\le N$, local root-of-unity condition, Frobenius matching, and determinant-sum error.
- `exists_sharp_fitting_poly`, `src/New/Selmer/LinePointPowers.lean:64-70`, with local constancy modulo $\ell^M$ and exact sharpness at $y_0$, followed by the universal base-change length inequality.

These are components of the named deep proof, not extra axioms introduced by this report. Proving them, and the preceding row-balanced and value-family constructions from more basic inputs, is outside this entry's declared boundary. In particular, the wrapper uses `IsRow.eventually_isBalanced`, `RowBalanced.lean:124-129`, and `exists_isFamily`, `ValueFamilies.lean:111-115`, as named earlier proved results with their assumptions and outputs displayed in Parts 5.1 and 5.2; it does not claim to re-prove those files.

The accepted Step 2 context and outline v1.5.15 were read. The outline's ell-power, Chebotarev, Stickelberger, and Gauss-norm discussion is motivation only. Its conditional one-value Fourier-inversion observation is not the simultaneous family bound used here. No external outline statement is substituted for a compact declaration.

Validation is deliberately limited. `lean --version` reports installed Lean 4.33.1. `TwistToyChecks.lean` passed as a module-independent check, after one retained failed draft whose exact diagnostic is in `TwistToyChecks-attempt1.log`; the passing log is `TwistToyChecks-attempt2.log`. `twist_toy.py` exited zero. The compact project was not built, because this task forbids the global replay and its documented expected memory is 24 GB, compared with about 15 GiB here. There is no `sorry`, `admit`, `native_decide`, custom axiom, source placeholder, compact-source edit, Prove2Me write, or authentication import in this work. This is an eight-part local explanation and read self-review, not independent referee approval.
