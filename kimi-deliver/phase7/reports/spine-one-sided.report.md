# The one-sided prime-error bound

**Grade after Phase 6 review: EXPLAINED.** This is an eight-part explanation of `eventually_primeError_le_rpow`, at `src/New/Main.lean:149-167`, using the expanded Phase 5 data construction and the existing polar window lemma. It is self-review, not a replay of compact Lean 4.35.0 or independent referee approval.

## 1. Plain statement

Let $P$ be a parameter record and $0<\varepsilon<1/100$. For all sufficiently large $x$,

$$
\operatorname{primeError}(P.d,P.N_0,x)\le x^{8\varepsilon-1/2}.
$$

This is an upper bound only. It is compatible with negative oscillations and is not an absolute-value estimate. The exponent in Lean, $8\varepsilon+2^{-1}-1$, equals $8\varepsilon-1/2$.

## 2. Objects and exact Lean locations

- `primeError`, `src/New/Endgame/PrimeError.lean:23-39`, is the centered weighted prime remainder $R_M(x)$. Set $R_M=\operatorname{primeError}(P.d,M)$.
- `exists_data`, `src/New/Data/DataExist.lean:49-108`, supplies an admissible record $D$ with $D.x=x$, prescribed logarithmic scales and enough thick places.
- `Data.remainder_eq`, `src/New/Endgame/ShortAndEnough.lean:86-112`, is
  $$\operatorname{rem}(D)=a\bigl(T(R_{N_0}(x)-R_{N_0}(x_1))+A R_1(x_1)\bigr),$$
  where $a=D.a$, $T=\#D.\mathrm{thick}$ and $A=\#D.\mathrm{tops}$.
- `star_inequality`, `src/New/Main.lean:121-146`, bounds $m\operatorname{rem}$ by $(\log b)^2\mathcal B$ with $\mathcal B=fa(\log b)^3$.
- `exists_window_sub_mul_le`, `src/New/Endgame/OneSidedCriterion.lean:73-99`, finds a second logarithmic scale at which $R_{N_0}(e^u)-XR_1(e^u)\le e^{-t}$ for every $0\le X\le e^t$.
- `D.scale`, `Data.le_of_hasLogBound` and the `HasLogLower` instances in `src/New/Data/Magnitudes.lean:16-20,86-143` supply positivity, scale separation and positive denominators. The `HasLogUpper` and `HasLogLower` abbreviations are quantified bounds with absolute value for the upper variant and positivity for the lower variant, not absolute values of the whole data package.

## 3. Why this is the endpoint of the arithmetic construction

The volume comparison cannot immediately bound $R_{N_0}(x)$ alone: its remainder also contains errors at the larger second scale $x_1$. A different second scale must be chosen to make those errors small. The polar window lemma makes that possible without changing the primary scale $x$, so the main inequality can finally be converted into a bound at $x$ alone. Landau's criterion consumes precisely this one-sided estimate in the next entry.

## 4. Idea before algebra

Choose data at a large $x$. Then lower $x_1$ within a long logarithmic window, preserving all other data. At one point in that window the two unwanted second-scale errors are exponentially small. Divide the remainder identity by $maT$, not by $m$ alone, so the normalized first term becomes exactly $R_{N_0}(x)$. The shared large term cancels algebraically, and the star bound is absorbed into the small exponent.

## 5. Full proof

### 5.1 Fix data and preserve all but their second scale

Use `exists_data P` with $0<\varepsilon/6$ and $\varepsilon<1/100$ at `Main.lean:151`. In parallel, specialize `exists_window_sub_mul_le` to the polar prime error at $N_0$ and at $1$, and let the window parameter be

$$
t_0=10^6\log x,
$$

as explained in the source's scale guide at `Main.lean:89-94`. The filter expression at lines 151-154 supplies one sufficiently large $x$, an admissible $D$, and a window proposition $W$ for that parameter.

Write $X_1=D.x_1=\exp(D.\operatorname{logX_1})$. The constructor gives the one-sided bounds $t_0\le t_0^2\le\log X_1$, not the reverse upper bound $\log X_1\le t_0^2$. Apply $W$ to

$$
X=\frac{\operatorname{towerDeg}(D.s)}{\#D.\mathrm{thick}}.
$$

The constructor's thick-place density and scale bounds discharge the required $0\le X\le e^{t_0}$ (`Main.lean:158`). The window returns $u\in[t_0,t_0^2]$ with

$$
R_{N_0}(e^u)-XR_1(e^u)\le e^{-t_0}=\exp(-10^6\log x).
$$

Now put $D'=\{D\text{ with }\operatorname{logX_1}=u\}$ (`Main.lean:159`). All other fields, including $m,a,T,A$ and $\log b$, are unchanged. Because $t_0\le u\le t_0^2\le\log X_1$, we have $10^6u\le10^6\log X_1\le\log B$ and $6\log u\le6\log\log X_1=\log\log b$ at the eventual positive scales. Thus every `scale` field is preserved by the bounds `b` and `l` in the source. In particular $D'.x_1=e^u$ and `D'.hasLogLower_of_le` still supplies the positivity used in the denominators. This modification depends on $x$ through $D$; there is no hidden independent choice of $u$ for all $x$.

### 5.2 Recover $R_{N_0}(x)$ exactly

`card_placeClass_eq` identifies $\#D'.\mathrm{tops}=\operatorname{towerDeg}(D.s)$; so `remainder_eq` at $D'$ gives

$$
\operatorname{rem}(D')=a\left(T(R_{N_0}(x)-R_{N_0}(D'.x_1))+
 \operatorname{towerDeg}(D.s)R_1(D'.x_1)\right).
$$

Division by $maT$ and rearrangement give the exact identity used by the `calc` at `Main.lean:161-163`:

$$
\begin{aligned}
R_{N_0}(x)
 &= \frac{m\operatorname{rem}(D')}{maT} \\
 &\quad + \left(R_{N_0}(D'.x_1)-
 \frac{\operatorname{towerDeg}(D.s)}{T}R_1(D'.x_1)\right).
\end{aligned}
$$

The factors $aT$ cancel between $D'.x_1$ and $R_1(D'.x_1)$. The divisions are valid because $m$, $a$ and $T$ are positive, not merely nonnegative natural numbers. This is also why the final bound does not require a nonzero sequential exchange scalar.

### 5.3 Apply the window and star estimates

`star_inequality` controls the first term, while the preceding window controls the bracket:

$$
R_{N_0}(x)
 \le\frac{(\log b)^2\mathcal B}{maT}+\exp(-10^6\log x).
 \tag{1}
$$

At this stage both terms retain their exact signs. The bracket is replaced by an upper bound, not its absolute value and not a two-sided approximation.

### 5.4 The scale calculation

Since $\mathcal B=fa(\log b)^3$ and $f=\varphi(N_0)A$, the first term in (1) is

$$
\frac{f(\log b)^5}{mT}
 =\frac{\varphi(N_0)A(\log b)^5}{mT}.
$$

The density relation $A/T\le\log b$ turns this into the source's displayed intermediate upper bound

$$
\frac{\varphi(N_0)(\log b)^6}{m}.
$$

With $m\ge\sqrt x$, this is at most $\varphi(N_0)(\log b)^6/\sqrt x$. The identity $\log\log b=\varepsilon\log x$ gives $\log b=x^\varepsilon$ (taking `rpow` in the real convention used in `exists_data`). Hence the first factor is $\varphi(N_0)x^{6\varepsilon-1/2}$. For fixed $P$, `D'.le_of_hasLogBound` compares this term and $\exp(-t_0)$ to $x^{8\varepsilon-1/2}$. In ordinary notation, one can avoid that automation entirely: the eventual bounds $2\varphi(N_0)\le x^{2\varepsilon}$ and $2\le x^{10^6+8\varepsilon-1/2}$ make $\varphi(N_0)x^{6\varepsilon-1/2}$ and $x^{-10^6}$ each at most $\tfrac12x^{8\varepsilon-1/2}$. The second term is a fixed power saving (not literally super-polynomial decay), and it is more than sufficient (`Main.lean:166-167`). $P.\varphi(N_0)$ and all other parameter constants are bounded by $P.c$ through `c_ge` at `Magnitudes.lean:21-22`. The output is exactly

$$
R_{N_0}(x)\le x^{8\varepsilon-1/2}.
$$

No lower bound on $R_{N_0}$ has been produced.

## 6. Worked real-number example

Take $x=e^{2000}$, $\varepsilon=1/200=0.005$, and $\varphi(N_0)=3840$ for an initial-legality toy normalization. Then the target exponent is

$$
8\varepsilon-\frac12=-0.46.
$$

The intermediate non-window term has exponent $6\varepsilon-1/2=-0.47$. On the logarithmic scale it satisfies

$$
\log3840+2000(6\varepsilon-1/2)
 =\log3840-940\approx-931.746772,
$$

whereas $\log(x^{-0.46})=-920$. The window term is $\exp(-t_0)$ with $t_0=10^6\cdot2000=2\times10^9$. This example checks only the scale calculation, not the existence of admissible data or a numerical RH computation. The decimal displayed for the logarithm is an approximation computed numerically; the exponent and window parameter are exact.

## 7. What breaks without each hypothesis

- Without `exists_data`, there may be no record whose scales, density of thick places and positivity permit this assembly. In particular, $T=0$ would invalidate the division by $maT$.
- Without `Data.remainder_eq`, the left-hand side in the normalized sum need not be the desired $R_{N_0}(x)$. The terms at $D'.x_1$ cannot just be discarded.
- Without the window lemma `IsPolar.exists_window_sub_mul_le`, the second-scale bracket has no exponentially small upper bound. The star inequality alone does not close (1) with an uncontrolled bracket.
- Without `star_inequality`, the first normalized remainder term has no volume-derived bound.
- Without the scale inequalities $A/T\le\log b$, $m\ge\sqrt x$, $\log b=x^\varepsilon$ and $t_0\le u\le t_0^2\le\log X_1$, moving $D'$ or absorbing the final terms need not be valid.
- The condition $0<\varepsilon<1/100$ is separate from the assumption $0<\varepsilon/6$. Both are required by `exists_data`; an unsupported larger epsilon cannot be inserted into the stated construction.

## 8. Remaining background

The constructor at `DataExist.lean:52-108` was fully expanded in Phase 5, so the former blocker is no longer an unresolved local construction. Its prime-window attribution to Montgomery and Vaughan Corollary 11.19 remains pending independently of the mathematical exposition. The polar proof and full integral proof of the window lemma are separate CHECKED entries, not silently promoted by this assembly. This report relies on them as named inputs. A full proof of the scale-instance automation is outside this entry's dependency level; the exact inequalities consumed here were displayed and checked against `Magnitudes.lean`.

## Attempt and validation

Phase 6 Attempt 1: successful at the requested assembly granularity. The earlier summary's false continuation from the pre-upgrade `exists_data` blocker was rejected, and the actual lines 151-167 were read. The normalization $maT$, the exact window parameter $t_0=10^6\log x$, and the preservation of all non-`logX₁` fields were checked against the Lean. This is not a third-party proof review and not a Lean 4.35.0 build. The numerical calculation is in `checks/numerical.py`; `checks/OneSidedChecks.lean` checks the exact finite exponent comparisons under Lean 4.33.1 only.
