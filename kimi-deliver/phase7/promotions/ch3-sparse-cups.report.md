# ch3-sparse-cups: local eight-part explanation

Source: `.scratch/grh-lean/grh-compact` at commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The entry is `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick`, `src/New/Lift/SparseThickLetters.lean:253-270`.

**Dependency level.** The proof below is complete from `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_of_cut_windows`, `src/New/Lift/SparseThickLetters.lean:199-243`, treated as a named deep input. Every one of its inputs is instantiated, including its local packing and sign condition. This is read self-review, not independent referee approval, and not a compact Lean 4.35 replay.

## 1. Statement in plain words

When thick letters are sufficiently sparse in the Frobenius orbit and the two sides have jumps in the prescribed low and far windows, multiplying the second crystalline cocycle by an explicitly bounded power of the prime makes its cup product with the first cocycle a continuous coboundary.

The explicit exponent is $10000X(J+1)$. The rank of the coefficient module does not enter it.

## 2. Objects and exact declarations

### Fixed objects and hypotheses

All file paths in this subsection are relative to the pinned compact source.

| Object | Exact declaration and meaning |
| --- | --- |
| $p$ and `ThePrime p` | The prime parameter. `ThePrime` packages `Fact p.Prime`, `src/Lib/General/Algebra/AdicRingHomExt.lean:74-75`. In particular `j.out.one_lt`, used at `SparseThickLetters.lean:265,270`, gives $2\le p$. All scale variables below are natural numbers. |
| $\Gamma$ | `GroupOverGp p`, a group with an open-range map to $G_p$, `src/Lib/PadicHodge/Crystalline/Defs.lean:19-21`. The map `toGp` is exported at line 26. |
| $k$ | `KummerChart Γ`, `src/Lib/PadicHodge/WachKisin/KummerChartExists.lean:147-154`. Its ramification index is `k.e`, not the cup-product exponent. |
| $D$ and unramifiedness | In this report $D:=k.differentExp$. It is zero if `k.e=1` and $v_p(k.e)+1$ otherwise, `KummerChartExists.lean:161-162`. `IsUnramified` means `k.E = k.z + p`, `k.e=1`, and $D=0$, lines 164-165. |
| $O,S,S',h,c,c'$ | `PairingSide O` extends `JumpLattice O`, has coefficient lattice `C` and cocycle map $\alpha$, and requires zero in every jump set, `src/New/Lift/CupProductBound.lean:15-18`. Here $c\in S.C$ and $c'\in S'.C$. The pairing $h$ is a `SidePairing`, the abbreviation at `src/New/Lift/LongGap.lean:65`. |
| Letters and $F$ | `Letter` is the unit group of the finite field, `src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:156`. $F:=k.letterFrob$ is the Frobenius permutation, line 164. `i.stepBack a` is $(F^a)^{-1}i$, lines 193-195. Write $B_a i:=i.stepBack a$. Thus $F^r(B_a i)=B_{a-r}i$ when $r\le a$, and $B_a i=F^{J+1}(B_{a+J+1}i)$. These are the `pow_add`, `pow_sub`, and `pow_mul_pow_sub` normalizations used at `SparseThickLetters.lean:259-260,266-268`. |
| Jump sets | `JumpLattice.U` and its relation to embedded jumps are at `KisinModuleDefs.lean:182-189`. `IsInJumpWindow` is defined at `src/New/Lift/CokernelKillers.lean:15-18`: every $u$ is in $[-\eta,\eta]$ or in the far window $\varepsilon[\beta,\beta+V]$. The two sides use signs $-\varepsilon_i$ and $\varepsilon_i$, respectively. |
| $T,\varepsilon,\beta$ | Section variables at `SparseThickLetters.lean:164-172`. $T(i)$ says that a letter is thick, $\varepsilon_i$ is a unit sign, and $\beta_i$ is its far-window center. `hβ`, line 172, gives $\beta_i=b$ if $T(i)$ and $\beta_i=G$ otherwise. |
| $\eta,V,W,X,b,J,G$ | Natural scale variables at lines 165-172. The inherited hypotheses are `hW`: $V+4\eta\le W$; `hU`: the opposite jump windows just described; `hδ`: $k.e(2b)\le p^{J+1}X$; `h₈`: $8k.e\le p^{J+1}$; and `hη`: $1\le\eta$, lines 166-172. |
| `hε,hG,hb,hth,he` | Target hypotheses at lines 253-256. They say respectively: either the chart is unramified and $7\le p$, or all signs agree; $G+V\le\eta$; $11(p^J+1)W\le b$; for $s,t\in[1,J]$, $T(i)$ and $T(F^s i)$ imply not $T(F^{s+t}i)$; and $4(J+1+D+\log_p(2b))W\le X$. Here `p.log` is natural logarithm floor, with base $p$. |
| Output | `Pairing.ScaledCupBounds`, `src/New/Lift/CupProductBound.lean:64-67`. If $E$ is its exponent, its exact normal form is quantified over every topology on $\Gamma$: an open embedding of `toGp` implies `h.CupBounds (S.α c) (p^E • S'.α c')`. `CupBounds` itself is membership in `B2` of the displayed cup-product function, `src/Lib/PadicHodge/Herr/GaloisLattices.lean:62-65`. |
| Local cut predicate $C$ | `SparseThickLetters.lean:257`: $C(i)$ means $\forall r\in[1,J]$, not $T(F^r i)$. It concerns the next $J$ letters, not the current letter. This is the actual cut supplied at line 261, not $T$ itself. |
| Deep local input | `SidePairing.scaledCupBounds_of_cut_windows`, `SparseThickLetters.lean:198-205`, proof at lines 206-243. Its walk reduces to `SidePairing.scaledCupBounds_of_points_at_cuts`, `src/New/Lift/LongGap.lean:273-309`. |
| Geometric normalization | `Finset.sum_range_succ` splits off the last power. `Nat.geomSum_lt` takes $2\le p$ and a proof that every index in the finite set is below $n$, and returns $\sum_{k\in s}p^k<p^n$. The installed 4.33.1 source is `Mathlib/Algebra/Order/Ring/GeomSum.lean:198-206`; the compact invocation itself is at `SparseThickLetters.lean:270`. |
| Actual downstream use | `crystalline_defect_le`, `src/New/Selmer/CrystallineBound.lean:17-30`, invokes the sparse lemma at lines 52-56 and converts its cup bounds through `k.mem_cupOrthogonal_of_scaledCupBounds`, lines 45-47. |

There are two final input objects $c,c'$, and they are not replaced by chosen abbreviations. The new objects used only in the proof are

$$s_*(i)=0,\qquad n_*=2W,\qquad s_{0,*}=3b/5\quad\text{(natural division)},\qquad G_*=2W,$$
$$A=(J+1)X,\qquad \kappa_* = 12A+1,\qquad E=10000A.$$

### The precise conclusion

For the stated `hW,hU,hδ,h₈,hη,hβ` and target hypotheses, `scaledCupBounds_sparse_thick` proves

$$h.\mathrm{ScaledCupBounds}\;(10^4(X(J+1)))\;c\;c'.$$

After unfolding, the same $c,c'$ and the same pairing $h$ are retained, and the scalar multiplies only $S'.\alpha c'$. No unit-modulus assertion, nonzero sequential scalar, class-number theorem, or analytic estimate is used.

## 3. Role and what uses this step

The previous local result handles cup products when suitable cuts exist near every letter. This entry constructs those cuts from the no-three-thick-letters condition and pays the numerical price of that construction. It is therefore the sparse-window interface between jump geometry and the cup-product walk.

Alpöge's comment at `SparseThickLetters.lean:248-250` supplies exactly this architecture: opposite low and far jump windows, two possible far-window sizes, no three thick letters with gaps in $[1,J]$, and the displayed rank-free exponent. The proof expansion below is source-matched detail, not an argument imported from an external outline.

The direct downstream user is the sparse branch of `crystalline_defect_le` at `CrystallineBound.lean:52-59`. That branch needs the cup bound to turn selected crystalline cocycles into `cupOrthogonal`, not a qualitative statement that cup products are small. Keeping $p^E$ and $c,c'$ in the normal form in Part 2 is therefore necessary.

## 4. Motivating idea before the algebra

A cut should mean that the next $J$ letters are thin. If a thick letter stands at one end of such a would-be block and the block is not thin, there is another thick letter within the next $J$ steps. A thick letter $J+1$ steps earlier would then be the middle term of a forbidden three-term pattern. This converts the no-three condition into propagation of thin blocks.

Once a nearest backward cut is fixed, any positive-distance thick letter between it and the current letter must sit exactly $J+1$ before the cut. It cannot be closer to the cut, because the cut is thin for the next $J$ steps. It cannot be farther, because the propagation rule would create an earlier cut. This single distinguished thick index explains the sign dichotomy and the trailing thin-window condition.

The geometric sum is the cost of walking through the intervening Frobenius powers. Splitting off the last term makes it less than $2p^J$, rather than replacing it by an uncontrolled geometric-series slogan. The coefficient $11(p^J+1)W$ then absorbs both this cost and the floor-normalized shift $3b/5$. Finally, the cut-window walk has overhead $51\kappa$; taking $\kappa$ just above $12(J+1)X$ fits it comfortably below $10000X(J+1)$.

## 5. Complete local proof from the cut-window theorem

### 5.1 The allowed input, with its full quantifier order

For generic `cut,s,b,n,J,s₀,G`, `scaledCupBounds_of_cut_windows` takes the ambient `hW,hU,hX,hκ,hδ,h₈,hη,hs,hy,hK,hz`, followed by `hd,he,hL,H,c,c'`. The substantial later inputs are exactly:

- `hd`: $\forall i$, $s_i+W\le pn$.
- `he`: $51\kappa\le e$.
- `hL`: $\forall i$, $\exists l\in(0,2J+1]$ such that $cut(B_l i)$.
- `H`: if $cut(B_l i)$ and $cut(B_a i)$ is false for every $0<a<l$, then some $t$ satisfies
  $$\Big(\forall a<l,\ \varepsilon_{B_ai}=\varepsilon_{B_ti}\ \text{or}\ \beta_{B_ai}+V\le\eta\Big)$$
  or the conjunction of $k.IsUnramified$, $5\le p$, $s_{B_li}=0$, $t+J+1=l$, $(s_i=0\lor t=0)$,
  $$s_0+G\sum_{a=0}^{J}p^a<\beta_{B_ti},$$
  and, for every $a<l$ with $a\ne t$,
  $$(\varepsilon_{B_ai}\ne\varepsilon_{B_ti}\ \text{or}\ \beta_{B_ai}+V\le\eta)
   \quad\text{and}\quad(t<a\Rightarrow\beta_{B_ai}+W\le G).$$

The output is `h.ScaledCupBounds e c c'`. Thus this is the precise input being used, not a generic cup-product estimate.

The earlier arithmetic inputs specialize exactly as follows:

$$hX_*:\ (J+1+D+\log_p(2b))n_*+DG_*\le X,$$
$$h\kappa_*:\ 12(J+1)X<\kappa_*,$$
$$hs_*:\ W\le n_*\land W\le G_*\land\forall i,\ \beta_i+s_{*,i}+W\le2b,$$
$$hy_*:\ G_*\le(p-1)n_*,$$
$$hK_*:\ \forall i,\ C(i)\Rightarrow\Big(s_{*,i}=0\land\forall r\in[1,J],\
 \beta_{F^r i}+W\le G_*\Big)\ \lor\
 \Big(s_{*,i}<\beta_i\land k.IsUnramified\land5\le p\land s_{0,*}\le\kappa_*+s_{*,i}\Big),$$
$$hz_*:\ 5\le p\Rightarrow\forall i,\ \beta_i+W\le(p-3)s_{0,*}.$$

`hW,hU,hδ,h₈,hη` are passed unchanged.

### 5.2 Propagation of a thin block

First expand lines 257-260. Assume not $C(B_ai)$ and $T(B_ai)$. Put $Q=B_{a+J+1}i$, so $B_ai=F^{J+1}Q$. Failure of $C(B_ai)$ supplies $r\in[1,J]$ with

$$T(F^r(B_ai))=T(F^{J+1+r}Q).$$

Suppose $C(Q)$ failed at $n\in[1,J]$, hence $T(F^nQ)$. Apply the original `hth` to the base $F^nQ$ and gaps $J+1-n$ and $r$. Both gaps are in $[1,J]$. The second thick letter is $T(F^{J+1}Q)=T(B_ai)$, and the forbidden third letter is precisely $T(F^{J+1+r}Q)$. This contradiction proves $C(Q)$.

We use this propagation statement twice below. This is the content of the replacement of `hth` at lines 258-260; the direction of the powers is not optional.

### 5.3 Exact specialization

Use the following values in the cut-window theorem:

| Cut-window parameter | Value |
| --- | --- |
| `cut` | $C(i):=\forall r\ge1,\ r\le J\Rightarrow\neg T(F^r i)$ |
| `s` | $s_*(i)=0$ |
| `b` | unchanged |
| `n` | $n_*=2W$ |
| `J` | unchanged |
| `s₀` | $s_{0,*}=3b/5$ |
| `G` | $G_*=2W$ |
| `κ` | $\kappa_* = 12(J+1)X+1$ |
| `e` | $E=10^4(X(J+1))$ |
| `V,W,X,β,ε,T,p,k` | unchanged |
| `c,c'` | unchanged |

The reflexive proof of `hκ` at line 261 fixes the otherwise local metavariable $\kappa$ to $12(J+1)X+1$. The six subsequent arithmetic goals are the ones discharged at line 265. Expand them as follows.

**(a) Window-size inequality `hX`.** The left side is

$$(J+1+D+L)(2W)+D(2W)=2W(J+1+2D+L),$$

where $L=\log_p(2b)$. Since every term is nonnegative,

$$J+1+2D+L\le2(J+1+D+L).$$

Multiplying by $2W$ and using target `he` gives

$$2W(J+1+2D+L)\le4W(J+1+D+L)\le X.$$

**(b) The three `hs` inequalities.** Clearly $W\le2W=n_*$ and $W\le2W=G_*$. Since $s_{*,i}=0$, it remains to prove $\beta_i+W\le2b$. From `hG,hW`, $G\le\eta$ and $4\eta\le W$, hence $G\le W$. From `hb`, $W\le b$. If $i$ is thick, `hβ` gives $\beta_i=b$ and $b+W\le2b$. If it is thin, $\beta_i=G$ and $G+W\le2W\le2b$.

**(c) The `hy` inequality.** Primality gives $p\ge2$, hence

$$G_*=2W\le(p-1)(2W)=(p-1)n_*.$$

**(d) The cut condition `hK`.** Assume $C(i)$ and use the left disjunct. The zero shift is immediate. For $r\in[1,J]$, $C(i)$ gives $\neg T(F^r i)$. Therefore `hβ` gives $\beta_{F^r i}=G$, and $G+W\le2W=G_*$ by Part (b). The unramified right disjunct is not needed here.

**(e) The `hz` denominator calculation.** Put $r=\lfloor3b/5\rfloor=s_{0,*}$. From $W\ge4$ and `hb`, $b\ge11W\ge5W+8$. Euclidean division by the nonzero denominator 5 gives, over the integers,

$$3b-4\le5r\le3b.$$

Consequently $10r\ge6b-8\ge5(b+W)$, so $2r\ge b+W$. If $p\ge5$, then $p-3\ge2$, hence

$$b+W\le2r\le(p-3)r.$$

For a thick $i$, this is exactly the desired inequality. For a thin $i$, $\beta_i=G\le b$, so it follows from the same display. This is the `grw` and `grind` goal at line 263, with all floors and denominators accounted for.

**(f) Depth `hd`.** Since $s_{*,i}=0$ and $p\ge2$,

$$s_{*,i}+W=W\le2pW=p n_*.$$

### 5.4 Existence of a cut within $2J+1$ steps

This proves `hL`, lines 263-264. Fix $i$ and suppose there were no $l\in[1,2J+1]$ with $C(B_li)$.

For each $n\in[1,J]$, set $a=J+1-n$, so $a\in[1,J]$. The false-cut assumption gives not $C(B_ai)$. If $T(B_ai)$ held, Part 5.2 would give $C(B_{a+J+1}i)$. But

$$a+J+1=2J+2-n\in[J+2,2J+1],$$

so that would be a permitted cut, a contradiction. Therefore $T(B_ai)$ is false. The power identity

$$F^n(B_{J+1}i)=B_{J+1-n}i=B_ai$$

for every $n\in[1,J]$ now proves $C(B_{J+1}i)$. Since $J+1$ itself is in $[1,2J+1]$, this contradicts the initial assumption. Thus `hL` holds with the exact upper endpoint $2J+1$.

### 5.5 The exponent budget $51\kappa_*\le E$

First, `hW` and `hη` imply $W\ge4$. Target `he` then gives $X\ge4(J+1+D+L)W\ge16$, so $A=(J+1)X\ge16$. With $\kappa_* = 12A+1$,

$$51\kappa_* = 612A+51\le612A+9388A=10000A=E.$$

The first inequality uses only $A\ge1$, and $A\ge16$ has been recorded to show its source. The reflexive `hκ` condition is also immediate: $12A<12A+1$. No division by $X$ or by $J+1$ occurs.

### 5.6 The distinguished thick index at a nearest cut

Fix $i,l$ with $C(B_li)$ and assume that $C(B_ai)$ is false for all $0<a<l$. Write $\beta_a,\varepsilon_a,T_a$ for their values at $B_ai$.

We first prove the index statement implicit in lines 266-268:

$$\forall a<l,\qquad T_a\Rightarrow(a=0\ \text{or}\ a+J+1=l).$$

Assume $T_a$. Since $B_ai=F^{l-a}(B_li)$, $C(B_li)$ would forbid $T_a$ whenever $1\le l-a\le J$. Thus $l-a>J$, so $a+J+1\le l$. If $a>0$, the false-cut hypothesis gives not $C(B_ai)$. Propagation in Part 5.2 then gives $C(B_{a+J+1}i)$. Minimality forbids $a+J+1<l$, hence $l\le a+J+1$. Combining the two inequalities gives $a+J+1=l$.

Now construct the required `H` witness.

**Case 1.** Suppose that for every $a<l$,

$$\varepsilon_a=\varepsilon_0\quad\text{or}\quad\beta_a+V\le\eta.$$

Take $t=0$ and choose the left alternative of `H`. There is no geometric or unramified obligation in this case.

**Case 2.** Otherwise choose $t<l$ for which the displayed property fails. Then

$$\varepsilon_t\ne\varepsilon_0,\qquad \beta_t+V>\eta.$$

In particular $t>0$. If $t$ were thin, `hβ` and `hG` would give $\beta_t+V=G+V\le\eta$, a contradiction. Hence $T_t$ holds and $\beta_t=b$. The index statement and $t>0$ give $t+J+1=l$.

The constant-sign alternative of `hε` is incompatible with $\varepsilon_t\ne\varepsilon_0$, so the other alternative holds: `k.IsUnramified` and $7\le p$, hence $5\le p$. Both zero-shift requirements are immediate from $s_* = 0$, and $(s_i=0\lor t=0)$ is true by its left side.

For the remaining local conditions, take any $a<l$ with $a\ne t$.

- If $a$ is thin, $\beta_a=G$, so $\beta_a+V=G+V\le\eta$. This proves the first alternative.
- If $a$ is thick, the index statement gives $a=0$ or $a=t$. Since $a\ne t$, $a=0$, and then $\varepsilon_a=\varepsilon_0\ne\varepsilon_t$. This proves the first alternative in the thick case.
- If $t<a$, then $a>0$ and $a\ne t$, so the index statement shows that $a$ cannot be thick. Hence $\beta_a=G$ and $\beta_a+W=G+W\le2W=G_*$, which is exactly the trailing-window condition.

The only outstanding conjunct is therefore the strict thick-center inequality, established next.

### 5.7 The exact geometric sum and the factor $11(p^J+1)W$

Let $q=p^J$ and $S=\sum_{a=0}^{J}p^a$. `sum_range_succ` and `Nat.geomSum_lt`, with $n=J$ on `range J`, give

$$S=\left(\sum_{a<J}p^a\right)+p^J<q+q=2q.$$

Every index side condition is just $a<J$ on `range J`, including the harmless case $J=0$. Also $11qW\le11(q+1)W\le b$ by `hb`. Since $W>0$, multiplication preserves the strict inequality. Working over $\mathbb R$ after casting nonnegative naturals,

$$2WS<4qW\le\frac4{11}b.$$

Natural division satisfies $(3b/5:\mathbb N)\le3b/5$ after casting to $\mathbb R$. Therefore

$$s_{0,*}+G_*S
 <\frac35b+\frac4{11}b=\frac{53}{55}b<b.$$

The last inequality uses $b>0$, which follows from `hb` and $W\ge4$. All displayed real denominators $5,11,55$ are positive. Casting back gives the required natural-number statement

$$3b/5+2W\sum_{a=0}^{J}p^a<b=\beta_{B_ti}.$$

This is exactly the final `grw` at lines 269-270. It supplies the missing conjunct in Case 2 and thereby proves `H` completely.

### 5.8 Output normalization

All inputs of `scaledCupBounds_of_cut_windows` are now proved at the specialization in Part 5.3. Its output is

$$h.\mathrm{ScaledCupBounds}\;E\;c\;c',
\qquad E=10^4(X(J+1)).$$

This is syntactically the target conclusion up to the same product ordering, not a monotonicity argument that silently enlarges an exponent. Unfolding `ScaledCupBounds` gives the open-topology statement with scalar $p^E$ on $S'.\alpha c'$ exactly as in Part 2. The cut-window proof itself applies `scaledCupBounds_of_points_at_cuts` with both side exponents $25\kappa$ and third-side exponent $\kappa$, so its closing condition $25\kappa+25\kappa+\kappa\le e$ is exactly `he`: $51\kappa\le e$ (`SparseThickLetters.lean:212,240-243`).

## 6. Computed real-number toy and index toy

These are **toy calculations**, not witnesses for the p-adic side pairings and not nonvacuity proofs for the full theorem.

Take

$$p=7,\ J=2,\ W=80,\ V=2,\ \eta=10,\ G=8,\ b=50000,\ X=2560,$$
$$k.e=1,\qquad D=0,\qquad \log_7(2b)=\lfloor\log_7 100000\rfloor=5.$$

The last value follows from $7^5=16807\le100000<117649=7^6$. The source hypotheses used in the numerical part evaluate to

$$V+4\eta=42\le80=W,\qquad G+V=10\le\eta=10,$$
$$11(p^J+1)W=11\cdot50\cdot80=44000\le50000=b,$$
$$4(J+1+D+L)W=4\cdot8\cdot80=2560=X,$$
$$k.e(2b)=100000\le878080=7^3X,\qquad 8k.e=8\le343=7^3.$$

The instantiated values are $n_* = G_* = 160$, $A=7680$, $\kappa_* = 92161$, and $E=76800000$. The two central budget checks are

$$1280=(3+0+5)160\le2560=X,$$
$$51\kappa_* = 4700211\le76800000=E.$$

For the geometric calculation, the terms are $1,7,49$. Hence

$$S=1+7+49=57<98=2\cdot7^2,$$
$$s_{0,*}=30000,\qquad 2WS=9120,\qquad s_{0,*}+2WS=39120<50000.$$

The separate real-number comparison used in Part 5.7 computes, rather than merely estimates verbally,

$$\frac35(50000)+\frac4{11}(50000)=\frac{530000}{11}
 =48181.8181818\ldots<50000.$$

For the index calculation, use an integer offset line where $F$ decreases the offset by 1. **Toy definition:** $T$ holds exactly at offsets 0 and 1, $\varepsilon_0=-1$, every other sign is $+1$, $\beta=50000$ at the two thick offsets, and $\beta=8$ elsewhere. With $J=2$,

$$C(1)=\mathrm{false},\quad C(2)=\mathrm{false},\quad C(3)=\mathrm{false},\quad C(4)=\mathrm{true}.$$

Thus the nearest positive backward cut has $l=4$ and the distinguished index is $t=1$, satisfying $t+J+1=4$. At $a=0$, the thick sign differs from $\varepsilon_t$. At $a=2,3$, the letters are thin, $\beta+V=10\le10$, and $\beta+W=88\le160=G_*$. The no-three premise is nonvacuous only at base offset 1 with first gap 1, reaching offset 0; its two possible third offsets $-1,-2$ are thin. These facts check the actual sign and trailing-window mechanisms, not merely a geometric sum.

Reproduction: `python3 checks/numerical.py` exits 0 and writes `checks/numerical.json`. The successful module-independent Lean check also proves the real equality and strict real comparison above.

## 7. Hypothesis-removal failures

- **No-three-thick condition `hth`.** If every offset in the integer toy were thick, then every $C(i)$ would be false, so `hL` fails outright. The bounded cut construction cannot be recovered from `hU` or from the size inequalities.
- **Thick-size condition `hb`.** The strict geometric inequality can fail without it. Take $p=2,J=1,W=1,b=5$: the left side is $3+2(1+2)=9>5$. This is a direct failure of the required `H` conjunct, not an assertion that cohomology supplies a counterexample.
- **Thin-window condition `hG`.** If $G+V>\eta$, a thin letter no longer satisfies its required low-window alternative. Case 2 and the `hz` proof both use this control on $\beta=G$.
- **Large window `hW` and positivity `hη`.** They imply $G\le W$ and $W\ge4$. The former is used in `hs`, `hK`, the trailing windows, and `hz`; the latter is used in the denominator floor estimate and to ensure $b>0$.
- **Scale condition `he`.** For example, with $J=D=L=0,W=1,X=1$, the instantiated cut-window size inequality requires $2\le X$, which fails. The original scale condition $4\le X$ also fails. Thus the target exponent cannot simply be declared without this input.
- **Jump-window condition `hU`.** The sparse predicate constrains letters, not individual jumps. Without the low and far jump-window inclusions, the deep cut-window theorem's local exponent estimates have no input.
- **Sign or unramified alternative `hε`.** In Case 2, $\varepsilon_t\ne\varepsilon_0$ excludes constant signs. The proof then needs the unramified statement and $5\le p$ in `H`, supplied here by `IsUnramified` and $7\le p$. Arbitrary signs at a ramified chart leave this branch without the required input.
- **The inherited `hδ` and `h₈`.** They are passed unchanged to the cut-window theorem. Its long-gap deepening step uses both the scaling bound and the power-of-$p$ comparison; the local packing argument does not recreate them.
- **Primality of $p$.** The proof uses $p\ge2$ in `Nat.geomSum_lt`, in `hy`, and in `hd`, and the deeper input uses the p-adic ring structure. Replacing $p$ by 0 or 1 invalidates these steps.
- **Attempting to drop the strictness at the thick center.** The geometric estimate must be $<b$, not merely $\le b$, because the geometric sum is absorbed only afterward into strict long-gap hypotheses. The split sum supplies the strict room; the final factor 10000 does not by itself prove the local strict inequality.

## 8. Remaining deep inputs and verification limits

### Deep inputs not re-proved here

1. **The named cut-window theorem.** `scaledCupBounds_of_cut_windows`, `SparseThickLetters.lean:199-243`, is the one substantial input assumed at this report's declared level. Its exact input and output, and every specialization needed by this entry, are in Part 5. Its proof constructs `HasDeepPoint` at lines 210-239 with side exponents $25\kappa$ and finishes through `scaledCupBounds_of_points_at_cuts` at lines 240-243. It is not replaced here by external p-adic Hodge theory.
2. **Cokernel killing at cuts.** Inside that named proof, `killsCokernel_at_cut`, `SparseThickLetters.lean:178-194`, supplies `S.KillsCokernel i κ (s i)` under the displayed `hX,hκ,hδ,h₈,hs,hy,hK,hz` and an upper bound on jumps. Its two branches are the iterated lift-ideal argument and `killsCokernel_of_isUnramified`, line 194. This report does not claim to expand those cokernel calculations.
3. **Point construction and cost accounting.** `pointsOver_nonempty_of_killsCokernel`, `src/New/Lift/LongGap.lean:153-159`, turns a killed cokernel into a point over $p^\kappa c$. `pointsOver_nonempty_of_long_gap`, lines 463-467, has output exponent $\kappa+4\delta$ and explicitly contains the geometric sum $\sum_{t<l}p^t$ in its $N$-normalization. `pointsOver_nonempty_of_costs`, lines 197-206, adds the sum of `cost` over the selected index set. Within the cut-window proof, lines 228-234 use the sigma set on `range (4*J+2)`, `sum_twoWindows_le` (`src/New/Lift/CokernelKillers.lean:32-38`), and the local per-window bound $72X$. These calculations remain inside the allowed deep input.
4. **The cohomological walk.** `SidePairing.scaledCupBounds_of_points_at_cuts`, `LongGap.lean:273-309`, takes nearest-cut deep points and proves `ScaledCupBounds E c c'` for $e+e'+\kappa\le E$. Its final cup-product conversion uses `Pairing.ScaledCupBounds.of_isSafe`, `CupProductBound.lean:83-112` and continuation in that declaration. No claim is made that this report proves the underlying Galois-cohomology or Kisin-module lemmas.

The outline comparison in `work/phase7/reports/OUTLINE-V1.5.15.md` does not supply any of these local arguments and is not used as evidence.

### Checks actually run

- `lean --version` reports Lean 4.33.1.
- `lean checks/SparseCupsChecks.lean` exits 0 after one recorded repair. The log is `checks/SparseCupsChecks-attempt2.log`. This file imports only Mathlib and checks the generic geometric bound, the generic $51\kappa$ comparison, the instantiated size bound, the scale lower bound, and the numerical and real toy computations. It is module-independent and is not a compact 4.35 replay.
- `python3 checks/numerical.py` exits 0. Its output and diagnostics are in `checks/numerical.json` and `checks/numerical.log`.
- A separate independent permutation-index check did not compile. Its diagnostics are retained in `checks/SparseCupsIndexChecks-attempt1.log` and `checks/SparseCupsIndexChecks-attempt2.log`, and exactly three total failed repair attempts are recorded in `attempts.md`. No further repair was made. Consequently no compiled-check claim is attached to the index proof; Part 5 supplies that proof explicitly in prose.
- No global compact build was attempted. `README.md:25` specifies Lean 4.35.0 and 24 GB memory; this VM reports 15 GiB memory and no swap. The successful small check does not verify the compact declaration, its imports, or any deep input.

**Self-review conclusion.** The eight parts give a complete source-matched expansion of `scaledCupBounds_sparse_thick` from the explicitly named cut-window theorem. The remaining named inputs are above, and the unsuccessful index harness is not hidden. Coordinator review is still required before changing the self-review ledger from INFERRED to EXPLAINED.
