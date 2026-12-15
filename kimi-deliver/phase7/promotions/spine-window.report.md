# A good second scale in every long window

## 1. Plain statement

For every sufficiently long logarithmic window, the weighted difference of two polar error functions is exponentially small somewhere in that window, uniformly for every weight in the stated range.

More precisely, `IsPolar.exists_window_sub_mul_le` says that if $E$ and $E'$ are polar, then for every sufficiently large real $t$ and every real $X$ with $0\le X\le e^t$, there is a real $u\in[t,t^2]$ such that

$$
E(u)-XE'(u)\le e^{-t}.
$$

This is an upper bound on a signed difference, not an absolute-value bound and not a two-sided prime number theorem. The source is `src/New/Endgame/OneSidedCriterion.lean:73-99`; the pinned file ends at line 99.

**Status.** This report gives the eight parts in order at the dependency level of that declaration. It is self-review for coordinator checking, not independent referee approval and not a replay of the pinned Lean 4.35.0 project.

## 2. Objects and exact Lean locations

- `IsPolar.exists_window_sub_mul_le`, `src/New/Endgame/OneSidedCriterion.lean:73-99`, is the target. Its implicit objects are $E,E':\mathbb R\to\mathbb R$ and $r,r':\mathbb C\to\mathbb C$. The variables $t,u,v,X$ are real. The prime on $E'$ is part of the Lean identifier, not differentiation.
- `IsPolar`, `src/Lib/Analytic/Landau/PolarLandau.lean:34-36`, packages the exact input. It requires measurability of $E$, a real constant $C$ and a complex meromorphic $\Phi$, the growth bound $|E(v)|\le Ce^v$ for $v\ge0$, and the Laplace representation
  $$
  \Phi(s)=\int_{0}^{\infty}E(v)e^{(1-s)v}\,dv\qquad(\Re s>2).
  $$
  It also requires $(s-1)\Phi(s)$ to be analytic on $\Re s\ge1$, and, for every $\Re\rho>0$, the punctured-neighborhood limit of $(z-\rho)\Phi(z)$ to be $r(\rho)$. Thus poles are at most simple in that region, and there is no pole at $s=1$. No additional positivity or nonvanishing of $r$ is assumed here.
- `IsPolar.eventually_moment_le`, `src/New/Endgame/OneSidedCriterion.lean:41-67`, is the preceding local result. For $R>3$ sufficiently close to $3$ and then for all large $t$, it supplies both
  $$
  |F(v)|\le te^v\quad(v\ge0)
  $$
  and, for every $k\in\mathbb N$, integrability and the moment estimate
  $$
  \left|\mathcal M_F(k)\right|\le \frac{k!\,t}{R^k},
  \qquad
  \mathcal M_F(k):=\int_0^\infty v^ke^{-3v}F(v)\,dv.
  $$
  Here $F$ is instantiated first with $E$ and then with $E'$. The notation $\mathcal M_F$ is introduced only for this explanation; it is not a new Lean declaration.
- At `OneSidedCriterion.lean:75-79`, the two eventual moment statements are intersected with $R\in(3,4)$. Consequently one fixed real $R$ serves both functions. The eventual lower bounds on $t$ include
  $$
  t\ge9,\qquad t\ge\frac{99}{\log R-\log3}.
  $$
- At line 80, $k=\lceil t^2/9\rceil_{\mathbb N}$. The parentheses in $k!$ denote the natural factorial, cast to $\mathbb R$ in the formulas below. At lines 74-75 the weight range is exactly $X\in[0,e^t]$.
- `laplace_pow`, `src/Lib/Analytic/Landau/PolarLandau.lean:45-50`, is the factorial Laplace formula used at `OneSidedCriterion.lean:82-83`. After its real cast, for $\lambda>0$ it gives
  $$
  \int_0^\infty v^ke^{-\lambda v}\,dv=\frac{k!}{\lambda^{k+1}}.
  $$
- The exact integrand introduced at `OneSidedCriterion.lean:85-88` is
  $$
  v^k\left(e^{7t-Rv}+e^{2t-t^2-v}
  +e^{-3v}\bigl(E(v)-XE'(v)-e^{-t}\bigr)\right).
  $$
  Its integral on $(0,\infty)$ will be called $\mathscr I_k$.
- For the calculation it is convenient to name four real numbers:
  $$
  \begin{aligned}
  \mathcal A_t&=e^{7t}\frac{k!}{R^{k+1}},&
  \mathcal B_t&=e^{2t-t^2}k!,\\
  \mathcal C_t&=e^{2t}\frac{k!}{R^k},&
  \mathcal D_t&=e^{-t}\frac{k!}{3^{k+1}}.
  \end{aligned}
  $$
  These are expository names for the expressions at lines 86-93, not additional source declarations. In particular, $\mathcal D_t$ is the magnitude of the negative $e^{-t}$ contribution omitted by the earlier exposition.
- For the downstream role, `primeError` is defined at `src/New/Endgame/PrimeError.lean:36-39`, and `isPolar_primeError` at lines 66-71 supplies polar instances for $v\mapsto\operatorname{primeError}(d,M,e^v)$ under its stated congruence and coprimality hypotheses. The target does not reprove those analytic inputs.

All integrals are the source's Bochner integrals on `Ioi 0`. Integrability is established before the source splits them; a nonintegrable integral is not treated as though the Laplace formula applied to it.

## 3. Why this step is needed

The volume and height estimates do not directly control the second-scale prime errors at every point. They need one logarithmic scale in a long interval at which the combination $E(u)-XE'(u)$ is already below the permitted error. Changing to that scale then makes the one-sided prime-error estimate possible.

This necessity is stated by Alpöge's own module comment at `OneSidedCriterion.lean:4-7`: the conclusion supplies a point in $[t,t^2]$ and replaces a pointwise prime number theorem in progressions when the second scale is chosen. His architecture comment at `src/New/Main.lean:69-75` likewise identifies this declaration as the step producing the second-scale estimate.

The immediate consumer is `eventually_primeError_le_rpow`, `src/New/Main.lean:149-167`. At lines 151-158 it instantiates $E$ and $E'$ with polar prime errors, applies the result to a density ratio $X$, and obtains $u$. At lines 159-165 it changes only the second logarithmic scale to $u$ and combines the resulting small term with `star_inequality`. Without the window result, that second-scale bracket has no exponentially small upper bound.

## 4. Motivating proof idea before algebra

Assume that no point in the window works. The signed term is then strictly positive throughout the window. Outside the window it need not be positive, so the proof adds two positive exponential terms. One controls the region before the window, and the other controls the region after it. Their integrals can be computed exactly.

Multiplying by a high power of the integration variable creates three positive or potentially positive contributions to compare with the fixed negative contribution coming from the tolerated error. The power is chosen so that each of those three contributions is at most one third of the negative reference in magnitude. That makes the total integral negative, contradicting the pointwise nonnegativity.

The two key ideas are Alpöge's own comments: `OneSidedCriterion.lean:85` says that the error expression plus two exponentials dominates outside the window, and line 89 says that in the mean with $k\approx t^2/9$, three terms are each at most a third of the negative one. The calculation below supplies the exact content of those comments.

## 5. Complete local proof

### 5.1 The moment input and its factorial origin

First specialize `IsPolar.eventually_moment_le` to both functions and choose one $R$ satisfying $3<R<4$. For all subsequent sufficiently large $t$, this gives the growth and moment inequalities displayed in Part 2.

The source of the moment bound is visible at `OneSidedCriterion.lean:43-67`, rather than being a generic assertion that factorials grow quickly:

1. The local statement `J` at lines 49-60 proves, by induction and dominated differentiation under the integral, that for $\Re s>2$ the $k$th iterated derivative of $\Phi$ is
   $$
   \Phi^{(k)}(s)=\int_0^\infty(-v)^kE(v)e^{(1-s)v}\,dv.
   $$
   At $s=4$ its modulus is $|\mathcal M_E(k)|$. The same statement applies to $E'$.
2. Lines 43-47 use analyticity of $(s-1)\Phi(s)$ and a compact thickening to obtain a ball about $4$ on which the removable-singularity hypothesis holds. Lines 63-67 apply `summable_taylor_of_removable`, declared at `src/Lib/Analytic/Landau/PolarLandau.lean:78-82`, at center $4$ and evaluation point $4+R$.
3. The norm of the $k$th Taylor term is $R^k|\mathcal M_E(k)|/k!$. It is bounded by the sum of the Taylor norms. Line 61 chooses $t$ at least that sum, so
   $$R^k|\mathcal M_E(k)|/k!\le t,$$
   which is exactly the stated moment estimate. The other eventual choice $t\ge C$ turns the `IsPolar` growth constant $C$ into $t$.

At the target, the factorial Laplace calculations themselves come from `laplace_pow`. For every $\lambda>0$, the nonzero right side and `Integrable.of_integral_ne_zero` at `OneSidedCriterion.lean:83` also yield integrability of $v^ke^{-\lambda v}$ on $(0,\infty)$. This is used for $\lambda=R,1,3$.

### 5.2 Parameters, the ceiling, and the scalar envelope

Write $L=\log3$ and $\delta=\log R-L$. The choices in Part 2 imply

$$
\delta>0,\qquad t\delta\ge99,
$$

where the second inequality is obtained by multiplying $t\ge99/\delta$ by the positive $\delta$. The source's `abs_sub_ceil_le` at line 96 gives

$$
\left|\frac{t^2}{9}-k\right|\le1,
$$

hence both

$$
\frac{t^2}{9}-1\le k,
\qquad
k\le\frac{t^2}{9}+1.
\tag{1}
$$

Also $R<4<3^2$, so strict monotonicity of the real logarithm and `Real.log_pow` give

$$
\log R<\log4<2L,
\qquad\text{therefore}\qquad \delta<L.
\tag{2}
$$

The source's `log_three_lt_d9` at line 95 implies the weaker rational bound used below,

$$
L<\frac{10}{9}.
\tag{3}
$$

The last preliminary inequality is the one proved by `nlinarith [t.add_one_le_exp]` at lines 81-82. Since $0\le X\le e^t$ and $t+1\le e^t$,

$$
t+tX+1=(t+1)+tX\le e^t+te^t=(t+1)e^t\le e^{2t}.
\tag{4}
$$

The two uses of $t+1\le e^t$ and the use of $t\ge0$ are essential in this chain.

### 5.3 Why the full integrand is nonnegative

Suppose, for contradiction, that no $u\in[t,t^2]$ satisfies the conclusion. Then for every $v$ in that closed interval,

$$
E(v)-XE'(v)-e^{-t}>0.
\tag{5}
$$

Within the window, both auxiliary exponentials are also positive, so the expression in parentheses in $\mathscr I_k$ is positive.

Now suppose $v>0$ is outside the window. The growth bounds give $-te^v\le E(v)$ and $E'(v)\le te^v$. Because $X\ge0$, and because $-t\le v$ implies $e^{-t}\le e^v$,

$$
\begin{aligned}
E(v)-XE'(v)-e^{-t}
&\ge-(t+tX)e^v-e^{-t}\\
&\ge-(t+tX+1)e^v\\
&\ge-e^{2t}e^v,
\end{aligned}
$$

where the last step is (4). Multiplication by $e^{-3v}>0$ therefore yields the common lower envelope

$$
e^{-3v}\bigl(E(v)-XE'(v)-e^{-t}\bigr)\ge-H(v),
\qquad H(v):=e^{2t-2v}.
\tag{6}
$$

There are two outside cases, exactly corresponding to lines 97-99:

- If $0<v<t$, use the first auxiliary. By `Real.exp_le_exp`, $H(v)\le e^{7t-Rv}$, because
  $$
  (7t-Rv)-(2t-2v)=(7-R)t+(R-2)(t-v)>0.
  $$
  Both terms are positive since $3<R<4$ and $v<t$. The second auxiliary is nonnegative.
- If $v>t^2$, use the second auxiliary. Here $H(v)\le e^{2t-t^2-v}$, because
  $$
  (2t-t^2-v)-(2t-2v)=v-t^2>0.
  $$
  The first auxiliary is nonnegative.

Thus the sum of the two auxiliaries is at least $H(v)$ outside the window. Together with (5) and (6), the parenthesized expression is nonnegative for every $v>0$. Since $v^k\ge0$, `setIntegral_nonneg` at line 88 gives

$$
0\le\mathscr I_k.
\tag{7}
$$

### 5.4 Split the integral, retaining the negative contribution

The Laplace integrability from Section 5.1, the moment integrability from `eventually_moment_le`, and `integral_add` and `integral_sub` at lines 90-93 permit exact splitting:

$$
\mathscr I_k
=\mathcal A_t+\mathcal B_t+\mathcal M_E(k)-X\mathcal M_{E'}(k)-\mathcal D_t.
\tag{8}
$$

Indeed, the first auxiliary uses $\lambda=R$, the second uses $\lambda=1$, and the tolerance term uses $\lambda=3$. Explicitly, the often omitted negative term is

$$
-\int_0^\infty v^ke^{-3v}e^{-t}\,dv
=-e^{-t}\frac{k!}{3^{k+1}}
=-\mathcal D_t.
$$

The two-sided moment bounds give

$$
\mathcal M_E(k)\le\frac{k!\,t}{R^k},
\qquad
-\mathcal M_{E'}(k)\le\frac{k!\,t}{R^k}.
$$

Since $X\ge0$, multiplication of the second inequality by $X$ preserves its direction. Therefore

$$
\begin{aligned}
\mathcal M_E(k)-X\mathcal M_{E'}(k)
&\le \frac{k!(t+tX)}{R^k}\\
&<\frac{k!(t+tX+1)}{R^k}\\
&\le e^{2t}\frac{k!}{R^k}=\mathcal C_t.
\end{aligned}
\tag{9}
$$

The strict step uses $k!/R^k>0$, and the last step uses (4). This is the force of `lt_add_one`, `K`, and the ring identity at source lines 92-93. Combining (7), (8), and (9) gives

$$
\mathcal D_t<\mathcal A_t+\mathcal B_t+\mathcal C_t.
\tag{10}
$$

### 5.5 Each positive term is at most one third of the negative reference

All four quantities $\mathcal A_t,\mathcal B_t,\mathcal C_t,\mathcal D_t$ are positive. Also

$$
\frac{\mathcal D_t}{3}=e^{-t}\frac{k!}{3^{k+2}}.
$$

Direct cancellation of the positive factorial and exponential factors gives the three ratios and their logarithms:

$$
\begin{aligned}
\frac{\mathcal A_t}{\mathcal D_t/3}
&=\frac{e^{8t}3^{k+2}}{R^{k+1}},&
\log\frac{\mathcal A_t}{\mathcal D_t/3}
&=8t+L-(k+1)\delta,\\
\frac{\mathcal B_t}{\mathcal D_t/3}
&=e^{3t-t^2}3^{k+2},&
\log\frac{\mathcal B_t}{\mathcal D_t/3}
&=3t-t^2+(k+2)L,\\
\frac{\mathcal C_t}{\mathcal D_t/3}
&=\frac{e^{3t}3^{k+2}}{R^k},&
\log\frac{\mathcal C_t}{\mathcal D_t/3}
&=3t+2L-k\delta.
\end{aligned}
\tag{11}
$$

These use `Real.log_exp` and `Real.log_pow`; every denominator is nonzero. It remains to prove that all three logarithms are negative.

**First auxiliary.** From (1), $k+1\ge t^2/9$. Since $\delta>0$ and $t\delta\ge99$,

$$
(k+1)\delta\ge\frac{t^2\delta}{9}
=\frac{t(t\delta)}9\ge11t.
$$

Consequently, by $t\ge9$ and (3),

$$
8t+L-(k+1)\delta\le L-3t<\frac{10}{9}-27<0.
\tag{12}
$$

**Second auxiliary.** From the other side of (1), $k+2\le t^2/9+3$. Since $L>0$,

$$
3t-t^2+(k+2)L\le3t-t^2+\left(\frac{t^2}{9}+3\right)L.
$$

Using (3), then $t^2\ge9t$, and finally $t\ge9$, gives the fully explicit chain

$$
\begin{aligned}
3t-t^2+\left(\frac{t^2}{9}+3\right)L
&<3t-\frac{71}{81}t^2+\frac{10}{3}\\
&\le3t-\frac{71}{9}t+\frac{10}{3}\\
&=\frac{10}{3}-\frac{44}{9}t\\
&\le-\frac{122}{3}<0.
\end{aligned}
\tag{13}
$$

**Moment envelope.** From $k\ge t^2/9-1$ and the same estimate $t^2\delta/9\ge11t$,

$$
k\delta\ge11t-\delta.
$$

Using (2) and then (3),

$$
3t+2L-k\delta\le\delta+2L-8t<3L-8t<\frac{10}{3}-72<0.
\tag{14}
$$

The tactic block at `OneSidedCriterion.lean:94-96` uses `log_three_lt_d9`, `abs_sub_ceil_le`, and the threshold on $t$ for these comparisons. Equations (12), (13), and (14) expose the arithmetic behind that block.

A positive ratio with negative logarithm is less than $1$. Hence (11) through (14) imply

$$
\mathcal A_t\le\frac{\mathcal D_t}{3},
\qquad
\mathcal B_t\le\frac{\mathcal D_t}{3},
\qquad
\mathcal C_t\le\frac{\mathcal D_t}{3}.
$$

Thus `add_le_add_three` and `add_thirds`, used at source line 94, give

$$
\mathcal A_t+\mathcal B_t+\mathcal C_t\le\mathcal D_t,
$$

contradicting (10). The assumed absence of a good point is therefore false, which proves the required existence statement exactly on $[t,t^2]$.

## 6. Computed real-number toy examples

These are toy checks of the real arithmetic only. They do not construct $E,E'$, do not establish `IsPolar`, and do not constitute numerical evidence for GRH.

### 6.1 A toy satisfying the actual tail thresholds

Take

$$
t=400,\qquad R=\frac{39}{10},\qquad k=\left\lceil\frac{400^2}{9}\right\rceil=17778.
$$

Numerical evaluation of the real logarithms gives

$$
\delta=\log(13/10)\approx0.26236426446749084,
$$

so

$$
t\delta\approx104.94570578699634\ge99,
\qquad
\frac{99}{\delta}\approx377.3379739841321<400.
$$

Also $3<R<4$, $t\ge9$, and $t^2/9=17777.777777\ldots$, so the stated ceiling is correct. Substitution into the three logarithms in (11) gives approximately

$$
\begin{aligned}
\log\frac{\mathcal A_t}{\mathcal D_t/3}&=-1463.4756456788518,\\
\log\frac{\mathcal B_t}{\mathcal D_t/3}&=-139266.673507481,\\
\log\frac{\mathcal C_t}{\mathcal D_t/3}&=-3462.114669125716.
\end{aligned}
$$

All are negative, as (12) through (14) predict. The decimals are ordinary floating-point approximations computed by `checks/window_toy.py`; the exact parameter choices and integer ceiling were also checked there. No enormous factorial or exponential was evaluated directly.

### 6.2 Small exact real-power and sign checks

For a separate small formula test, take $k=2$. The real-power calculations are

$$
\frac{2!}{4^{2+1}}=\frac{2}{64}=\frac1{32}=0.03125,
\qquad
\frac{2!\,(2+2\cdot1)}{4^2}=\frac8{16}=\frac12.
$$

At $t=2,X=1$, equation (4) is the valid small inequality

$$
2+2X+1=5=4+1\le e^4=e^2e^2.
$$

After this envelope step, the small $\mathcal C_t$ value is $2e^4/4^2=e^4/8\approx6.82476875414303$. The negative reference is

$$
\mathcal D_2=e^{-2}\frac{2!}{3^3}=\frac{2}{27}e^{-2}
\approx0.0100248357953046.
$$

Here $R=4$ and $t=2$ are deliberately only algebra-test values. They do not satisfy the theorem's selected regime $R<4$ and $t\ge9$, and no tail contradiction is inferred from these small values.

For the two outside signs, the compiled toy checks use $t=9$. At $R=7/2,v=1$, the low-region exponents satisfy

$$
2t-2v=16<\frac{119}{2}=7t-Rv,
$$

so $H(1)\le e^{7t-R}$. At $v=100$, the high-region exponents are

$$
2t-2v=-182<-163=2t-t^2-v,
$$

so $H(100)\le e^{2t-t^2-100}$. These are proofs by monotonicity of `Real.exp`, not tests of transcendental values by computation.

## 7. What breaks when a hypothesis is removed

- **Removing either `IsPolar` hypothesis** removes the growth, moment-integrability, and moment-bound inputs. Then (6), (8), and (9) are unavailable. The analytic continuation fields of `IsPolar` are what support the preceding Taylor-moment argument; measurability alone would not suffice.
- **Removing the growth bound on $E$ or $E'$** leaves no common lower envelope outside the window. Even if all Laplace auxiliaries remain integrable, their sum need not dominate an uncontrolled signed error, so (7) can fail as a proof step.
- **Removing $X\ge0$** invalidates two sign arguments. Outside the window, $E'(v)\le te^v$ cannot be converted to the stated bound on $-XE'(v)$ without tracking the reversed multiplication. In (9), the lower moment bound for $\mathcal M_{E'}$ cannot be multiplied by $X$ in the same direction.
- **Removing the upper range $X\le e^t$** invalidates (4). For fixed $t$, the left side $t+tX+1$ is unbounded as $X$ increases, while $e^{2t}$ is fixed. Then the signed moments have no stated comparison with $\mathcal C_t$.
- **Removing $R>3$** makes $\delta\le0$ at the boundary or negative beyond it. The threshold $t\delta\ge99$ and the decisive positive multiples of $k\delta$ in (12) and (14) disappear. At $R=3$, for example, the first log ratio in (11) is $8t+L$, which is positive rather than negative.
- **Removing $R<4$** breaks both uses in this proof. The low-window exponent comparison in Section 5.3 need not hold, and the deduction $\delta<L$ used in (14) is unavailable.
- **Replacing $k$ by an unrelated index** invalidates (1). In particular, at $k=0$, the first and third log ratios in (11) contain positive dominant terms $8t+L-\delta$ and $3t+2L$, so the one-third comparison is not asserted by this argument. A different large index would require its own estimates.
- **Removing $t\delta\ge99$ or $t\ge9$** removes respectively the $11t$ lower bounds and the numerical absorption of logarithms and ceiling errors in (12) through (14). The theorem is eventual, and this proof does not claim the displayed contradiction at every small $t$.
- **Dropping integrability** would make the algebraic split (8) unjustified. The exact Laplace values are applied only after the positive decay parameter and the required moment integrability are available.
- **Weakening the contradiction hypothesis inside the window** removes the strict positivity in (5). More importantly, dropping the strict `lt_add_one` step in (9) would lose the strict inequality in (10); the source proves a contradiction, not merely two compatible non-strict inequalities.

These are failures of this proof when its inputs are removed, not claims that no other analytic argument could recover related conclusions.

## 8. Exact remaining deep inputs

At the target's dependency level, the proof above closes the window argument from its named preceding declarations. The following deeper inputs are not reproved by this report:

1. **Differentiation and Taylor analysis in the moment lemma.** `OneSidedCriterion.lean:43-67` uses dominated differentiation for `J`, an analytic compact thickening, and `summable_taylor_of_removable` from `src/Lib/Analytic/Landau/PolarLandau.lean:78-82`. A fuller explanation must justify the domination hypotheses and the removable-singularity Taylor theorem, not merely quote their names.
2. **The complex factorial Laplace formula.** `laplace_pow`, `PolarLandau.lean:47-50`, uses `iteratedDeriv_complexMGF` and `integral_exp_mul_complex_Ioi`. Proving those underlying exponential integrals and differentiation identities is the next analytic background level.
3. **Polarity of actual prime errors.** `isPolar_primeError`, `src/New/Endgame/PrimeError.lean:69-111`, supplies the real objects consumed by `Main.lean`. Its finite prime-sum Laplace identities, meromorphic continuation, logarithmic-derivative residues, and denominator calculations belong to the separate polar entry. The present theorem assumes `IsPolar`; it does not manufacture it.
4. **The arithmetic use of the good scale.** The normalization by the second-scale parameters and the final prime-error exponent absorption occur in `src/New/Main.lean:149-167`, not in this declaration. They are separate local dependencies.
5. **Kernel and toolchain verification.** The pinned compact source at commit `72fead102f663d5c7a407964a13dc0cf9d977207` was read, but its Lean 4.35.0 modules were not rebuilt. The new checks are module-independent arithmetic under Lean 4.33.1 and cannot certify source elaboration or the deep analytic declarations.

No external outline, book theorem number, page citation, or analogy is used to close any of these inputs.

## Self-review and validation

- Phase 7 Attempt 1 is recorded in [attempts.md](attempts.md). No compact source or prior record was edited.
- [WindowChecks.lean](checks/WindowChecks.lean) checks the three general log-ratio arguments, the ceiling consequences, $\delta<L$, the explicit real-power calculations, the scalar envelope toy, and both outside-exponent toys. The command `lean --version` followed by `lean checks/WindowChecks.lean` exited 0. [WindowChecks-attempt1.log](checks/WindowChecks-attempt1.log) records Lean 4.33.1 and empty compiler diagnostics.
- [window_toy.py](checks/window_toy.py) exited 0 and wrote [window_toy.json](checks/window_toy.json). Its decimals are approximations; its assertions check the exact rational parameters as represented by the script, the integer ceiling, the threshold, and negativity of the computed logs.
- The checked integrand is exactly the one at source lines 86-88. The negative term is exactly $-\mathcal D_t$, the outside sign cases are exactly $v<t$ and $v>t^2$, and the final contradiction uses all three one-third bounds. This review does not claim independent referee approval or promote any other entry.
