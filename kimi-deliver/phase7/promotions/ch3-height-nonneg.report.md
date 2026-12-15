# 1. Statement in plain words

The product formula forces every height bound for the constant family one to be nonnegative.

Formally, `HeightLe.nonneg` proves $0\le c$ from `HeightLe c 1`. The conclusion is only for the constant family $1$; it is not a claim that every family has nonnegative height, nor that its individual archimedean or p-adic logarithms are nonnegative.

All compact source locations in this report refer to pinned compact commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The one displayed Mathlib source location refers to that project's pinned manifest revision `56a005855ea17e0b0958f73ec801ae140b0a1679`. The small checks mentioned below are module-independent checks under Lean 4.33.1, not a replay of the pinned Lean 4.35.0 project.

# 2. Every object, with its Lean declaration and exact location

The symbols introduced below are report notation for the expressions at the cited locations, not new Lean declarations.

- `HeightLe.nonneg` is the target at `src/New/Heights/Heights.lean:65-77`. Its real parameter is $c$, and `HeightLe.mul` and `HeightLe.pow`, used in the consumer described below, are at `src/New/Heights/Heights.lean:47-50` and `src/New/Heights/Heights.lean:59-60`.
- `HeightLe c y` is defined at `src/New/Heights/Heights.lean:21-23`. It supplies a complex $H\ne0$, a real $\alpha$, and $e:\mathbb N\to\mathbb R$ with
  $\|\sigma H\|\le\exp\alpha$ for every $\sigma:\mathbb C\simeq\mathbb C$, and
  $\|\iota_2(Hy_\iota)\|\le\exp(e(\iota_1))$ for every relevant $\iota$, together with the eventual finite-prime estimate. At line 66, simplification of `y = 1` removes the factor $1$. The source names `d`, `f`, and `g` at lines 66 and 74 denote respectively the archimedean bound, the p-adic bounds, and the eventual sum bound.
- `PrimePadicIso` is the dependent pair of a prime `l` and a ring isomorphism from $\mathbb C$ to `PadicAlgCl l`, declared at `src/New/Heights/Heights.lean:15-17`. `PadicAlgCl` is the normed algebraic-closure target whose restriction to rational p-adic elements is used at lines 74-76.
- `log_product_formula` is at `src/New/Heights/Heights.lean:28-30`, with its meaning documented at lines 25-27. Its rational input is $q$, its finite cutoff is $M$, and `padicNorm p q` is the rational-valued p-adic norm whose real logarithm appears in the sum. Its hypothesis is
  `q.num.natAbs ⊔ q.den < M`.
- `isAlgebraic_of_padic` is declared at `src/Lib/CM/Genus/QuadraticZeta.lean:15-24` and invoked at `src/New/Heights/Heights.lean:67-68`. It uses the uniform 2-adic bounds to prove that $H$ is algebraic over $\mathbb Q$. Consequently `adjoin.finiteDimensional` and `NumberField.mk`, used at those same two lines, give the number-field structure on
  $$K=\mathbb Q\langle H\rangle.$$
- `AdjoinSimple.gen`, written `gen ℚ H` in the source, and `Algebra.norm` occur at `src/New/Heights/Heights.lean:70`. Write $u=\operatorname{gen}_{\mathbb Q}(H)\in K$, $n=\operatorname{finrank}_{\mathbb Q}K$, and
  $$q_0=\operatorname{Algebra.norm}_{\mathbb Q}(u)\in\mathbb Q.$$
  The subtype element $u$ coerces to $H$ in $\mathbb C$.
- The local estimate `k` is at `src/New/Heights/Heights.lean:69-73`. For a normed, characteristic-zero, algebraically closed field $F$, it concerns the finite type $E_F=(K\to_{\mathrm{alg},\mathbb Q}F)$ and proves the degree-normalized logarithmic norm bound from bounds for all global isomorphisms $\mathbb C\simeq F$.
- `Algebra.norm_eq_prod_embeddings`, `norm_prod`, and `prod_le_prod₀` are invoked at `src/New/Heights/Heights.lean:71`. The needed positivity and nonzero-degree facts are supplied by `finrank_pos.ne'`, `prod_pos`, and `Subtype.ext_iff` at line 73. The embedding count is `AlgHom.card`, declared at `Mathlib/FieldTheory/PrimitiveElement.lean:360-362` in the pinned Mathlib revision and available to the simplifier at compact Heights line 73.
- `exists_ringEquiv_extend` is declared at `src/Lib/General/LinearAlgebra/CommonEigenvectors.lean:35-47` and used at `src/New/Heights/Heights.lean:72-73`. It extends an embedding of the countable field $K$ to a global ring isomorphism. `mk_complex_eq_mk_padicAlgCl`, declared at `src/Lib/PadicHodge/PeriodRings/Ainf.lean:16-18`, supplies the cardinal equality for the p-adic instantiation at Heights line 75.
- `PadicAlgCl.norm_extends` and `Padic.eq_padicNorm` are the two norm-compatibility results rewritten at `src/New/Heights/Heights.lean:74-76`. They convert the norm in `PadicAlgCl p` of a rational element first to its norm in $\mathbb Q_p$ and then to `padicNorm p q_0`.
- The downstream consumer is `Data.integral_forms_long` at `src/New/Endgame/LongForms.lean:63-71`. Its source comment at lines 65-69 identifies the reciprocal-volume product, addition of heights, and the call to `.nonneg` at line 69.

# 3. Why this step is needed

`HeightLe.mul` adds height bounds under pointwise products, but addition alone can turn a useful lower bound into an assertion about a signed real constant with no known sign. The present lemma supplies exactly that missing sign when the pointwise product is the constant family $1$.

Concretely, `Data.integral_forms_long` takes the squared volume ratio, its reciprocal ratio, and uses `HeightLe.pow`, `HeightLe.mul`, and monotonicity before calling `.nonneg` at `src/New/Endgame/LongForms.lean:68-69`. Thus the product formula converts the sum of the two reciprocal height bounds into the lower bound needed for Theorem C.

Credit for both the role and the restriction to the constant family belongs to Alpöge's own comments. The architecture list at `src/New/Main.lean:49-60` calls `HeightLe.nonneg` the product formula input to the lower bound. The comment at `src/New/Endgame/LongForms.lean:67` gives the exact reciprocal-product use. The module comment at `src/New/Heights/Heights.lean:3-11` and the declaration comment at lines 62-64 say that bounds add in products and that a bound for the constant family $1$ is nonnegative.

# 4. Motivating proof idea, before algebra

A height witness need not itself be rational, but its 2-adic uniformity forces it to be algebraic. One can therefore replace it by the generator of the finite field it generates and take the rational algebra norm of that generator.

The key is to prove one norm estimate uniformly in any algebraically closed normed target. Every conjugate embedding of the generated field extends to a global isomorphism, so every factor in the norm product obeys the corresponding supplied bound. The complex choice gives the archimedean inequality, while each p-adic choice gives a finite-place inequality. Because all these products have the same number of conjugate factors, division by the field degree puts them on a common scale.

What remains is one rational number. A single sufficiently large finite cutoff includes every prime occurring in its numerator or denominator, and the rational product formula then cancels the complete normalized expression exactly. This mechanism is the one summarized by Alpöge's comments at `src/New/Heights/Heights.lean:19-27` and lines 62-64.

# 5. Complete proof, with the source results for each step

### 5.1. Extract the witness and obtain a number field

From `HeightLe c 1` and the simplification at Heights line 66, write the bounds as

$$d:\quad \forall\sigma:\mathbb C\simeq\mathbb C,\qquad \|\sigma H\|\le\exp\alpha,$$

$$f:\quad \forall\iota:\mathrm{PrimePadicIso},\qquad \|\iota_2H\|\le\exp(e(\iota_1)),$$

and, eventually in $M$,

$$g_M:\quad \alpha+\sum_{p<M,\ p\ \mathrm{prime}}e(p)\le c.$$

The factor $H*1$ has already simplified to $H$. Restricting $f$ to the displayed family at prime 2 gives exactly the hypothesis simplified by `simpa` at Heights lines 67-68. Hence `isAlgebraic_of_padic` proves `IsAlgebraic ℚ H`; `adjoin.finiteDimensional` makes $K=\mathbb Q\langle H\rangle$ finite-dimensional, and `NumberField.mk` installs its number-field structure. In particular $n=[K:\mathbb Q]$ is positive.

### 5.2. Prove the local normalized estimate `k`

Fix $F$ as in `k`, with a bound parameter $r$ and

$$h_F:\quad \forall\tau:\mathbb C\simeq F,\qquad \|\tau H\|\le\exp r.$$

The local source lemma also takes an equality of the cardinalities of $\mathbb C$ and $F$. By `Algebra.norm_eq_prod_embeddings` at Heights line 71,

$$\operatorname{algebraMap}_{\mathbb Q,F}(q_0)
 =\prod_{\sigma\in E_F}\sigma(u).$$

For each $\sigma\in E_F$, `exists_ringEquiv_extend` is applied at Heights lines 72-73 to the inclusion `K.val` and the underlying ring homomorphism `σ.1`. It produces $\tau:\mathbb C\simeq F$ with $\tau(H)=\sigma(u)$, by its `choose_spec` evaluated at the subtype generator. Consequently $h_F(\tau)$ yields

$$\|\sigma(u)\|=\|\tau H\|\le\exp r.$$

Now `norm_prod` and `prod_le_prod₀` at Heights line 71 give

$$0<\|\operatorname{algebraMap}_{\mathbb Q,F}(q_0)\|
 =\prod_{\sigma\in E_F}\|\sigma(u)\|
 \le(\exp r)^{|E_F|}=(\exp r)^n.$$

Here $|E_F|=n$ is `AlgHom.card`, the finite-embedding count simplified at Heights line 73. The lower positivity is not decorative: each $\sigma(u)$ is nonzero because $H\ne0$, embeddings are injective, and the generator coerces to $H$. These are the obligations discharged with `prod_pos` and `Subtype.ext_iff` at line 73. Thus the product is positive even when some conjugate norm is smaller than $1$.

Taking logarithms with `Real.log_le_log`, simplifying with `Real.log_pow` and `Real.log_exp`, and dividing by the positive integer $n$ using `div_le_iff₀` give

$$A_F(r):=\frac{\log\|\operatorname{algebraMap}_{\mathbb Q,F}(q_0)\|}{n}\le r.$$

This is precisely the conclusion displayed for `k` at Heights lines 69-70. The nonzero divisor is justified there by `finrank_pos.ne'`; positivity of the product is what permits the logarithmic monotonicity step. The standalone arithmetic from the product bound to this normalized inequality is also checked at `checks/HeightArithmeticChecks.lean:12-17`, whose named declarations `Real.log_le_log`, `Real.log_pow`, `Real.log_exp`, and `div_le_iff₀` occur at lines 14-16.

### 5.3. Instantiate the same estimate at the complex and p-adic targets

For $F=\mathbb C$, the cardinal equality is `rfl`, and $h_F$ is $d$. Rational casting and the complex norm also give the explicit archimedean expression

$$A_{\mathbb C}(\alpha)
 =\frac{\log\|\operatorname{algebraMap}_{\mathbb Q,\mathbb C}(q_0)\|}{n}
 =\frac{\log q_0}{n}\le\alpha.$$

For each prime $p$ in the filtered finite sum, the cardinal equality is `mk_complex_eq_mk_padicAlgCl`, and $h_F$ comes from $f$ at the pair containing that prime. The corresponding norm bound is

$$A_p(e(p)):=
 \frac{\log\|\operatorname{algebraMap}_{\mathbb Q,\mathrm{PadicAlgCl}(p)}(q_0)\|}{n}
 \le e(p).$$

The rewriter at Heights lines 74-76 then uses `PadicAlgCl.norm_extends` followed by `Padic.eq_padicNorm` to identify

$$A_p(e(p))=\frac{\log(\operatorname{padicNorm}\ p\ q_0)}{n}.$$

This explains two different senses in which the indices agree. First, every complex or p-adic norm product is indexed by its own finite type $E_F$ of $\mathbb Q$-embeddings, and every such type has the same cardinal $n$, so division by one common degree is legitimate. Second, after these local bounds are summed, all p-adic summands use the same finite filtered `range M` as the archimedean-height estimate. There is no sum over infinitely many primes and no replacement of conjugates by a different index set in a particular target.

### 5.4. Choose a cutoff satisfying both finite conditions

The eventual predicate extracted from $g$ has a threshold $N$. Set

$$B=q_0.\mathrm{num.natAbs}\sqcup q_0.\mathrm{den},
 \qquad M=N+(B+1).$$

Then $N\le M$ is exactly the use of `le_self_add` at Heights line 74, so $g_M$ holds. Also $B+1\le M$ by `Nat.le_add_left`, which is exactly the strict inequality $B<M$ supplied to `log_product_formula` at line 77. This single choice reconciles the eventual estimate with the strict numerator-denominator cutoff. Both arithmetic facts are checked at `checks/HeightArithmeticChecks.lean:7-8`.

Since $q_0\ne0$, `log_product_formula` gives

$$\log q_0+\sum_{p<M,\ p\ \mathrm{prime}}
 \log(\operatorname{padicNorm}\ p\ q_0)=0.$$

Here `Real.log q_0` is the real logarithm, hence the logarithm of the real absolute value; this agrees with the complex norm. The nonzero rational norm follows from the positive conjugate products above, not from an unsupported assumption about heights.

### 5.5. Finish by exact cancellation

Combining the normalized terms with `sum_div` and applying the rational product formula yields the complete chain

$$\begin{aligned}
0
&=\frac{\log q_0+\sum_{p<M,\ p\ \mathrm{prime}}
       \log(\operatorname{padicNorm}\ p\ q_0)}{n}\\
&=A_{\mathbb C}(\alpha)+\sum_{p<M,\ p\ \mathrm{prime}}A_p(e(p))\\
&\le \alpha+\sum_{p<M,\ p\ \mathrm{prime}}e(p)\\
&\le c.
\end{aligned}$$

The first equality is `log_product_formula`; the second uses the two local norm identifications and a common denominator; the first inequality uses `k` at the complex target and filtered `sum_le_sum` from `k` at each p-adic target; the last inequality is $g_M$. These are respectively the operations visible at Heights lines 74-77, including `sum_le_sum`, `sum_div`, `field`, and `zero_div`.

Finally, the finite support inside `log_product_formula` is not an extra assumption. Its proof at Heights lines 28-30 starts from `Nat.prod_pow_prime_padicValNat`, then uses `log_prod`, `padicValRat`, `padicValInt`, `q.cast_def`, and `log_div`. Prime factorization of the numerator and denominator gives $\log|q_0|$ as a signed prime sum, while the p-adic terms are its negative. The condition $B<M$ puts every supporting prime in the finite filtered range; outside it the rational p-adic valuation is zero, so the norm is $1$ and its logarithm is $0$. That is why the preceding equation is an exact finite calculation, rather than an appeal to an undefined infinite product.

# 6. A computed real-number toy example

This is a toy rational scalar example, not a construction of a `HeightLe` witness, not a proof of nonvacuity, and not a substitute for the conjugate-embedding argument. Take $q=-6/5$ and $M=13$. Its numerator is $-6$, its denominator is $5$, and the required cutoff is $\max(6,5)=6<13$. In the rational-generated-field specialization the degree is $1$ and the algebra norm is $q$, so this example tests the final exact cancellation.

Write $v_p=\operatorname{padicValRat}\ p\ q$. The primes below $13$ give the following values, with the usual convention $\operatorname{padicNorm}\ p\ q=p^{-v_p}$ for this nonzero rational:

| $p$ | valuation $v_p(q)$ | p-adic norm | real logarithm, displayed to double precision |
|---:|---:|---:|---:|
| 2 | $1$ | $1/2$ | $-0.6931471805599453$ |
| 3 | $1$ | $1/3$ | $-1.0986122886681098$ |
| 5 | $-1$ | $5$ | $1.6094379124341003$ |
| 7 | $0$ | $1$ | $0$ |
| 11 | $0$ | $1$ | $0$ |

The sign of $q$ does not change the absolute-value convention: $\operatorname{Real.log}(-6/5)=\operatorname{Real.log}(6/5)$. Also $\log(6/5)$ is displayed as $0.1823215567939546$, while the five nonarchimedean terms sum in double precision to $-0.18232155679395498$. Their displayed total is approximately $-1.942890293094024\times10^{-16}$, a rounding artifact, not an exact nonzero answer.

The exact real calculation is

$$\begin{aligned}
&\log(6/5)+\log(1/2)+\log(1/3)+\log 5+\log1+\log1\\
&\quad=(\log2+\log3-\log5)-\log2-\log3+\log5=0.
\end{aligned}$$

Division by the toy degree $1$ leaves zero. `checks/HeightToyChecks.lean:30-46` proves the cutoff and all five p-adic norm evaluations, and lines 48-55 prove the exact real logarithm identity. `checks/toy.json` records the separately labelled double-precision displays. This example deliberately distinguishes the valuation $v_5(q)=-1$ from the p-adic norm value $5$ and from its positive logarithm.

# 7. What breaks if a hypothesis is removed

- **Nonzero $H$.** This is essential, not merely a convenience for writing a norm. If the condition $H\ne0$ were deleted from `HeightLe`, then for any chosen $c<0$ the modified definition would admit $H=0$, $\alpha=c$, and $e=0$. All local norm bounds become $0\le\exp(\cdot)$, and the eventual sum is identically $c$. Thus the nonnegativity conclusion would be false for the modified notion. In the actual proof, $H=0$ also destroys the positive conjugate products used before taking logarithms.
- **The 2-adic family in $f$.** Without the uniform bounds used at Heights lines 67-68, `isAlgebraic_of_padic` is unavailable. A transcendental $H$ gives no finite-dimensional $K$, no positive finite degree, and no finite algebra-norm product of this form. Deleting any other p-adic bound also deletes the corresponding inequality $A_p(e(p))\le e(p)$ in the sum.
- **The archimedean bound $d$.** The complex instantiation of `k` has no input from which to prove $A_{\mathbb C}(\alpha)\le\alpha$. Individual p-adic bounds do not imply this complex conjugate estimate.
- **The eventual bound $g$.** The proof must choose $M$ after seeing $q_0$ so that the product-formula cutoff is large enough and the height estimate holds at that same $M$. A bound at an unrelated or fixed small cutoff is insufficient. For example, truncating the toy $q=-6/5$ at $M=3$ keeps only $p=2$ and gives $\log(6/5)+\log(1/2)=\log(3/5)<0$, not the required exact zero.
- **Finite-dimensionality and positive degree.** Removing either loses the finite conjugate index or makes division by $n$ invalid. The explicit `finrank_pos.ne'` at Heights line 73 is therefore a genuine proof obligation.
- **The product formula or prime support.** Omitting a supporting prime leaves its signed $\log p$ behind, so the first equality in the final chain fails. Conversely, one cannot infer nonnegativity from separate local logarithms: the toy terms at $2$ and $3$ are negative, the term at $5$ is positive, and only their total is zero.
- **A zero rational norm in an attempted shortcut.** The Lean rational lemma itself handles its zero branch by simplification, but that does not rescue the earlier positivity and logarithm argument for a zero $H$. The kernel's convention for `Real.log 0` must not be confused with the analytic product-formula reasoning for nonzero algebraic numbers.

# 8. Exact remaining deep inputs and validation status

At this dependency level the local calculation is complete, but it deliberately leaves the following earlier results unexpanded:

1. `isAlgebraic_of_padic`, `src/Lib/CM/Genus/QuadraticZeta.lean:17-24`. Its own proof uses countability of polynomials, density in the 2-adic setting, and extension of a ring isomorphism to refute a transcendence hypothesis. Explaining that analytic-countability argument is a separate dependency-level task.
2. `exists_ringEquiv_extend`, `src/Lib/General/LinearAlgebra/CommonEigenvectors.lean:38-47`. Its proof uses transcendence bases and cardinal arithmetic to extend the given embeddings. The present report verifies exactly how its `choose_spec` is used, but does not reprove that construction.
3. `mk_complex_eq_mk_padicAlgCl`, `src/Lib/PadicHodge/PeriodRings/Ainf.lean:16-18`. This cardinal comparison is the input allowing the same extension theorem to be applied in every `PadicAlgCl p`.
4. The imported `Algebra.norm_eq_prod_embeddings`, `AlgHom.card`, `PadicAlgCl.norm_extends`, and `Padic.eq_padicNorm`, used respectively at `src/New/Heights/Heights.lean:71` and lines 73-76. These supply the finite separable norm product, the common field-degree embedding count, and the two p-adic norm identifications. The finite prime-power factorization `Nat.prod_pow_prime_padicValNat`, invoked at Heights line 29, is likewise an earlier library input to `log_product_formula`.

No external book theorem, theorem number, or page is needed to close this local dependency chain.

Self-review: all eight parts are present in the required order, and the proof above includes the field degree, both norm calculations, positivity, finite support, common indices, the strict cutoff, and the nonzero divisor omitted by the previous version. This is AI-drafted self-review, not independent referee approval, not a source edit, and not an automatic grade promotion.

Validation: `lean --version` reported Lean 4.33.1, recorded in `checks/lean-version.log`. The commands `lean checks/HeightArithmeticChecks.lean` and `lean checks/HeightToyChecks.lean` both exited zero with empty diagnostics. Their logs are in `checks/HeightArithmeticChecks.log` and `checks/HeightToyChecks.log`, and the combined zero-exit and source-hygiene record is `checks/validation.log`. These focused checks are module-independent; the pinned compact Lean 4.35.0 module and the global compact build were not run. The attempt history, including two rejected drafts of the optional toy check, is in `attempts.md`.
