# Phase 4 report: `ch3-ribet`

## 1. Chosen label, blocker, and outcome

**Label:** `ch3-ribet` (`ribet_first_order`).

**Source blocker.** Expand `src/New/Selmer/RibetFirstOrder.lean:167-245`: the character-channel relations `B`, the Fitting-ideal elements `Gamma`, the block matrices `M`, the low-degree coefficient identity `H`, and the final valuation calculation. In particular, the existing prose does not explain the normalization by `C`, the factor `C ^ #s`, the ordered-product/support argument, or how the coefficient of `prod X_j` becomes the displayed valuation budget.

**Outcome.** The block-determinant/Fitting-ideal/coefficient/valuation core at lines 185-245 is expanded below, including an exact closed formula for the constructed coefficient. One earlier subcalculation remains: the normaliser/nonunit identity inside `B` at lines 171-184, especially the `K`/`linear_combination` step at lines 178-184, has not been independently expanded to the same standard. The recommendation therefore remains **INFERRED**, with that calculation as the smallest precise residual.

There is also a correction to the earlier prose statement: the common losses are **outside** the sum over character channels. The source proves

$$
 v(c)\le b_0+\sum_e b_e
 +t\Bigl(\sum_v v(o_v(1))+2|s|v(C)\Bigr)
 +(|J|+1)v(C),
$$

not `b0 + sum_e (b_e + t * (...) + (|J|+1) * v(C))`. A Lean parser check is in `parse-check.lean`.

## 2. Verification scope and sources

I read the pinned compact source at commit `72fead102f663d5c7a407964a13dc0cf9d977207` (checked with `git rev-parse`), the Phase 2 call map, the Phase 3 entry, `GAPS.md`, the article, and the saved accepted source

`.scratch/rh-grh-readable/selected-proofs/24472fde-bc4d-59a7-a02f-455d03578992.solution.lean`.

The accepted artifact contains the same argument under the internal name `ribet_first_order_oai`; a readable extraction is saved here as `accepted-first-order.lean`. I did **not** replay the full compact build. This report is an exposition/source analysis, not a new proof of RH/GRH and not a new kernel verification. No external Ribet literature or theorem/page match is needed for the deductions below: the external-looking inputs used here are explicitly stated internal Lean lemmas, not appeals to a citation.

## 3. Corrected plain statement

### 3.1 Objects and quantifiers

Let `O` be a DVR, `L` a commutative `O`-algebra, and let `Y` and `J` be finite, with `J` linearly ordered. Put

$$
 \Lambda=O[X_j:j\in J],\qquad v=\operatorname{addVal}_O.
$$

There are a group `G`, multiplicative matrix-valued maps `u_x:G\to M_\sigma(O)` for `x:Y`, a distinguished subset `\mathcal X\subseteq Y`, and a point `π : \mathcal X`. On `\mathcal X`, after reindexing by `epsilon`, each `u_x(g)` has block form

$$
 u_x(g)\sim \begin{pmatrix}\rho_x(g)&0\\0&
 \operatorname{diag}(\xi_e(g))_{e\in\operatorname{Fin}t}\end{pmatrix},
 \qquad \xi_0=1.
$$

The source assumes the spanning hypothesis `hρ`, scalar elements `γ_x,y_x` with `y_x-1` a unit, the trace-ideal hypothesis `h𝒥`, the tie hypotheses `hε,hC`, the annihilating-polynomial hypotheses `hδ,hH`, and the channel-cost hypothesis `hb`. Their exact uses are in Section 5.11; the following three definitions are essential to reading the conclusion.

**Trace ideal (`IsTraceIdeal`, lines 67-71).** The subalgebra `S` contains every variable `X_j` and all characteristic-polynomial coefficients of every `u_x(g)`. For every `g`, the family `p tr(u_x(g))` lies in `𝒥`. For every tie index `k`, the family

$$
 \operatorname{tr}((u_x(\tau_k)-1)u_x(g))
 -X_{k.1}\operatorname{tr}\bigl((((X-1)\varepsilon_{k.1})(u_x(\phi_k)))u_x(g)\bigr)
$$

also lies in `𝒥`. These are relations in the `S`-module `𝒥`, not merely numerical congruences.

**Ribet normaliser (`RibetCramer.lean:77-80`).** For finitely supported `n`, it is the group-algebra element

$$
 \omega=[\gamma_\pi a]-y_\pi[a]+p_0C\sum_g n_g[g].
$$

Paired with `u_x(g)-1` and followed by the determinant, it defines `β_x` by `hβ`.

**Conclusion predicate (`IsRibetElement`, lines 73-77).** Let

$$
 \Delta=\sum_j\operatorname{single}(j,1),
 \qquad X^\Delta=\prod_jX_j.
$$

There exist `c\in O` and `f\in S` such that:

1. the family of constant polynomials `x\mapsto \mathbf C(β_x)` lies in `S`;
2. `f\cdot \mathbf C(β)` lies in `𝒥`;
3. for **every** `x\in \mathcal X`, `β_x=0` and `[X^d]f_x=0` for **every** exponent `d<\Delta`;
4. at the distinguished point, `[X^\Delta]f_\pi=\operatorname{algebraMap}_{O\to L}(c)`.

Thus the statement is not just that some determinant vanishes. It specifies the first possibly nonzero coefficient, its value at one point, and the trace-ideal membership globally on `Y`.

### 3.2 Exact bound

With `I_e={j | ty(j)=e}`, the theorem supplies the above `c` with

$$
 \boxed{
 v(c)\le b_0+\sum_e b_e
 +t\Bigl(\sum_v v(o_v(1))+2|s|v(C)\Bigr)
 +(|J|+1)v(C).}
$$

All operations are those of the extended valuation range. In particular, no proof that `c`, `C`, or the scalar `a_sc` below is nonzero is silently inserted. Multiplicativity of `addVal` is used in its source-supported extended form.

### 3.3 The quantitative hypotheses, with their quantifier order

The elements `p,p₀` are assumed nonzero and `b₀<v(p₀)`. The initial length input `hb₀` is exactly

```lean
length O ↥(obeyingCocycles u (ρ π) p₀ ⊓ .pi (.range τ) ⊥ ⊓
  (LinearMap.proj (γ π)).ker) ≤ b₀
```

For every character channel `e` and tie index `k`,

$$
p\mid \varepsilon_{k.1}(\xi_e(\phi_k))-1,
\qquad
\prod_{i\in\{e\}^{\mathsf c}}(\xi_e(a)-\xi_i(a))\mid C.
$$

For every `v` and every `x`, `ξ_e(δ_v)=1` for all `e`, and evaluation of `o_v(X)(X-1)` at `u_x(δ_v)` is zero.

The channel hypothesis `hb` has the following meaning. Fix `e` and an `O`-module `Z`. Suppose every `c\in Z` is a cocycle modulo `p` for the scalar representation `ξ_e` and obeys the linear relations among the original deviations; suppose `c(δ_v)=0` for every `v`; and suppose that whenever `m` satisfies `c(g)=(ξ_e(g)-1)m` for all `g`, one also has `(ξ_e(a)-1)c(g)=0` for all `g`. Then `hb` gives **both**:

1. `HasTriangleCost Z τ φ I_e C (b e)`;
2. detection by `s`: every `c\in Z` with `c(g)=0` for all `g\in s` is itself zero.

Finally, `HasTriangleCost Z τ φ I C b` (lines 20-24) means that there is an `L` such that two conditions hold. First, for every `j\in I` and `c\in Z` vanishing on `L`, agreement of all earlier `τ`-pairs, and of earlier `φ`-pairs indexed in `I`, implies

$$
C\,c(\tau_{j,\mathrm{true}})=C\,c(\tau_{j,\mathrm{false}}).
$$

Second, for every submodule `S\le Z` of elements vanishing on `L`, if every `c\in S` vanishes at all `τ_k` and has equal values on every `φ`-pair indexed in `I`, then

$$
\operatorname{relLength}(Z,\operatorname{pi}(L)\bot)+
\operatorname{relLength}(S,\{x:Cx=0\})\le b.
$$

Here `relLength(A,B)` is the length of `A/(A∩B)`. These existential (`L`) and universal (`S,c,j`) quantifiers are part of the cost input, not conclusions proved by `ribet_first_order`.

## 4. Notation used in the derivation

To distinguish the group element `a` in the theorem from the scalar constructed at line 206, write

$$
 a_{\rm sc}=\Bigl(\prod_v o_v(1)\Bigr)C^{|s|}\in O.
$$

Write `X^{I_e}=\prod_{j\in I_e}X_j` and `X^{<e}=\prod_{ty(j)<e}X_j`. A bar denotes constant coefficient, for example `\bar\Gamma_e=\Gamma_e(0)`. Let

$$
 \iota:\Lambda\to L[X_j:j\in J]
$$

be coefficientwise application of `algebraMap O L`; this is the map hidden by `MvPolynomial.coeff_map` at lines 234-237.

The proof extends `u,\rho,\xi` to the group algebra `A=\Lambda[G]`, obtaining

$$
 \chi_x:A\to M_\sigma(\Lambda),\qquad
 \psi_x:A\to M_r(\Lambda),\qquad
 \eta_e:A\to\Lambda .
$$

The map `ψ_0` is `ψ_π` followed by `X_j\mapsto0` for all `j`.

## 5. Step-by-step derivation

### 5.1 The tying elements `k` and `q_e` (lines 107-121)

Induction over `x\in \mathcal X`, using a left inverse of the unit `y_x-1`, constructs `k\in A` such that

$$
 \eta_e(k)=1\quad(e<t),\qquad \psi_x(k)=0\quad(x\in \mathcal X).
$$

The induction multiplies by a unit multiple of `y_xI-U(γ_x)`. The factor kills `ψ_x` by `h₀`, while `hγ` makes its `η_e`-value a unit multiple of `y_x-1`.

The Lagrange nodal polynomials at the values `ξ_e(a)` give `q_e\in A` with

$$
 \eta_i(q_e)=\begin{cases}C,&i=e,\\0,&i\ne e.\end{cases}
$$

Existence of the required coefficient is exactly `hC`: the product of the nonzero character differences at `a` divides `C`. No distinctness or nonzero-divisor assumption beyond that divisibility is added.

### 5.2 Finite deviation coordinates and the relation module `N` (lines 122-150)

A finite set `s₀` spans the deviations `u(g)-1` as a module over the coefficient ring. The index type is `W\sqcup s₀\sqcup s`, and `V` sends coordinates to the corresponding group-algebra deviations `U(x_i)-1`. The finite-support vector `z` expresses every original deviation in these coordinates (`hz`). The normaliser `ω` is transported to these coordinates.

The module `N` is the preimage under `V` of the sum of:

* the span of elements whose every translated trace lies in `𝒥`; and
* right multiples of `V(v(ω))` by `ker(η₀)`.

Lines 135-148 prove six kinds of membership, denoted `le,hg,hx,hK,hτ,hω,hW`. They encode respectively vanishing `χ_x(V(r))`, the cocycle identity, coordinate relations, linear relations among the original deviations, the tie relation, multiplication of the normaliser by `U(g)-1`, and multiplication by `p`. These are the relations consumed by both the initial determinant and every character channel.

### 5.3 Initial determinant `B₀` and the master block identity (lines 151-169)

Surjectivity of `ψ₀` follows from `hρ` and `ψ₀(U(g))=ρ_π(g)`. The general lemma `exists_rows_addVal_det_le` (`BlockFittingBound.lean:14-30`) then gives a square matrix `B₀` whose rows lie in `N` and

$$
 v(\delta_0)\le b_0,\qquad
 \delta_0=\det\bigl(\operatorname{comp}(B_0\mapsto\psi_0(B_0))\bigr).
$$

The length input is `hb₀`; the defining relations of its cocycle/projection module are supplied by `hg,hK,hτ,hω,hx`. The strict condition `b₀<v(p₀)` required by the general lemma is exactly `hlt`.

For any matrix `ℳ` of the same shape, `R` and `D` give the determinant factorization

$$
 \boxed{
 \det\chi_x(ℳ)=\det\psi_x(ℳ)\prod_{e<t}\det\eta_e(ℳ),
 \qquad x\in \mathcal X.}
$$

Here `det` on `χ` and `ψ` includes the flattening `Matrix.comp`. The equality is just `hu`: after reindexing, the matrix is block diagonal with one `ρ` block and one `1\times1` block per character. Determinants are unchanged by the reindexing and multiply over blocks.

### 5.4 Character-channel verification and the residual (lines 170-193)

For each `e`, `E_e` evaluates a tuple through `η_e` and restricts to the non-`W` coordinates. The assertion `B` applies `hb` to the corresponding `formsMod` module. Its cocycle relation follows from `hg` and `hK`; vanishing at `δ_v` follows from `hx` and `hδ`. The peculiar scalar-torsion condition in `hb` is proved using `hω`, `hC`, the expansion of `ribetNormaliser`, `hy π`, and `hlt`.

The local-ring part of that last argument is clear: a sum of two nonunits cannot equal the unit `y_π-1`. The `p₀`-multiple is a nonunit because `hlt` forces `v(p₀)>0`. What remains insufficiently expanded in this report is the preceding explicit normaliser computation `K` and its combination with `hω` at lines 178-184 that identifies the other summand and gives its required annihilation relation. This is recorded as the residual in Section 7 rather than replaced by the phrase “Ribet's method applies.”

The output of `B`, together with `mem_of_forall_form_eq_zero`, next supplies relations `m`. Induction over the character set combines these relations into elements `ν_i\in N` with Kronecker-delta evaluations on the `s₀` block (`hn,hn'`). Finally `A_e` is row-vector multiplication by the matrix written at line 193: upper rows are the negatives of the evaluated `ν`-rows and the lower block is the identity. This is the matrix that makes the Schur-complement calculation in Section 5.6 possible.

### 5.5 Channelwise Fitting ideals and the low-support ideal (lines 194-205)

Let `𝔮` be the ideal of polynomials supported on exponents **not** below or equal to `Δ`:

$$
 P\in\mathfrak q\quad\Longleftrightarrow\quad
 [X^n]P=0\ \text{for every }n\le\Delta.
$$

This is `restrictSupportIdeal` applied to the complement of the lower set `Iic(Δ)`. Define

$$
 \mathfrak Q_e=\mathfrak q:(X^{<e})
 =\{P:PX^{<e}\in\mathfrak q\}.
$$

For each character channel, `exists_mem_fittingIdeal_block` (lines 30-55) yields `Γ_e\in\Lambda` such that

$$
 \boxed{v(\bar\Gamma_e)\le b_e+(|I_e|+|s|)v(C)}
$$

and `Γ_eX^{I_e}` belongs to the Fitting ideal of the channel relation module enlarged by `𝔮_e`. The four inputs checked at lines 197-204 are respectively: multiplication by `p`, the coordinate relations, the tie relation modulo `p` using `hε`, and the earlier-variable condition. If `i<j` and `j\in I_e`, then either `i\in I_e` or `ty(i)<e`; in the latter case multiplication by `X_i` lands in `𝔮_e`.

For clarity, the general Fitting-ideal lemma at lines 30-55 is not an unbounded black box. Its cost comes from two applications of `fittingIdeal.exists_cost_le_relLength`, one triangular iteration costing `C^{|I_e|}`, and the final `|s|` coordinate relations costing `C^{|s|}`. `HasTriangleCost` bounds the sum of the two relative lengths by `b_e`; hence the displayed valuation. The underlying definition `fittingIdeal N=span{det B | every row of B lies in N}` is at `FittingDuality.lean:213-215`.

Applying `fittingIdeal.sup_smul_top_le` gives decompositions

$$
 \boxed{\Gamma_eX^{I_e}=d_e+\zeta_e},\qquad
 d_e\in\operatorname{Fitt}(\mathcal N_e),\quad
 \zeta_e\in\mathfrak Q_e.
$$

Expanding `d_e` in the determinant generators of the Fitting ideal gives

$$
 \boxed{d_e=\sum_{\ell}w_{e\ell}\det B_{e\ell}}.
$$

The rows of `B_{e\ell}` have lifts `w'_{e\ell}` in `N`; this is the content of choices `B,h,e',w',k'` at lines 207-209.

### 5.6 The matrix `M` and its character determinant (lines 206-218)

For a choice `i=(i_e)` of one determinant generator in each channel, `M(i)` has three row blocks:

* at `v\in W`, the coordinate row supported at `v` with value `o_v(U(δ_v))`;
* at `s₀`, the rows `ν`;
* at `s`, the sum `∑_e q_e w'_{e,i_e}`.

Fix a character `i` (temporarily using the source's letter). Applying `η_i` produces a block matrix with the following structure:

1. On the `W` block it is diagonal. Indeed `hδ` gives `ξ_i(δ_v)=1`, hence
   \[
   \eta_i(o_v(U(δ_v)))=o_v(1).
   \]
   The determinant contributed by this block is `∏_v o_v(1)`.
2. The upper-right block after `W` is zero, so ordinary block-triangular determinants apply.
3. By `hn'`, the next diagonal block is the identity. The remaining determinant is therefore a Schur complement with respect to that identity.
4. The definition of `A_i`, the lifts `k'`, and `η_i(q_e)=Cδ_{ie}` identify that Schur complement as `C B_{i,j_i}`. There are no contributions from `e\ne i`, because `η_i(q_e)=0`.

Consequently

$$
 \det(CB_{i,j_i})=C^{|s|}\det B_{i,j_i}
$$

(the matrix has `|s|` rows), and the exact identity `e` at lines 212-218 is

$$
 \boxed{
 \det\eta_i(M(j))=\mathbf C(a_{\rm sc})\det B_{i,j_i},
 \qquad a_{\rm sc}=\Bigl(\prod_v o_v(1)\Bigr)C^{|s|}.}
$$

This explains a normalization absent from the old prose: the exponent is `|s|`, not `1`, because `C` multiplies an entire `s\times s` block.

### 5.7 Why `d_e` may be replaced by `Γ_eX^{I_e}` at low coefficients (lines 219-223)

The ordered-product identity (`Finset.prod_add_ordered`) states

$$
 \prod_e(d_e+\zeta_e)=\prod_e d_e+
 \sum_e\zeta_e\Bigl(\prod_{f<e}(d_f+\zeta_f)\Bigr)
                 \Bigl(\prod_{f>e}d_f\Bigr).
$$

For each summand,

$$
 \prod_{f<e}(d_f+\zeta_f)
 =\prod_{f<e}(\Gamma_fX^{I_f})
$$

is divisible by `X^{<e}`. Hence that summand is divisible by `ζ_eX^{<e}`, which lies in `𝔮` by `ζ_e\in𝔮_e`. Since `𝔮` is an ideal, the whole error term lies in `𝔮`. For **every** `D\in\Lambda`,

$$
 D\prod_e(\Gamma_eX^{I_e})-D\prod_e d_e\in\mathfrak q.
$$

Equivalently, `hd'` says

$$
 \boxed{
 [X^n]\Bigl(D\prod_e\Gamma_eX^{I_e}\Bigr)
 =[X^n]\Bigl(D\prod_e d_e\Bigr)
 \quad(n\le\Delta).}
$$

Finally, the fibers `I_e` partition `J`, so

$$
 \prod_eX^{I_e}=X^\Delta.
$$

This is the precise support argument that the previous exposition omitted.

### 5.8 Applying the Cramer construction (lines 224-230)

The earlier internal theorem `exists_ribet_element_cramer` (`RibetCramer.lean:40-46`) has two relevant outputs. First, `hS` gives the required constant-polynomial family `β` in `S`. Second, for each choice tuple `i`, with

$$
 h_i=k\Bigl(\prod_e w_{e,i_e}\Bigr)q_0,
 \qquad \mathcal M_i=B_0+k(M(i)-B_0),
$$

it supplies `f_i\in S` such that `f_i\mathbf C(β)\in𝒥`. Whenever the annihilation side condition holds, its value is

$$
 f_i(y)=\iota\Bigl(\det\chi_y(\mathcal M_i)
                           \operatorname{tr}\chi_y(h_i)\Bigr).
$$

For `y\in\mathcal X`, the side condition follows from the block form: `ψ_y(k)=0` kills the `ρ` block; `η_e(q_0)=0` for `e\ne0` kills the nontrivial character blocks; and the `ker η_0` assumption kills the remaining trivial-character block. Rows of `ℳ_i` lie in `N` by `hB₀`, `hn`, the determinant-generator lifts, and `hH`; the last verifies the `W` rows.

### 5.9 Summing all Cramer elements (lines 231-237)

On `\mathcal X`, evaluate the determinant and trace separately.

**Trace.** The `ρ` block is zero because `ψ_y(k)=0`. For `e\ne0`, `η_e(q_0)=0`. Since `η_0(k)=1`, `η_0(q_0)=C`, and scalars `w` are fixed by `η_0`, only the trivial character survives:

$$
 \operatorname{tr}\chi_y(h_i)=C\prod_e w_{e,i_e}.
$$

**Determinant.** Since `ψ_y(k)=0`, the `ρ` determinant is just

$$
 d_y:=\det\psi_y(B_0).
$$

Since `η_e(k)=1`, the `e` character block is `η_e(M(i))`, to which Section 5.6 applies. Thus

$$
 \det\chi_y(\mathcal M_i)
 =d_y\,a_{\rm sc}^{\,t}\prod_e\det B_{e,i_e}.
$$

Combining the two gives

$$
 f_i(y)=\iota\Bigl(d_y C a_{\rm sc}^{\,t}
 \prod_e(w_{e,i_e}\det B_{e,i_e})\Bigr).
$$

Now sum over all independent choices `i_e`. Finite distributivity (`Fintype.prod_sum`) turns the sum of products into a product of sums:

$$
 \begin{aligned}
 F(y):=\sum_i f_i(y)
 &=\iota\Bigl(d_y C a_{\rm sc}^{\,t}
   \prod_e\sum_\ell w_{e\ell}\det B_{e\ell}\Bigr)\\
 &=\iota\Bigl(d_y C a_{\rm sc}^{\,t}\prod_e d_e\Bigr).
 \end{aligned}
$$

Apply Section 5.7 with `D=d_y C a_{\rm sc}^{\,t}` and map coefficients by `ι`. This is exactly `H`: for `y\in\mathcal X` and `n\le\Delta`,

$$
 \boxed{
 [X^n]F(y)=\iota\Bigl([X^n]\bigl(d_y C a_{\rm sc}^{\,t}
 (\prod_e\Gamma_e)X^\Delta\bigr)\Bigr).}
$$

If `n<\Delta`, then `Δ\nleq n`; `coeff_mul_monomial'` therefore makes the right side zero. At `n=\Delta`, it is the constant coefficient of the factor before `X^\Delta`. At `y=\pi`, define

$$
 \boxed{c=\overline{d_\pi C a_{\rm sc}^{\,t}\prod_e\Gamma_e}
 =\delta_0\,C\,a_{\rm sc}^{\,t}\prod_e\bar\Gamma_e,}
$$

where `\bar d_\pi=\delta_0` because `ψ_0` is the zero-variable specialization of `ψ_\pi`. This is the coefficient hidden by the underscore in `H` and the first underscore of the final `exact`.

The final assembly is now immediate: `hS` supplies property 1; `F=\sum_i f_i` is in `S` and `F\mathbf C(β)=\sum_i f_i\mathbf C(β)\in𝒥`; and `β_y=0` on `\mathcal X` because the entire trivial-character column of the normaliser matrix is zero (`ξ₀=1`), so `det_eq_zero_of_column_eq_zero` applies. The coefficient assertions are the two cases just proved.

### 5.10 Valuation expansion and normalization (lines 241-245)

The scalar `a_sc` gives

$$
 v(a_{\rm sc})=\sum_v v(o_v(1))+|s|v(C).
$$

Multiplicativity of the constant coefficient and `addVal`, followed by `e₀` and `hl`, yields

$$
 \begin{aligned}
 v(c)
 &=v(\delta_0)+v(C)+t\,v(a_{\rm sc})
           +\sum_e v(\bar\Gamma_e)\\
 &\le b_0+v(C)
   +t\Bigl(\sum_v v(o_v(1))+|s|v(C)\Bigr)\\
 &\qquad+\sum_e\Bigl(b_e+(|I_e|+|s|)v(C)\Bigr)\\
 &=b_0+\sum_e b_e+t\sum_v v(o_v(1))
   +2t|s|v(C)+(|J|+1)v(C)\\
 &=b_0+\sum_e b_e
   +t\Bigl(\sum_v v(o_v(1))+2|s|v(C)\Bigr)
   +(|J|+1)v(C).
 \end{aligned}
$$

The last equality uses `∑_e|I_e|=|J|` and `∑_{e<t}|s|=t|s|`. This accounts explicitly for all three `C`-losses: one from `q_0` in the trace, `t|s|` from the character determinants through `a_sc^t`, and another `t|s|` inside the sum of the `Γ_e` bounds, in addition to the `|J|` tie cost.

### 5.11 Hypothesis-use audit

| Hypothesis | Exact use above |
|---|---|
| `hu`, `ξ₀`, `hρ` | Block determinant `D`; trace calculation; spanning/surjectivity for `B₀`; zero trivial-character column in `β`. |
| `h₀`, `hy`, `hγ` | Construction of `k`; normaliser calculations in `B₀` and `B`; unit argument `y_π-1`. |
| `hC` | Existence/evaluations of `q_e`; the scalar-torsion check in `B`. |
| `h𝒥`, `hp`, `hε` | Trace generators of `N`, multiplication by `p`, and channel tie relations after reduction modulo `p`. |
| `hp₀`, `hlt`, `hb₀` | Initial determinant `B₀`; strict valuation and length bounds; nonunit `p₀` multiple in `B`. |
| `hδ`, `hH` | Diagonal `W` block and membership of the polynomial rows in `N`. |
| `hb` | The channel triangle costs and `s`-detection used by `B`. |
| `ty` | Fibers `I_e`, earlier-channel monomials `X^{<e}`, partition `∑|I_e|=|J|`. |
| `hβ` | Identification of the determinant entering `exists_ribet_element_cramer` with the required `β`. |

## 6. Exact source map

| Source lines | Mathematical content |
|---|---|
| `RibetFirstOrder.lean:20-24` | Definition/expansion of `HasTriangleCost`. |
| `:30-55` | Channel Fitting-ideal lemma and its `b+(|I|+|s|)v(C)` bound. |
| `:67-71` | `IsTraceIdeal`. |
| `:73-77` | `IsRibetElement` and coefficient quantifier order. |
| `:91-106` | Exact theorem statement and correct parenthesization of the budget. |
| `:107-121` | `χ,ψ,η`, common zero/character-one element `k`, nodal elements `q_e`. |
| `:122-150` | Finite spanning coordinates, `V`, `N`, and relation memberships. |
| `:151-161` | `B₀` and `v(δ₀)≤b₀`. |
| `:162-169` | Master block determinant `D`. |
| `:170-184` | `E_e` and channel verification `B`; **residual `K`/nonunit calculation at 178-184**. |
| `:185-193` | Relations `m`, Kronecker rows `ν`, projection matrices `A_e`. |
| `:194-205` | `𝔮`, channel `Γ_e`, valuation `hl`, decomposition into `d_e,ζ_e`. |
| `:206-218` | Scalar `a_sc`, matrices `M`, block/Schur determinant identity `e`. |
| `:219-223` | Ordered-product/support identity `hd'`. |
| `:224-230` | Cramer application and family `f_i`. |
| `:231-237` | Coefficient identity `H`. |
| `:238-245` | Final `IsRibetElement`, closed coefficient, valuation expansion. |
| `RibetCramer.lean:40-46` | Exact Cramer/adjugate theorem used in Section 5.8. |
| `RibetCramer.lean:77-80` | `ribetNormaliser`. |
| `BlockFittingBound.lean:14-30` | Initial rows-and-determinant lemma. |
| `FittingDuality.lean:130-131` | `addVal_prod`. |
| `FittingDuality.lean:213-223` | Fitting-ideal definition and `sup_smul_top_le`. |
| `FittingDuality.lean:237-280` | Triangular and relative-length cost lemmas. |
| Mathlib `Algebra/BigOperators/Ring/Finset.lean:204-224` | `prod_add_ordered`. |
| Mathlib `RingTheory/MvPolynomial/Basic.lean:149-163` | `restrictSupportIdeal`. |
| Mathlib `Algebra/MvPolynomial/Basic.lean:728-729` | `coeff_mul_monomial'`. |

## 7. Remaining gap and recommendation

**Remaining gap (single precise residual).** Expand the normaliser evaluation called `K` at `RibetFirstOrder.lean:178-180` and the subsequent module equality at lines 183-184. Specifically, one must write out the contributions of `[γ_\pi a]`, `-y_\pi[a]`, and `p₀C∑n_g[g]`, use `C=(ξ_e(a)-1)w` from `hC`, and show how `hω g` produces the annihilation relation required by the two-nonunits argument. The local-ring inference itself is explained above; the missing part is the explicit intermediate algebra, not a new theorem or literature reference.

**Recommendation: INFERRED.** The previously missing determinant/Fitting/coefficient/valuation expansion is now source-mapped and human-checkable, and the prose budget should be corrected as in Sections 3 and 5.10. Promotion to CHECKED would be justified only after the residual `B` calculation at lines 171-184 is expanded and checked against the exact quotient/module types. This report deliberately does not claim that last step.

## 8. Local checks

* `parse-check.lean` was run with Lean 4.33.1. The `rfl` example confirms that the source's `∑ e, b e + t*A + D` parses as `(∑e,b e)+t*A+D`.
* `checks.py` was run successfully with SymPy. It checks: (i) a two-channel ordered-product/support example at every exponent below or equal to `(1,1)`; (ii) a fully symbolic block matrix whose determinant exhibits `C^{|s|}`; and (iii) the final valuation arithmetic. Output:
  
  ```text
  support/product check: all four coefficients with exponents <= (1,1) agree; top coefficient = 10
  block determinant check: det M = o0*o1*C^2*det(B), so the scalar cost is C^|s|
  valuation arithmetic check: assembled sum equals the theorem budget
  ```

These checks test the displayed mathematics, not the completeness of the formal development, and do not substitute for the residual human exposition work.
