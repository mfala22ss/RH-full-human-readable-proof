# Phase 7 local exposition repair: `spine-polar`

## 1. Statement in plain words

The scaled prime error has a meromorphic Laplace transform whose residues detect the orders of completed Dirichlet functions.

More precisely, let $M\ne0$, let $d$ be prime with $d\bmod 8=7$, and assume $\gcd(M,d)=1$. Put $R_{d,M}(x)=\mathrm{primeError}(d,M,x)$ and $E(v)=R_{d,M}(e^v)$. `isPolar_primeError` proves that $E$ satisfies `IsPolar` with residue function

$$
r(s)=\frac{\displaystyle\sum_{\xi\bmod M}
 \left(\operatorname{ord}_s\widetilde L(\xi)-
       \operatorname{ord}_s\widetilde L(\xi\chi_d)\right)}
 {\varphi(M)\,s(1-s)}.
$$

Here $\widetilde L$ is `entireL`, $\chi_d$ is `chiK d`, and $\xi\chi_d$ is `quadTwist ξ d`. The two orders are natural numbers coerced to $\mathbb C$ before subtraction. Thus this is not truncated subtraction of natural numbers.

The transform constructed by the proof is

$$
\Phi(s)=\frac{G(s)/s-\kappa}{s-1},\qquad
G(s)=\operatorname{logDerivMean}(d,M,s),\qquad
\kappa=\operatorname{Re}G(1).
$$

At $s=1$ the displayed formula for $r$ has zero denominator. Lean's division convention makes $r(1)=0$, and the proof separately shows that the punctured residue limit really is zero. This point is not handled by naively substituting into the generic calculation away from $1$.

## 2. Every object and its exact source location

All compact paths below are relative to `.scratch/grh-lean/grh-compact`, whose checked-out commit is `72fead102f663d5c7a407964a13dc0cf9d977207`. These are the declarations used in the local argument, not merely related declarations.

| Object | Exact Lean declaration or local expression | Exact file and lines | Meaning |
|---|---|---|---|
| Prime-class weight | `lambdaClass` | `src/New/Endgame/PrimeError.lean:23-25` | $\lambda_n=\Lambda_{\{n\equiv1\pmod M\}}(n)(1-\chi_d(n))$. It is supported on prime powers in the selected residue class, with the quadratic factor subtracted. |
| Smoothed coefficient sum | `lambdaSum` | `src/New/Endgame/PrimeError.lean:27-29` | For $j:\mathbb N$, $\Lambda_j(y)=y^{-j}\sum_{1\le n\le\lfloor y\rfloor}\lambda_n n^j/n$. |
| Character average | `logDerivMean` | `src/New/Endgame/PrimeError.lean:31-34` | $G(s)=(\sum_\xi(\ell_{\xi^*}(s)-\ell_\xi(s))-1)/\varphi(M)$. The subtraction of $1$ is after the character sum, as elaboration confirms. |
| Prime error | `primeError` | `src/New/Endgame/PrimeError.lean:36-39` | $R_{d,M}(x)=\Lambda_0(x)-\Lambda_1(x)-\log x/\varphi(M)-\kappa$. |
| Weight bound | `lambdaClass_nonneg_and_abs_le` | `src/New/Endgame/PrimeError.lean:41-43` | The class weight is nonnegative and has absolute value at most $2n$. |
| Exponential sum bound | `abs_lambdaSum_exp_le` | `src/New/Endgame/PrimeError.lean:45-48` | $|\Lambda_j(e^v)|\le2e^v$. |
| Main theorem | `isPolar_primeError` | `src/New/Endgame/PrimeError.lean:66-71` | The exact polar package and residue formula proved at lines 72-111. |
| Polar data | `IsPolar` | `src/Lib/Analytic/Landau/PolarLandau.lean:31-36` | Measurability, a meromorphic transform, exponential growth, the far-right Laplace identity, analyticity after multiplication by $s-1$, and all punctured residue limits. |
| Quadratic character | `chiK`, `chiK_eq_legendreSym` | `src/Lib/General/NumberTheory/QuadField.lean:18-22` | The integer-valued Legendre character. |
| Twisted character | `quadTwist` | `src/Lib/General/NumberTheory/QuadField.lean:24-27` | The level-changing product $\xi\chi_d$. |
| Completed function | `entireL` | `src/Lib/General/NumberTheory/QuadField.lean:29-31` | The ordinary Dirichlet function for nonprincipal $\xi$, and the continuation of $(s-1)L(s,\xi)$ for principal $\xi$. |
| Twist evaluation | `quadTwist_apply` | `src/Lib/Analytic/Landau/PolarLandau.lean:18-22` | $(\xi\chi_d)(n)=\xi(n)(n/d)$. |
| Twist nonprincipality | `quadTwist_ne_one` | `src/Lib/Analytic/Landau/PolarLandau.lean:24-29` | For odd $d$ coprime to $M$, every quadratic twist is nonprincipal. |
| Laplace integrability | `integrableOn_laplace_of_abs_le` | `src/Lib/Analytic/Landau/PolarLandau.lean:40-43` | Converts the exponential majorant into integrability when $\Re s>2$. |
| Power transform | `laplace_pow` | `src/Lib/Analytic/Landau/PolarLandau.lean:45-50` | $\int_0^\infty t^ke^{-st}dt=k!/s^{k+1}$ for $\Re s>0$. |
| Analyticity input | `analyticAt_entireL` | `src/Lib/Analytic/Landau/PolarLandau.lean:52-53` | Every `entireL` is entire. |
| Right-half-plane nonvanishing | `entireL_ne_zero` | `src/Lib/Analytic/Landau/PolarLandau.lean:55-56` | `entireL` is nonzero where $\Re s\ge1$. |
| von Mangoldt series | `LSeriesHasSum_mul_vonMangoldt` | `src/Lib/Analytic/Landau/PolarLandau.lean:58-62` | Identifies the character-twisted prime-power series, including the principal-character term. |
| Logarithmic-derivative residue | `tendsto_sub_mul_logDeriv_entireL` | `src/Lib/Analytic/Landau/PolarLandau.lean:64-73` | Relates nonvanishing to zero order and computes the punctured logarithmic-derivative residue. |
| Downstream consumer | `entireL_ne_zero_of_primeError_le` | `src/New/Endgame/OneSidedCriterion.lean:23-36` | Instantiates this polar package, applies Landau's lemma, and derives nonvanishing. |

The following notation is used only to make the proof readable; it does not introduce new Lean declarations. Write $F=\varphi(M)$, $\xi^*=\operatorname{quadTwist}(\xi,d)$, and $\ell_\xi(s)=\operatorname{logDeriv}(\widetilde L(\xi),s)$. The local real constant $\kappa$ is introduced at `PrimeError.lean:72`; $C=|\kappa|+5$ and $\Phi$ are the explicit witnesses at lines 75-76. I write

$$H(s)=G(s)/s-\kappa,$$

so that $\Phi(s)=H(s)/(s-1)$. The source's local transform identities are named `e r` at lines 92-102. Its analyticity assertion for $H$ is named `A` at lines 73-74.

For the finite-sum calculation, define

$$a_{j,n}=\lambda_n n^j/n,\qquad
S_j(y)=\sum_{1\le n\le\lfloor y\rfloor}a_{j,n},\qquad
\Lambda_j(y)=S_j(y)/y^j.$$

For positive $n$, $a_{0,n}=\lambda_n/n$ and $a_{1,n}=\lambda_n$. Also write

$$D(s)=\sum_{n=1}^{\infty}\lambda_n n^{-s},\qquad
I_j(s)=\int_0^\infty\Lambda_j(e^v)e^{(1-s)v}\,dv.$$

These series and integrals are used only where the proof establishes convergence, initially $\Re s>2$.

## 3. Why this step is needed

Before this theorem, the prime error has been defined by finite prime-power sums and by a character average, and the library has supplied the relevant Laplace and logarithmic-derivative calculations. What is still missing is the bridge between those two descriptions. This theorem supplies that bridge with an exact meromorphic continuation and an exact residue formula.

After this theorem, `entireL_ne_zero_of_primeError_le` at `OneSidedCriterion.lean:28-36` feeds the package to `IsPolar.landau`, declared at `PolarLandau.lean:88-89`. A one-sided upper bound on the prime error then forces the residue to vanish to the right of the chosen exponent. If a target untwisted function vanished while all selected twists were nonzero, the order sum would be positive; the denominator $\varphi(M)s(1-s)$ is what turns that positivity into the final contradiction. The separate `IsPolar.eventually_moment_le` declaration beginning at `OneSidedCriterion.lean:41` also consumes the growth and analyticity fields.

This role is stated by Alpöge's own comments, not imported from an external outline. In particular, `PrimeError.lean:13-14` says that the Mellin transform of the weighted non-split prime sums has poles at zeros of the functions, and `PolarLandau.lean:31-33` describes the required analyticity and simple-pole package. The explanation below expands those comments into the actual calculation and gives Alpöge credit for the organizing idea.

## 4. Motivating proof idea

Alpöge's comment at `PrimeError.lean:13-14` supplies the idea: pass from a finite weighted prime sum to its Mellin transform and read zeros from the poles. There are two smoothings in the error. Their transforms look different near the origin but produce the same prime-power Dirichlet series, with two different polynomial prefactors. Subtracting them therefore creates a simple rational denominator rather than two unrelated analytic objects.

Character orthogonality then separates the residue-class count into an untwisted channel and a quadratic-twist channel. Only the untwisted principal character contributes an explicit elementary pole. The logarithmic and constant terms in the definition of the error are chosen to cancel this elementary contribution. What remains is a candidate whose non-elementary singularities come from logarithmic derivatives.

Finally, near a candidate pole, each logarithmic derivative contributes the order of its completed function. The two character channels enter with opposite signs. Tracking the two rational prefactors and reversing both signs yields the advertised residue. At point one, the principal completed function is entire and the explicit denominator vanishes, so the generic calculation is unavailable. The transform is real on the far-right real axis, and analytic uniqueness propagates this reality back to the exceptional point, making the required product analytic there.

## 5. Complete proof at the chosen dependency level

The source proves the Laplace identity after stating the other fields. For readability, the calculation below proves that identity before using its reality consequence. This is only a reordering of the proof explanation, not a source edit.

### 5.1 Measurability and the exact exponential majorant

Finite sums, division by natural powers, and the floor-indexed cutoff are measurable. `fun_prop [primeError, lambdaSum]` at `PrimeError.lean:75` therefore proves measurability of $E$.

Now let $v\ge0$. `abs_lambdaSum_exp_le` gives both $|\Lambda_0(e^v)|\le2e^v$ and $|\Lambda_1(e^v)|\le2e^v$. Also $\log(e^v)=v$, $F\ge1$ because $M\ne0$, and $0\le v\le e^v$ by `add_one_le_exp`. Consequently

$$
\begin{aligned}
|E(v)|
&\le|\Lambda_0(e^v)|+|\Lambda_1(e^v)|+|v|/F+|\kappa|\\
&\le2e^v+2e^v+v+|\kappa|\\
&\le4e^v+e^v+|\kappa|e^v\\
&=(|\kappa|+5)e^v.
\end{aligned}
$$

This is exactly the growth field with $C=|\kappa|+5$ at `PrimeError.lean:75-76,88-89`. No unproved positivity of $\kappa$ is used; only $1\le e^v$ multiplies $|\kappa|$.

### 5.2 The finite-prime Laplace identity and change of variables

Fix $\Re s>2$ and $j\in\mathbb N$. The estimate at `PrimeError.lean:45-48`, evaluated at $\log n$, gives $|\Lambda_j(n)|\le2n$ for positive natural $n$. Since $\Lambda_j(n)=S_j(n)/n^j$,

$$|S_j(n)|\le2n^{j+1}.$$

Thus the partial sums of $|a_{j,n}|$ are $O(n^{1+j})$. This is the big-O input supplied at lines 96-98 to the imported partial-summation theorem `LSeries_eq_mul_integral'`, invoked at lines 95-98.

Put $w=s+j-1$. The condition $\Re s>2$ is exactly what gives $\Re w>1+j$. The integral form of the Dirichlet series is therefore

$$D_j(s):=\operatorname{LSeries}(a_j,w)
=w\int_1^\infty S_j(y)y^{-(w+1)}\,dy
=w\int_1^\infty S_j(y)y^{-(s+j)}\,dy.$$

The coefficients cast to $\mathbb C$ in this formula. The substitution $y=e^v$, $dy=e^v\,dv$ from `integral_comp_exp_Ioi`, used at `PrimeError.lean:93-95`, gives

$$
\begin{aligned}
\int_1^\infty S_j(y)y^{-(s+j)}\,dy
&=\int_0^\infty S_j(e^v)e^{(1-s-j)v}\,dv\\
&=\int_0^\infty \frac{S_j(e^v)}{e^{jv}}e^{(1-s)v}\,dv
=I_j(s).
\end{aligned}
$$

Hence the source identity `e j` is

$$\boxed{(s+j-1)I_j(s)=D_j(s).}$$

For $j=0$, $w=s-1$ and $a_{0,n}=\lambda_n/n$, so

$$D_0(s)=\sum_n\frac{\lambda_n}{n}n^{-(s-1)}
=\sum_n\lambda_nn^{-s}=D(s).$$

For $j=1$, $w=s$ and $a_{1,n}=\lambda_n$, so again $D_1(s)=D(s)$. The two required identities are therefore

$$\boxed{(s-1)I_0(s)=D(s),\qquad sI_1(s)=D(s).}\tag{1}$$

The factor $s-1$ belongs to the unweighted sum and $s$ belongs to the sum normalized by $y$. This is the precise origin of both factors in the final denominator.

### 5.3 Character orthogonality and the two series channels

The imported `residueClass_apply`, used at `PrimeError.lean:99-102`, expands selection of the class $1\bmod M$ by character orthogonality. Together with `quadTwist_apply` and `chiK_eq_legendreSym`, it gives

$$\lambda_n=\frac1F\sum_\xi\Lambda(n)(\xi(n)-\xi^*(n)).$$

Thus, after the finite character sum and the convergent prime-power series are interchanged,

$$D(s)=\frac1F\sum_\xi\left(
\operatorname{LSeries}(n\mapsto\xi(n)\Lambda(n),s)-
\operatorname{LSeries}(n\mapsto\xi^*(n)\Lambda(n),s)\right).\tag{2}$$

For $\Re s>1$, `LSeriesHasSum_mul_vonMangoldt` gives, for any character $\chi$,

$$\operatorname{LSeries}(n\mapsto\chi(n)\Lambda(n),s)
=\frac{\mathbf1_{\chi=1}}{s-1}-\ell_\chi(s).\tag{3}$$

Every $\xi^*$ is nonprincipal by `quadTwist_ne_one`. The local proof of that lemma uses the two standing arithmetic hypotheses. Since $d\bmod8=7$, $d\ne2$. A quadratic nonresidue supplies an integer with Legendre symbol $-1$ modulo $d$. Coprimality allows the Chinese remainder construction in `PolarLandau.lean:27-29`, choosing an integer congruent to $1$ modulo $M$ and to that nonresidue modulo $d$. There $\xi$ evaluates to $1$ while the quadratic factor evaluates to $-1$, so $\xi^*$ cannot be the principal character.

Consequently, in the untwisted channel exactly the principal $\xi$ contributes $1/(s-1)$, while no twisted channel contributes such a term. Substitution of (3) into (2) yields

$$D(s)=\frac{\sum_\xi(\ell_{\xi^*}(s)-\ell_\xi(s))+1/(s-1)}{F}.$$

By the exact definition of $G$, this is

$$\boxed{D(s)=G(s)+\frac1F+\frac1{F(s-1)}.}\tag{4}$$

The constant $1/F$ comes from the $-1$ after the character sum in `logDerivMean`; it is not $1$ per character. This distinction is essential to (4) and was checked against elaboration rather than inferred from the prose comment.

### 5.4 The full Laplace combination

Apply `laplace_pow` with parameter $s-1$. Its real part is positive because $\Re s>2$. For $k=0$ and $k=1$,

$$J_0:=\int_0^\infty e^{(1-s)v}\,dv=\frac1{s-1},\qquad
J_1:=\int_0^\infty v e^{(1-s)v}\,dv=\frac1{(s-1)^2}.\tag{5}$$

These are the source's `L 0` and `L 1` at `PrimeError.lean:91,103-104`. Since $s-1\ne0$, the nonzero right sides also rule out the zero-by-nonintegrability convention, which is how the source obtains integrability of the two power integrands. `integrableOn_laplace_of_abs_le` at lines 105-106 supplies integrability for the two $\Lambda_j$ terms. Thus the subsequent integral subtraction at lines 107-109 is justified term by term.

Using (1), $s\ne0$, and $s-1\ne0$,

$$I_0=\frac{D}{s-1},\qquad I_1=\frac{D}{s},\qquad
I_0-I_1=\frac{D}{s(s-1)}.\tag{6}$$

The Laplace transform of $E(v)=\Lambda_0(e^v)-\Lambda_1(e^v)-v/F-\kappa$ is therefore

$$\int_0^\infty E(v)e^{(1-s)v}\,dv
=\frac{D}{s(s-1)}-\frac1{F(s-1)^2}-\frac{\kappa}{s-1}.\tag{7}$$

Now insert (4). All non-$G$, non-$\kappa$ terms are $1/F$ times

$$
\begin{aligned}
Q&=\frac1{s(s-1)}+\frac1{s(s-1)^2}-\frac1{(s-1)^2}\\
&=\frac1{s(s-1)}+\frac{1-s}{s(s-1)^2}
=\frac1{s(s-1)}-\frac1{s(s-1)}=0.
\end{aligned}
$$

Hence

$$\int_0^\infty E(v)e^{(1-s)v}\,dv
=\frac{G(s)}{s(s-1)}-\frac{\kappa}{s-1}
=\frac{G(s)/s-\kappa}{s-1}=\Phi(s).\tag{8}$$

The final `linear_combination ... e 1 / s - e 0 / (s - 1)` at `PrimeError.lean:110` is exactly the combination (6) to (8). This proves the Laplace field `?q`, not merely its formal shape.

### 5.5 Meromorphic continuation, reality, and analyticity at one

The candidate $\Phi$ is meromorphic on $\mathbb C$: logarithmic derivatives of entire functions are meromorphic, and finite sums and quotients by polynomials preserve meromorphicity. This is the `fun_prop [logDerivMean]` field at `PrimeError.lean:76`. It does not require nonvanishing everywhere.

Stronger analyticity is available on $\Re s\ge1$. There `entireL_ne_zero` and `analyticAt_entireL` make every $\ell_\xi$ and $\ell_{\xi^*}$ analytic, and $\Re s\ge1$ also gives $s\ne0$. Hence

$$H(s)=G(s)/s-\kappa$$

is analytic on a neighborhood of every point of $\{\Re s\ge1\}$. This is local assertion `A` at `PrimeError.lean:73-74`.

It remains to show that $(s-1)\Phi(s)$ is analytic on that same region. Away from $1$, this product is $H(s)$. At $s=1$, the product is zero by Lean's multiplication, so the required fact is $H(1)=0$.

For real $x>2$, equation (8) gives

$$\frac{H(x)}{x-1}=\int_0^\infty E(v)e^{(1-x)v}\,dv.$$

The right side is real because $E$ is real and the exponential parameter is real. Since $x-1$ is real and nonzero, $H(x)$ is real. Thus $\Im H(x)=0$ on an interval around $3$. The source restricts the analytic function to the real axis with `AnalyticOnNhd.im_ofReal`, then applies `AnalyticOnNhd.eqOn_zero_of_preconnected_of_eventuallyEq_zero` on the connected set $[1,\infty)$ at `PrimeError.lean:78-81`. Therefore $\Im H(x)=0$ for every real $x\ge1$, including $x=1$.

By definition, $\kappa=\Re G(1)$, so $\Re H(1)=0$ as well. Complex extensionality gives $H(1)=0$, and consequently

$$(s-1)\Phi(s)=H(s)$$

throughout $\Re s\ge1$, with both sides zero at $1$. The left side is therefore analytic there. This is the `?B` obligation referred to in the special case at lines 82-83.

The promised uniqueness argument can now be stated without embellishing the code. If two meromorphic candidates agree with the same Laplace integral on the open half-plane $\Re s>2$, their meromorphic difference is zero there. The meromorphic identity principle makes them equal on any connected open domain on which both are meromorphic. In other words, the far-right transform determines the continuation, not an arbitrary choice of polar data. The concrete theorem invoked in this declaration is the real restriction of the analytic identity principle displayed above; it is used specifically to propagate reality to $1$. It is not a numerical evaluation of $G(1)$ and it does not redefine $\kappa$.

### 5.6 Both residue channels and the denominator factors

Let $\Re\rho>0$ and first assume $\rho\ne1$. Then $\rho\ne0$, $F\ne0$, and division by $\rho$ and $\rho-1$ is valid. For every character $\chi$, `tendsto_sub_mul_logDeriv_entireL` gives

$$\lim_{z\to\rho,\ z\ne\rho}(z-\rho)\ell_\chi(z)
=\operatorname{ord}_\rho\widetilde L(\chi).\tag{9}$$

The proof multiplies $G(z)/z-\kappa$ by $z-\rho$ before dividing by $z-1$. There are two numerator channels with different behavior:

1. The character channel contributes $(z-\rho)\ell_{\xi^*}-(z-\rho)\ell_\xi$ for each $\xi$.
2. The explicit $-1$ channel contributes $-(z-\rho)$, and the $-\kappa$ channel contributes another term tending to zero; neither affects the residue away from $1$.

Writing

$$B_\rho=\sum_\xi\left(
\operatorname{ord}_\rho\widetilde L(\xi^*)-
\operatorname{ord}_\rho\widetilde L(\xi)\right),$$

equations (9) and finite-sum continuity give

$$
\begin{aligned}
(z-\rho)\Phi(z)
&=\left.\left(\frac{\frac1F\left(\sum_\xi[(z-\rho)\ell_{\xi^*}(z)-(z-\rho)\ell_\xi(z)]-(z-\rho)\right)}z-(z-\rho)\kappa\right)\right/(z-1)\\
&\longrightarrow \frac{B_\rho/F}{\rho(\rho-1)}
\qquad (z\to\rho,\ z\ne\rho).
\end{aligned}
\tag{10}
$$

The two displayed denominator factors have distinct origins: $\rho$ is the limit of $z$ in $G(z)/z$, while $\rho-1$ is the limit of $z-1$ in the definition of $\Phi$.

Finally set

$$A_\rho=\sum_\xi\left(
\operatorname{ord}_\rho\widetilde L(\xi)-
\operatorname{ord}_\rho\widetilde L(\xi^*)\right)=-B_\rho.$$

Reversing both the numerator and the denominator sign gives

$$\frac{B_\rho}{F\rho(\rho-1)}
=\frac{A_\rho}{F\rho(1-\rho)}=r(\rho).\tag{11}$$

This is the exact sign reconciliation hidden by the final `simp` and `grind` at `PrimeError.lean:84-87`.

For the exceptional case $\rho=1$, the analyticity just proved says that $(z-1)\Phi(z)=H(z)$ near $1$ on the punctured neighborhood, and $H$ is continuous at $1$ with $H(1)=0$. Therefore

$$\lim_{z\to1,\ z\ne1}(z-1)\Phi(z)=0.$$

Independently, $1*(1-1)=0$, so $r(1)=0$ by Lean's division-by-zero convention. This proves the last `IsPolar` field at $1$ and explains why the generic formula (10), which uses $\rho-1\ne0$, cannot simply be substituted there.

Together, Sections 5.1 to 5.6 establish every `IsPolar` component: measurability; the meromorphic candidate; the majorant with $C=|\kappa|+5$; the Laplace identity for $\Re s>2$; analyticity of $(s-1)\Phi$ on $\Re s\ge1$; and the residue limit for every $\Re\rho>0$, including the separate case $\rho=1$.

## 6. Computed real-number toy examples

These are explicitly toy arithmetic examples. The values of $G$, the orders, and the character count are chosen rational data, not evaluations of an actual Dirichlet function. They test the two local algebraic calculations only. They do not construct an `IsPolar` witness, prove convergence, or establish any zero of a function.

### 6.1 Toy transform cancellation

Take the real values

$$F=1,\qquad s=3,\qquad G(s)=6,\qquad\kappa=1.$$

Equation (4) gives

$$D=6+1+\frac12=\frac{15}{2}.$$

Equation (1) and equation (5) give

$$I_0=\frac{15/2}{2}=\frac{15}{4},\qquad
I_1=\frac{15/2}{3}=\frac52,\qquad
J_0=\frac12,\qquad J_1=\frac14.$$

The direct Laplace combination (7) is

$$\frac{15}{4}-\frac52-\frac14-\frac12=\frac12.$$

The candidate value is independently

$$\Phi(3)=\frac{6/3-1}{3-1}=\frac12.$$

Thus both real calculations give exactly $1/2$.

### 6.2 Toy residue sign conversion

Take one toy character channel, $F=1$, $\rho=1/2$, untwisted order $1$, and twisted order $0$. Then

$$B_\rho=0-1=-1,\qquad A_\rho=1-0=1.$$

The direct limit formula (10) gives

$$\frac{-1}{(1/2)((1/2)-1)}
=\frac{-1}{-1/4}=4.$$

The advertised formula (11) gives

$$\frac{1}{(1/2)(1-(1/2))}=\frac{1}{1/4}=4.$$

The two negative signs cancel exactly as claimed. These exact fractions were computed with Python's `Fraction` in `toy-check.json` and independently proved by `norm_num` in `PolarChecks.lean`.

## 7. What breaks when a hypothesis or input is removed

1. **Remove $M\ne0$.** The proof uses $F=\varphi(M)\ge1$ in the exponential bound and $F\ne0$ in character orthogonality, the series normalization, and the residue limit. The divisions by $F$ can no longer be justified by the source's `NeZero` facts. Merely treating $1/F$ formally would erase the normalizing term needed in (4).

2. **Remove primality of $d$.** The Legendre-character interpretation, multiplicativity of the quadratic twist, and the prime-power series channel are no longer supplied by the cited declarations. The local `e j` algebra would still make sense for an abstract sequence, but its identification with completed quadratic-twist functions would not follow.

3. **Remove $d\bmod8=7$ without adding another proof that $d\ne2$.** The final simplification at `PrimeError.lean:107-108` calls `quadTwist_ne_one` and discharges oddness from this congruence. At $d=2$, the nonresidue argument in `PolarLandau.lean:26-29` is unavailable. The congruence is stronger than the exact oddness needed here, but no alternative oddness hypothesis is present in this theorem.

4. **Remove coprimality of $M$ and $d$.** The Chinese remainder step proving every $\xi^*$ nonprincipal fails. If an untwisted character already contains the same quadratic factor, multiplying by that factor can cancel it and produce a principal twist. Then (3) contributes another $1/(s-1)$ term, equation (4) is no longer the complete correction, and the advertised residues need not result.

5. **Weaken $\Re s>2$ in the Laplace field.** The majorant only bounds the integrand by a constant times $e^{(2-\Re s)v}$. Its convergence argument and the parameter comparison $\Re(s+j-1)>1+j$ both require $\Re s>2$. The meromorphic formula may continue outside that region, but the integral equality cannot be asserted there without a new argument.

6. **Remove either `e 0` or `e 1`.** Equation (1) would leave one of $I_0$ or $I_1$ uneliminated. The subtraction producing $D/[s(s-1)]$ and both denominator factors would be incomplete.

7. **Lose nonvanishing on $\Re s\ge1$.** A zero of an `entireL` factor creates a pole in its logarithmic derivative. Then $H=G/s-\kappa$ need not be analytic, and the required analyticity of $(s-1)\Phi$ on the whole closed half-plane fails, even though $\Phi$ can remain meromorphic.

8. **Lose the far-right Laplace identity or the connected identity principle.** There would be no propagation of reality from the real integral to $H(1)$. Choosing $\kappa=\Re G(1)$ makes only the real part of $H(1)$ vanish. Without the imaginary-part argument, $H(1)$ could be nonzero, creating a genuine pole at $1$ and invalidating both the analytic field and the exceptional residue calculation.

9. **Drop the separation $\rho\ne1$.** Equations (10) and (11) divide by $\rho-1$. At $\rho=1$ they are not valid derivations. The actual theorem needs the separate removable-singularity argument and Lean's zero-denominator evaluation.

10. **Drop $\Re\rho>0$ from the region being proved.** The source performs no separate residue calculation at $\rho=0$, where division by $\rho$ appears in (10), and the `IsPolar` definition does not request a residue field there. Extending the residue assertion to the whole plane would require new cases.

11. **Replace `entireL` by the ordinary principal $L$-function without adjusting the formulas.** The principal ordinary function has its own pole at $1$, whereas the completed function is entire and (3) keeps the pole as a separate explicit term. Mixing these conventions would double-count or lose the principal correction and would contradict the analyticity assertion for $H$.

12. **Lose measurability, the exponential majorant, or termwise integrability.** The change to complex meromorphic algebra alone does not justify (7). The integral subtractions use the two power-integrability facts and `integrableOn_laplace_of_abs_le`; without them, Lean's convention for nonintegrable integrals cannot be read as an analytic identity.

## 8. Exact remaining deep inputs and self-review

### Deep inputs deliberately left at named dependency level

The local finite-sum, change-of-variables, rational-cancellation, reality, and residue calculations are expanded above. The following earlier results remain deep inputs rather than being reproved here:

1. `LSeriesHasSum_mul_vonMangoldt` at `PolarLandau.lean:58-62`. Its background includes the Dirichlet-series formula for the von Mangoldt derivative, differentiation of the relevant functions, and the special principal-character continuation. Equation (3) relies on its exact sign and normalization.

2. `analyticAt_entireL` and `entireL_ne_zero` at `PolarLandau.lean:52-56`. The underlying analytic continuation and nonvanishing for $\Re s\ge1$ are substantial analytic number theory inputs. They are used twice: to make $H$ analytic and to identify orders with zeros.

3. `tendsto_sub_mul_logDeriv_entireL` at `PolarLandau.lean:64-73`. Its local factorization of an analytic function and derivative-quotient limit justify (9). Its first conjunct, not just its limit conjunct, is important downstream when orders are converted to nonvanishing.

4. The imported `residueClass_apply` character-orthogonality formula used at `PrimeError.lean:99-102`, together with `quadTwist_apply` and `quadTwist_ne_one`. These supply (2) and the single principal correction in (4).

5. The imported partial-summation and integral theorem `LSeries_eq_mul_integral'`, invoked at `PrimeError.lean:95-98`, and the monotone exponential change of variables `integral_comp_exp_Ioi`, invoked at lines 93-95. Their convergence and big-O hypotheses are the explicit calculations in Section 5.2.

6. `laplace_pow` at `PolarLandau.lean:45-50`, whose proof uses complex moment-generating-function derivatives, and `integrableOn_laplace_of_abs_le` at lines 40-43. They supply (5) and the legitimate termwise integral operations.

7. The analytic and meromorphic identity principles, finite-sum meromorphic operations, and the real restriction `AnalyticOnNhd.im_ofReal` used at `PrimeError.lean:76,78-81`. Connectedness of the relevant domain is essential, as Section 7 explains.

This report does not expand `IsPolar.landau`, the good-twist zero-density theorem, or the downstream one-sided criterion. Those are separate dependencies of `entireL_ne_zero_of_primeError_le`, not hidden algebraic steps of `isPolar_primeError`. No literature theorem number, page, or unverified bibliographic hypothesis is used as a substitute for any of the source calculations above.

### Focused checks and limitations

`PolarChecks.lean` contains only module-independent complex-field identities and exact rational toy calculations. It checks the full identity in (7) to (8), the sign conversion (11), the zero-denominator formula at $1$, and the toy fractions. It was run with the following recorded result:

```text
Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
lean PolarChecks.lean
exit status 0, no diagnostics
```

The first version of the residue check omitted the side condition $1-\rho\ne0$ needed by `field_simp`; its failed output is retained in `PolarChecks-attempt1.log`. Adding the equivalent consequence of $\rho-1\ne0$ made the second check pass. `toy_check.py` computes the same examples with exact rational arithmetic and writes `toy-check.json`.

These checks do not import the compact modules, do not constitute a pinned Lean 4.35 replay, and do not certify the deep inputs listed above. No compact source or prior phase record was edited, no global compact build was run, and no new axioms or proof placeholders were introduced.

### Self-review conclusion

At the dependency level stated in this section, all eight parts now close the local exposition of `isPolar_primeError`: the finite-prime sum is displayed, both changes of variables and series channels are calculated, every `IsPolar` field is established, the two denominator factors and sign reversal are derived, the exceptional residue at $1$ is separate, and the uniqueness mechanism is identified accurately. This is a self-review of exposition, not independent referee approval and not a compact-kernel status change.
