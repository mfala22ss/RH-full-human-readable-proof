# Phase 4 report: `spine-landau`

## 1. Chosen label and exact blocker

**Label:** `spine-landau`.

**Blocker:** expand `IsPolar.landau` in the pinned compact source and justify its use in `entireL_ne_zero_of_primeError_le`. In particular, the saved prose did not explain:

1. why the signed density used to define the measure is nonnegative, including the finite initial interval;
2. why the Laplace/moment-generating-function identity extends to the endpoint half-plane;
3. how the nonnegative-residue hypothesis removes the possible endpoint pole;
4. how the Taylor coefficients lead to a *divergent* integral at a point outside the exponential-integrability interval; and
5. how the prime-error order formula supplies the residue-sign and final nonvanishing arguments.

The source pointer also requests comparison with Montgomery--Vaughan, *Multiplicative Number Theory I*, Lemma 15.1. That comparison remains unresolved, as detailed in §6; no statement or page match is invented here.

**Source examined.** I verified that the compact checkout is commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The declaration occupies lines 88--136 of `src/Lib/Analytic/Landau/PolarLandau.lean` in that checkout (the older “88--141” pointer runs past the end of the current file). I also extracted the declaration from the accepted Lean 4.33.1 snapshot embedded in `4cd11fc3-7c8c-4684-99f8-6b2f6da2de68.solution.lean`; its 3,848-character declaration body is textually identical to the compact declaration. This is a text/source check, not a new compact-kernel replay.

---

## 2. Corrected plain statements

### 2.1 The actual `IsPolar` package

Let $E:\mathbb R\to\mathbb R$ and $r:\mathbb C\to\mathbb C$. The predicate `IsPolar E r` at `PolarLandau.lean:34--36` says that $E$ is measurable and that there are $C\in\mathbb R$ and $\Phi:\mathbb C\to\mathbb C$ such that:

1. $\Phi$ is meromorphic on $\mathbb C$;
2. for every real $v\ge0$,
   $$|E(v)|\le C e^v;$$
3. for every $s\in\mathbb C$ with $\Re s>2$,
   $$\Phi(s)=\int_0^\infty E(v)e^{(1-s)v}\,dv;$$
4. $(s-1)\Phi(s)$ is analytic on a neighborhood of every point of $\{\Re s\ge1\}$; and
5. for every $\rho$ with $\Re\rho>0$,
   $$\lim_{z\to\rho,\ z\ne\rho}(z-\rho)\Phi(z)=r(\rho).$$

Thus $\Phi$ has at most simple poles in $\Re s>0$, with residue function $r$. The growth bound forces $C\ge0$ already at $v=0$. Item 4 rules out a pole at $1$, although `IsPolar.landau` itself discards and does not use that particular conjunct.

### 2.2 Corrected statement of Landau's lemma

`IsPolar.landau` at lines 88--89 says the following, in this quantifier order.

Given the above data $(E,r,C,\Phi)$, a real $\beta>0$, and a complex $\rho$, assume:

- for every **real** $x>\beta$, $\Re r(x)\ge0$;
- eventually as $v\to+\infty$,
  $$E(v)\le e^{(\beta-1)v};$$
- $\Re\rho>\beta$.

Then
$$r(\rho)=0.$$

There is no assumption that $E$ itself is nonnegative, and no lower one-sided bound on $E$ is used. Nor is $r(\rho)$ assumed real for a nonreal $\rho$. The eventual upper bound is used to construct a nonnegative **corrected** density, while the residue-sign assumption is used later to remove a possible endpoint pole.

### 2.3 The endgame statement to which it is applied

At `OneSidedCriterion.lean:28--30`, let $M\ne0$, $a\in\mathbb Z/M\mathbb Z$, $\beta>1/2$, and suppose $a$ is a unit. The hypothesis is

$$
\forall d\ \text{prime},\quad (d:\mathbb Z/M\mathbb Z)=a\Longrightarrow
\big((d\equiv7\pmod8\ \land\ \gcd(M,d)=1)
\ \land\ \text{eventually }R_{d,M}(x)\le x^{\beta-1}\big).
$$

Here $R_{d,M}$ is the source's `primeError d M`, $x$ is real and tends to $+\infty$, and $x^{\beta-1}$ is the real power. For every $\rho$ with $\Re\rho>\beta$ and every Dirichlet character $\chi$ modulo $M$, the conclusion is
$$\widetilde L(\rho,\chi)\ne0.$$

This is an **upper one-sided error bound**, not an assumption that the prime error is positive.

### 2.4 Corrections to the existing exposition

Three sentences in the saved guide need sharpening:

- The source proves $Ke^{\beta v}-E(v)e^v\ge0$ for **all** $v\in(0,\infty)$, not merely eventually.
- That density nonnegativity does **not** use the hypothesis $\Re r(x)\ge0$. Removing the residue-sign hypothesis does not destroy positivity of the measure; it prevents removal of the endpoint pole.
- The final contradiction is not just a loosely stated “negative limiting value.” Right-hand limits first force $r(a)=0$ at the endpoint $a$. After that, a finite Taylor-series sum is compared with an infinite exponential integral.

---

## 3. Step-by-step derivation of `IsPolar.landau`

### Step 1: Unpack the eventual bound and define the corrected measure

Choose $Y$ such that
$$v\ge Y\Longrightarrow E(v)\le e^{(\beta-1)v}.$$
Define, exactly as at lines 91--93,
$$K=\max\bigl(1,|C|e^{2Y}\bigr),$$
$$q(v)=Ke^{\beta v}-E(v)e^v,$$
$$d\mu(v)=q(v)_+\,dv\quad\text{on }(0,\infty),$$
where the source writes `Real.toNNReal q(v)` and uses `volume.restrict (Ioi 0)`. Also define
$$X(v)=-|v|,\qquad S=\{t\in\mathbb R:e^{tX}\in L^1(\mu)\},$$
$$\Psi(s)=\frac{K}{s-\beta}-\Phi(s).$$

On $(0,\infty)$, $X(v)=-v$. The notation $q_+$ is only the nonnegative coercion used to define the density; the next step proves $q\ge0$, so its coercion back to $\mathbb R$ is $q$ itself.

For $v>0$ with $v\ge Y$, the eventual bound gives
$$
E(v)e^v\le e^{(\beta-1)v}e^v=e^{\beta v}
\le Ke^{\beta v},
$$
because $K\ge1$. Hence $q(v)\ge0$.

For the previously missing initial-interval estimate, suppose $0\le v<Y$. Then
$$
\begin{aligned}
E(v)e^v
&\le |E(v)|e^v\\
&\le Ce^{2v} &&\text{by }|E(v)|\le Ce^v,\\
&\le |C|e^{2v}\\
&\le |C|e^{2Y} &&\text{since }v<Y,\\
&\le K\\
&\le Ke^{\beta v},
\end{aligned}
$$
where the last step uses $K\ge1$, $\beta>0$, and $v\ge0$. Thus $q(v)\ge0$ on the initial interval as well. Combining the two cases proves $q\ge0$ on all of $(0,\infty)$. This is the content of the case split and bounds at lines 100--104, not an extra positivity assumption.

### Step 2: Identify $\Psi$ with a positive Laplace transform on the far right

Write
$$\mathcal G(s)=\operatorname{complexMGF}(X,\mu)(s)
=\int_{\mathbb R}e^{sX(v)}\,d\mu(v).$$
For $s$ with
$$\Re s>2,\qquad \Re s>\beta,$$
lines 94--104 prove both $\Re s\in S$ and
$$\mathcal G(s)=\Psi(s).$$

Indeed, on the support of $\mu$,
$$e^{sX(v)}q(v)
=Ke^{(\beta-s)v}-E(v)e^{(1-s)v}.$$
The first term is absolutely integrable because $\Re(\beta-s)<0$. The second is absolutely integrable by
$$
|E(v)e^{(1-s)v}|
\le Ce^v e^{(1-\Re s)v}
=Ce^{(2-\Re s)v},
$$
and $\Re s>2$. Consequently their difference is integrable, which also gives the real membership $\Re s\in S$.

Using the standard exponentially weighted integral at `integral_exp_mul_complex_Ioi` and the defining formula for $\Phi$, linearity of the integral gives
$$
\begin{aligned}
\mathcal G(s)
&=K\int_0^\infty e^{(\beta-s)v}\,dv
  -\int_0^\infty E(v)e^{(1-s)v}\,dv\\
&=\frac{K}{s-\beta}-\Phi(s)=\Psi(s).
\end{aligned}
$$
The sign in the first denominator is correct:
$$\int_0^\infty e^{(\beta-s)v}\,dv=-\frac1{\beta-s}=\frac1{s-\beta}.$$

No circular appeal to Landau's theorem has occurred.

### Step 3: Compute the residue limit of $\Psi$

For any $\rho$ with $\Re\rho>\beta$, line 105--106 (`H`) gives
$$\lim_{z\to\rho,\ z\ne\rho}(z-\rho)\Psi(z)=-r(\rho).$$
To see this, split
$$
(z-\rho)\Psi(z)
=K\frac{z-\rho}{z-\beta}-(z-\rho)\Phi(z).
$$
Since $\Re\rho>\beta$, $\rho\ne\beta$, so the first term tends to $0$. Since $\Re\rho>\beta>0$, the last `IsPolar` hypothesis applies and the second term tends to $r(\rho)$.

### Step 4: Locate the convergence endpoint $a$

Let
$$B=S^c\cup\{\beta\}.$$
Every real $t>\beta+2$ belongs to $S$ by Step 2 and is distinct from $\beta$, so $\beta+2$ is an upper bound for $B$. Since $\beta\in B$, a least upper bound $a$ exists (line 107). LUB properties give
$$\beta\le a\le\beta+2,$$
and
$$x>a\Longrightarrow x\in S.$$
Because $(a,\infty)$ is open and contained in $S$, it is also contained in the interior of $S$.

The general MGF analyticity theorem `analyticOnNhd_complexMGF`, invoked at line 110, now shows that $\mathcal G$ is analytic on the half-plane
$$H_a=\{s:\Re s>a\}.$$
Meanwhile $\Psi$ is meromorphic, since it is a rational function minus $\Phi$.

On the smaller half-plane $\Re s>\beta+2$, Step 2 gives $\Psi=\mathcal G$. This half-plane lies in $H_a$ because $a\le\beta+2$. The meromorphic identity theorem on the connected half-plane $H_a$, implemented at lines 111--114 by `meromorphicOrderAt_ne_top_of_isPreconnected` and `meromorphicOrderAt_eq_top_iff`, propagates the equality. At every $\rho\in H_a$, $\Psi$ and $\mathcal G$ agree on a punctured neighborhood; at a point where both are analytic, this upgrades to agreement on a full neighborhood. Call this assertion $(I)$.

### Step 5: The easy endpoint case $a=\beta$

Assume $a=\beta$ and let $\Re\rho>\beta=a$. Since $\mathcal G$ is analytic at $\rho$,
$$(z-\rho)\mathcal G(z)\longrightarrow0.$$
Assertion $(I)$ allows this to be compared with Step 3 on a punctured neighborhood. Uniqueness of limits yields
$$-r(\rho)=0,$$
which is the desired conclusion. This is lines 115--117.

It remains to rule out $a>\beta$.

### Step 6: Use the residue sign to remove the endpoint pole

Assume for contradiction that $a>\beta$.

Approach $a$ through real $x\downarrow a$. Lines 118--119 (`J`) arrange that, eventually, $\Psi$ is analytic at $x$ and agrees with $\mathcal G$ on a neighborhood of $x$. For such $x>a$,
$$\Psi(x)=\mathcal G(x)=\int_0^\infty e^{-xv}\,d\mu(v)\ge0,$$
and the value is real. Since $x-a>0$,
$$(x-a)\Psi(x)\ge0.$$
Taking $x\downarrow a$ in Step 3 with $\rho=a$ therefore identifies $-r(a)$ as a nonnegative **real** limit. On the other hand, $a>\beta$ and the standing residue hypothesis give $\Re r(a)\ge0$. Hence
$$\Re(-r(a))\ge0,\qquad \Re(-r(a))\le0,
\qquad \Im r(a)=0,$$
so
$$r(a)=0.$$

The limit in Step 3 is consequently
$$\lim_{z\to a,\ z\ne a}(z-a)\Psi(z)=0.$$
The function $F(z)=(z-a)\Psi(z)$ is meromorphic at $a$, and $F(a)=0$ by its defining multiplication. The zero punctured limit therefore says precisely that its singularity is removable. `MeromorphicAt.analyticAt` at lines 120--123 turns this into analyticity at $a$. Thus there is $\varepsilon>0$ such that
$$F(z)=(z-a)\Psi(z)\quad\text{is analytic on }B(a,\varepsilon).$$

This is exactly where $\Re r(x)\ge0$ is used. It is not used to make $\mu$ positive.

### Step 7: Place $z$ and a nonintegrability point $\sigma$ in one Taylor disk

Choose a real $z$, using lines 124--125, such that
$$a<z<a+\frac\varepsilon2,$$
$\Psi$ is analytic at $z$, and $\Psi=\mathcal G$ on a neighborhood of $z$. Then
$$B(z,\varepsilon/2)\subset B(a,\varepsilon),\qquad a\in B(z,\varepsilon/2),$$
because $|z-a|<\varepsilon/2$.

Set
$$b=\max\bigl(\beta,z-\varepsilon/2\bigr).$$
Both $\beta<a$ and $z-\varepsilon/2<a$, so $b<a$. By the defining LUB property of $a$, there is $\sigma\in B$ with
$$b<\sigma\le a.$$
Since $\sigma>\beta$, it cannot be the inserted point $\beta$; hence
$$\sigma\notin S.$$
Moreover,
$$0<z-\sigma<\frac\varepsilon2,$$
using $z>a\ge\sigma$ for the first inequality and $\sigma>z-\varepsilon/2$ for the second. Thus $\sigma\in B(z,\varepsilon/2)$. This explicitly justifies all the geometric constants hidden in lines 124--126.

The auxiliary lemma `summable_taylor_of_removable` at `PolarLandau.lean:78--82` now applies. Its content is elementary: if $(w-a)\Psi(w)$ is analytic on a disk, its divided difference at $a$ agrees with $\Psi$ away from $a$ and supplies the analytic quotient; Taylor convergence on the disk then applies to $\Psi$. Since $z\ne a$ and $a,\sigma\in B(z,\varepsilon/2)$, the Taylor series of $\Psi$ about $z$ is summable at $\sigma$:
$$\sum_{k=0}^\infty \frac{(\sigma-z)^k}{k!}\Psi^{(k)}(z)
\quad\text{is summable}.$$

### Step 8: Compute every Taylor term, including its sign

Differentiation under the integral, `iteratedDeriv_complexMGF`, is valid at $z$ because $z>a$ lies in the interior of $S$. The source also invokes `integrable_pow_mul_exp_of_mem_interior_integrableExpSet` at line 126, supplying all required moment integrability. Using $X(v)=-v$ almost everywhere for $\mu$,
$$\Psi^{(k)}(z)=\mathcal G^{(k)}(z)
=\int_0^\infty (-v)^k e^{-zv}\,d\mu(v).$$
Put $\delta=z-\sigma>0$. Then $\sigma-z=-\delta$, and the two sign factors cancel:
$$
(\sigma-z)^k(-v)^k=((-\delta)(-v))^k=(\delta v)^k.
$$
Therefore
$$
\boxed{
\frac{(\sigma-z)^k}{k!}\Psi^{(k)}(z)
=\int_0^\infty \frac{(\delta v)^k}{k!}e^{-zv}\,d\mu(v)
\ge0.}
$$
There is no missing factor $(-1)^k$ and no hidden absolute value: after multiplication by $(\sigma-z)^k$, every coefficient is nonnegative real. Summability of the complex Taylor series, followed by taking real parts as at lines 127--135, gives summability of these nonnegative real terms.

### Step 9: Tonelli gives an integral that must diverge

Tonelli's theorem for the nonnegative summands yields the extended-nonnegative-real identity
$$
\begin{aligned}
\sum_{k=0}^\infty
\int_0^\infty \frac{(\delta v)^k}{k!}e^{-zv}\,d\mu(v)
&=\int_0^\infty
\left(\sum_{k=0}^\infty\frac{(\delta v)^k}{k!}\right)e^{-zv}\,d\mu(v)\\
&=\int_0^\infty e^{\delta v}e^{-zv}\,d\mu(v)\\
&=\int_0^\infty e^{(z-\sigma)v}e^{-zv}\,d\mu(v)\\
&=\int_0^\infty e^{-\sigma v}\,d\mu(v).
\end{aligned}
$$
The last integral is exactly the integral defining membership of $\sigma$ in $S$, because $X(v)=-v$ on the support. Since $\sigma\notin S$, the nonnegative measurable function $e^{\sigma X}$ is not integrable and its lower Lebesgue integral is $+\infty$.

On the other hand, the Taylor-series summability from Step 7 makes the left-hand sum finite. This is the contradiction at lines 127--136. Hence $a>\beta$ is impossible, so $a=\beta$ and Step 5 proves $r(\rho)=0$.

**Technical point:** the source uses `lintegral` for this contradiction. That matters in Lean, because a nonintegrable Bochner integral is assigned value zero by convention and could not itself witness divergence.

---

## 4. Application to the prime-error criterion

This section expands the compressed call at `OneSidedCriterion.lean:31--36`; it does not attempt to resolve the independent zero-density proof used to select the twist.

### 4.1 Select the good quadratic twist

For the fixed target $\rho$, `exists_entireL_quadTwist_ne_zero` at `ZeroFreeTwist.lean:193--206`, instantiated with height $|\Im\rho|$, supplies a prime $d$ in the required unit class such that for every character $\xi$ modulo $M$ and every $s$,
$$
\Re s\ge\beta,\qquad |\Im s|\le|\Im\rho|
\quad\Longrightarrow\quad
\widetilde L(s,\xi(\cdot/d))\ne0. \tag{Z}
$$
The prime also satisfies the mod-$8$ and coprimality hypotheses needed by `isPolar_primeError`.

### 4.2 Normalize the prime-error residue function

For $E(v)=R_{d,M}(e^v)$, `isPolar_primeError` at `PrimeError.lean:69--111` gives the `IsPolar` package with residue function
$$
r(s)=\frac{A_d(s)}{\varphi(M)\,s(1-s)},
$$
where, writing $\operatorname{ord}_s$ for `analyticOrderNatAt`,
$$
A_d(s)=\sum_{\xi\pmod M}
\bigl(\operatorname{ord}_s\widetilde L(\xi)
      -\operatorname{ord}_s\widetilde L(\xi(\cdot/d))\bigr).
$$
The subtraction is in $\mathbb C$, after coercion of the natural orders; it is not truncated natural subtraction.

The eventual prime-error bound substitutes correctly into `IsPolar.landau`. Since $e^v\to\infty$, for all sufficiently large $v$,
$$
E(v)=R_{d,M}(e^v)
\le (e^v)^{\beta-1}=e^{(\beta-1)v}.
$$
Also $\beta>1/2$ supplies the lemma's $\beta>0$ hypothesis.

### 4.3 Verify the real-residue sign

The order/nonvanishing equivalence is the first component of `tendsto_sub_mul_logDeriv_entireL` at `PolarLandau.lean:64--73`:
$$\operatorname{ord}_s\widetilde L(\xi)=0
\iff \widetilde L(s,\xi)\ne0.$$

Fix real $x>\beta$.

- If $x\ge1$, all ordinary and twisted completed $L$-functions are nonzero by `entireL_ne_zero`, so every order in $A_d(x)$ is zero and $r(x)=0$.
- If $\beta<x\le1$, condition $(Z)$ applies because $\Im x=0$ and $0\le|\Im\rho|$. Thus every twisted order is zero. The remaining untwisted natural orders are nonnegative, hence $A_d(x)$ is a nonnegative real sum.

For the denominator, a direct complex calculation gives, for any $z=x+iy$,
$$
\Re\!\left(\frac1{z(1-z)}\right)
=\frac{x(1-x)+y^2}{(x(1-x)+y^2)^2+y^2(1-2x)^2}
=\frac{x(1-x)+y^2}{|z(1-z)|^2}. \tag{D}
$$
The formula also respects Lean's zero-division convention at a zero denominator. On a real $0<x\le1$, the numerator $x(1-x)$ is nonnegative, so $(D)$ is nonnegative. Together with $\varphi(M)>0$ (because $M\ne0$), the two cases prove
$$x>\beta\Longrightarrow \Re r(x)\ge0,$$
which is exactly the `le_total · 1` argument compressed into `OneSidedCriterion.lean:32--36`.

`IsPolar.landau` therefore yields $r(\rho)=0$ at the target $\rho$.

### 4.4 Turn $r(\rho)=0$ into nonvanishing

If $\Re\rho\ge1$, `entireL_ne_zero` proves the conclusion directly. Otherwise assume $\Re\rho\le1$ and suppose, for contradiction, that $\widetilde L(\rho,\chi)=0$.

Condition $(Z)$ applies at $\rho$ itself, so every twisted order in $A_d(\rho)$ is zero. Every untwisted order is nonnegative and the order at $\chi$ is at least one. Therefore $A_d(\rho)$ is a strictly positive real number.

Write $\rho=x+iy$. Here $1/2<x\le1$. If $x<1$, then
$$x(1-x)+y^2>0.$$
If $x=1$, the assumed zero is already impossible by `entireL_ne_zero`; equivalently $\rho\ne1$ gives $y\ne0$ in this case. Consequently the numerator and denominator in $(D)$ are positive, and
$$\Re\!\left(\frac1{\rho(1-\rho)}\right)>0.$$
Multiplying by $A_d(\rho)/\varphi(M)>0$ gives $\Re r(\rho)>0$, contradicting $r(\rho)=0$. This explains the source's `div_re`, `normSq`, `ne_of_apply_ne re`, `ne_of_gt`, and final arithmetic bounds.

Thus $\widetilde L(\rho,\chi)\ne0$. Once the order formula is in hand, no additional vague “logarithmic derivative blows up along a real approach” step is needed: the contradiction is the explicit positive-real-part calculation above.

---

## 5. Exact source map and verification status

All compact paths below are relative to the pinned checkout.

| Mathematical step | Exact source declaration and lines | What I checked |
|---|---|---|
| Definition of the polar data | `src/Lib/Analytic/Landau/PolarLandau.lean`, `IsPolar`, 34--36 | Expanded all six clauses and their quantifiers |
| Laplace integrability | same file, `integrableOn_laplace_of_abs_le`, 40--43 | Expanded exponent chain $Ce^{(2-\Re s)v}$ |
| Simple-pole order detection | same file, `tendsto_sub_mul_logDeriv_entireL`, 64--73 | Distinguished its order/nonvanishing equivalence from its limit statement |
| Removable/Taylor helper | same file, `summable_taylor_of_removable`, 78--82 | Expanded divided-difference/analytic-quotient mechanism |
| Landau theorem statement | same file, `IsPolar.landau`, 88--89 | Corrected plain statement in §2.2 |
| Unpacking and threshold $Y$ | same declaration, 90 | Chose eventual-bound threshold |
| $K,\mu,S,\Psi$ definitions | 91--93 | Expanded MGF, support, density, and integrability set |
| Global density nonnegativity and far-right identity | 94--104, especially 100--104 | Derived large-$v$ and initial-interval chains in Steps 1--2 |
| Residue limit of $\Psi$ | 105--106 | Evaluated the rational term and obtained $-r(\rho)$ |
| Construction of endpoint $a$ | 107 | Proved boundedness by $\beta+2$ and $\beta\le a\le\beta+2$ |
| Analytic half-plane and right approach | 108--110 | Proved $(a,\infty)\subset\operatorname{int}S$ |
| Meromorphic identity propagation | 111--114 | Identified connected-half-plane input and punctured equality |
| Case $a=\beta$ | 115--117 | Verified limit uniqueness argument |
| Right-side positivity and analyticity upgrades | 118--119 | Identified this as preparation for sign and derivative steps |
| Vanishing of $r(a)$ and removable product | 120--123 | Derived both real-part inequalities and zero imaginary part |
| Choice of $z$, $\sigma$, and moment integrability | 124--126 | Verified all $\varepsilon/2$ inequalities and $\sigma\notin S$ |
| Taylor/Tonelli contradiction | 127--136 | Derived signs, factorials, exponential normalization, and divergence |
| Good-twist selection | `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean`, `exists_entireL_quadTwist_ne_zero`, 193--206 | Checked exact quantifiers and height bound; did **not** expand its zero-density proof |
| Polar prime-error data | `src/New/Endgame/PrimeError.lean`, `isPolar_primeError`, 69--111 | Checked exact order-sum and denominator normalization |
| Overall criterion | `src/New/Endgame/OneSidedCriterion.lean`, `entireL_ne_zero_of_primeError_le`, 28--36 | Expanded substitution, sign split, and final denominator calculation |

### General library inputs invoked by the source

The derivation above uses the source's standard, already formalized inputs for: exponential integration/differentiation under the integral (`analyticOnNhd_complexMGF`, `iteratedDeriv_complexMGF`), the meromorphic identity theorem, removable singularities, Taylor convergence on a disk (`hasSum_taylorSeries_on_ball`), and Tonelli (`lintegral_tsum`). Their required hypotheses have been checked at the points of use above. These are not supplied by the unavailable Montgomery--Vaughan text.

### Small Lean checks

`checks.lean` in this member directory was checked with the active Lean 4.33.1 toolchain:
```text
$ lean checks.lean
exit code 0 (no diagnostics)
```
It proves three general algebra/normalization identities used above:

1. $(\sigma-z)^k(-v)^k=((z-\sigma)v)^k$;
2. $\Re((z(1-z))^{-1})=(x(1-x)+y^2)/\operatorname{normSq}(z(1-z))$;
3. $(e^v)^{\beta-1}=e^{(\beta-1)v}$ for the real power.

These are only algebra checks. They are not claimed as a re-elaboration of `IsPolar.landau`.

---

## 6. Remaining gap and recommendation

### What is resolved by this report

The mathematical proof of `IsPolar.landau` is expanded through the endpoint and Taylor argument, and its application to the prime-error criterion is expanded through the final nonvanishing contradiction. No literature theorem is needed as an unstated substitute for that source calculation. The independent entries `ch1-quad-twist` and `spine-polar` are not repaired by this report.

### Smallest precise residual

**Montgomery--Vaughan Lemma 15.1 remains unexamined.** The local citation audit has only publisher front matter confirming its location, not its statement or hypotheses. The source comment at `PolarLandau.lean:3--6` names that lemma and Widder's *The Laplace Transform*, II Theorem 5b, but there is no locally saved theorem text permitting an exact comparison. Accordingly, this report does not claim that the Lean statement is a verbatim instantiation of either reference.

The locally saved primary Landau 1906 article was also checked: its general positive-coefficient Dirichlet-series argument appears on pages 534--537 and an eventual-sign integral convergence-boundary criterion on page 548. That is the classical mechanism behind the Taylor/Tonelli argument, but it is not the custom `IsPolar` statement with the corrected measure, arbitrary polar residues on the right, and the endpoint residue-removal step. It therefore does not close the Montgomery--Vaughan comparison.

### Recommendation: **INFERRED**, with only the bibliography comparison as this label-specific residual

Under the blocker as written, promotion to **CHECKED** would overclaim because the requested comparison with Lemma 15.1 has not been performed. The precise remaining task is: obtain a primary copy of Montgomery--Vaughan Lemma 15.1, record its exact hypotheses and normalization, and compare it with §2.2 and Steps 1--9. If the coordinator deliberately separates bibliographic provenance from mathematical exposition, the source-mathematics portion above is ready for independent human review, but this report itself does not authorize a status change.

Separately, and as already required by the project, no compact Lean 4.35.0 replay was run. The saved accepted Lean 4.33.1 body was textually compared and the three small active-Lean checks passed; neither fact is a substitute for the compact build or for human review of this derivation.
