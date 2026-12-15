# ch2-root: root lemma and the Stepanov count

Source: `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

Target: `TwistingData.root_lemma`, `src/New/TwistedHecke/RootLemma.lean:88-154`, with the residual block at lines 121-143.

Review status: this is a complete eight-part, source-matched explanation at the dependency level stated below, submitted for coordinator review. It is self-review, not independent referee approval. The current ledger read before this work was 17 EXPLAINED, 21 CHECKED, 7 INFERRED. No source or ledger file has been edited. The focused checks use installed Lean 4.33.1 and are module-independent, not a compact Lean 4.35.0 replay. No global compact build was attempted: the documented source requirement is 24 GB RAM and this VM has about 15 GiB.

## 1. Statement in plain words

A monomial that is minimal in valuation and weight throughout an allowable family of linear changes cannot have positive excess at the selected letter.

More precisely, minimality forces a specially constructed univariate polynomial to vanish often at every residue-class point. Its cross terms also vanish enough above an explicit degree bound. The original coefficient prevents this polynomial from being zero. Counting zeros against degree therefore gives the required linear inequality among the exponents.

The exact target at `RootLemma.lean:88-91` has the following quantifier order and hypotheses:

$$
\begin{gathered}
\forall g\in\operatorname{levi}(W,\tau),\quad
T.\operatorname{polyAction}(g^{-1})f\in
\operatorname{gaussFiltration}(\operatorname{adicFiltration}(T.w),c,
  l+\operatorname{weight}(c,\alpha)),\\
\neg(T.w^{l+1}\mid f.\operatorname{coeff}(\alpha)),\qquad
\tau(a)=\tau(a'),\qquad a\ne a',\\
\forall s,\quad c(y_s)-c(x_s)\in[0.4,1.6],
\end{gathered}
$$

and concludes

$$
\operatorname{weight}(T.\operatorname{excessWeight}(i,a,a'),\alpha)\le 0.
$$

## 2. Objects, declarations, and what uses them

### 2.1 Input objects and ring assumptions

| Object | Exact declaration | Meaning here |
|---|---|---|
| `N`, `k` | implicit natural parameters, `RootLemma.lean:20-22`, used at line 88 | Number of letters and matrix size. `[NeZero N]` is assumed. |
| `W`, `R` | `RootLemma.lean:20-22` | `W` is a commutative local ring and `R` is a commutative ring. Neither `R` nor its quotient is assumed to be a field or a domain. |
| `T : TwistingData N W R` | structure at `TwistingData.lean:25-34` | Fixes `p,o₀`, maps `ι_s : W →+* R`, a parity `isEven`, and `w : R`, with `p` prime, `5 ≤ P`, `w² = p`, the Frobenius congruences, alternating parity, and `#ResidueField(W) = q`. |
| `P`, `q` | abbreviations at `TwistingData.lean:41-45` | `P = p^o₀` and `q = P^N`. |
| `i : ZMod N` | argument at `RootLemma.lean:88` | The distinguished letter. |
| `a,a' : Fin k`, `ha` | implicit variables at lines 20 and 56, argument at line 88 | Two different matrix indices. |
| `τ`, `hτ` | arguments at lines 88-91 | Labels matrix indices; `hτ : τ a = τ a'` puts the root transvections in the Levi subgroup defined at `ExtendColumns.lean:173-176`. |
| `c`, `hc` | arguments at lines 88-91 | Real variable weights with increments in `[0.4,1.6]`. |
| `f`, `α`, `l`, `h`, `h0` | lines 88-91 | A multivariable polynomial, a finitely supported exponent, a natural valuation threshold, the uniform translate bound, and nondivisibility of the selected coefficient. |
| `gaussFiltration`, `adicFiltration` | `RootLemma.lean:36-54` | `adicFiltration(w,t)` consists of elements divisible by `w^⌈t⌉₊`; a polynomial is in the Gauss level `b` exactly when its coefficient at `β` lies in the coefficient filtration at level `b-weight(c,β)`. |
| `polyAction` | `TwistingData.lean:53-61`, expanded on variables at lines 126-129 | Linear action on variables, using `ι_s(g)` at even letters and inverse transpose at odd letters. |
| `excessWeight` | `TwistingData.lean:79-82` | The signed root weights whose weighted sum is the target. |
| `levi` | `Lib/General/LinearAlgebra/ExtendColumns.lean:173-176` | Matrices whose `(i,j)` entry vanishes when `τ i ≠ τ j`. |
| `transvectionGL` | `Lib/General/Groups/ValuationPair.lean:138-141` | The unipotent matrix `1 + aE_{ij}` and its inverse `1 - aE_{ij}`. |

The only field used for scalar algebra is `ℝ`. Quotient-ring divisibility, not a field inverse in `R`, proves coefficient vanishing.

### 2.2 Local constructions in the target proof

The following are the source's local declarations, not guessed external notation. Write `X_s = x_s` and `Y_s = y_s` only as reading aids.

| Lean object | Location | Exact role |
|---|---|---|
| `y`, `x` | `RootLemma.lean:92` | `y_s = T.rootVar a a' s` and `x_s = T.rootVar a' a s`; `rootVar` is at `TwistingData.lean:76-77`. |
| `π` | line 92 | Replaces `y_i` by `x_i` and fixes every other variable. |
| `hm` | lines 93-94 | The exponent identity `mapDomain π β + single(y_i,β(y_i)) = β + single(x_i,β(y_i))`, used to recover an exponent from its merged image and its `m`-weight. |
| `g r` | line 95 | A swap followed by a transvection with parameter `-r` at even `i` and `r` otherwise. |
| local `σ` | line 96 | Swaps `x_s` and `y_s` and fixes off-root variables. To avoid confusing it with a type parameter, call it `sw` below. |
| `f1`, `hs`, `ω` | lines 97-100 | `f1` is the identity-translate Gauss bound, `hs` instantiates `five_mul_P_pow_le_q`, and `qω = c(y_i)-c(x_i)` with `ω > 0`. |
| `ε` | line 101 | A sign at each `y_s` and zero elsewhere. It is `-1` when `s` and `i` have the same parity and `1` otherwise. |
| `cs` | lines 102-104 | The exhaustive variable case split: a variable is `y_s`, `x_s`, or off every root variable; when `s ≠ i`, also `y_s ≠ y_i` and `5 ≤ P_s`. |
| `m` | line 105 | `m(x_s) = qP_s` and zero elsewhere, where `P_s = P^((s-i).val)`. |
| `e` | line 106 | `e(y_i) = q`, `e(y_s) = P_s` for `s ≠ i`, and zero elsewhere, using `one_add_val_sub_one_sub` at `TwistingData.lean:144-145`. |
| `χ` | line 107 | Main substitution, `z ↦ t^(m z) X_(π z)`. |
| `η` | lines 108-109 | Cross substitution, with an `e(sw z)` power of `t`, variable `sw z`, and a sign that vanishes at letter `i`. |
| `d`, `G` | lines 110-111 | `d(u,v,z) = c(z)-v(z)u`; `G(u,v)` is the iterated Gauss filtration with `t` of weight `u` and outer variable `z` of weight `d(u,v,z)`. |
| `ag` | lines 112-116 | Computes `polyAction(g r)(X z) = X(sw z) + C(ε z * ι_(z.2) r)X z`. |
| `A`, `D` | lines 117-118 | `A` is the infinity filtration for `aeval(χ-η) f`; `D` is the stronger filtration for its difference from `aeval χ f`. |
| `l2` | lines 119-123 | The Frobenius-error bound with valuation gain `2`. |
| `u` | line 124 | `MvPolynomial.uniqueAlgEquiv R Unit`, identifying one-variable multivariable polynomials with `Polynomial R`. |
| `S` | lines 125-134 | The shifted finite-point filtration. Only `S.1` enters the remaining proof. |
| `V` | lines 135-140 | Converts one iterated-Gauss membership and a strict numerical inequality into vanishing modulo `w^(l+1)` of any selected coefficient. |
| unnamed quotient and auxiliary polynomial | lines 141-146 | I call them `Q` and `Φ`: `Q = R ⧸ Ideal.span {w^(l+1)}` and `Φ` is the quotient map of `u((aeval(χ-η) f).coeff(mapDomain π α))`. |
| `E`, `M` | expository abbreviations for lines 141-146 | `E = weight e α` and `M = weight m α`. These are natural numbers, cast to real numbers only in the final normalization. |

## 3. Why this step is needed and what uses it

The lemma turns a least term under all Levi translates into a root-by-root linear constraint on its exponent. That is the bridge from valuation minimality to the geometry of the exponent polytope.

There are two direct compact-source uses:

1. `Counting.lean:108-115` applies `T.root_lemma` at the other roots after putting the relevant translates into a Gauss filtration. The resulting excess inequalities feed the subsequent `excessWeight_dotProduct_permStep` calculation at lines 118-126.
2. `ElementaryDivisors.lean:118-134` chooses a term minimizing valuation plus a weight, applies `T.root_lemma` at lines 128-131, and uses the resulting inequality in the elementary-divisor estimate at lines 132-134.

Alpöge's compact header at `RootLemma.lean:3-6` already supplies the motivating description: a least term satisfies linear inequalities by Stepanov's count of zeros against degree. The statement comment at lines 83-87 gives the same role in terms of Frobenius inequalities. Those comments, rather than an external proof outline, motivate this expansion.

## 4. The idea before the algebra

Pair the root variables in every letter. The main substitution attaches a large power of a new variable `t` to every `X_s` and merges `Y_i` into `X_i`. The cross substitution records the smaller companion terms. The chosen powers make the total weight of every main term visible either at infinity or at each finite shift.

At infinity, filtration forces all coefficients above degree `M` to vanish. At each of the `q` residue-class points, the transformed polynomial has a zero of order at least `E`. Nondivisibility of the original coefficient is exactly what keeps the top coefficient nonzero modulo `w^(l+1)`, so the auxiliary polynomial is not the zero polynomial. Thus `Eq ≤ M`. The definitions of `e` and `m` turn this into nonpositive excess.

The `1/20` allowance pays for replacing the main substitution by the substitution containing cross terms. Frobenius congruences pay for changing Levi frames at the finite points, with a valuation gain of `2`. This is the mechanism advertised in Alpöge's file comments, not an appeal to a generic cup estimate or a projective-line theorem with unmatched hypotheses.

## 5. Complete calculation at the declared dependency level

Put

$$
\Delta_s=c(y_s)-c(x_s),\qquad \omega=\frac{\Delta_i}{q},\qquad
P_s=P^{(s-i).\mathrm{val}},\qquad b=l+\operatorname{weight}(c,\alpha).
$$

`T.one_lt_q` at `TwistingData.lean:105` gives `q > 1`, so the construction at lines 97-99 obtains exactly `qω = Δ_i`. The lower bound in `hc i` gives `ω > 0`. `hs` is `T.five_mul_P_pow_le_q` at lines 147-148, hence `5P_s ≤ q`. If `s ≠ i`, then `(s-i).val ≠ 0`, so `P_s ≥ P ≥ 5`.

### 5.1 The two prior general lemmas, with their actual inputs and outputs

**Substitution.** `aeval_sub_mem_of_gaussFiltration`, `RootLemma.lean:70-81`, takes

1. `f ∈ gaussFiltration F c b`;
2. for every variable `z`, `χ(X_z) ∈ G(c z)`;
3. for every `z`, `ψ(X_z)-χ(X_z) ∈ G(c z+1/20)`;
4. coefficient inclusions `F(s) → G(s)` under the algebra map.

It returns the ordered pair

$$
\psi f\in G(b),\qquad \psi f-\chi f\in G(b+1/20).
$$

Its proof is induction on `f`. Constants use item 4. Addition uses additivity. In the `pX_z` case, `p` belongs to the Gauss level `b-c z`, since

$$
\operatorname{weight}(c,\beta+\operatorname{single}(z,1))
=c z+\operatorname{weight}(c,\beta).
$$

Multiplicativity of `IsRealFiltration`, lines 64-68, gives the main product at level `b`. The difference is

$$
(\psi p-\chi p)\chi(X_z)+\psi p\,(\psi(X_z)-\chi(X_z)),
$$

whose two summands lie at level `b+1/20`. This is the full content used below, with `χ` and `ψ` instantiated separately at infinity and with `ψ = χ` at a finite point.

**Zeros against degree.** `stepanov_count`, lines 24-34, takes a ring hom `ι : W →+* R`, a nonzero `Φ : R[X]`, a natural `E`, and, in this quantifier order,

$$
\forall r:W,\quad X^E\mid \operatorname{taylor}(\iota r)\Phi.
$$

It concludes `E * Nat.card(ResidueField W) ≤ Φ.natDegree`. For each residue class, choose a lift. If two classes differ, the difference of their lifts is a unit in the local ring and remains a unit after `ι`. Therefore the polynomials `(X-C(a_ξ))^E` are pairwise coprime by `isCoprime_X_sub_C_of_isUnit_sub`. Their product divides `Φ` by `Fintype.prod_dvd_of_coprime`. It is monic of degree `E * q`, using `monic_prod_X_sub_C`, so `Monic.not_dvd_of_natDegree_lt` gives the inequality. The infinite-residue-field branch has `Nat.card = 0`; the present `T.card_residueField` instead identifies the count with the positive `q`.

### 5.2 All variable forms and both substitutions

For `s ≠ i`, write `ε_s = ε(y_s) ∈ {1,-1}`. The definitions at lines 92 and 101-109 give the following exhaustive table. The off-root row means `z ≠ y_t` and `z ≠ x_t` for every `t`.

| case | `χ z` | `η z` | `m z` | `e z` |
|---|---|---|---:|---:|
| `z = y_i` | `X_(x_i)` | `0` | `0` | `q` |
| `z = x_i` | `t^q X_(x_i)` | `0` | `q` | `0` |
| `z = y_s`, `s ≠ i` | `X_(y_s)` | `ε_s X_(x_s)` | `0` | `P_s` |
| `z = x_s`, `s ≠ i` | `t^(qP_s) X_(x_s)` | `ε_s t^P_s X_(y_s)` | `qP_s` | `0` |
| off-root `z` | `X_z` | `0` | `0` | `0` |

Also `sw(x_s)=y_s`, `sw(y_s)=x_s`, and `sw(z)=z` off the root. This table is the explicit content of the six `cs` branches generated by lines 132-134: `s=i` or `s≠i`, followed by `y_s`, `x_s`, or off-root.

### 5.3 Infinity: constructing `A` and `D`

A monomial `r t^n X_z` has total weight

$$
c z-v(z)u+nu
$$

in `G(u,v)`. If `r` is `1` or `-1`, membership at a requested level follows from the corresponding weight inequality; a zero coefficient is automatic.

For the main substitution at `u=-ω`, `v=m`, the weights are:

| case | weight of `χ z` in `G(-ω,m)` | comparison with `c z` |
|---|---:|---|
| `y_i` | `c(x_i)+qω` | equal to `c(y_i)` because `qω=Δ_i` |
| `x_i` | `c(x_i)+qω-qω` | equal to `c(x_i)` |
| `y_s` | `c(y_s)` | equal |
| `x_s` | `c(x_s)+qP_sω-qP_sω` | equal |
| off-root | `c z` | equal |

Thus the first substitution premise of `aeval_sub_mem_of_gaussFiltration` holds exactly. In both the infinity and finite applications, the coefficient-inclusion premise is the default argument at lines 72-73: iterated `C` maps and two uses of `monomial_mem_gaussFiltration` send an adic coefficient level to the same iterated-Gauss level.

For `-η z`, the nonzero comparisons at level `c z+1/20` are:

* At `y_s`, `s≠i`, the outer variable is `x_s` and the weight is `c(x_s)+qP_sω`. Since `qP_sω=P_sΔ_i ≥ 5·0.4=2` and `Δ_s≤1.6`,

  $$c(y_s)+0.05\le c(x_s)+qP_sω.$$

* At `x_s`, the weight of `ε_s t^P_s X_(y_s)` is `c(y_s)-P_sω`. Since `5P_s≤q` and `Δ_i≤1.6`,

  $$P_s\Delta_i/q\le1.6/5=0.32.$$

  Consequently `Δ_s-P_sΔ_i/q ≥ 0.4-0.32=0.08`, so

  $$c(x_s)+0.05\le c(y_s)-P_sω.$$

The `y_i`, `x_i`, and off-root cross terms are zero. Applying the substitution lemma to `f1`, obtained from `h 1 (one_mem _)`, therefore yields exactly

$$
A:\ \mathfrak p:=\operatorname{aeval}(\chi-\eta)f\in G(-\omega,m)(b),
$$

$$
D:\ \mathfrak p-\operatorname{aeval}(\chi)f\in G(-\omega,m)(b+1/20).
$$

These are the two components produced at lines 117-118.

### 5.4 The Frobenius error `l2`

For a variable `z`, `r:W`, and natural `n`, let `L_(z,r,n)` be the outer monomial at `z` with coefficient

$$
C(\iota_{i+n}r)+X^{P^n}-(X+C(\iota_i r))^{P^n}.
$$

By `add_pow_prime_pow_eq'` for the prime `T.p`, `p` divides the difference between `(X+C(ι_i r))^(P^n)` and `X^(P^n)+C(ι_i r)^(P^n)`. By `T.frobenius_pow_congr` at `TwistingData.lean:108-109` and `map_dvd C`, `p` also divides `C(ι_(i+n)r)-C(ι_i r)^(P^n)`. Subtraction shows that `p` divides every coefficient of the displayed error.

Now `T.w_sq` at `TwistingData.lean:31` says `w²=p`. For the coefficient of `t^j`, the residual inner level is `2-jω≤2`, since `ω>0`. Thus `pow_dvd_pow` upgrades `w²` divisibility to the exact adic level requested. `C_dvd_iff_dvd_coeff` converts polynomial divisibility to coefficientwise divisibility. Hence

$$
l2:\quad L_{z,r,n}\in G(\omega,e)(d(\omega,e,z)+2),
$$

which is `RootLemma.lean:119-123`. No characteristic-zero or domain assumption on `R` is used.

### 5.5 Finite shifts: constructing `S`, including every case

Let `Sh_r` be the coefficient shift `t ↦ t+ι_i r` in lines 125-126 and let

$$
B_r=Sh_r\circ\operatorname{aeval}(\chi-\eta)\circ T.\operatorname{polyAction}(g r).
$$

Since `g r` is in the Levi subgroup, `h (g r)` supplies the Gauss bound for `polyAction((g r)⁻¹)f`. Applying `B_r` cancels the two mutually inverse polynomial actions. Thus the substitution lemma, with both its main and comparison substitutions equal to `B_r`, gives

$$
S.1:\quad Sh_r(\mathfrak p)\in G(\omega,e)(b).
$$

It remains to expand the variable premise `B_r(X_z)∈G(ω,e)(c z)`. The identity `ag`, proved from `polyAction_X`, `letterMatrix_apply`, `transvectionGL`, and the parity cases, gives

$$
T.\operatorname{polyAction}(g r)(X_z)=X_{sw(z)}+C(\varepsilon z\,\iota_{z.2}r)X_z.
$$

Direct substitution yields the exact error formula used by `Eq.subst` at lines 127-129:

$$
B_r(X_z)=(\chi-\eta)(sw z)
-L_{sw(z),|\varepsilon z|r,N+(z.2-i).\mathrm{val}}
+\varepsilon z\,L_{z,r,(z.2-i).\mathrm{val}}.
$$

Here `P^(N+(s-i).val)=qP_s` and `i+N+(s-i)=s` in `ZMod N`. Evaluating this formula in all cases gives:

| case | `B_r(X_z)` |
|---|---|
| `z=y_i` | `((t+ι_i r)^q-ι_i r)X_(x_i)` |
| `z=x_i` | `X_(x_i)` |
| `z=y_s`, `s≠i` | `((t+ι_i r)^(qP_s)-ι_s r)X_(x_s) + ε_s(ι_s r-(t+ι_i r)^P_s)X_(y_s)` |
| `z=x_s`, `s≠i` | `X_(y_s)-ε_s X_(x_s)` |
| off-root `z` | `X_z` |

For the first term `(χ-η)(sw z)`, the memberships are as follows.

* `z=y_i`: its weight is `c(x_i)+qω=c(y_i)`, exactly the target.
* `z=x_i` and off-root `z`: the weight is exactly `c z`.
* `z=y_s`, `s≠i`: the term `t^(qP_s)X_(x_s)` has weight `c(x_s)+P_sΔ_i`, at least `c(y_s)` because `P_sΔ_i≥2≥Δ_s`. In the cross term `ε_s t^P_s X_(y_s)`, the outer weight contributes `-P_sω` and `t^P_s` contributes `+P_sω`, so its weight is exactly `c(y_s)`.
* `z=x_s`, `s≠i`: the term `X_(y_s)` has weight `c(x_s)+Δ_s-P_sΔ_i/q`, at least `c(x_s)` because the difference is at least `0.08`. The companion `ε_s X_(x_s)` has exactly weight `c(x_s)`.

For the two error terms, antitonicity requires:

* at `y_i`, `Δ_i≤2` for both directions;
* at `y_s`, `Δ_s≤2` for the exchanged term and `P_sΔ_i/q≤2` for the self term;
* at `x_s`, `P_sΔ_i/q≤Δ_s+2` for the exchanged term and `0≤2` for the self term;
* at `x_i` and off-root, only `0≤2`.

All follow from `Δ_s≤1.6` and `P_sΔ_i/q≤0.32`. This completes every goal discharged by lines 127-134, rather than citing the tactic block as a black box.

### 5.6 The coefficient engine `V` and the exact role of `hj`

Let `g` temporarily denote any outer polynomial in `G(t,v)(s)`, and let `C=weight c α`, `V_wt=weight v α`. The hypothesis

$$
K:\quad \forall z,\ d(t,v,\pi z)=d(t,v,z)
$$

makes the outer weight invariant under the merge. Both instantiations satisfy `K`: at infinity, `d(-ω,m,x_i)=c(x_i)+qω=c(y_i)=d(-ω,m,y_i)`; at a finite point, `d(ω,e,y_i)=c(y_i)-qω=c(x_i)=d(ω,e,x_i)`. Every other variable is fixed by `π`.

Using `Finsupp.sum_mapDomain_index` and `K` gives the explicit weight identity

$$
\operatorname{weight}(d(t,v),\operatorname{mapDomain}\pi\,\alpha)
=C-V_{wt}t.
$$

The Gauss hypothesis `h`, at outer exponent `mapDomain π α` and inner exponent `single () j`, therefore gives divisibility of the selected coefficient by

$$
w^{\left\lceil s-(C-V_{wt}t)-jt\right\rceil_+}.
$$

The strict source hypothesis is exactly

$$
hj:\quad l<s-(C-V_{wt}t)-jt.
$$

`lt_ceil` turns it into `l+1≤⌈...⌉₊`, and `pow_dvd_pow` gives divisibility by `w^(l+1)`. `Ideal.Quotient.eq_zero_iff_dvd` and `MvPolynomial.coeff_uniqueAlgEquiv` then convert this into the coefficient-zero statement in `Q`. This is the entire content of `V` at lines 135-140; the default `rify` and `nlinarith` merely discharge the following three numerical instances.

### 5.7 All three uses of `V`: degree, finite roots, and `D`

**Degree from `A`.** Take level `s=b`, `v=m`, and `t=-ω`. The expression in `hj` simplifies to

$$
b-(C+M\omega)+j\omega=l+(j-M)\omega.
$$

For `j>M`, this exceeds `l` because `ω>0`. Hence every quotient coefficient of `Φ` in degree `j>M` vanishes. `Polynomial.natDegree_le_iff_coeff_eq_zero` gives

$$
\Phi.\operatorname{natDegree}\le M.
$$

**Zeros from `S.1`.** Take level `s=b`, `v=e`, and `t=ω`. The expression in `hj` is now

$$
b-(C-E\omega)-j\omega=l+(E-j)\omega.
$$

For `j<E`, it exceeds `l`. After `Polynomial.map_taylor`, `coeff_map`, and the identification of `Sh_r` with Taylor expansion, `Polynomial.X_pow_dvd_iff` yields, for every `r:W`,

$$
X^E\mid \operatorname{taylor}((Q.\mathrm{mk}\circ\iota_i)r)\Phi.
$$

This is the exact root input to `stepanov_count`.

**Top coefficient from `D`.** Take `s=b+1/20`, `v=m`, `t=-ω`, and `j=M`. The expression in `hj` simplifies to

$$
b+1/20-(C+M\omega)+M\omega=l+1/20.
$$

Thus `V M D` says that the degree-`M` coefficient of `mathfrak p-aeval(χ)f` is zero in `Q`. This is the precise and only final use of `D`.

### 5.8 The main-substitution coefficient and nonvanishing

For a monomial `monomial β r`, `aeval χ` gives

$$
\operatorname{monomial}(\operatorname{mapDomain}\pi\,\beta)
\bigl(\operatorname{monomial}(\operatorname{single}(() ,\operatorname{weight}(m,\beta)))r\bigr).
$$

This follows by `aeval_monomial`, `monomial_pow`, `monomial_sum_prod`, and `single_finsetSum`, the identities invoked at lines 147-150. For `u` and coefficient extraction, `coeff_uniqueAlgEquiv` identifies the inner degree with `weight m β`.

To show that only `β=α` contributes at outer exponent `mapDomain π α` and inner degree `M`, use `hm` at lines 93-94:

$$
\operatorname{mapDomain}\pi\,\beta+
\operatorname{single}(y_i,\beta(y_i))
=\beta+\operatorname{single}(x_i,\beta(y_i)).
$$

Applying `weight m` and using `m(y_i)=0`, `m(x_i)=q` gives

$$
\operatorname{weight}(m,\operatorname{mapDomain}\pi\,\beta)
=\operatorname{weight}(m,\beta)+q\,\beta(y_i).
$$

If the merged exponents agree and `weight m β=weight m α=M`, this identity for `β` and `α` yields `qβ(y_i)=qα(y_i)`. Since `q≠0` from `T.prime.ne_zero`, `β(y_i)=α(y_i)`. Substitution into the two `hm` identities and additive cancellation then yields `β=α`.

The monomial case plus the additive induction `f.induction_on'` therefore proves the exact top-coefficient identity

$$
\bigl(u((\operatorname{aeval}\chi f).\operatorname{coeff}
  (\operatorname{mapDomain}\pi\,\alpha))\bigr).\operatorname{coeff}(M)
=f.\operatorname{coeff}(\alpha).
$$

If `Φ=0`, its degree-`M` coefficient is zero in `Q`. `V M D` then makes the degree-`M` coefficient of the main substitution zero in `Q`, and the identity above gives `f.coeff α=0` in `Q`. By `Ideal.Quotient.eq_zero_iff_dvd`, this says `w^(l+1)∣f.coeff α`, contradicting `h0`. Hence `Φ≠0`. This is the nonvanishing argument at lines 141 and 146-154, not merely an assumption that some generic auxiliary polynomial is nonzero.

### 5.9 The count and output normalization

Now `stepanov_count` applies with ring map `(Ideal.Quotient.mk _).comp (T.ι i)`, polynomial `Φ`, multiplicity `E`, the nonzero proof just given, and the finite-root proof from `S.1`. It gives

$$
E\,\operatorname{Nat.card}(\operatorname{ResidueField}W)
\le \Phi.\operatorname{natDegree}.
$$

Using `T.card_residueField`, the quotient polynomial degree bound from `A`, and the definition of `q`, this becomes the natural-number inequality

$$
Eq\le M.
$$

Finally, directly from `TwistingData.excessWeight` and the local definitions of `e` and `m`,

$$
e(z)=\text{the first numerator of }excessWeight(z),
\qquad m(z)=q\cdot\text{the second numerator of }excessWeight(z).
$$

Linearity of `Finsupp.weight` and `q>0` therefore give

$$
\operatorname{weight}(excessWeight,\alpha)
=\frac{E}{q}-\frac{M}{q^2}
=\frac{Eq-M}{q^2}\le0.
$$

There is no `q-1` denominator in the compact target. The `field` simplification at lines 144-145 is real-field arithmetic only. This completes `TwistingData.root_lemma` at the stated dependency level.

## 6. Computed real-number toy example

**Toy arithmetic only, not a model of `TwistingData`, not an existence witness, and not a vacuity proof.** Take `P=5`, two letters, `q=25`, `s≠i`, and hence `P_s=5`. Let a toy exponent have coefficients

$$
\alpha(y_i)=1,\qquad \alpha(y_s)=1,\qquad \alpha(x_s)=7,
$$

and zero elsewhere. The actual weight formulas give

$$
E=q+P_s=25+5=30,\qquad M=qP_s\cdot7=25\cdot5\cdot7=875.
$$

The count against degree is therefore

$$
Eq=30\cdot25=750\le875=M.
$$

The normalized excess is the exact real number

$$
\frac{E}{q}-\frac{M}{q^2}
=\frac{30}{25}-\frac{875}{625}
=1.2-1.4=-0.2=-\frac15\le0.
$$

For the substitution inequalities, take `Δ_i=Δ_s=0.4`. Then `ω=0.4/25=0.016`, and

$$
qP_sω=25\cdot5\cdot0.016=2,\qquad
P_sΔ_i/q=5\cdot0.4/25=0.08.
$$

Thus the first nonzero comparison has gain `2`, more than `Δ_s+0.05=0.45`, and the other has remaining gain `Δ_s-0.08=0.32`, more than `0.05`. These are direct numerical instances of the proof, not an assertion that the toy determines the real scales.

`RootToy.py` computes these values with exact rational arithmetic and writes `RootToy.log`. Independently, the final `norm_num` examples in `RootLemmaChecks.lean` verify the integer count, the real-number identity `-1/5`, and the two cross-term constants.

## 7. What breaks when a hypothesis is removed

* **Distinct root indices `ha`.** The `transvectionGL ha` term cannot be formed when `a=a'`. Independently, `x_s` and `y_s` would no longer be disjoint, so the swap, the values of `m` and `e`, and the uniqueness argument based on `hm` all lose their meaning.
* **Levi compatibility `hτ`.** Without `τ a=τ a'`, `g r` need not be in `levi W τ`, so `h (g r)` and hence `S.1` are unavailable. Infinity via `f1` survives, but the finite zeros do not.
* **The uniform translate hypothesis `h`.** Dropping the identity instance removes `f1`, hence both `A` and `D`. Dropping the instances at `g r` removes `S.1`. `V` cannot produce divisibility without a Gauss input.
* **Nondivisibility `h0`.** If `w^(l+1)` divides `f.coeff α`, the displayed argument permits `Φ=0`. `stepanov_count` explicitly requires a nonzero polynomial. The degree bound alone does not rule out the zero polynomial, whose coefficients carry no root information.
* **The lower increment bound `0.4≤Δ_s`.** At `i`, it gives `ω>0`, which makes every `hj` strict and makes `2-jω≤2`. At `s≠i`, it gives `P_sΔ_i≥2` and the positive margin `Δ_s-P_sΔ_i/q`. With `ω=0`, the `hj` inequalities collapse to non-strict equalities; with negative `ω`, their directions reverse.
* **The upper increment bound `Δ_s≤1.6`.** The `y_s` comparison uses `P_sΔ_i≥2≥Δ_s+0.05`; the `y_i` and exchanged error comparisons use `Δ_i,Δ_s≤2`; the estimate `P_sΔ_i/q≤0.32` also uses `Δ_i≤1.6`. Removing the upper bound invalidates these explicit gains.
* **Prime and Frobenius fields of `T`.** Without primality of `p`, `add_pow_prime_pow_eq'` is unavailable. Without `frobenius_congr`, the constant part of `l2` is uncontrolled. Without `w²=p`, divisibility by `p` supplies only one unit of the required two units of `w`-adic filtration.
* **The size and cardinality fields of `T`.** Without `5≤P` and `five_mul_P_pow_le_q`, the constants `2`, `0.32`, and `0.08` cannot be obtained. Without `card_residueField`, Stepanov counts `Nat.card(ResidueField W)` rather than the `q` appearing in the output normalization.
* **Alternating parity and the root action.** The formula `ag`, the signs `ε_s`, and the evaluation of `B_r(X_z)` depend on `letterMatrix` using inverse transpose at alternate letters. Removing `isEven_succ` breaks these computations.
* **Locality of `W`.** The proof that distinct residue classes give coprime linear factors uses a lift whose difference is a unit. For a general commutative `W`, the factors need not be coprime and multiplicities cannot simply be added.
* **Commutativity.** `MvPolynomial` evaluation, the multiplicative Gauss filtration, Taylor expansion, and the quotient-ring formulation all use the commutative-ring structures stated by the source. No stronger field assumption on `R` can be silently substituted for them.
* **Zero denominator checks.** Division is by real `q` or `q²`, justified by `T.one_lt_q`. Cancellation of `qβ(y_i)=qα(y_i)` uses natural `q≠0` from primality of `p`. Neither cancellation is valid without those facts.

## 8. Remaining deep inputs and verification limits

At the declared dependency level, no external deep theorem is invoked without an exact input and output. The two substantial prior Lean declarations are `aeval_sub_mem_of_gaussFiltration` at `RootLemma.lean:70-81` and `stepanov_count` at lines 24-34; their induction and product-of-coprime-factors proofs are included in Section 5.1. The remaining named inputs are the explicit `TwistingData` fields and earlier declarations `one_lt_q`, `frobenius_pow_congr`, `polyAction_X`, `one_add_val_sub_one_sub`, and `five_mul_P_pow_le_q` at `TwistingData.lean:105-109,126-129,144-148`. Their statements have been instantiated above, not treated as background slogans.

The still-deep tasks are outside this local declaration: constructing useful `TwistingData` instances with the required Frobenius and residue-cardinality fields, and proving the consumer-specific Gauss and minimality hypotheses at `Counting.lean:109-115` and `ElementaryDivisors.lean:121-131`. This report does not claim to close those arguments or any downstream entry. It also does not verify literature attributions mentioned in the file header, since none is needed as a proof input here.

`RootLemmaChecks.lean` is a module-independent Lean check of the real normalization, the sign deduction, the cross inequalities, the error inequalities, and the toy constants. It compiled under installed Lean 4.33.1 with empty final diagnostics; see `RootLemmaChecks.log`. One earlier proof-script factor-order failure is retained verbatim in `RootLemmaChecks-attempt1.log` and documented in `attempts.md`. These small checks and the numerical script do not constitute a compact 4.35 replay or an independent review of the source proof.
