# ch3-low-jumps: exact local explanation

## Review status

This is an eight-part self-review at the dependency level stated in Part 8. It is not independent referee approval and not a replay of the compact project. Source locations refer to `.scratch/grh-lean/grh-compact` at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The compact source was not edited.

## 1. Statement in plain words

The proof bounds how many crystalline classes can fail the required cup-product orthogonality when only a few Hodge-Tate weights lie near zero.

More precisely, `Lift.KummerChart.few_low_jumps` has two conclusions. Under the window alternative in `ExponentTheorems.lean:73-74`, all crystalline cocycles are already cup-orthogonal. Independently, if every embedding has at most $m$ jumps in $[-\eta,\eta]$, then

$$
\ell_O\!\left(Z_f(L)/(Z_f(L)\cap L^{\perp})\right)
\le N_0\,\ell_O(O/pO),
\qquad
N_0=11k.f\bigl(m(a+1)+(\operatorname{finrank}_O L)(W+1)\bigr).
$$

Here $Z_f(L)$ is `crysCocycles L.ρ`, $L^{\perp}$ is `cupOrthogonal (InClass ⊤ ⊥ U) L`, and this relative length is the length of the defect, not the length of all crystalline cohomology. The local engine produces one $\mathbb Z_p$-submodule $V$ of the crystalline cocycles with two properties: its relative colength is bounded, and every element of $V$ has exponent-zero scaled cup bounds against every paired side with the opposite windows.

## 2. Objects, declarations, and exact locations

All paths in this section are relative to the pinned compact root.

### 2.1 Chart, letters, jumps, and lengths

| Object | Meaning and declaration |
|---|---|
| $p$, $\Gamma$, $k$, $O$ | The prime and typeclass context, Kummer chart, and coefficient ring, `src/New/Lift/FewLowJumps.lean:15-16,25-29`; `ThePrime p`, `GroupOverGp p`, `KummerChart Γ`, and `PadicIntegerRing O p` also occur in `src/New/Lift/ExponentTheorems.lean:31-34`. |
| `Letter`, `k.f`, `letterFrob` | Letters are units of the finite flat residue field, `src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:154-168`; the residue field has cardinality $p^{k.f}$ by `card_flatFq`, `src/Lib/PadicHodge/WachKisin/HodgeFrame.lean:86-95`. Frobenius permutes letters. |
| `i.stepBack a` | The letter $a$ Frobenius steps before $i$, `Letter.stepBack`, `src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:193-195`. In particular, `stepBack_zero`, `src/New/Lift/LongGap.lean:37`, is $i.stepBack\ 0=i$. |
| $S$, $T$, $P$ | `PairingSide O` consists of a jump lattice, a lattice $C$, and $\alpha:C\to Z_f$, `src/New/Lift/CupProductBound.lean:15-18`. `SidePairing` is a pairing of the two underlying lattices, `src/New/Lift/LongGap.lean:64-65`. In the cup conclusion, $P$ is a `SidePairing T S`. |
| $a,\eta,W,b_i,\varepsilon_i$ | Natural size parameters, far-window centers, and unit signs, with hypotheses `ha`, `hb`, `hs`, `hU`, `hn`, `hr`, `src/New/Lift/FewLowJumps.lean:25-29`. The final cup theorem additionally assumes `hη : 1 ≤ η`, line 148. |
| `IsInJumpWindow` | $U\subseteq[-\eta,\eta]\cup\varepsilon[b,b+W]$, including the sign cases, `src/New/Lift/CokernelKillers.lean:15-18`. |
| `NoMultipleNear` | No nonzero multiple of $p$ lies in the radius-$n$ windows centered at $0,b,-b$, `twoWindows` and `NoMultipleNear`, `src/New/Lift/CokernelKillers.lean:25-30`. |
| `jump` and `HasJumps` | Jump multiplicity is the dimension of a Hodge-Tate map space, `src/Lib/PadicHodge/Crystalline/Defs.lean:88-101`; `IsPotCrys.exists_hasJumps` supplies a multiset $J$ with $J.card=\operatorname{finrank}_O L$ and multiplicities given by counts, `src/Lib/PadicHodge/Crystalline/HodgeTateFrame.lean:172-180`. |
| `jumpMultiplicity` | At letter $i$, it sums `jump L.ρ γ u` over embeddings $\gamma$ with $\gamma(\zeta)=\theta(\omega(i))$, `src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:282-288`. Write $\mu_i(u)$ for it below. |
| `relLength` | $\ell_A(S/(S\cap T))$, `src/Lib/General/Algebra/FittingDuality.lean:53-60`. The additive estimate is `relLength_trans`, lines 187-189, and the intersection estimate is `relLength_iInf_le`, lines 65-67. |
| $\ell_O$, $\ell_{\mathbb Z_p}$ | Module lengths in `ExponentTheorems.lean:75-99`; `IsLocalRing.length_restrictScalars` is used at lines 79 and 84, with positive finite residue length used in the `ENat` cancellation at line 78. |

### 2.2 Depth and lattice objects

| Object | Meaning and declaration |
|---|---|
| $c,c'$ | Systems $\mathbb N\times\mathbb Z\to\mathbb Z$ of filtration depths. A smaller integer means a deeper Hodge filtration. |
| `raisedAtE t` | $R(t)(\ell,u)=(\text{if }\ell=0\text{ then }t\text{ else }0)-u$, `src/New/Lift/CokernelKillers.lean:22-23`. I write $R(t)$ below. |
| `stdExponent` | Zero below the specified Frobenius level and $-u$ otherwise, `src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:197-198`. |
| `improvedExponent lo hi` | $\min(hi,\text{if }0<lo\text{ then }hi\text{ else }0)$, `src/New/Lift/HodgeExpansion.lean:33-36`; `mem_withExponents_of_deep` proves that initial exponents `lo` and Galois depth `hi` give these exponents, lines 38-46. Write $I(lo,hi)$ below. |
| `raiseExponent` | Raises exactly one depth by one, `src/New/Lift/LongGap.lean:358-360`. |
| `withExponents` | Elements of the localized Kisin span and letter part whose type-$u$ forms at $\phi^{-\ell}$ lie in filtration $c(\ell,u)$, `src/New/Lift/ExponentLattices.lean:83-90`. `mem_withExponents_of_le`, lines 127-128, changes to smaller exponents. |
| `locKisinPart`, `invariantsMod` | The $\mathbb Z_p$-part of a lattice inside `kisinLoc`, and elements whose every $g-1$ difference lies in a specified lattice, `src/New/Lift/ExponentLattices.lean:19-28` and `src/New/Lift/HodgeExpansion.lean:21-28`. |
| `constantAt`, `projTrivLoc` | The letter-$i$ projection of $1\otimes c$, `src/New/Lift/CokernelKillers.lean:55-58`, and projection on Kisin localizations to the trivial side, `src/New/Lift/LongGap.lean:42-45`. |
| `deepElements` | Kisin-local elements over a constant at $i$ whose Galois differences have depth $c$, `src/New/Lift/LongGap.lean:47-51`. |
| `kerWithExponents` | Elements with depth $c$ and zero projection to the trivial side, `src/New/Lift/LongGap.lean:53-56`; strictness is `exists_inclKer_eq_of_projTriv_eq_zero`, lines 129-148. |
| `deepConstants` | `S.deepConstants i t c` is the projection of elements with initial exponents $R(t)$ and deep elements of depth $c$, `src/New/Lift/FewLowJumps.lean:18-21`. Write $\mathsf D_i(t,c)$ below. |
| `cost` | $\operatorname{cost}(\ell,n)=v_p(n)+k.differentExp+3\ell$, with the compact valuation convention at zero, `src/New/Lift/ExponentLattices.lean:20-24`. In the unramified case `differentExp=0`, `src/Lib/PadicHodge/WachKisin/KummerChartExists.lean:161-165`, and `cost_le_of_isUnramified`, `src/New/Lift/HodgeExpansion.lean:30-31`, bounds cost by $3\ell$ when every nonzero integer in question is prime to $p$. |
| $C_i$ | The final depth at `FewLowJumps.lean:102-104`: $C_i=R(2a+\eta)$ if $\varepsilon_i=1$; otherwise $C_i(0,u)=b_i+W+2a$, $C_i(1,u)=W+1-u+2a\mathbf 1_{|u|\le\eta}$, and $C_i(\ell,u)=-u$ for $\ell\ge2$. |
| $q$ | The integer chosen at `FewLowJumps.lean:130-137`. With $B=b_i+W+2a$, `existsUnique_add_zsmul_mem_Ico` gives $qp\in[B,B+p)$. |

### 2.3 Cup, common-submodule, and output objects

| Object | Meaning and declaration |
|---|---|
| `pointsOver` | A Kisin-local point over $p^e$ times a constant, with initial exponents and Galois depth, `src/New/Lift/LongGap.lean:67-70`. |
| `Reaches` and `exists_reaches_deep` | An additive operator with an explicit $p$-power defect and the ability to reach every covered deeper depth, `src/New/Lift/LongGap.lean:58-62,161-191`. |
| `exists_comb_of_jumpMultiplicity_le` | A unimodular $\mathbb Z_p$-relation among $k.f\,n+1$ elements when jump multiplicity is at most $n$, `src/New/Lift/LongGap.lean:361-404`. Its full inputs are instantiated in Part 5.1. |
| `HasDeepPoint` | The point, cut, and strict exponent inequalities needed by the walk, `src/New/Lift/LongGap.lean:72-79`. |
| `Pairing.ScaledCupBounds` | `P.CupBounds (S.α c) (p^e • S'.α c')` for every topology making the group map an open embedding, `src/New/Lift/CupProductBound.lean:64-67`. |
| $V_i$, $V$ | The proof witness at `FewLowJumps.lean:151-159` is $V_i=(S.constantAt\ i)^{-1}(\mathsf D_i(0,C_i))$ and $V=\bigcap_iV_i$. It is an intersection in $S.C$, independent of $T,P,c,d$. |
| `universalSide` | The side with $C=Z_f(L)$, the identity for $\alpha$, and `letterJumps`, `src/New/Lift/ExponentTheorems.lean:47-52`; `letterJumps` itself is defined at lines 42-45. |
| `crysCocycles`, `InClass`, `cupOrthogonal` | Crystalline cocycles are defined at `src/Lib/PadicHodge/Crystalline/Defs.lean:51-56`; class and jump support at `src/Lib/PadicHodge/Herr/GaloisLattices.lean:39-44`; cup orthogonality at lines 70-75. |
| `mem_cupOrthogonal_of_scaledCupBounds` | The adapter from exponent-$e$ scaled cup bounds to $p^e$ times a class in the orthogonal, `src/New/Lift/ExponentTheorems.lean:56-59`. |
| $\mathcal E_i$, $n_i$, $r_i$ | In Part 5.5, $\mathcal E_i$ is the finite set of algebra embeddings above letter $i$. The proof can be normalized with $n_i=k.f\,m|\mathcal E_i|$ and $r_i=k.f(\operatorname{finrank}_O L)|\mathcal E_i|$. |
| $\rho,d,N_0$ | In Part 5.5, $\rho=\operatorname{finrank}_{\mathbb Z_p}O$, $d$ is the positive finite residue-field length, and $N_0=11k.f(m(a+1)+(\operatorname{finrank}_O L)(W+1))$. |

## 3. Role and users

`FewLowJumps.lean` is imported at `src/New/Lift/ExponentTheorems.lean:3`. Its final theorem is instantiated on `k.universalSide ζ le_top hL` at lines 88-94. The adapter `M` from line 77 turns the resulting zero-exponent scaled cup bounds into actual membership in `cupOrthogonal`. Thus the local submodule is not merely descriptive: it supplies the inclusion needed to compare the two relative lengths.

`KummerChart.few_low_jumps` is used at `src/New/Selmer/CrystallineBound.lean:65-74`. There its first disjunct gives zero defect in the no-small-negative-weight branch, while its second estimate is multiplied by the later normalized-length and chart-index factors. `crystalline_defect_le` is then used by `block_defect_le_at_place`, `src/New/Selmer/OnePlaceDefect.lean:57-83`. These are source dependencies. The expository edges to sparse cups, twists, or fitting in older papers are not needed in this proof and are not treated as Lean dependencies here.

Alpöge's file comment at `FewLowJumps.lean:3-7` states the local division of labor: bound colength for constants lifting to deep points, then prove that cup products vanish on the resulting submodule. `ExponentTheorems.lean:15-20` states why this matters: the length is a loss above $p$ in the Selmer estimate and depends on low weights and window widths.

## 4. Motivating idea, before the algebra

A filtration depth is a divisibility requirement. Requiring greater depth can only shrink the module, and `relLength` measures exactly how much is lost. The proof makes this measurement one filtration step at a time. At a jump $u$ of multiplicity $\mu$, linear dependence modulo $p$ appears after $k.f\,\mu+1$ elements, so a relation with one coefficient equal to one raises that line without charging a full basis. The relation lemma turns this into a colength charge proportional to multiplicity. This is the purpose of `exists_comb_of_jumpMultiplicity_le` in `LongGap.lean:361-365`.

Alpöge's comment at `LongGap.lean:161-164` supplies the second mechanism: an additive Galois operator raises any prescribed finite collection of depths, with $p$-cost equal to the sum of the explicit costs. The proof uses the least remaining jump, pays for one cost-raising step, and applies induction to what remains. Low jumps receive an extra charge because the sign-dependent depth has an additional $2a$ interval only there.

The cup half is a walk along Frobenius orbits, credited to Alpöge's comment at `LongGap.lean:16-18` and the detailed walk comment at lines 269-277. At each cut, three explicit points provide exponents whose sums are strictly positive. `scaledCupBounds_of_points_at_cuts` turns these safe-pairing inequalities into a coboundary conclusion. The submodule $V$ is intersected before any pairing is chosen, so the same deep points work for every paired side.

Finally, the factor $k.f$ in `jumpMultiplicity` and the factor $\operatorname{finrank}_{\mathbb Z_p}O$ from summing over embeddings are not decorative. Multiplication by residue-field length converts the $\mathbb Z_p$ relative length to $O$-length, and $\rho=\operatorname{finrank}_{\mathbb Z_p}O=d\,\ell_O(O/pO)$ turns that factor into precisely the target normalization. No nonzero sequential scalar or unit-modulus assertion is used anywhere in this argument.

## 5. Complete local proof at the declared dependency level

### 5.1. The general depth-raising estimate, `relLength_deepConstants_le`

Fix $i.stepBack\ a=i'$. The hypotheses at `FewLowJumps.lean:35-39` are:

1. no integer divisible by $p$, including zero, lies strictly between $c(0,v)$ and $c(0,v)+p^a$ for any $v$;
2. $-u\le c(\ell,u)$ on every relevant line, and $c'(\ell,u)\le c(\ell,u)$ for $\ell\ne a$;
3. $c'(a,\cdot)$ is antitone on $S.U(i')$;
4. for each $u\in S.U(i')$,
   $$
   \sum_{n\in[c(a,u),c'(a,u))}\operatorname{cost}(a,n)
   \le A+B\mathbf 1_{u\in[-\eta,\eta]}.
   $$

The assertion is $\operatorname{relLength}(\mathsf D_i(0,c),\mathsf D_i(0,c'))\le Ar(i')+Bn(i')$.

**Weighted cost first.** Let $\Sigma(c,c')$ be the finite sigma set of pairs $(u,n)$ with $u\in S.U(i')$ and $n\in[c(a,u),c'(a,u))$. Multiplying item 4 by $k.f\,\mu_{i'}(u)\ge0$ and summing gives

$$
K(c):=\sum_{(u,n)\in\Sigma(c,c')}k.f\,\mu_{i'}(u)\operatorname{cost}(a,n)
\le A\sum_u k.f\,\mu_{i'}(u)+B\sum_{u\in[-\eta,\eta]}k.f\,\mu_{i'}(u)
\le Ar(i')+Bn(i').
$$

This is exactly `hA` after `sum_le_sum`, `add_mul`, `sum_mul`, `sum_sigma'`, `hr`, and `hn` at lines 40-43. It now suffices to prove $\operatorname{relLength}(\mathsf D_i(0,c),\mathsf D_i(0,c'))\le K(c)$.

**Induction on the remaining finite intervals.** If every interval is empty, then $c'\le c$ at every relevant jump. `mem_withExponents_of_le`, monotonicity of `deepElements`, and `relLength_eq_zero` give the base case at lines 48-51. Otherwise choose the least jump $u$ for which $c(a,u)<c'(a,u)$, and set $n=c(a,u)$. Put $c^+=\mathrm{raiseExponent}\ c\ a\ u$. The sigma set splits into the single new pair $(u,n)$ and $\Sigma(c^+,c')$. Hence, by `relLength_trans` and `add_sum_erase` at line 54, it is enough to charge the first step by $k.f\,\mu_{i'}(u)\operatorname{cost}(a,n)$ and then apply the induction hypothesis to $c^+$.

For the first step, lines 55-57 unfold `deepConstants`, use `relLength_comap`, `comap_map_eq`, and `relLength_mono`, and reduce to `relLength_le_of_relations`, `FittingDuality.lean:191-207`. Its numerical parameters are

$$
t=\operatorname{cost}(a,n),\qquad m=k.f\,\mu_{i'}(u),
$$

so its output is precisely $t\,m$.

The two inputs of that relation lemma are supplied as follows.

* **Power input.** Instantiate `exists_reaches_deep` on the singleton $\{(a,n)\}$. Its output is an additive operator $A_0$ with `Reaches (cost a n) A_0`, and $A_0x\in\mathsf D_i(0,c^+)$ whenever the only required interval is $(a,n)$. The defining equation $A_0x-p^{cost(a,n)}x\in\kerWithExponents$ and `Reaches.mem_of_stable`, `LongGap.lean:122-124`, express $p^{cost(a,n)}x$ as $A_0x$ minus an element already in the target. This is the membership constructed at `FewLowJumps.lean:58-59`.
* **Relation input.** For $m+1$ elements, `exists_comb_of_jumpMultiplicity_le` is instantiated with old depth $c$, multiplicity $\mu_{i'}(u)$, Frobenius position $b=a$, base letter $i$, and the equality $i.stepBack\ a=i'$. Its hypothesis order matters: first the old depth and `hk`, then multiplicity, position indices, strict ordering, elements, and their exponent membership. For the strict ordering, fix $v<u$. Since $u$ was the least jump with a nonempty interval, the interval at $v$ is empty, so $c'(a,v)\le c(a,v)$. AntitoneOn gives $c'(a,u)\le c'(a,v)$, and therefore $c(a,u)<c'(a,u)\le c'(a,v)\le c(a,v)$. This is the `grind [AntitoneOn]` step at line 64. The output is coefficients $\lambda_j$ and an index $j$ with $\lambda_j=1$, and $\sum_j\lambda_jx_j$ in the supremum of the lattice raised by one at $E$ and the lattice `raiseExponent c a u`. `exists_inclKer_eq_of_projTriv_eq_zero` transfers kernel summands back to the sublattice, and lines 65-73 close the Galois-difference and sum memberships using `smul_sub_mem_withExponents` and `kerWithExponents_le_deepElements`.

Before that identity, the memberships are explicit. For each input index, `mem_sup.1` decomposes its projected summand, and strictness produces a $y_j$ in the sublattice with `S.inclKer.wittMap y_j` equal to the kernel summand. After applying the relation lemma, `mem_sup.1 t` separates its two exponent-lattice summands. `sum_smul_mem` preserves the first original lattice, `S.inclKer.map_mem_withExponents` and `Hom.wittMap_mem_kisinLoc` preserve the kernel contribution, and line 69 expresses the corrected sum as $p$ times the original combination minus a kernel element together with a Galois-difference term. This proves membership in `S.deepElements i (raiseExponent c a u)`, not merely an exponent bound.

There is one further zero-cost identity in this relation step. Lines 75-81 apply `exists_reaches_deep` to the level-zero open intervals $(c(0,v),c(0,v)+p^a)$. Hypothesis 1 and `cost_le_of_isUnramified` make every cost zero. Unramifiedness also gives the explicit divisibility checked at lines 82-83:

$$
(k.z+p)^{p^a}-k.z^{p^a}=p\,r,
$$

which, after the identifications `frobE_eq`, `phi_pow_smul_z`, and $E=z+p$, says that $\operatorname{frobE}_0^{p^a}-\operatorname{frobE}_a$ is divisible by $p$. This is the modular binomial step. `frobEUnit_zpow_mem_withExponents` transfers depth by the two Frobenius scalars, and `mem_withExponents_of_smul not_frobE_dvd_p` removes the auxiliary scalar. In lines 84-88, `R.mem_of_stable` applies the zero-cost operator to the kernel summand, and `sub_mem` defines a correction $n$ in `locKisinPart (S.kerWithExponents i c)`. The final `mem_sup.2` checks the first component by `sub_mem t.1 (M n)`, uses $n$ as the second component, and proves the invariance field by adding the stable deep-element term to `smul_sub_mem_withExponents (frobEUnit_zpow_mem_withExponents a 1 m₂)`. The remaining equality is just expansion of $f:(k.z+p)^{p^a}-k.z^{p^a}=pr$, Frobenius power composition, and additive cancellation. This obtains exactly the relation target. In particular, no assertion that a cocycle, cup constant, or pairing scalar is nonzero is hidden in this cancellation.

The induction therefore proves the general bound $K(c)$, and the weighted estimate proves the stated $Ar(i')+Bn(i')$ bound.

### 5.2. The explicit per-letter depth, `exists_relLength_deepConstants_le`

This subsection verifies

$$
\operatorname{relLength}\bigl((S.constantAt\ i).range,\mathsf D_i(0,C_i)\bigr)
\le (2a+1)n_i+3(W+1)r_{i.stepBack\ 1}+6a\,n_{i.stepBack\ 1}.
\tag{5.2.1}
$$

**Stage I: moving the low endpoint to zero.** Set $D=R(2a+\eta)$. For $-\eta\le t\le0$, the local assertion `h₁` at lines 108-109 is

$$
\operatorname{relLength}\bigl((S.constantAt\ i).range,\mathsf D_i(t,D)\bigr)
\le a\sum_{u\in[-\eta,t)}k.f\,\mu_i(u).
\tag{5.2.2}
$$

The point constructor `X` at lines 110-114 has the following exact normalization. `killsCokernel_of_isUnramified s (a-s)` applies because `ha` and the window inclusion bound every jump by $(p-3)(s+(a-s))$. It gives a point over $p^s$ times a constant with initial and deep exponents $R(-(a-s))$. `pointsOver_nonempty_of_noMultipleNear`, `LongGap.lean:317-323`, then raises its depth to $D$. In general that lemma adds $(8n+4)differentExp$ to the scalar exponent and returns exponents $I(lo,hi)$; here `hk` makes `differentExp=0`, so the scalar remains exactly $p^s$. Its interval hypothesis requires every changed depth to occur at level zero in the two gap windows, which is what `hs` supplies.

`h₁` is proved by integer induction from $-\eta$ to $0$. The interval at $-\eta$ is empty and `X 0` gives the base. In the step $t\mapsto t+1$, `relLength_trans`, `relLength_comap`, and `relLength_le_of_relations` reduce to a relation with parameters $t=a$ and $m=k.f\,\mu_i(t)$. `X a` supplies the scaled power. `exists_comb_of_jumpMultiplicity_le` supplies the unimodular relation, with `jump_extension_le` bounding extension jumps by the original jumps. Its nonzero-jump hypothesis is valid because $t<0$ in the induction step. The order condition is immediate from $R(t)(0,u)=t-u$. Lines 123-125 use `mem_withExponents_of_le` and `mem_withExponents_of_deep` to identify the resulting target. Thus the step costs $a\,k.f\,\mu_i(t)$ and summing gives (5.2.2). At $t=0$, `Ico_subset_Icc_self`, nonnegativity of $\eta$, and `hn` give

$$
\operatorname{relLength}((S.constantAt\ i).range,\mathsf D_i(0,D))\le a n_i.
\tag{5.2.3}
$$

If $\varepsilon_i=1$, then $C_i=D$ and (5.2.3) already implies (5.2.1), since all remaining terms are nonnegative.

**Stage II: the same-letter factorial charge.** Now suppose $\varepsilon_i=-1$. The intermediate depth is $D_q=R(qp+u)$ at `FewLowJumps.lean:133-135`. Apply Section 5.1 at level $a=0$, with $A=0$ and $B=a+1$, from $D$ to $D_q$. Away from level zero the two systems are both $-u$. At level zero, the interval is

$$
[L_u,N):=[2a+\eta-u,qp).
$$

The level-zero cost is $v_p(n)$ because `differentExp=0`.

For a low jump $|u|\le\eta$, $L_u\ge0$, and `hn` controls the resulting $(a+1)n_i$ term. The finite identity `U` at lines 105-107 is induction on a natural $N$:

$$
\sum_{n\in[0,N]}v_p(n)=v_p(N!).
$$

It follows from $\operatorname{cost}(0,n)=v_p(n)$ and `padicValNat.mul`. Therefore the interval sum is at most $v_p(N!)$, where $N=qp$. The chosen window gives

$$
N<B+p,\qquad B=b_i+W+2a\le(p-3)a+2a-\eta=(p-1)a-\eta,
$$

using `ha`. Hence $N<(p-1)(a+1)+1-\eta$, so integrality gives $N\le(p-1)(a+1)$. Also `hb` gives $N\ge B>L_u$ on low jumps, so the interval inclusion used above is valid. Write $s_p(N)$ for the sum of the base-$p$ digits. Since $N>0$, `sub_one_mul_padicValNat_factorial` gives

$$
(p-1)v_p(N!)=N-s_p(N)\le N-1\le(p-1)(a+1)-1.
$$

Division by $p-1>0$ gives $v_p(N!)<a+1$, hence the integral bound $v_p(N!)\le a$, which is more than enough for the proof's allowance $a+1$. This is the arithmetic discharged with `grind [tsub_mul]` at line 141.

For a far jump, the sign at this letter is $-1$, so $u=-v$ with $b_i\le v\le b_i+W$. If a nonzero multiple $y$ of $p$ lay in $[L_u,N)$, then $y\le N-p<B$. On the other hand $y\ge L_u=2a+\eta+v$. Thus $y$ is positive and within distance at most $W+2a$ of $b_i$, hence inside the radius $6(a+\eta+W)$ gap window. This contradicts `hs`. Every level-zero cost on the far interval is consequently zero. These are the `sum_le_sum_of_subset` and `sum_nonpos` branches at lines 139-143.

Section 5.1 and (5.2.3) now give the same-letter total

$$
a n_i+(a+1)n_i=(2a+1)n_i.
\tag{5.2.4}
$$

**Stage III: the previous-letter window charge.** Apply Section 5.1 again, now at level $1$, from $D_q$ to $C_i$, with

$$
A=3(W+1),\qquad B=6a,\qquad i'=i.stepBack\ 1.
$$

At levels $\ell\ge2$ the depths are unchanged. At level zero, $qp\ge b_i+W+2a$ guarantees the required decrease from $D_q$ to $C_i$. The short-interval nondivisibility hypothesis is immediate because $D_q(0,v)=qp$ and $(qp,qp+p)$ contains no multiple of $p$; this is the use of `Int.not_dvd_iff_lt_mul_succ` at line 136.

At level one the interval is

$$
[-u,\;W+1-u+2a\mathbf 1_{|u|\le\eta}).
$$

It has $W+1+2a\mathbf 1_{|u|\le\eta}$ integers. For every $n$ in it, a nonzero multiple of $p$ would violate `hs (i.stepBack 1)`: for low $u$ it lies near zero, and for a far jump it lies near $-u$, hence near the appropriate $\pm b_{i.stepBack\ 1}$. The distance is bounded by $2W+2a+1+\eta$, which is below the radius $6(a+\eta+W)$. So `cost_le_of_isUnramified` gives cost at most $3$ at level one. Summing gives at most $3(W+1)+6a\mathbf 1_{|u|\le\eta}$ per jump, exactly the required `hA`. Section 5.1 then charges $3(W+1)r_{i.stepBack\ 1}+6a n_{i.stepBack\ 1}$. Together with (5.2.4), this proves (5.2.1).

The antitone and auxiliary inequalities required by both uses of Section 5.1 are linear consequences of the window definitions and `ha`, `hb`; this is the `grind [card_Ico, AntitoneOn]` calculation at lines 137-143, not an additional cohomological input.

### 5.3. One common submodule and the cup bounds

For each letter define $V_i$ as in Part 2.3 and set $V=\bigcap_iV_i$. By `relLength_iInf_le`, `relLength_comap`, and `map_top`,

$$
\operatorname{relLength}(\top,V)
\le\sum_i\operatorname{relLength}((S.constantAt\ i).range,\mathsf D_i(0,C_i)).
\tag{5.3.1}
$$

This is the object chosen existentially at lines 151-154. It is important that the intersection is formed before $T,P,c,d$ are introduced.

To describe the cup witnesses, put $D=R(2a+\eta)$ and define three improved-exponent systems:

$$
F=I(R(-a),D),\qquad G_i=I(R(0),C_i),\qquad H=I(R(-a),R(a)).
\tag{5.3.2}
$$

These are not abbreviations for unknown bounds. They can be evaluated directly from the definition of $I$. In particular, for $\ell\ge1$, $H(\ell,u)=-u$, while at level zero

$$
H(0,u)=
\begin{cases}
a-u,&u<-a,\\
0,&-a\le u\le a,\\
a-u,&u>a.
\end{cases}
\tag{5.3.3}
$$

Thus $H(\ell,\cdot)$ is antitone. Direct substitution also gives the complete table

$$
\begin{array}{c|c|c}
&F(\ell,u)&G_i(\ell,u)\\ \hline
\ell=0&
\begin{cases}D(0,u),&u<-a,\\\min(D(0,u),0),&u\ge-a,\end{cases}&
\begin{cases}C_i(0,u),&u<0,\\\min(C_i(0,u),0),&u\ge0,\end{cases}\\[4pt]
\ell=1&-u&
\begin{cases}C_i(1,u),&u<0,\\\min(C_i(1,u),0),&u\ge0,\end{cases}\\[4pt]
\ell\ge2&-u&-u
\end{array}
\tag{5.3.3a}
$$

Here $D(0,u)=2a+\eta-u$ and $D(\ell,u)=-u$ for $\ell\ge1$. Together with the three-line definition of $C_i$ in Part 2.2, this table evaluates every depth atom below; there are no further implicit depth choices.

For every letter and every $d\in V$, choose $x_{i,d}$ in the extension's Kisin localization representing the membership $S.constantAt\ i\ d\in\mathsf D_i(0,C_i)$. Unfolding `deepConstants` gives:

* projection to $S.constantAt\ i\ d$;
* initial exponents $R(0)$;
* Galois depth $C_i$;
* Kisin-local membership.

`mem_withExponents_of_deep` changes the first two bullet's exponent data into precisely $G_i$. This one $x_{i,d}$ is the second-side point over $d$ at every subsequent use of the cut theorem.

Now fix $T$, $P:T.SidePairing\ S$, $c:T.C$, $d\in V$, and assume that $T.U(i)$ has the opposite window sign $-\varepsilon_i$ for every $i$. Instantiate `SidePairing.scaledCupBounds_of_points_at_cuts`, `LongGap.lean:273-309`, with

$$
cut=\top,\qquad Q(i)=(\varepsilon_i=1),\qquad \ell(i)=1,\qquad e=e'=\kappa=0,\qquad E=0.
$$

Since every letter is a cut and the walk requires a positive step, $1$ is indeed the least cut step. The exponent comparison is $0+0+0\le0$, so the output is exactly $P.ScaledCupBounds\ 0\ c\ d$.

The three families of points at each cut are:

1. **First side, over $c$.** Start with `killsCokernel_of_isUnramified 0 a`, then apply `pointsOver_nonempty_of_noMultipleNear` with target $D$. Its point has depth $D$ and exponents $F$. The power remains $p^0=1$ because $\kappa=0$ and `differentExp=0`.
2. **Second side, over $d$.** Use $x_{i,d}$ above. Its depth is $C_i$ and its exponents are $G_i$. Its projection, Kisin-local, and invariance fields are exactly those supplied by $V_i$.
3. **Third side.** Apply the same two lemmas to `P.thirdSide`, with constant $1$ and target $R(a)$. Its depth is $R(a)$ and its antitone exponents are $H$. The jump upper bound needed by `killsCokernel_of_isUnramified` follows by expanding `thirdSide`: its jumps have the form $-u-v-1$, and `ha`, `hb`, and the opposite windows bound them by $(p-3)a$.

It remains to verify `HasDeepPoint`. To make the arithmetic auditable, write $\Phi_1G(\ell,v)=0$ for $\ell=0$ and $\Phi_1G(\ell,v)=G_{i.stepBack\ 1}(\ell-1,v)$ for $\ell\ge1$, using `frobExponent` from `HodgeExpansion.lean:94-96`. Let $u\in T.U(i.stepBack\ \ell)$, $v\in S.U(i.stepBack\ \ell)$, and $w=-u-v-1$. The unshifted pair of strict inequalities is

$$
-H(\ell,w)-D(\ell,u)<\min(-v,G_i(\ell,v))
\tag{5.3.4}
$$

and, with the two sides interchanged,

$$
-H(\ell,w)-C_i(\ell,v)<\min(-u,F(\ell,u)).
\tag{5.3.5}
$$

If $\varepsilon_i=1$, the $Q$ branch additionally requires `stdExponent 1 ℓ u ≤ F(ℓ,u)` and

$$
-H(\ell,w)-D(\ell,u)<
\min\bigl(G_i(\ell,v),\Phi_1G(\ell,v)\bigr).
\tag{5.3.6}
$$

If $\varepsilon_i=-1$, the complementary branch requires the analogous standard-exponent inequality for $G_i$ and

$$
-\Phi_1H(\ell,w)-C_i(\ell,v)<
\min\bigl(F(\ell,u),\Phi_1F(\ell,u)\bigr).
\tag{5.3.7}
$$

Here $\Phi_1H$ and $\Phi_1F$ have the same level-zero convention as $\Phi_1G$; $F$ and $H$ do not depend on $b_i$ or $\varepsilon_i$.

Substitute (5.3.2), (5.3.3), and table (5.3.3a). Split according to $\ell=0$, $\ell=1$, $\ell\ge2$, according to whether each of $u,v$ is low or far, and according to $\varepsilon_i$ and the sign at the preceding letter. After splitting the two minima, every goal in (5.3.4)-(5.3.7) is a linear integer inequality. The standard-exponent inequalities are immediate in these branches: at level zero the relevant improved exponent is nonnegative in the selected sign branch, and at positive levels it dominates $-u$ by the definition of $I$. The strict inequalities use only `ha`, `hb`, `hU`, the opposite-window hypothesis, and `hη`. This is exactly the source's `rintro (_ | _ | _)` level split, `units_eq_one_or`, simplification of `raisedAtE`, `stdExponent`, `abs_le`, and final `omega` at lines 160-162. The residual antitone and membership side goals are the finite linear `grind` calculation at line 163. There is no unexpanded analytic cup estimate in this step: the deep input is the named safe-pairing walk, and all of its numerical inputs are the formulas above.

For orientation, one low branch of (5.3.4) has $\ell=1$, $u=0$, $v=-1$, and $\varepsilon_i=1$. Then $w=0$, $H(1,0)=0$, $D(1,0)=0$, and $G_i(1,-1)=1$, so the required comparison is $0<\min(1,1)=1$. The general proof treats every branch, not just this example.

### 5.4. The coefficient 11

Insert (5.2.1) into (5.3.1). Since `stepBack 1` is an equivalence on letters, `Equiv.sum_comp` reindexes both previous-letter sums. Therefore

$$
\begin{aligned}
\operatorname{relLength}(\top,V)
&\le\sum_i\bigl((2a+1)n_i+3(W+1)r_{i.stepBack\ 1}+6a n_{i.stepBack\ 1}\bigr)\\
&=\sum_i\bigl((8a+1)n_i+3(W+1)r_i\bigr)\\
&\le11\sum_i\bigl((a+1)n_i+(W+1)r_i\bigr).
\end{aligned}
\tag{5.4.1}
$$

The last line uses $8a+1\le11(a+1)$ and $3(W+1)\le11(W+1)$, with all quantities natural. Section 5.3 gives the second conjunct for every $T,P,c,d$ and opposite-window hypothesis. This completes `exists_scaledCupBounds_few_low_jumps`, `FewLowJumps.lean:148-163`.

### 5.5. Application to `KummerChart.few_low_jumps`

Let $S_0=k.universalSide\ \zeta\ le\_top\ hL$ and $Q_0=cupOrthogonal\ (InClass\ \top\ \bot\ U)\ L$. The hypothesis `hV` gives opposite windows for every paired universal side. The adapter at `ExponentTheorems.lean:77` is

$$
M(x):(\forall Y,P,c,\;P.ScaledCupBounds\ 0\ c\ x)\longrightarrow x\in Q_0,
\tag{5.5.1}
$$

with the quantifiers over $Y$, its class proof, and pairings made explicit by `mem_cupOrthogonal_of_scaledCupBounds` at lines 56-59. Its use of `ho` is exactly the open-embedding requirement in `ScaledCupBounds`.

**The orthogonal branch.** Under the left side of the final `∧`, `scaledCupBounds_of_killsCokernel`, `LongGap.lean:331-350`, is instantiated with $\kappa=0$ and $H=0$. Its three cokernel inputs on `thirdSide` and the two sides all follow from `killsCokernel_of_isUnramified 0 a`. Its gap input is `hs`, and its two window inputs are the two components of `hV`. The remaining alternative is precisely the input `h₀`: either no relevant jump lies in $[-a,0)$, or the second side is unramified with $p\ge5$, $\eta\ge1$, and jumps in $[-\eta,0]$. Its numerical exponent condition is

$$
3\bigl(0+(8\cdot6(a+\eta+W)+4)differentExp\bigr)\le0,
$$

which holds because `differentExp=0`. Hence every crystalline class has zero-exponent scaled cup bounds, and (5.5.1) gives $Z_f(L)\le Q_0$. This proves the first conjunct; the multiplicity bound `hm` is not used in this branch.

**Choice of per-letter budgets.** For the second conjunct, let $\mathcal E$ be all $\mathbb Z_p$-algebra embeddings $O\to\mathbb C_p$, and $\mathcal E_i=\{\gamma\in\mathcal E:\gamma(\zeta)=\theta(\omega(i))\}$. Normalize the implicit `n` and `r` in the application at lines 88-91 to

$$
n_i=k.f\,m|\mathcal E_i|,\qquad r_i=k.f(\operatorname{finrank}_O L)|\mathcal E_i|.
\tag{5.5.2}
$$

For `hn`, interchange the jump and embedding sums and use `hm`:

$$
\begin{aligned}
\sum_{u\in[-\eta,\eta]}k.f\,\mu_i(u)
&=k.f\sum_{\gamma\in\mathcal E_i}\sum_{u\in[-\eta,\eta]}jump(L.\rho,\gamma,u)\\
&\le k.f\sum_{\gamma\in\mathcal E_i}m=n_i.
\end{aligned}
\tag{5.5.3}
$$

For `hr`, `hL` says that every nonzero jump is in the displayed set. For each $\gamma$, choose the multiset $J_\gamma$ from `IsPotCrys.exists_hasJumps`. Then $J_\gamma.card=\operatorname{finrank}_O L$ and $jump(L.\rho,\gamma,u)=count(u,J_\gamma)$. Consequently,

$$
\sum_{u\in S_0.U(i)}k.f\,\mu_i(u)
\le k.f\sum_{\gamma\in\mathcal E_i}\sum_u jump(L.\rho,\gamma,u)
=k.f\sum_{\gamma\in\mathcal E_i}J_\gamma.card=r_i.
\tag{5.5.4}
$$

The sum over all integers is only notation for the finite $J_\gamma.toFinset$ sum. It is evaluated by `sum_le_sum_of_ne_zero` and `J.toFinset_sum_count_eq` at lines 90-91, not by assigning a value to an infinite sum.

Apply `exists_scaledCupBounds_few_low_jumps` with these $n_i,r_i$, `hk`, `hp`, `ha`, `hb`, `hs`, the second components of `hV`, and `hη`. Let its common submodule be $V$. For $x\in V$, the other two conclusions of that theorem and the first components of `hV` satisfy the universal hypothesis in (5.5.1), so $x\in Q_0$. `relLength_mono`, `relLength_eq_length_map_mkQ`, `Submodule.map_top`, `Submodule.range_mkQ`, and `length_top` therefore identify $\operatorname{relLength}_{\mathbb Z_p}(Z_f(L),Q_0)$ with a length bounded by $\operatorname{relLength}_{\mathbb Z_p}(\top,V)$. This is lines 92-95.

The fibers $\mathcal E_i$ are pairwise disjoint: $\theta(\omega(i))$ are distinct, as proved in the source using `isUnit_teichmuller_sub` and injectivity through `theta`. Thus `card_biUnion`, `card_le_univ`, and `card_algHom_eq_finrank` give

$$
\sum_i|\mathcal E_i|\le|\mathcal E|=\operatorname{finrank}_{\mathbb Z_p}O=\rho.
\tag{5.5.5}
$$

No comparison between the number of letters and $k.f$ is used. Combining (5.4.1), (5.5.2)-(5.5.5), and $N_0=11k.f(m(a+1)+(\operatorname{finrank}_O L)(W+1))$ yields the exact normalization

$$
\operatorname{relLength}_{\mathbb Z_p}(Z_f(L),Q_0)\le N_0\rho.
\tag{5.5.6}
$$

**Conversion to $O$-length.** Write $\ell_O(Q)$ and $\ell_{\mathbb Z_p}(Q)$ for the two relative lengths. Let $d$ be the finite positive residue-field length used by `ENat.mul_le_mul_right_iff` at line 78. `IsLocalRing.length_restrictScalars` gives

$$
\ell_{\mathbb Z_p}(Q)=d\,\ell_O(Q).
\tag{5.5.7}
$$

Applied to $O/pO$, the same theorem gives $\ell_{\mathbb Z_p}(O/pO)=d\,\ell_O(O/pO)$. Since $O$ is finite free over $\mathbb Z_p$, $\ell_{\mathbb Z_p}(O/pO)=\rho$. The source obtains this identification through the maximal-ideal rewrites, `length_eq_of_surjective residue_surjective`, `length_eq_finrank`, and `IsLocalRing.finrank_quotient_map` at lines 84-87. Therefore

$$
d\,\ell_O(O/pO)=\rho>0.
\tag{5.5.8}
$$

Substitute (5.5.8) into (5.5.6):

$$
d\,\ell_O(Q)\le N_0d\,\ell_O(O/pO).
$$

Cancelling the nonzero, non-top $d$ gives exactly

$$
\ell_O(Q)\le N_0\ell_O(O/pO),
$$

which is the second conjunct at `ExponentTheorems.lean:74-76`. The cancellation uses positivity and finiteness, not an assumption that any cohomology group is nonzero.

## 6. Computed numerical toys

These are finite arithmetic toys, not constructions of a Kummer chart, a Galois representation, or a nonzero crystalline cocycle. They test the displayed normalization and are not vacuity proofs for any theorem.

### 6.1. Depth windows and factorial charge

Take $p=101$, $a=3$, $\eta=1$, $W=2$, and $b=150$. Then

$$
R=6(a+\eta+W)=36<150=b,
\qquad b+W+\eta=153\le294=(p-3)a.
$$

The three radius-36 windows are $[-36,36]$, $[114,186]$, and $[-186,-114]$. Their only multiple of 101 is zero, so `NoMultipleNear` holds. Also $B=b+W+2a=158$, and the unique interval choice is $q=2$:

$$
qp=202\in[158,259)=[B,B+p).
$$

For a low jump $u=-1,0,1$, the stage-II interval is $[7-u,202)$. The Python computation sums $v_{101}(n)$ over each interval and gets $1$ in all three cases, caused by $n=101$. This is at most $a+1=4$. The full factorial comparison gives

$$
v_{101}(202!)=\left\lfloor\frac{202}{101}\right\rfloor=2\le4.
$$

For a far negative jump $u=-150,-151,-152$, the intervals begin at $157,158,159$ respectively and end at $202$. Their valuation sums are all zero, exactly as the gap argument predicts. At level one, a low interval has $W+1+2a=9$ steps of cost at most $3$, for charge $27=3(W+1)+6a=9+18$. A far interval has three steps and charge at most $9$.

### 6.2. Three-letter coefficient check

As a separate finite-budget toy, use three letters with cyclic predecessor and

$$
(n_0,n_1,n_2)=(4,2,5),\qquad(r_0,r_1,r_2)=(7,3,6).
$$

With $a=3,W=2$, the three actual per-letter charges are

$$
\begin{aligned}
C_0&=7(4)+9r_2+18n_2=28+54+90=172,\\
C_1&=7(2)+9r_0+18n_0=14+63+72=149,\\
C_2&=7(5)+9r_1+18n_1=35+27+36=98.
\end{aligned}
$$

Their sum is $419$. Reindexing and collecting coefficients gives

$$
25(4+2+5)+9(7+3+6)=275+144=419,
$$

while the common bound used in the theorem is

$$
11\bigl((3+1)(4+2+5)+(2+1)(7+3+6)\bigr)=11(44+48)=1012.
$$

This checks both the predecessor bookkeeping and the deliberate slack in the coefficient 11.

### 6.3. Real-number output normalization toy

Keep $a=3,W=2$ and take $k.f=5$, $m=4$, $\operatorname{finrank}_O L=7$. Then

$$
N_0=11\cdot5\bigl(4\cdot4+7\cdot3\bigr)=2035.
$$

Let $\rho=6$, $d=2$, and $\ell_O(O/pO)=3$, so $d\,\ell_O(O/pO)=\rho$. The $\mathbb Z_p$ bound is $N_0\rho=12210$. For the arithmetic illustration, take a sample $\mathbb Z_p$ relative length $12000\le12210$. The scalar conversion gives the real-valued calculation

$$
\ell_O(Q)=\frac{12000}{2}=6000\le N_0\ell_O(O/pO)=2035\cdot3=6105.
$$

Normalize lengths by the real factor $1/8$. Then the actual and bound sides are

$$
6000\cdot\frac18=750,
\qquad
6105\cdot\frac18=763.125,
$$

so the computed real comparison is $750\le763.125$. The sample length is merely a number between zero and the proved toy bound, not a claimed length of an actual cohomology quotient.

The script `checks/toy.py` exited 0 and wrote all of these values to `checks/toy.json`. `checks/ArithmeticChecks.lean` also proves the general coefficient comparison and the exact real-number identities under installed Lean 4.33.1. Its log is empty and its exit status is 0.

## 7. What fails when a hypothesis is removed

| Hypothesis | Exact obstruction in this proof |
|---|---|
| `hk : IsUnramified` | `differentExp` need not vanish, so `pointsOver_nonempty_of_noMultipleNear` can add a nonzero scalar exponent and `cost_le_of_isUnramified` is unavailable. The modular identity $E^{p^a}\equiv\phi^a(E)\pmod p$ also uses $E=z+p$. Neither the zero scalar nor the per-step cost $3$ can be retained without a new estimate. |
| `hp : 5 ≤ p` | `killsCokernel_of_isUnramified` explicitly requires it. Its $(p-3)$ jump bound and factorial comparison are used both for the points and for the zero-exponent cup conclusion. Small primes are not covered by silently weakening $(p-3)$. |
| `ha` | It bounds all jumps by $(p-3)a$ in the cokernel applications and bounds $N=qp$ in the factorial estimate. Without it, a low interval can have arbitrarily large factorial valuation relative to $a$, and no common $T=E^a$ cokernel killer is obtained. |
| `hb : 6(a+\eta+W)<b_i` | It separates the far windows from the low window and supplies the linear strict inequalities at the cuts. If far and low weights overlap, the explicit depth $C_i$ no longer has the required sign and positivity behavior. |
| `hs : NoMultipleNear` | The no-multiple point theorem needs every changed depth in its two windows. In the length calculation, a nonzero multiple on a level-zero interval contributes positive $v_p$, invalidating the far-cost-zero claim. For example, replacing $b=150$ by $b=101$ preserves `hp`, `ha`, and `hb` in the toy, but $b$ itself is a forbidden nonzero multiple. |
| `hU` and opposite windows | Without the low/far alternative, there is no interval classification for stage II or stage III. Without the opposite sign for $T$, the paired point inequalities and the bound on third-side jumps can fail. |
| `hη : 1 ≤ η` | It is an explicit hypothesis of `exists_scaledCupBounds_few_low_jumps` and is present after the final `clear` before the cut arithmetic. The preceding per-letter length lemma does not assume it, so one cannot correct the cup proof merely by citing the length lemma. |
| `hn` or `hr` | The weighted cost still exists, but it cannot be bounded by $A r_i+B n_i$. Removing either inequality removes the corresponding finite low-jump or total-jump budget and invalidates (5.4.1). |
| The no-multiple condition in Section 5.1 | It makes the auxiliary level-zero operator have cost zero. Dropping it permits positive-cost terms that were never included in $K(c)$. |
| Antitone final depth in Section 5.1 | `exists_comb_of_jumpMultiplicity_le` needs its strict order at lower jumps. The least-jump induction uses that order to obtain it. Without antitonality the relation input is not justified. |
| Reaching the induction endpoint $t=0$ from above | In (5.2.2), `jump_extension_le` is applied at the current nonzero negative jump. The source stops the induction at $t=0$; extending the same relation through zero would require a separate treatment of the trivial extension direction. |
| `h₀` in the first conjunct | `scaledCupBounds_of_killsCokernel` has two explicit alternatives. If neither holds, the zero-defect conclusion is not supplied. This hypothesis is not needed for the separate length-bound branch. |
| `hm` in the second conjunct | It is exactly what turns the per-letter low-jump counts into $n_i=k.f\,m|\mathcal E_i|$. It is not needed for the first orthogonal branch. |
| `hL` and potential crystallinity | They provide jump support and the finite multisets $J_\gamma$ of cardinality $\operatorname{finrank}_O L$. Without them, (5.5.4) and the total-rank budget have no basis. `crysCocycles.fg` is also used to form `universalSide`. |
| `ho : IsOpenEmbedding Γ.overGp.toGp` | `ScaledCupBounds` only yields `CupBounds` after this is supplied. Removing it leaves the scaled pairing statement but not the required `cupOrthogonal` membership. |
| Positive finite residue length | The last `ENat` cancellation is false if the multiplier is zero or top. The source uses `length_pos.ne'` and `length_ne_top`; no unrestricted cancellation is performed. |

Dropping the assumption that a pairing scalar is nonzero is not listed as a failure because the proof never assumes it. All divisions in this report are either finite integer estimates or the explicit cancellation by the positive finite residue length $d$.

## 8. Exact remaining deep inputs and validation

The following are the remaining deep interfaces. Their inputs and output normalizations were matched above. They are not proved again in this report, and none is replaced by a generic reference to standard theory.

1. **Unramified cokernel killing.** `PairingSide.killsCokernel_of_isUnramified`, `src/New/Lift/CokernelKillers.lean:190-201`: for every letter and jump $u\le(p-3)(s+t)$, with `IsUnramified` and $5\le p$, it proves `KillsCokernel i s t`. Its local proof uses `exists_z_pow_mem_liftIdeal` at lines 176-188, `mem_liftIdeal_zero_of_mem_one` at lines 146-157, and `liftIdeal_le_of_p_pow_mem` at lines 92-99. Those Nakayama and derivation calculations remain deeper inputs here.
2. **Points from cokernel killers.** `pointsOver_nonempty_of_killsCokernel`, `src/New/Lift/LongGap.lean:150-159`: a `KillsCokernel i κ s` input produces a point over $p^\kappa c$, with both initial and deep exponents $R(-s)$. `pointsOver_nonempty_of_noMultipleNear`, lines 314-323: given such a point, `NoMultipleNear p n b`, and the level-zero window condition for every changed depth, it produces a point over $p^{\kappa+(8n+4)differentExp}c$ with depth `hi` and exponents `improvedExponent lo hi`. This is why `differentExp=0` is essential to all exponent-zero outputs.
3. **Galois depth operators.** `exists_reaches_deep`, `src/New/Lift/LongGap.lean:161-191`: for a finite set $I$ of pairs $(\ell,n)$, there is an additive $A$ with `Reaches (∑ cost over I) A`, and $Ax$ has any deeper depth whose every required interval is contained in $I$. Its one-step input `exists_reaches_depth_succ`, `src/New/Lift/HodgeExpansion.lean:51-74`, is the remaining Galois-operator calculation.
4. **Multiplicity-to-relation lemma.** `exists_comb_of_jumpMultiplicity_le`, `src/New/Lift/LongGap.lean:361-404`: with `hk`, $\mu_i(u)\le n$, position equality $stepBack\ \ell\ b=i$, strict old-depth ordering at lower jumps, and $k.f\,n+1$ elements of `kisinLoc` having old exponents, it returns coefficients and an index with coefficient one, and the combination lies in the stated supremum of the globally $E$-raised and single-line-raised lattices. Its Auerbach separation, minimum-valuation coefficient, and Hodge-form estimates at lines 372-404 remain deep inputs. No unlisted linear independence assumption was added.
5. **Safe-pairing walk.** `scaledCupBounds_of_points_at_cuts`, `src/New/Lift/LongGap.lean:269-309`: for nearest cuts $\ell(i)$, both sides' `HasDeepPoint` data, a third point with antitone exponents, and $e+e'+\kappa\le E$, it proves `ScaledCupBounds E c c'`. The walk uses `isSafe_of_exponents` at lines 239-259, `isSafe_smul_sub` at lines 261-267, and `Pairing.ScaledCupBounds.of_isSafe`, `src/New/Lift/CupProductBound.lean:80-110`. Those period-pairing and continuity calculations remain deep. The report has expanded the numerical point data fed into them.
6. **Crystalline jump packages.** `jump_extension_le`, `src/Lib/PadicHodge/BlochKato/CocycleContinuity.lean:62`, is used only for nonzero jumps of the extension. `IsPotCrys.exists_hasJumps`, `src/Lib/PadicHodge/Crystalline/HodgeTateFrame.lean:178-180`, supplies each $J_\gamma$ with cardinality $\operatorname{finrank}_O L$ and multiplicities equal to `jump`. The Hodge-Tate frame construction behind it is not reproved.
7. **Local-ring length identities.** `IsLocalRing.length_restrictScalars` and `IsLocalRing.finrank_quotient_map` are used at `ExponentTheorems.lean:79,84-87`. Their types were inspected independently under installed Lean 4.33.1 in `checks/InspectLengths.lean` and `checks/InspectLengths.log`; that inspection was not a compact-module replay. The positive finite multiplier required by cancellation is retained explicitly.

The Phase 7 outline's discussion of Galois representations at Step 14(f) is background about where a hard input lives. It does not prove any declaration above and was not used to close a gap. Likewise, no sparse-cup theorem from Phase 5 is a dependency of this file; the actual import chain is `FewLowJumps -> LongGap -> CokernelKillers -> CupProductBound/HodgeExpansion` together with `ExponentTheorems`' two additional imports.

### Checks and status boundary

`python3 checks/toy.py` exited 0. `lean checks/ArithmeticChecks.lean` exited 0 with empty diagnostics under Lean 4.33.1. That file is module-independent and checks arithmetic only. It is not a compact 4.35 replay. Three name-inspection commands had exact unknown-name diagnostics in the older installed environment; their logs and resolutions are retained in `attempts.md` and `checks/`. No global compact build was run: the pinned README asks for 24 GB, while this VM reports about 15 GiB.

At the declared dependency level above, all eight required parts are present. This report therefore records `ch3-low-jumps` as **EXPLAINED by local self-review**, not as independently refereed and not as a new kernel verification. The prior external-outline summary is not the basis of this verdict.
