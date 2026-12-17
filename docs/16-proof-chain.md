# The proof chain across the twelve section reviews

The twelve section reviews each cover one part of a single route, from the admissible data to the
critical line. This summary is Kimi's (Open Math, 17 December 2026). Claude Code checked it against the
twelve companion files. One
correction is marked, and Kimi's verdict on the whole proof is set beside the independent machine
checks at the end.

$$
\begin{aligned}
\text{admissible data}
&\longrightarrow \text{short forms A and enough forms B}\\
&\longrightarrow \text{long forms C}\\
&\longrightarrow \text{family covolume bound}
\longrightarrow \text{main star inequality}\\
&\longrightarrow \text{good second scale}
\longrightarrow \text{one-sided prime-error bound}\\
&\longrightarrow \text{half-plane nonvanishing}
\longrightarrow \text{critical-line statements for Dirichlet }L\text{-functions and }\zeta.
\end{aligned}
$$

**What the companions do and do not check.** The Lean companions do not verify this whole chain. Each
one compiles the algebraic, arithmetic and logical steps of its own section, without importing the
compact project. The deeper analytic, automorphic and existence arguments are named as open
dependencies. Across the twelve companions there are 92 axiom reports, and every one uses only
`propext`, `Classical.choice` and `Quot.sound`. Claude Code counted the 92 from the logs and recompiled
all twelve companions under the compact edition's own Lean 4.35.0 ([recheck](../data/section-audits-recheck-2026-12-16.md)).

The whole chain is checked by a different route: the full compact project itself, built and checked
by independent kernels ([Status](../README.md#status)). The open dependencies below are gaps in the written
explanation, not in that machine check.

Every mathematical result listed below under **Not covered by this section's companion** is proved in
the full Lean build ([docs/17](17-certification.md)). The heading names what the section's small companion file
does not check, and what this translation does not yet explain in words. Until 17 December 2026 the
heading read "Not proved here", which wrongly suggested the results were unproved. Two kinds of entry
are not proofs at all: the textbook comparisons (matching a Lean comment to a book) and the full
replay (a machine check, now done).

| Section | Its job in the chain | Open dependencies |
|---|---|---|
| 1. Introduction and covolume comparison | the scalar cancellation behind the star inequality, and the reflection to the critical line | 3 |
| 2. Architecture before the machinery | the algebraic models behind covolumes, partners and scale selection | 3 |
| 3. Relation to other expositions | a comparison with Banks, Rubinstein and Adriazola, not a proof chapter | 4 |
| 4. Analytic reduction | the prime error as a polar transform, and twists removing the opposite channel | 6 |
| 5. Admissible data | how scales, exponents, primes and ideal classes are chosen | 6 |
| 6. Short forms and enough translates | Theorems A and B | 6 |
| 7. One-sided transforms and quadratic twists | the analytic inputs to a good twist | 7 |
| 8. Ribet normalizers and exchange identities | the scalar normalizations in the Ribet and exchange steps | 6 |
| 9. Seven residual local expansions | the remaining local calculations | 8 |
| 10. Lower bound from reciprocal volume heights | the lower covolume bound (Theorem C) | 3 |
| 11. The star inequality and the good second scale | the star inequality and the second scale | 4 |
| 12. Half-plane nonvanishing and final wrappers | the zero-free half-plane and the exported statements | 3 |

### 1. Introduction and covolume comparison

**Role.** The scalar cancellation used near the end of the proof, and the logical reflection to the
critical line.

**Companion proofs.**

- `covolume_cancellation` derives
  $$mR\le4L+4x^{99}+10\log(1+b^2)\mathcal B$$
  from the dimension, crude-bound and index hypotheses. It multiplies the crude bound by $d-n$,
  cancels $b^2$ using $b>0$, and divides by the positive dimension $d$.
- `critical_line_of_reflection` uses trichotomy. If $\Re\rho<1/2$, then $\Re(1-\rho)>1/2$, so the
  reflected zero contradicts half-plane nonvanishing. If $\Re\rho>1/2$, the original zero contradicts
  it. Therefore $\Re\rho=1/2$.
- The numerical value of $\varepsilon$ is checked by direct rational computation.

**Not covered by this section's companion.** Theorem C, the determinant construction, the prime-window estimate, and the
analytic functional equation. The three open dependencies are the two textbook comparisons and a full
replay of the compact project. [Companion](../kimi-deliver/section-audits/01-introduction/section-01.lean)

### 2. Architecture before the machinery

**Role.** Check the algebraic models behind covolumes, partner operations and scale selection.

**Companion proofs.**

- From $dh\le d(h-\rho)$ and $d>0$, `covolume_rho_nonpos` gives $\rho\le0$. This does not establish
  the Hadamard comparison itself.
- Identities such as $(a^2)^{-1}=(a^{-1})^2$ are checked, including at $a=0$.
- The partner identity reduces a power to $1$ when its top class is $1$ and the partner class is $-1$.
- The rank condition gives $2^s=m^{22}$ by expanding the exponent product.
- The exact combinatorial cap is
  $$u-\min(u,v)=\max(u-v,0),$$
  proved by the two possible orderings of $u$ and $v$.
- The top-to-thick ratio bound follows by clearing the positive thick-cardinality and logarithm
  denominators.

**Not covered by this section's companion.** The rank-one local valuation theorem, Theorem C, the full lattice construction,
and the existence of a nonzero row space. Three open dependencies.
[Companion](../kimi-deliver/section-audits/02-architecture/section-02.lean)

### 3. Relation to other expositions

**Role.** Compare the compact argument with Banks, Rubinstein and Adriazola without confusing
different quantifiers, witnesses or definitions.

**Companion proofs.**

- The comparison is recorded as finite lists with cardinalities
  $$0\text{ closed},\qquad 5\text{ partial},\qquad 8\text{ open},$$
  checked by `decide`. They are bookkeeping, not theorems about the other papers.
- The counterexample $z=2$ gives a nonzero complex number with $\lVert z\rVert\neq1$. So "nonzero
  complex scalar" and "complex number of modulus one" are different conditions.

**Not covered by this section's companion.** An exact term-by-term match between all thirteen Rubinstein v2 hypotheses and the
compact declarations. Four open dependencies: the deeper A, B and C arguments, the exact v2 and
manuscript correspondences, and replay. [Companion](../kimi-deliver/section-audits/03-relations/section-03.lean)

### 4. Analytic reduction

**Role.** How the weighted prime error becomes a meromorphic polar transform, how twists remove the
opposite residue channel, and how a one-sided bound gives a zero-free region.

**Companion proofs.**

- For $s\neq0$ and $s\neq1$,
  $$\frac{D}{s-1}-\frac{D}{s}=\frac{D}{s(s-1)},$$
  by clearing denominators.
- The moment envelope uses $t+1\le e^t$ and multiplication of exponentials.
- The window contradiction is arithmetic: three contributions each at most one third cannot sum to
  more than their common bound.
- Continuity gives the required zero imaginary part at $1$, under the stated real-axis hypothesis.
- The critical-line reflection of section 1 is checked again.

**Not covered by this section's companion.** The continuation of the Dirichlet series, the logarithmic-derivative limit, the
moment differentiation, the twist-density estimate, the Landau criterion, and the gamma-factor and
primitive-character analysis. Six open dependencies. [Companion](../kimi-deliver/section-audits/04-analytic/section-04.lean)

### 5. Admissible data

**Role.** How the scale, exponent, primes, ideal classes and thick-place conditions are chosen.

**Companion proofs.**

- If every $I_kJ_k=1$ and $I_i=I_j$, then
  $$I_iJ_j=I_jJ_j=1$$
  in a commutative group. This is the class-group cross-product identity only, not the norm
  factorization $\pi_G\pi_G^*=g_0g_1$.
- $18480q$ is always divisible by $4$.
- $2^s=m^{22}$ follows from the rank and exponent definitions.
- An absolute-value estimate and a strict logarithm comparison give the scalar bound $F\le G$.
- The density models check the numerical product $1600$ and the ordering chain. They do not construct
  admissible data.

**Not covered by this section's companion.** The analytic prime-window theorem, the full Behrend construction, the
factorization of absolute ideal norms, positive row dimension, and the Montgomery and Vaughan
comparison. Six open dependencies. [Companion](../kimi-deliver/section-audits/05-data/section-05.lean)

### 6. Short forms and enough translates

**Role.** Theorems A and B: how short forms span, and how enough independent forms survive the spread
selection.

**Companion proofs.**

- The jet-size estimate uses the factorial bound and the sign condition $\log c\le0$, which decides the
  direction of the inequality after multiplying by that logarithm.
- A finite product $\prod_{\ell\in T}\ell^{g_\ell}$ of rational prime powers is positive, and its
  logarithm is $\sum_{\ell\in T}g_\ell\log\ell$.
- Expanding finite sums gives the height-per-row cancellation exactly, separating
  $H-m\,\operatorname{rem}$ from the level correction.
- The strict potential inequality is proved after showing the denominators are positive, with the
  assumption $4D\eta<k$ stated explicitly.
- The integer model proves $n=20$ from $n\le20$ and $19.2\le n$. (Correction: Kimi's summary wrote
  $19.2<n$. The hypothesis is $(1-4/10^2)\cdot20\le n$, and the proof derives $19<n$ from it.)
- The numerical polynomial is expanded and bounded term by term. The tail estimate uses $m\le f$ and
  $0<u\le1$ to drop unselected exponents.

**Not covered by this section's companion.** The final level-scale comparison, spanning and archimedean bounds, local
divisibility, the spread construction, packet and correlation estimates, and the full crude scale
bound. Six open dependencies. [Companion](../kimi-deliver/section-audits/06-upper-bound/section-06.lean)

### 7. One-sided transforms and quadratic twists

**Role.** The analytic inputs behind a good twist and the one-sided zero-density argument.

**Companion proofs.**

- The corrected density is controlled on both intervals. On the initial interval, by the exponential
  majorant and $v\le Y$. On the large interval,
  $$E(v)e^v\le e^{(\beta-1)v}e^v=e^{\beta v}\le Ke^{\beta v}.$$
- The real part of the reciprocal denominator is computed from its real and imaginary parts.
- The two Taylor signs cancel exactly:
  $$(\sigma-z)^k(-v)^k=((z-\sigma)v)^k.$$
- The interpolation exponent is at most $-2\eta$ throughout the required strip.
- The nonsquare Gaussian time exponent and the division by the positive bad-prime count are proved by
  explicit exponent algebra.
- If the real parts of $r$ and of $-r$ are both nonnegative and $\Im r=0$, then $r=0$. The hypothesis
  on the imaginary part is essential.

**Not covered by this section's companion.** The analytic polar construction, the Landau and Tonelli machinery, Gaussian theta
estimates, Pólya and Vinogradov convergence, primitive reductions, arithmetic progressions, and the
full twist-density argument. Seven open dependencies.
[Companion](../kimi-deliver/section-audits/07-analytic-components/section-07.lean)

### 8. Ribet normalizers and exchange identities

**Role.** The scalar normalization in the Ribet construction, and the identities governing exchange
ratios and square laws.

**Companion proofs.**

- Substituting $C=(\xi(a)-1)w$ and expanding gives the exact normalizer identity behind the channel
  contradiction.
- If $z$ is a unit and $zm=0$, then $m=0$. A unit product makes each factor a unit. These separate
  genuine cancellation from unjustified division.
- From $L>0$ and $C_0\neq0$, $A$ and $C$ are nonzero before rewriting $C=(C_0/A)L$.
- The square-law cancellation $(\kappa/c)c=\kappa$ is proved for $c\neq0$. It does not give
  $\kappa\neq0$.
- Phases of modulus one leave squared norms unchanged.

**Not covered by this section's companion.** The Fitting-ideal determinant construction, packet and filling estimates, period
identities and exchange limits. Six open dependencies. [Companion](../kimi-deliver/section-audits/08-arithmetic/section-08.lean)

### 9. Seven residual local expansions

**Role.** The remaining anticyclotomic, sparse-cup, root, lift-ratio, crude-row, low-jump and
global-fit calculations.

**Companion proofs.**

- The sparse exponent inequality is a finite estimate:
  $$p^J+\sum_{a<J}p^a<2p^J\qquad(p\ge2).$$
- The Stepanov output is normalized as
  $$\frac Eq-\frac M{q^2}=\frac{Eq-M}{q^2}.$$
  If $Eq\le M$ and $q>0$, this quotient is not positive.
- The crude square-root cancellation uses `Real.div_sqrt`, including Lean's convention for a zero
  denominator. It proves the local cancellation only, not the crude rows.
- The low-jump coefficients are absorbed into the factor $11$ with no rank-dependent exponent.
- The finite valuation sum is bounded by the full factorization logarithm, and the finite geometric
  sum by its full value $2$.
- The row-budget sum is expanded by finite induction, keeping the denominator and loss contributions
  apart.

**Not covered by this section's companion.** The sparse-window permutation and safe-pairing walk, the Gauss substitutions,
comparison forms, odd-class constructions and the global twist machinery. Two rejected sparse-cup
helper attempts are not counted as proofs. Eight open dependencies.
[Companion](../kimi-deliver/section-audits/09-residual/section-09.lean)

### 10. Lower bound from reciprocal volume heights

**Role.** How reciprocal covolume ratios combine with the height index to give the lower covolume
bound.

**Companion proofs.**

- From $U^*U=aS$, the determinant identity
  $$\det(U^*U)=a^n\det S$$
  follows from multiplying the scalar matrix's determinant. No step divides by a determinant.
- If both volumes are nonzero, the product of their reciprocal ratios is exactly $1$.
- The affine volume inequality follows by adding the two reciprocal height directions and applying
  $db\le dL$.
- The signed crude estimate handles a signed main height and a signed remainder without declaring
  either positive.
- For $q=-6/5$, the local valuations at $2,3,5,7,11$ and the product formula for absolute logarithms
  are checked explicitly.

**Not covered by this section's companion.** The weighted-chain and Hecke-pairing arguments, comparison forms, the fit-family
construction, the basis association and the final scale bounds. Three open dependencies.
[Companion](../kimi-deliver/section-audits/10-lower-bound/section-10.lean)

### 11. The star inequality and the good second scale

**Role.** Combine the family, covolume and crude estimates into the star inequality, then choose a
second scale with an exponentially small residual error.

**Companion proofs.**

- The missing-dimension multiplication gives the $4dx^{99}$ term after cancelling $b\neq0$, using
  $b^2x^{99}\ge0$.
- Substituting $h=H-m\,\operatorname{rem}+L$ and using $d>0$ gives the star cancellation.
- The full denominator $maT$ is nonzero, since all three factors are positive.
- The exact prime-error identity is proved by field algebra:
  $$R=\frac{m\,\operatorname{rem}}{maT}+\left(R_x-\frac AT R_1\right).$$
  The second residual term keeps its sign.
- The residue class squares to $1$, and the exponential substitution keeps the required exponent.

The resulting bound in the review is
$$R_{N_0}(x)\le\frac{(\log b)^2\mathcal B}{maT}+e^{-10^6\log x}.$$

**Not covered by this section's companion.** The higher family data, the final scale bounds, the polar moments, admissibility
after the record change, and replay. Four open dependencies.
[Companion](../kimi-deliver/section-audits/11-final-bound/section-11.lean)

### 12. Half-plane nonvanishing and final wrappers

**Role.** Apply the one-sided analytic criterion, then carry it through primitive characters and the
zeta functional equation.

**Companion proofs.**

- For $r>1/2$, the parameter
  $$\varepsilon=\frac{\min(r,1)-1/2}{51}$$
  satisfies $0<\varepsilon/6$, $\varepsilon<1/100$ and
  $$\tfrac12<8\varepsilon+\tfrac12<r.$$
  At $r=4/5$, $\varepsilon=1/170$ and $8\varepsilon+1/2=93/170$.
- The class $9240q-1$ squares to $1$ modulo $18480q$, which gives an actual unit, not just a residue of
  modulus one.
- Modulo eight, the parameter congruences and coprimality are checked, with primality kept as a
  separate premise.
- The principal and nonprincipal branches of `entireLModel` preserve permitted zeros. The finite
  change-of-level product preserves a zero in the forward direction.
- The full zeta statement is
  $$\zeta(s)=0,\quad s\neq1,\quad s\neq-2(n+1)\quad\Longrightarrow\quad\Re s=\tfrac12.$$
  It does not also require $0<\Re s<1$. The critical-strip form is a special case, obtained by
  excluding the pole and the negative even integers by their real parts.
- The primitive wrapper specializes the all-character result. It does not build a primitive
  representative for an arbitrary character.

**Not covered by this section's companion.** The polar prime-error construction, the eventual prime bound, the twist-density
result, the Landau criterion, the primitive functional equation, and a full compact replay. The five
exported declarations are kept separate from those analytic inputs.
[Companion](../kimi-deliver/section-audits/12-final-wrappers/section-12.lean)

### What this does and does not show

Kimi's bottom line: the twelve companions verify the stated algebraic and logical components, and the
written account of the full chain still rests on the analytic and automorphic inputs listed as open
dependencies.

Asked what this means for the Alpöge and Claude proof, Kimi answered that, on the evidence of its own
review, the status is "unverified globally, not disproved". It said certification would need a full
compact build under Lean 4.35, global axiom reports for `riemannHypothesis`, `New.grh` and the final
exports, and scrutiny of the main statements and deep arguments. Its summary was "reviewed locally with
explicit open dependencies".

That verdict describes Kimi's review, not the state of the proof. The two machine checks Kimi lists as
missing have been carried out by others, on the same commit `72fead1`: independent kernels accept the
full compact build with only the three standard axioms, and the top-level statement is Mathlib's own
`RiemannHypothesis` ([Status](../README.md#status), [docs/12](../docs/12-verification.md) section 1). What no one has done yet is the
third item, a human referee's reading of the deep arguments.

**Done (17 December 2026).** Kimi has since run that full build itself, with the user's approval. Lean 4.35.0 compiled all 9,843 jobs of commit `72fead1` with exit status 0. `#print axioms` for the five exports and for `New.grh`, `New.zeros_on_line` and `New.zeta_zeros_on_line` gives only `propext`, `Classical.choice` and `Quot.sound`. The limit that had held it up was a 16 GiB disk quota, not memory, and the run finished once the quota was raised to 32 GiB. So both machine checks in Kimi's list are now done by Kimi too. The human referee is still missing. Evidence and Claude Code's recheck: [docs/17](17-certification.md) and [`kimi-deliver/rh-certification/`](../kimi-deliver/rh-certification/README.md).