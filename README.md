# RH and Dirichlet GRH: toward a human-readable proof

**What we did was translation. We turned each Lean step into a mathematical sentence, then audited each
sentence. That makes every step readable and checkable.**

This repository turns the Lean proof of the Riemann Hypothesis (RH) and of the Generalized Riemann
Hypothesis for Dirichlet L-functions (GRH) into ordinary mathematics that a person can read and
referee. The proof is by Levent Alpöge with Claude. The prose is written by the Open Math model
(Kimi K3.1 Pro), and this repository holds the prompts, the deliveries, the checks and the record.

**Status, 16 December 2026: the formal proof is machine-checked and independently verified. The
readable proof is a draft. No mathematician has refereed it.** Nothing in this repository is peer
reviewed.

## What the theorem says, in one picture

<img src="docs/images/zeta-on-the-critical-line.svg" width="100%" alt="The Riemann zeta function in motion: a point climbs the critical line s = 1/2 + it from t = 0 to 50, and the curve of zeta(s) loops through the complex plane, passing through zero at each of the first 10 nontrivial zeros: t = 14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92, 43.33, 48.01 and 49.77.">

A point climbs the critical line s = 1/2 + it (left), and the curve shows where ζ sends it (right).
Each time the curve passes through 0 is a nontrivial zero. RH says every nontrivial zero lies on this
one line. The picture shows only the first 10 zeros, computed numerically with mpmath; it illustrates
the statement and is not part of the proof.

## Read this first: the proof, section by section

**Start here.** These short, journal-style reviews are the recommended way into the proof. Each one
takes one section of the [guided paper](kimi-deliver/phase7/paper.pdf), explains why its reasoning
holds, ties every statement to the exact line of Lean it comes from, and comes with a small Lean file
that checks the section's elementary algebra. Read them in order. For the complete version, go to the
two full papers listed [below the table](#the-full-papers).

**Which Lean they follow.** Every Lean reference in these sections points to the **compact edition**,
[lsernau/grh-lean, folder `grh-compact`, commit `72fead1`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact).
That is a shorter rewrite (about 76,000 lines) of Alpöge's original release, by Luke Sernau, colleagues
at Anthropic and Claude, and it was machine-checked separately. It proves the same five theorems as
the original. The sections do not cite Alpöge's original code directly: see [docs/12, section 1](docs/12-verification.md).

What "sound" means here, and what it does not: the theorem itself is already machine-checked (see
[Status](#status)). A section review adds a human-readable reason why each step is valid, and names
exactly which premises the step takes from later sections. It is not a new proof, not a replay of the
compact project, and not a referee's approval.

**What "open dependency" means, and what it does not.** It does not mean a step is unproved or in
doubt. Every lemma the sections list as an open dependency is a proved lemma in the compact Lean: the
code has no `axiom` declarations and no `sorry`. Independent kernels accept the whole proof from the
three standard axioms ([docs/12, section 1](docs/12-verification.md)). An open dependency marks a gap in
the *human-readable* explanation, and there are three kinds:

| Kind | Example | Already settled by the machine check? |
|---|---|---|
| The Lean proves it, but the section does not yet give an ordinary-mathematics proof | the quadratic-twist density argument (`exists_entireL_quadTwist_ne_zero`), the moment lemma, `Data.integral_forms_long` | Correctness, yes. A written explanation is what is missing. |
| A match with a textbook statement has not been checked | Montgomery and Vaughan Lemma 15.1 against `IsPolar.landau` | The Lean lemma is proved in its own form, so correctness does not depend on the book. Only the citation is unchecked. |
| Kimi did not rebuild the whole project itself | "no global replay" | Yes: [Sutherland](https://math.mit.edu/~drew/shortgrh/) and [Molnár](https://arxiv.org/abs/2611.39024) replayed commit `72fead1`. |

Kimi's section 4 README says the same: the dependencies "are distinct scopes of proof, not
counterexamples to the compact declarations and not claims that the cited states are false."

**Progress: all 12 sections reviewed.** All twelve follow the house style in
[`kimi/STYLE.md`](kimi/STYLE.md). That means a journal register (AMS Style Guide: Journals), numbered
theorem and proof environments, and fixed notation and step names. Each claim is either proved, cited by
number, located in the Lean at commit `72fead1`, or marked an open dependency. These journal versions
replace the earlier section 1 review. [Index of the reviews](kimi-deliver/section-audits/README.md) ·
[combined archive, sections 1 to 4](kimi-deliver/section-audits/journal-sections-01-04.zip).
Every section has its own zip. The index also links a combined `journal-sections-01-12.zip`; that file
was not delivered, so the link is dead until it is.

| Section | What it establishes (Kimi) | Open dependencies | Files | Independent recheck |
|---|---|---|---|---|
| 1. The introduction and the covolume comparison | The star inequality's two-sided cancellation follows from four named inputs: the crude height bound, the `4/b²` share of missing dimensions, the index bound and the lower bound for integral forms. The critical-line step is pure logic once the functional equation and a zero-free right half-plane are given. | 3: Montgomery and Vaughan Cor. 11.19 against the prime-window declaration; MV Lemma 15.1 against the compact Landau theorem; no global replay | [PDF, 4 pp](kimi-deliver/section-audits/01-introduction/section-01.pdf) · [Lean](kimi-deliver/section-audits/01-introduction/section-01.lean) · [README](kimi-deliver/section-audits/01-introduction/README.md) · [zip](kimi-deliver/section-audits/01-introduction/section-01.zip) | [Compiles under pinned Lean 4.35.0, standard axioms; hypotheses match `star_inequality` line by line; one imprecise line citation](data/section-audits-recheck-2026-12-16.md) |
| 2. Architecture before the machinery | The covolume model, the rank-one heuristic, the local partner operation and the admissible scales are each checked at their declared dependency boundary. The models are not used as substitutes for the valuations or the determinant constructions. | 3: the full rank-one valuation argument; no ordinary proof of `Data.integral_forms_long`; no global replay | [PDF, 4 pp](kimi-deliver/section-audits/02-architecture/section-02.pdf) · [Lean](kimi-deliver/section-audits/02-architecture/section-02.lean) · [README](kimi-deliver/section-audits/02-architecture/README.md) · [zip](kimi-deliver/section-audits/02-architecture/section-02.zip) | [Compiles, standard axioms (six theorems); one citation lands on a docstring](data/section-audits-recheck-2026-12-16.md) |
| 3. Relation to other expositions | Deduction roles compared with Banks, Rubinstein's outline and zeta paper, and Adriazola's manuscript, without treating different objects or quantifier orders as the same theorem | 4: Theorems A to C have no independent ordinary proof; only a partial match to the 13 Rubinstein v2 hypotheses; original-window witnesses; no global replay or referee | [PDF, 4 pp](kimi-deliver/section-audits/03-relations/section-03.pdf) · [Lean](kimi-deliver/section-audits/03-relations/section-03.lean) · [README](kimi-deliver/section-audits/03-relations/README.md) · [zip](kimi-deliver/section-audits/03-relations/section-03.zip) | [Compiles, standard axioms; all citations resolve](data/section-audits-recheck-2026-12-16.md) |
| 4. Analytic reduction: prime errors, polar transforms and critical-line reflection | The analytic chain from the prime-error bound to the zero-free half-plane: the Laplace-transform subtraction $D/(s-1)-D/s=D/(s(s-1))$, the one-sided moment and window contradiction, quadratic twists removing the opposite-sign channel (with no positivity claimed for the untwisted function), the level change to $N_0=18480q$, and the reflection $s\mapsto 1-s$ that gives the critical line | 6: the underlying analytic number theory (continuation, nonvanishing, partial summation); the full quadratic-twist density proof; the moment differentiation and Taylor estimate; the Montgomery and Vaughan Lemma 15.1 comparison; the gamma-factor normalization; no global replay | [PDF, 6 pp](kimi-deliver/section-audits/04-analytic/section-04.pdf) · [Lean](kimi-deliver/section-audits/04-analytic/section-04.lean) · [README](kimi-deliver/section-audits/04-analytic/README.md) · [zip](kimi-deliver/section-audits/04-analytic/section-04.zip) | [Compiles, standard axioms (five theorems); all 18 citations resolve; no new slips](data/section-audits-recheck-2026-12-16.md) |
| 5. Admissible data exist at every sufficiently large scale | How `exists_data` builds the record: $y=\log x$, $a=\varepsilon/6$, $W=x^a$, then `logX₁ = W` and `logB = W^6` (so $W$ is neither $b$ nor $\log b$); power bracketing gives $2^s=m^{22}$ with no uniqueness claimed; two distinct prime-window selections, one giving separated primes with $10W^6\le\log p_i\le 11W^6$ | 6: the norm of the principal product; the analytic proof of the prime-window theorem and its textbook attribution; sphere and ideal-norm factorization; the filling and row-space construction; no global replay | [PDF, 7 pp](kimi-deliver/section-audits/05-data/section-05.pdf) · [Lean](kimi-deliver/section-audits/05-data/section-05.lean) · [README](kimi-deliver/section-audits/05-data/README.md) · [zip](kimi-deliver/section-audits/05-data/section-05.zip) | [Compiles, standard axioms (6 reports); all 27 citations resolve; no slips](data/section-audits-recheck-2026-12-16.md) |
| 6. Short forms and enough translates | The upper bound for short integral forms: the factorial correction needs $\log(\Omega/g)\le 0$, not just positivity; an exact finite-sum identity separates $h_{\mathrm{main}}-m\,\mathrm{rem}$ from the level correction, and the leftover term's comparison with $\mathcal B$ is kept open rather than assumed | 6: the final scale and place-count comparison; short spanning and archimedean norms; local divisibility and the index comparison; the analytic spread and filling construction; packet and correlation inputs; no global replay | [PDF, 8 pp](kimi-deliver/section-audits/06-upper-bound/section-06.pdf) · [Lean](kimi-deliver/section-audits/06-upper-bound/section-06.lean) · [README](kimi-deliver/section-audits/06-upper-bound/README.md) · [zip](kimi-deliver/section-audits/06-upper-bound/section-06.zip) | [Compiles, standard axioms (9 reports); all 36 citations resolve; one cites a `variable` line two lines above `heightPerRow`](data/section-audits-recheck-2026-12-16.md) |
| 7. One-sided transforms and quadratic twists | The corrected Landau density with $K=\max(1,|C|e^{2Y})$; the positive transform $K/(s-\beta)-\Phi(s)$, whose residue limit is $-r(\rho)$; Taylor-coefficient signs at an endpoint pole; the prime-error residue and why a zero in the strip gives a positive untwisted order after the good twist | 7: the Montgomery and Vaughan Lemma 15.1 comparison; the general analytic library; the prime-error polar construction; theta and interpolation inputs; Pólya and Vinogradov; primitive reduction and reciprocity; no global replay | [PDF, 8 pp](kimi-deliver/section-audits/07-analytic-components/section-07.pdf) · [Lean](kimi-deliver/section-audits/07-analytic-components/section-07.lean) · [README](kimi-deliver/section-audits/07-analytic-components/README.md) · [zip](kimi-deliver/section-audits/07-analytic-components/section-07.zip) | [Compiles, standard axioms (9 reports); all 23 citations resolve; one lands on the line before `zero_density_quadTwist`](data/section-audits-recheck-2026-12-16.md) |
| 8. Ribet normalizers, packet normalization and one square | The Ribet evaluation $\Psi(\omega)=((\xi(a)-1)(1-y)+p_0Cr)m$, whose first two terms combine with a plus sign; why $y-1$ is a nonunit, as the channel contradiction needs; the energy normalization keeping both $\nu^2$ and $r^2$, reduced to one explicit polynomial inequality | 6: Fitting ideals and the determinant construction; character ties and channel lengths; packet and positive-type passage; equal-rank and plane-descent analysis; limits and equivariance; no global replay | [PDF, 5 pp](kimi-deliver/section-audits/08-arithmetic/section-08.pdf) · [Lean](kimi-deliver/section-audits/08-arithmetic/section-08.lean) · [README](kimi-deliver/section-audits/08-arithmetic/README.md) · [zip](kimi-deliver/section-audits/08-arithmetic/section-08.zip) | [Compiles, standard axioms (8 reports); all 22 citations resolve; no slips](data/section-audits-recheck-2026-12-16.md) |
| 9. Seven residual local expansions | One twist serves all rows, powers and Hecke signs; the sparse theorem outputs $10000X(J+1)$ with no rank exponent; the root normalization $(Eq-M)/q^2$ has no $q-1$ factor; lift-volume heights share the witness $\Delta_1$ | 8: the anticyclotomic selection; cuts and the cut-window walk; substitution and residue-field inputs; comparison forms and the Hecke height; grid periods and dual pairings; the safe-pairing walk; rows and odd classes; no global replay | [PDF, 7 pp](kimi-deliver/section-audits/09-residual/section-09.pdf) · [Lean](kimi-deliver/section-audits/09-residual/section-09.lean) · [README](kimi-deliver/section-audits/09-residual/README.md) · [zip](kimi-deliver/section-audits/09-residual/section-09.zip) | [Compiles, standard axioms (12 reports); all 38 citations resolve; no slips](data/section-audits-recheck-2026-12-16.md) |
| 10. Lower bound from reciprocal volume heights | The lower bound for long forms: the covolume $\mathfrak z(\vartheta)$ is nonzero because the chain map is injective, and no step divides by the possibly zero square-law scalar; the squared-ratio height $2d(2L-h_{\mathrm{main}})$ against the row height $V+2\delta+db$ gives $d(h_{\mathrm{main}}-3L)\le V+2\delta$ | 3: triangle and Hecke-pairing inputs; comparison forms and the fit-family construction; the common family and final scale calculations | [PDF, 4 pp](kimi-deliver/section-audits/10-lower-bound/section-10.pdf) · [Lean](kimi-deliver/section-audits/10-lower-bound/section-10.lean) · [README](kimi-deliver/section-audits/10-lower-bound/README.md) · [zip](kimi-deliver/section-audits/10-lower-bound/section-10.zip) | [Compiles, standard axioms (9 reports); all 26 citations resolve; no slips](data/section-audits-recheck-2026-12-16.md) |
| 11. The star inequality and a good second scale | The main inequality $m\,\mathrm{rem}(D)\le 4L+4x^{99}+10\log(1+b^2)\mathcal B$: the one-sided crude bound $-h\le b^2x^{99}$ (no sign assumed for $h$), Theorem C applied after $dh+(d-n)(-h)=nh$, then division by the positive row dimension. The prime-error identity divides the exact remainder identity by $maT$. The second record changes only `logX₁` | 4: the higher-level family data (spanning set, translates, `IndexLe` witnesses); the final scale-magnitude comparison `Data.le_of_hasLogBound`; the polar moments and the record change; scale normalization and no global replay | [PDF, 5 pp](kimi-deliver/section-audits/11-final-bound/section-11.pdf) · [Lean](kimi-deliver/section-audits/11-final-bound/section-11.lean) · [README](kimi-deliver/section-audits/11-final-bound/README.md) · [zip](kimi-deliver/section-audits/11-final-bound/section-11.zip) | [Compiles, standard axioms (seven theorems, one definition); all 30 citations resolve; no new slips](data/section-audits-recheck-2026-12-16.md) |
| 12. Half-plane nonvanishing and critical-line wrappers | The step from `New.grh` to the five exported theorems: the choice $\varepsilon=(\min(\Re\rho,1)-1/2)/51$ (exactly $1/170$ at $\Re\rho=4/5$), the self-inverse class $9240q-1$ modulo $18480q$, the change of level, principal regularization by `entireL`, reflection to $1-s$, and the zeta statement, which has no extra $0<\Re s<1$ condition | 3: the analytic inputs to the half-plane conclusion; primitive representatives and the functional equation behind `LFunction_one_sub_eq_zero`; no compact rebuild or axiom reports for the main declarations | [PDF, 5 pp](kimi-deliver/section-audits/12-final-wrappers/section-12.pdf) · [Lean](kimi-deliver/section-audits/12-final-wrappers/section-12.lean) · [README](kimi-deliver/section-audits/12-final-wrappers/README.md) · [zip](kimi-deliver/section-audits/12-final-wrappers/section-12.zip) | [Compiles, standard axioms (eleven theorems, five definitions); its four statement definitions are word for word `src/Statements.lean`; all 30 citations resolve](data/section-audits-recheck-2026-12-16.md) |

All 187 files listed in Kimi's checksum files match (between 14 and 18 per section). The
[recheck](data/section-audits-recheck-2026-12-16.md) records five slips in Kimi's files, left
unedited. First, the section 4 version of the index cites the commit as `…f683…` instead of `…f663…`
(the new 12-section index corrects it). Second, section 1 places
`m_mem`, `r_mem` and `g_mem` at line 27, but they are at lines 31, 32 and 42. Third, section 2 cites
`norm_schurJet_le` at its docstring (line 57); the lemma itself is declared at line 65. Fourth, section 6 cites
`SizeEstimates.lean:16`, a `variable` line; the definition it describes begins at line 18. Fifth,
section 7 cites `ZeroFreeTwist.lean:140`, the last line of the preceding proof; `zero_density_quadTwist`
begins at line 142. None of the five changes a mathematical claim.

### The proof chain across the twelve sections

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
all twelve companions under the compact edition's own Lean 4.35.0 ([recheck](data/section-audits-recheck-2026-12-16.md)).

The whole chain is checked by a different route: the full compact project itself, built and checked
by independent kernels ([Status](#status)). The open dependencies below are gaps in the written
explanation, not in that machine check.

Every mathematical result listed below under **Not covered by this section's companion** is proved in
the full Lean build ([docs/17](docs/17-certification.md)). The heading names what the section's small companion file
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

#### 1. Introduction and covolume comparison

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
replay of the compact project. [Companion](kimi-deliver/section-audits/01-introduction/section-01.lean)

#### 2. Architecture before the machinery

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
[Companion](kimi-deliver/section-audits/02-architecture/section-02.lean)

#### 3. Relation to other expositions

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
manuscript correspondences, and replay. [Companion](kimi-deliver/section-audits/03-relations/section-03.lean)

#### 4. Analytic reduction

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
primitive-character analysis. Six open dependencies. [Companion](kimi-deliver/section-audits/04-analytic/section-04.lean)

#### 5. Admissible data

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
comparison. Six open dependencies. [Companion](kimi-deliver/section-audits/05-data/section-05.lean)

#### 6. Short forms and enough translates

**Role.** Theorems A and B: how short forms span, and how enough independent forms survive the spread
selection.

**Companion proofs.**

- The jet-size estimate uses the factorial bound and the sign condition $\log c\le0$, which decides the
  direction of the inequality after multiplying by that logarithm.
- A finite product $\prod_{\ell\in T}\ell^{g_\ell}$ of rational prime powers is positive, and its
  logarithm is $\sum_{\ell\in T}g_\ell\log\ell$.
- Expanding finite sums gives the height-per-row cancellation exactly, separating
  $H-m\,\mathrm{rem}$ from the level correction.
- The strict potential inequality is proved after showing the denominators are positive, with the
  assumption $4D\eta<k$ stated explicitly.
- The integer model proves $n=20$ from $n\le20$ and $19.2\le n$. (Correction: Kimi's summary wrote
  $19.2<n$. The hypothesis is $(1-4/10^2)\cdot20\le n$, and the proof derives $19<n$ from it.)
- The numerical polynomial is expanded and bounded term by term. The tail estimate uses $m\le f$ and
  $0<u\le1$ to drop unselected exponents.

**Not covered by this section's companion.** The final level-scale comparison, spanning and archimedean bounds, local
divisibility, the spread construction, packet and correlation estimates, and the full crude scale
bound. Six open dependencies. [Companion](kimi-deliver/section-audits/06-upper-bound/section-06.lean)

#### 7. One-sided transforms and quadratic twists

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
[Companion](kimi-deliver/section-audits/07-analytic-components/section-07.lean)

#### 8. Ribet normalizers and exchange identities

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
identities and exchange limits. Six open dependencies. [Companion](kimi-deliver/section-audits/08-arithmetic/section-08.lean)

#### 9. Seven residual local expansions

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
[Companion](kimi-deliver/section-audits/09-residual/section-09.lean)

#### 10. Lower bound from reciprocal volume heights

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
[Companion](kimi-deliver/section-audits/10-lower-bound/section-10.lean)

#### 11. The star inequality and the good second scale

**Role.** Combine the family, covolume and crude estimates into the star inequality, then choose a
second scale with an exponentially small residual error.

**Companion proofs.**

- The missing-dimension multiplication gives the $4dx^{99}$ term after cancelling $b\neq0$, using
  $b^2x^{99}\ge0$.
- Substituting $h=H-m\,\mathrm{rem}+L$ and using $d>0$ gives the star cancellation.
- The full denominator $maT$ is nonzero, since all three factors are positive.
- The exact prime-error identity is proved by field algebra:
  $$R=\frac{m\,\mathrm{rem}}{maT}+\left(R_x-\frac AT R_1\right).$$
  The second residual term keeps its sign.
- The residue class squares to $1$, and the exponential substitution keeps the required exponent.

The resulting bound in the review is
$$R_{N_0}(x)\le\frac{(\log b)^2\mathcal B}{maT}+e^{-10^6\log x}.$$

**Not covered by this section's companion.** The higher family data, the final scale bounds, the polar moments, admissibility
after the record change, and replay. Four open dependencies.
[Companion](kimi-deliver/section-audits/11-final-bound/section-11.lean)

#### 12. Half-plane nonvanishing and final wrappers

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
[Companion](kimi-deliver/section-audits/12-final-wrappers/section-12.lean)

#### What this does and does not show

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
`RiemannHypothesis` ([Status](#status), [docs/12](docs/12-verification.md) section 1). What no one has done yet is the
third item, a human referee's reading of the deep arguments.

**Done (17 December 2026).** Kimi has since run that full build itself, with the user's approval. Lean 4.35.0 compiled all 9,843 jobs of commit `72fead1` with exit status 0. `#print axioms` for the five exports and for `New.grh`, `New.zeros_on_line` and `New.zeta_zeros_on_line` gives only `propext`, `Classical.choice` and `Quot.sound`. The limit that had held it up was a 16 GiB disk quota, not memory, and the run finished once the quota was raised to 32 GiB. So both machine checks in Kimi's list are now done by Kimi too. The human referee is still missing. Evidence and Claude Code's recheck: [docs/17](docs/17-certification.md) and [`kimi-deliver/rh-certification/`](kimi-deliver/rh-certification/README.md).

The same text, typeset: [docs/16](docs/16-proof-chain.md) ([PDF](docs/16-proof-chain.pdf)).

#### The glue on eight pages

Kimi's phase 8 summary paper ([PDF](kimi-deliver/phase8/paper.pdf), [check](kimi-deliver/phase8/CHECK-REPORT.md), 17 December 2026) sets out, in eight pages, the part of the argument that
this translation writes in ordinary notation: the definitions, the algebra and the inequalities that
join the deep theorems into one chain (Claude Code's reading of the paper, checked page by page). The
deep theorems themselves are stated there, not derived. Page 5 lists Theorems A, B
and C (short forms, enough forms, integral forms long) as three numbered items with no proofs.
Proposition 4.1 has neither a proof nor a citation, and the half-plane theorem 7.1 gets one paragraph.
Those are the parts that Zhou et al. and Liu write out in full ([docs/21](docs/21-written-proofs-compared.md)).
Kimi's phase 10 paper ([PDF](kimi-deliver/phase10/paper.pdf), [check](kimi-deliver/phase10/CHECK-REPORT.md)) has since
written out the argument for Theorem C, conditional on seven inputs it quotes from the Lean source.
Click a page to enlarge it.

| | | | |
|:---:|:---:|:---:|:---:|
| [<img src="docs/images/phase8-glue/page-1.png" width="200" alt="Page 1: title, abstract, Theorems 1.1 and 1.2">](docs/images/phase8-glue/page-1.png) | [<img src="docs/images/phase8-glue/page-2.png" width="200" alt="Page 2: scales, prime errors and analytic data">](docs/images/phase8-glue/page-2.png) | [<img src="docs/images/phase8-glue/page-3.png" width="200" alt="Page 3: one-sided analytic estimates">](docs/images/phase8-glue/page-3.png) | [<img src="docs/images/phase8-glue/page-4.png" width="200" alt="Page 4: arithmetic covolumes and heights">](docs/images/phase8-glue/page-4.png) |
| 1. The two theorems and notation | 1. Scales and prime errors | 2. One-sided estimates | 3. Covolumes and heights |
| [<img src="docs/images/phase8-glue/page-5.png" width="200" alt="Page 5: Theorems A, B and C stated without proof, and the covolume prime-error bound">](docs/images/phase8-glue/page-5.png) | [<img src="docs/images/phase8-glue/page-6.png" width="200" alt="Page 6: the good second scale and half-plane nonvanishing">](docs/images/phase8-glue/page-6.png) | [<img src="docs/images/phase8-glue/page-7.png" width="200" alt="Page 7: functional equations and the final zero statements">](docs/images/phase8-glue/page-7.png) | [<img src="docs/images/phase8-glue/page-8.png" width="200" alt="Page 8: references">](docs/images/phase8-glue/page-8.png) |
| 4, 5. **A, B, C stated, not proved**; prime-error bound | 6, 7. Second scale; half-plane | 8. Functional equation; zeros on the line | 9. References |

**The note for referees (2 pages).** It comes with the paper. Page 1 states the two theorems and the
logical route from the covolume comparison to the critical line. Page 2 lists the imported results in
eight areas, fit families and Selmer-length normalizers among them, and then asks five questions.
In Claude Code's reading, all five questions concern bookkeeping: signs, hypotheses, normalizations and
two textbook references, still marked UNVERIFIED. None of them asks a referee whether the deep
theorems (A, B and C) are true, even though the note itself says that judgement is what formal
verification cannot replace.

**Fixed in [docs/22](docs/22-questions-for-referees.md)** ([PDF](docs/22-questions-for-referees.pdf)).
It adds six theorem-level questions: Theorems A, B and C, whether one family serves all three, the
bridge from a one-sided prime bound to no zeros, and the textbook prime windows. Each one names its
Lean declaration and where Zhou et al. and Liu write the argument out. Kimi's note is kept as delivered.
Since then, question 6 is settled from the book, and the guide
[`guides/covolume-slice/GUIDE.pdf`](guides/covolume-slice/GUIDE.pdf) explains in ordinary mathematics
why Theorem C's lower bound follows once both directions have upper bounds (see docs/22, question 3).

| | |
|:---:|:---:|
| [<img src="docs/images/phase8-glue/referees-page-1.png" width="200" alt="Note for referees, page 1: main statements and logical route">](docs/images/phase8-glue/referees-page-1.png) | [<img src="docs/images/phase8-glue/referees-page-2.png" width="200" alt="Note for referees, page 2: imported results and five questions for referee judgement">](docs/images/phase8-glue/referees-page-2.png) |
| Main statements; logical route | Imported results; five questions |

### The full papers

For the complete argument, rather than a section at a time:

| Paper | What it is |
|---|---|
| [`paper.pdf`](kimi-deliver/phase7/paper.pdf) (193 pp) | The guided paper: the whole proof as ordinary mathematics, in the order of the 45 steps |
| [`derivations.pdf`](kimi-deliver/phase7/derivations.pdf) (481 pp) | The derivation paper: every step worked out in full, with its link to the Lean |
| [Referee packet](kimi-deliver/phase7/REFEREE-PACKET.pdf) (5 pp) | The theorem chain, the 21 CHECKED steps and their gaps, the deep inputs, and 15 yes/no questions for a referee |

## On Prove2Me

The proof and this project's notes also live on [Prove2Me](https://prove2.me). Every link, checked on
16 December 2026, is in [docs/14](docs/14-prove2me.md). The main ones:

| What | Link |
|---|---|
| The proof chain as 43 ordered milestones (this project) | [The compact Lean edition of the Alpöge and Claude proof of GRH: a guided formal reading](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) |
| The community mission on the proof, with our eight notes (reading map, readers' guide, corrected Theorem B, analytic guide, endgame, verification status) | [Verifying the Alpöge–Claude Proof of the Riemann Hypothesis](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) |
| RH itself, Proved | [`Riemann_hypothesis`](https://prove2.me/theorems/91a06865-1b6c-4a2f-a519-8a38daad5ecf) and [`mathlib_riemannHypothesis`](https://prove2.me/theorems/f1eccbd4-3af0-46da-b120-55b13cc8d8db) |
| GRH for Dirichlet L-functions, Proved | [`AlpoegeClaudeRH.DirichletL_zeros_on_line`](https://prove2.me/theorems/4bcb146e-fdf4-4c09-9e00-da78e7353fe7) |
| Theorems A and C, with our accepted proofs | [`GRHLean.Data.short_forms`](https://prove2.me/theorems/3a093d8d-9319-5834-814e-bc6beaf20ebb) and [`GRHLean.Data.integral_forms_long`](https://prove2.me/theorems/7e9d17b1-6b8c-5db6-8aed-cf23a29bda50) |
| What RH says, in Riemann's terms (this project) | [Riemann (1859): the xi function and nontrivial zeros](https://prove2.me/missions/Riemann_(1859)%3A_the_xi_function_and_nontrivial_zeros) |
| Equivalent zero criteria and the explicit formula (this project) | [Universal vanishing and the π/ψ bridge](https://prove2.me/missions/Universal_vanishing_and_the_%24%5Cpi%2F%5Cpsi%24_bridge) |
| Search every uploaded node of the proof | [Formalpedia: `GRHLean`](https://prove2.me/formalpedia?q=GRHLean) and [`AlpoegeClaudeRH`](https://prove2.me/formalpedia?q=AlpoegeClaudeRH) |
| RH equivalents built on the shared RH theorem | [Broughan's Equivalents of the Riemann Hypothesis](https://prove2.me/collections/broughan-s-equivalents-of-the-riemann-hypothesis) |

Our submissions, the background missions on primes by last digit, the other RH missions and the
remaining Formalpedia searches are in [docs/14](docs/14-prove2me.md).

## Related repositories and papers

Many groups are working on the same proof. The full comparison, checked on 16 December 2026, is in
[docs/15](docs/15-related-work.md); all 379 GitHub repositories found are listed in
[`data/related-repos-2026-12-16.tsv`](data/related-repos-2026-12-16.tsv).

**Where the proof itself lives**

| Version | Repository | What it is | Relation to this repository |
|---|---|---|---|
| Alpöge's original, 20 Nov 2026 | Announced at [alpo.ge/remark.pdf](https://alpo.ge/remark.pdf); kept on the `original` and `alpoge` branches of [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis), and unchanged in [homeowmorphism/riemann-hypothesis-original](https://github.com/homeowmorphism/riemann-hypothesis-original) | 175,187 files, about 17.4 million lines, no comments | Not followed here |
| The compact rewrite, 25 Nov 2026 | [lsernau/grh-lean](https://github.com/lsernau/grh-lean) by Luke Sernau, colleagues at Anthropic and Claude | Two editions at commit `72fead1`: `grh/` (readable, about 300,000 lines) and `grh-compact/` (about 76,000 lines), same five theorems | **This repository follows `grh-compact/` only** |
| Community cleanup | `main` of [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) | Since 25 Nov, a copy of the readable edition `grh/` at `72fead1`, being tidied towards Mathlib style | Same commit, other edition |

**The closest relatives** (more in [docs/15](docs/15-related-work.md) section 3; the comparisons are this repository's reading of their READMEs)

| Repository | What it has | How it differs from this one |
|---|---|---|
| [yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis) | A 337-page natural-language proof of Dirichlet GRH | Same edition and commit; one continuous manuscript, with no per-step grades |
| [jimjamzola/RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction) | Reconstructions, including 117 pages from the readable edition, with "landmines" marked | Readable edition, not compact; already compared by Kimi |
| [mrubinst/alpoge-claude-rh-explained](https://github.com/mrubinst/alpoge-claude-rh-explained) | Rubinstein's 61-page outline in classical language | Different route; 0 of his 13 hypotheses closed, 5 partial, 8 open against ours |
| [nasqret/riemann-rev](https://github.com/nasqret/riemann-rev) | Dashboard, map and a draft layered write-up | Covers both versions; draft, not step-graded |
| [adjoint-functor/theta-periods-to-rh-reader](https://github.com/adjoint-functor/theta-periods-to-rh-reader) | Reading edition and proof map | Also on `grh-compact`; aims to shorten steps with literature theorems |
| [tamnd/grh-lean-handbook](https://github.com/tamnd/grh-lean-handbook), [tamnd/riemann-handbook](https://github.com/tamnd/riemann-handbook) | Textbooks for students | Readable edition and original respectively |
| [rh-lean-roadmap/rh-lean-roadmap](https://github.com/rh-lean-roadmap/rh-lean-roadmap) | An exposition and source index, book on Zenodo | Original release |
| [Sidler4Hare/alpoge-claude-rh-reconstruction](https://github.com/Sidler4Hare/alpoge-claude-rh-reconstruction) | A 329-page reconstruction | Original; its main theorem is conditional |
| [slatinwine/grh-lean-guide](https://github.com/slatinwine/grh-lean-guide) | Chinese guide, lemma-by-lemma account, build report | Same edition; much shorter |

**Papers since the announcement that write the proof in natural language** (arXiv, from 20 Nov 2026)

| Paper | Similar to this repository? |
|---|---|
| Liu, [arXiv:2611.38136](https://arxiv.org/abs/2611.38136), a complete written proof of Dirichlet GRH | Same arrangement as the compact edition, but written "without reference to any part of the Lean formalization"; this repository ties every step to Lean |
| Zhou, Terzopoulos and Wu, [arXiv:2612.13303](https://arxiv.org/abs/2612.13303), compressing the Lean proof for a graduate-student reader | Closest in method: AI-written, unit by unit, each unit tied to Lean, plus a roadmap; they also rebuild each unit in Lean |
| Banks, [arXiv:2612.09198](https://arxiv.org/abs/2612.09198), an expository account | Same aim; Theorems A, B and C sketched, which is where this repository also uses named deep inputs |
| Holtz, [arXiv:2612.03144](https://arxiv.org/abs/2612.03144), *The Riemann Hypothesis for humans* | Matches only the endgame; leaves the arithmetic bound underived, as it says |
| Askianakis, [arXiv:2612.00887](https://arxiv.org/abs/2612.00887), the proof's steps traced to earlier work | Complementary: traces the deep inputs to the literature, which this repository does not |
| Adriazola, [arXiv:2612.19682](https://arxiv.org/abs/2612.19682); Dehaye and Fröhlich, [arXiv:2612.04205](https://arxiv.org/abs/2612.04205) | Partial: a sharper final criterion; a condensed rewrite of selected parts |

Audits, history papers and claimed extensions are in [docs/15](docs/15-related-work.md) section 7.
None of these works has been refereed, and nothing here checks whether they are correct.

## Status

| Question | Answer | Evidence |
|---|---|---|
| Is RH proved? | Yes, as a formal Lean theorem with exactly Mathlib's statement [`RiemannHypothesis`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/RiemannZeta.html#RiemannHypothesis), on the axioms `propext`, `Classical.choice` and `Quot.sound` | [Lean FRO and Mathlib Initiative, 21 Nov 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/); [Sutherland](https://math.mit.edu/~drew/grh/) |
| Is GRH proved? | For Dirichlet L-functions only (all moduli, all characters). Not for Dedekind, Hecke or general automorphic L-functions. | [Sutherland](https://math.mit.edu/~drew/grh/) |
| Is it independently verified? | Yes, by machine: several independent kernels accept both the original release and the compact edition that this project follows | [docs/12](docs/12-verification.md) section 1 |
| Has Kimi reproduced the machine check? | Yes, 17 Dec 2026: full Lean 4.35.0 build of `72fead1` (9,843 jobs, exit 0); all 8 final theorems on the 3 standard axioms only | [docs/17](docs/17-certification.md); [`kimi-deliver/rh-certification/`](kimi-deliver/rh-certification/README.md) |
| Which Lean does the readable form follow? | The compact edition, [lsernau/grh-lean at commit `72fead1`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact), about 76,000 lines of code | [Sutherland, short proof](https://math.mit.edu/~drew/shortgrh/); [Molnár, arXiv:2611.39024](https://arxiv.org/abs/2611.39024) |
| How far is the readable form? | 45 steps: **24 EXPLAINED, 21 CHECKED, 0 INFERRED** (Kimi, phase 7, self-review) | [`GAPS.md`](kimi-deliver/phase7/reports/GAPS.md) |
| Does it follow the Lean? | All 45 step locations are correct; 9 steps read line by line; one statement is wrong (step 6.7) | [docs/12](docs/12-verification.md) section 2 |
| Has a human refereed it? | No | [docs/04](docs/04-getting-it-reviewed.md) |

## Start here

| If you want | Read |
|---|---|
| **Where to begin: the proof one section at a time** | [The section reviews](#read-this-first-the-proof-section-by-section), all 12 sections |
| The idea in plain English | [docs/00, summary](docs/00-summary.md) |
| To check whether the proof is verified, and whether the prose follows it | [docs/12, verification](docs/12-verification.md) |
| To referee | [Referee packet](kimi-deliver/phase7/REFEREE-PACKET.pdf) (5 pp): theorem chain, the 21 CHECKED steps with their gaps, the deep inputs, 15 yes/no questions |
| The full readable proof | [`paper.pdf`](kimi-deliver/phase7/paper.pdf) (193 pp) and the derivation paper [`derivations.pdf`](kimi-deliver/phase7/derivations.pdf) (481 pp) |
| One step at a time | [The 45 steps](docs/11-the-45-steps.md) and [one page per step](derivations/README.md) |
| Who did what | [docs/05](docs/05-who-did-what.md) |
| Everything on Prove2Me: missions, milestones, our notes and submissions, Formalpedia | [docs/14](docs/14-prove2me.md) |
| Other repositories and papers on the same proof, and how they differ | [docs/15](docs/15-related-work.md) |
| To run the same method on another proof | [The playbook](playbook/README.md), and [docs/13](docs/13-method-and-lessons.md) for why each rule is there |

## What is left

ESTABLISHED (sources in [docs/12](docs/12-verification.md)): nothing is left to prove; the theorem is
proved and machine-checked. What is left is to explain it and to have it read.

1. **Human review.** Every grade is Kimi reviewing Kimi. Routes: [docs/04](docs/04-getting-it-reviewed.md).
2. **Correct step 6.7** (`spine-rh`). Its prose states the critical-strip claim, but the Lean
   declaration is the full statement ([docs/12](docs/12-verification.md) section 2.2).
3. **21 CHECKED steps** lack parts of the eight-part standard in [docs/06](docs/06-what-understanding-means.md). Each gap is named in
   [`GAPS.md`](kimi-deliver/phase7/reports/GAPS.md).
4. **Deep inputs** are named but not explained: [`DEEP-INPUTS.md`](kimi-deliver/phase7/reports/DEEP-INPUTS.md).
5. **Two textbook citations** (Montgomery and Vaughan, Corollary 11.19 and Lemma 15.1) are
   pending until someone checks the book: [`ATTRIBUTION.md`](kimi-deliver/phase7/reports/ATTRIBUTION.md).
6. **Rubinstein v2**: of his 13 hypotheses, 0 are closed by the compact route, 5 are partial and 8 are
   open, because v2 follows the original development: [`RUBINSTEIN-V2-13.md`](kimi-deliver/phase7/reports/RUBINSTEIN-V2-13.md).
7. **Layout**: `chktex` not run; 29 overfull lines in the paper: [`VALIDATION.md`](kimi-deliver/phase7/VALIDATION.md).

Full list and history: [docs/09, checklist](docs/09-checklist.md) and [docs/10, plan and status](docs/10-plan-and-status.md).

## Progress by phase

Grades: **INFERRED** means a summary only; **CHECKED** means the prose matches the Lean line by line;
**EXPLAINED** means all eight parts of [docs/06](docs/06-what-understanding-means.md) are present.

| Phase | Explained / Checked / Inferred | What it did | Record |
|---|---|---|---|
| 1 | 0 / 22 / 23 | Mapped 45 steps and 59 arrows | [`phase1/FINAL-REPORT.md`](phase1/FINAL-REPORT.md) |
| 2 | 0 / 28 / 17 | 30-page paper, blueprint, citation audit, arrow kinds | [`phase2/`](phase2/FINAL-REPORT.md) |
| 3 | 13 / 15 / 17 (stated in chat 15 Dec 07:18 UTC; phase not delivered) | Introduced EXPLAINED; chat hit its size limit | [chat export](openmath-chats/pathway-rh-chat.md) |
| 4 | 32 combined / 13 | Eight-agent swarm on the hardest gaps | [`phase4/SWARM-SUMMARY.md`](phase4/SWARM-SUMMARY.md) |
| 5 | 15 / 21 / 9 | Closed `ch3-ribet`, `ch2-energy`, `ch3-exchange` | [`phase5/SUMMARY.md`](phase5/SUMMARY.md), [delivery](kimi-deliver/phase5/REPORT.md) |
| 6 | 11 / 27 / 7 | Re-audit demoted 6; compared other write-ups | [`phase6/SUMMARY.md`](phase6/SUMMARY.md), [delivery](kimi-deliver/phase6/README.md) |
| 7 | **24 / 21 / 0** | Repaired the 6 demotions, closed the last 7, compared with Rubinstein v2, referee packet | [delivery](kimi-deliver/phase7/README.md), [`RESIDUAL-WORK.md`](kimi-deliver/phase7/reports/RESIDUAL-WORK.md) |
| 8 | 24 / 21 / 0 (unchanged) | 8-page summary paper, 48-page derivations, provenance report, referee note; typeset to journal style | [delivery](kimi-deliver/phase8/README.md), [Claude Code's check](kimi-deliver/phase8/CHECK-REPORT.md) |
| 10 | 24 / 21 / 0 (unchanged) | 9-page [paper on Theorem C](kimi-deliver/phase10/paper.pdf), the covolume lower bound, conditional on seven inputs quoted from the Lean source (OD-1 to OD-7); no phase 9 delivery is in this repository | [delivery](kimi-deliver/phase10/README.md), [Claude Code's check](kimi-deliver/phase10/CHECK-REPORT.md) |

## Repository map

| Path | Contents |
|---|---|
| [`docs/`](#documents) | This project's documents, each with a typeset PDF |
| [`derivations/`](derivations/README.md) | One page per step: statement, derivation, grade, Lean and Prove2Me links, reports |
| [`kimi-deliver/`](kimi-deliver/phase7/README.md) | Kimi's deliveries for phases 5 to 8 and [10](kimi-deliver/phase10/README.md), and the [section reviews](kimi-deliver/section-audits/README.md), unchanged; [phase 7 passes Kimi's own `SHA256SUMS`](kimi-deliver/phase7/SHA256SUMS) (256 of 256 files) |
| [`kimi-work/`](kimi-work/README.md) | Kimi's working folders: the phase 4 swarm and the work for phases 2 to 6 |
| [`kimi/`](kimi/PROMPT.md) | The prompts given to Kimi ([phase 2](kimi/PROMPT-phase2.md), [3](kimi/PROMPT-phase3.md), [5](kimi/PROMPT-phase5.md), [6](kimi/PROMPT-phase6.md), [7](kimi/PROMPT-phase7.md)) the [skills](kimi/skills/SKILL-human-proof-blueprint.md) it reads first, and the [house style](kimi/STYLE.md) for the section reviews |
| [`phase1/`](phase1/FINAL-REPORT.md) to [`phase6/`](phase6/SUMMARY.md) | Kimi's per-phase reports |
| [`playbook/`](playbook/README.md) | Reusable kit for any verified Lean proof without a readable version: [one master prompt](playbook/MASTER-PROMPT.md), [skill](playbook/SKILL-lean-to-readable-proof.md), [style template](playbook/STYLE-TEMPLATE.md) ([PDF](playbook/PLAYBOOK.pdf)) |
| [`openmath-chats/`](openmath-chats/pathway-rh-chat.md) | Chat exports: [RH & GRH, before the project](openmath-chats/rh-grh-chat.md), [phases 1 to 3](openmath-chats/pathway-rh-chat.md), [3 to 7](openmath-chats/pathway-rh-continuation-chat.md), [phase 7 delivery](openmath-chats/pathway-rh-continuation-tail-chat.md), [paper review](openmath-chats/paper6-review-chat.md); all reviewed in [docs/13](docs/13-method-and-lessons.md) |
| [`releases/`](releases/) | [The phase 7 bundle as downloaded](releases/rh-grh-readable-form-kimi-k3.1-pro-phase7.zip), and the [superseded phase 6 guided reading](releases/guided-reading-phase6/rh-grh-guided-reading.pdf) (75 pp) |
| [`data/`](data/entry-check-2026-12-16.md) | [Entry check output](data/entry-check-2026-12-16.md), [section reviews recheck](data/section-audits-recheck-2026-12-16.md), [Prove2Me inventory](data/prove2me-inventory-2026-12-15.json), [Prove2Me mission screenshots](data/prove2me-grh-mission-2026-12-16/04-milestones.png) |
| [`scripts/`](#scripts) | The two scripts below |
| [`paper/`](paper/rh-readable-proof-status.pdf) | The earlier status report, typeset |

## Documents

| No. | Document | What it answers |
|---|---|---|
| 00 | [Summary](docs/00-summary.md) ([PDF](docs/00-summary.pdf)) | What RH is, what the proof does, what is open; every claim checked |
| 01 | [Why the Lean proof is not readable](docs/01-why-the-lean-proof-is-not-readable.md) | Why a verified proof does not give understanding |
| 02 | [The approach](docs/02-the-approach.md) | The blueprint method |
| 03 | [Uploads](docs/03-uploads.md) | Every RH and GRH upload to Prove2Me by this account |
| 04 | [Getting it reviewed](docs/04-getting-it-reviewed.md) | arXiv endorsement and journal routes |
| 05 | [Who did what](docs/05-who-did-what.md) ([PDF](docs/05-who-did-what.pdf)) | Alpöge's proof, the Prove2Me copies and this project |
| 06 | [What understanding means](docs/06-what-understanding-means.md) ([PDF](docs/06-what-understanding-means.pdf)) | The eight-part standard behind the EXPLAINED grade |
| 07 | [Reading the graph](docs/07-reading-the-graph.md) ([PDF](docs/07-reading-the-graph.pdf)) | Boxes, statuses and the five arrow kinds |
| 08 | [Lean uploads and translation](docs/08-lean-uploads-and-translation.md) ([PDF](docs/08-lean-uploads-and-translation.pdf)) | Why more Lean uploads add no understanding |
| 09 | [Checklist](docs/09-checklist.md) ([PDF](docs/09-checklist.pdf)) | Done and open, stage by stage |
| 10 | [Plan and status](docs/10-plan-and-status.md) ([PDF](docs/10-plan-and-status.pdf)) | The seven steps, grades by phase, open issues |
| 11 | [The 45 steps](docs/11-the-45-steps.md) ([PDF](docs/11-the-45-steps.pdf)) | Every step with its Lean declaration, node and grade |
| 12 | [Verification](docs/12-verification.md) ([PDF](docs/12-verification.pdf)) | Proof status from primary sources; check of the prose against the Lean |
| 13 | [Method and lessons](docs/13-method-and-lessons.md) ([PDF](docs/13-method-and-lessons.pdf)) | How the four Open Math conversations reached this point; what worked, what cost re-prompts and compute |
| 14 | [Prove2Me links](docs/14-prove2me.md) | Every Prove2Me link for this project: missions, milestones, notes, submissions, RH and GRH nodes, collections, Formalpedia |
| 15 | [Related work](docs/15-related-work.md) ([PDF](docs/15-related-work.pdf)) | Alpöge's original, the compact rewrite, the other readable reconstructions, verification repos, and the papers since 20 Nov 2026, each compared with this repository |
| 16 | [The proof chain](docs/16-proof-chain.md) ([PDF](docs/16-proof-chain.pdf)) | The route through the twelve section reviews, what each Lean companion checks with its equations, what it leaves open, and Kimi's verdict beside the independent machine checks |
| 17 | [Certification run](docs/17-certification.md) ([PDF](docs/17-certification.pdf)) | Kimi's full Lean 4.35 build and global axiom report, what is in the archive, Claude Code's recheck, and what "verified" covers |
| 18 | [After the proof](docs/18-after-the-proof.md) ([PDF](docs/18-after-the-proof.pdf)) | What is still not understood about RH, what the proof gives for primes, and Kimi's 59 open dependencies classified, with how to close each ([CSV](docs/18-open-dependencies.csv)) |
| 19 | [Phase 9 prompt](docs/19-kimi-phase9-prompt.md) ([PDF](docs/19-kimi-phase9-prompt.pdf)) | Kimi prompt to turn every open dependency into a written lemma in the paper |
| 20 | [Polymath raw AI output](docs/20-polymath-raw-ai-output.md) ([PDF](docs/20-polymath-raw-ai-output.pdf)) | All 19 posts in the G.R.H. Polymath `#raw AI output` channel, how they differ from this repository, and what is worth posting there |
| 21 | [Written proofs compared](docs/21-written-proofs-compared.md) ([PDF](docs/21-written-proofs-compared.pdf), [concordance CSV](docs/21-concordance.csv)) | Why our translation of a verified proof still had 59 gaps, and section by section which written proofs (Zhou et al., Liu, Banks, two Polymath notes) fill them |
| 22 | [Questions for referees](docs/22-questions-for-referees.md) ([PDF](docs/22-questions-for-referees.pdf)) | The theorem-level questions the phase 8 referee note leaves out: Theorems A, B and C, the shared family, the Landau bridge and the prime windows, each tied to its Lean declaration and to Zhou et al. and Liu |
| A | [Node ids](docs/APPENDIX-node-ids.md) | All 170 Prove2Me node ids and 4 mission links |

## Scripts

| Script | Use |
|---|---|
| [`scripts/check_entries.py`](scripts/check_entries.py) | `python3 scripts/check_entries.py kimi-deliver/phase7/reports/entries.json <grh-compact checkout>`: checks that each step's declaration is at the stated line and that cited names exist |
| [`scripts/build_derivation_pages.py`](scripts/build_derivation_pages.py) | `python3 scripts/build_derivation_pages.py`: regenerates [`derivations/`](derivations/README.md) from Kimi's phase 7 entries |

## Who did what

- **Levent Alpöge, with Claude**: the proof, released 20 Nov 2026.
- **Luke Sernau, colleagues at Anthropic, and Claude**: the [compact edition](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207), 25 Nov 2026.
- **Independent checks**: [Sutherland](https://math.mit.edu/~drew/shortgrh/), [Molnár](https://arxiv.org/abs/2611.39024) and the [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).
- **Open Math model (Kimi K3.1 Pro on Open Math OS)**: all mathematical content of the readable
  form (the map, derivations, explanations, checks, papers and referee packet).
- **Claude (Anthropic), through Claude Code**: the prompts, the documents in [`docs/`](docs/12-verification.md), the checks in
  [docs/12](docs/12-verification.md), the scripts and the organisation of this repository.
- **The account holder**: directed the work and decided what was accepted at each phase.

Details: [docs/05](docs/05-who-did-what.md).

## Third-party material

[`justrh-hypotheses-source.txt`](kimi-deliver/phase7/reports/justrh-hypotheses-source.txt) quotes hypothesis statements from J. Adriazola's
[RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction) (CC-BY-4.0).
[`RUBINSTEIN-V2-13.md`](kimi-deliver/phase7/reports/RUBINSTEIN-V2-13.md) restates, with page references, the 13 hypotheses of
M. O. Rubinstein's zeta paper v2 ([official page](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)); his files are not included. The compact
edition is Apache-2.0, Copyright 2026 Anthropic, PBC ([README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/README.md)).

## References

1. Lean FRO and Mathlib Initiative, "Lean verification of the Riemann Hypothesis", 21 Nov 2026. <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
2. A. Sutherland, "RH Lean proof: verification files", updated 27 Nov 2026. <https://math.mit.edu/~drew/grh/>
3. A. Sutherland, "Shorter Lean proof of RH and GRH for Dirichlet L-functions: verification files", updated 27 Nov 2026. <https://math.mit.edu/~drew/shortgrh/>
4. L. Sernau et al., grh-lean, commit 72fead1, 25 Nov 2026. <https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207>
5. Z. G. Molnár, "From Proof Construction to Independent Checking: Reproducing the Lean Verification of RH and Dirichlet GRH on AArch64", arXiv:2611.39024, 28 Nov 2026. <https://arxiv.org/abs/2611.39024>
6. M. O. Rubinstein, Alpöge/Claude proof of GRH, official page. <https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/>
7. Clay Mathematics Institute, "Riemann Hypothesis". <https://www.claymath.org/millennium/riemann-hypothesis/>

All sources were opened on 16 Dec 2026.
