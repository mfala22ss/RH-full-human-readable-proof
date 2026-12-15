# Phase 4 report — `ch1-quad-twist`

## 1. Chosen label and exact blocker

**Label:** `ch1-quad-twist` (`exists_entireL_quadTwist_ne_zero`).

**Blocker treated here:** `zero_density_quadTwist` in `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:147-188`, including the two substantive estimates on which it rests:

1. `three_lines_bound_of_LFunction_eq_zero`, lines 25-69;
2. the smoothed Jacobi mean-square and its integrated form, lines 91-140.

The earlier prose said that these steps had to be matched directly to a theorem and page in Jutila. That is not the only way to close the exposition blocker. The pinned source contains a proof of both estimates. Below I expand that proof mathematically. Jutila remains useful background, but is **not** invoked as a drop-in theorem.

This is a derivation of the exposition in the saved source, not a new proof of RH or GRH. All paths below without a repository prefix are relative to the pinned compact source at commit `72fead102f663d5c7a407964a13dc0cf9d977207`; I checked that commit hash locally.

## 2. Corrected plain statement and notation

### 2.1 The actual zero-density statement

Fix $N\ge1$, a Dirichlet character $\xi$ modulo $N$, $\eta>0$, and $y\in\mathbb R$. For a natural number $x$, let $\mathcal B_\xi(x;\eta,y)$ be the set of integers $d$ satisfying **all** of the following:

- $0<d\le x$ and $d$ is prime;
- $d\equiv7\pmod8$;
- $\gcd(N,d)=1$;
- there is $s\in\mathbb C$ such that
  $$\Re s\ge\frac12+9\eta,\qquad |\Im s|\le y,
  \qquad \widetilde L(s,\xi(\cdot/d))=0.$$

The theorem says
$$\boxed{\#\mathcal B_\xi(x;\eta,y)=O_{\xi,\eta,y}\bigl(x^{1-\eta/2}\bigr),
  \qquad x\to\infty.}$$
Here $x$ is a natural-number variable in the source. This is a count of bad primes, not a count of zeros with multiplicity. The displayed dependence of the implicit constant is harmless but slightly redundant: after primitive reduction it can be written through $j,\eta,y,M$, where $M$ is the conductor of $\xi$. The source docstring's “$d\nmid N$” is implemented more precisely by `N.Coprime d`; for prime $d$ and $N>0$ these agree.

The function $\widetilde L$ is `entireL`: it is $L(s,\chi)$ for nonprincipal $\chi$, and the continuation of $(s-1)L(s,\chi)$ for principal $\chi$ (`QuadField.lean:29-31`). The twists in the proof are nonprincipal, so only the first clause is used.

The argument proves the explicit eventual bound
$$\#\mathcal B_\xi(x;\eta,y)
 \le 2C\,M^{1-\eta/2}x^{1-\eta/2},$$
where $C=C(j,\eta)$ comes from the integrated mean-square estimate. It holds once $x>0$ and
$$x^\eta>\frac{K}{c^2},$$
with $K=K(j)$ from the three-lines estimate and $c=c(j,y)>0$ a lower bound for the Gaussian gamma factor on a compact rectangle. This explicit threshold and constant are more informative than the big-O statement.

### 2.2 Definitions used in the proof

For $j\in\{0,1\}$, define
$$g_j(x)=x^j e^{-\pi x^2},\qquad
\theta_{j,c}(t)=\sum_{n\ge1}c(n)g_j(nt),$$
$$I_{j,c}(r)=\int_r^\infty |\theta_{j,c}(t)|\,\frac{dt}{\sqrt t},
\qquad \Gamma_j(s)=\int_0^\infty g_j(t)t^{s-1}\,dt.$$
These are `gaussianMonomial`, `gaussianTheta`, `thetaTailIntegral`, and `gaussianMellin` (`MellinTheta.lean:15-27`). For $\Re s>0$,
$$\Gamma_j(s)=\frac12\pi^{-(s+j)/2}\Gamma\!\left(\frac{s+j}{2}\right),$$
by `gaussianMellin_eq`, lines 61-65. In particular $\Gamma_j$ has no zero in $\Re s>0$.

Write $\Theta_\chi=\theta_{j,\chi}$ and $\Theta_\chi^\mu=\theta_{j,\chi\mu}$. If $|c(n)|\le1$, the Gaussian series converges absolutely for $t>0$ and
$$|\theta_{j,c}(t)|\le \frac{3e^{-t}}t.$$
This is `summable_and_norm_gaussianTheta_le` (`MellinTheta.lean:50-59`). It also supplies the integrability needed to interchange finite sums and integrals below. For a primitive nonprincipal character $\chi$ of modulus $q$ and parity $\chi(-1)=(-1)^j$,
$$\sqrt q\,t\,|\Theta_\chi(t)|
 =|\Theta_\chi((qt)^{-1})|,$$
by `norm_gaussianTheta_functional_equation`, lines 135-143. The input to that identity is Poisson summation together with $|\tau(\chi)|=\sqrt q$; no unrecorded root-number argument is involved, since only absolute values are used.

## 3. Step-by-step derivation

### 3.1 The three-lines estimate

The source lemma has the following content. There is $K=K(j)$ such that, whenever:

- $\eta>0$, $T>0$;
- $\chi$ is primitive, nonprincipal, modulo $q$, with $\chi(-1)=(-1)^j$;
- $q\le T^2$;
- $L(s,\chi)=0$ and $\frac12+9\eta\le\Re s\le1$; and
- $J:=I_{j,\chi}(T^{-1})+I_{j,\chi\mu}(T^{-1})\le T^{2\eta}$,

we have
$$|\Gamma_j(s)|^2\le \frac K{T^{2\eta}}.$$
The proof in lines 25-69 gives $K=9+G^2$, where $G=G(j)$ is an upper bound for $|\Gamma_j(z)|$ on $\frac12\le\Re z\le2$.

#### (a) The interpolated function

Let
$$f(t)=\mathbf 1_{(1/T,\infty)}(t)\Theta_\chi^\mu(t)$$
and
$$F(z)=\Gamma_j(z)^2-\Gamma_j(z)L(z,\chi)\,\mathcal M f(z),$$
where $\mathcal M$ is the Mellin transform. `mellin_differentiableOn_and_bounded` (`MellinTheta.lean:31-43`) and `norm_gaussianTheta_char_le` (lines 145-154) show that $F$ is holomorphic in $\Re z>0$ and bounded on $\frac12\le\Re z\le2$. Since
$$\mathcal M\Theta_\chi(z)=\Gamma_j(z)L(z,\chi)\qquad(\Re z>0)$$
(`mellin_gaussianTheta_char`, lines 156-164), the zero hypothesis gives
$$F(s)=\Gamma_j(s)^2.$$

The last identity is first obtained for $\Re z>1$ by termwise integration of an absolutely convergent Dirichlet series and then extended to $\Re z>0$ by analytic continuation; this explains both the equality and why no Euler-product convergence in the critical strip is being assumed.

Set
$$a=(9+G^2)T^{4\eta},\qquad b=\frac aT.$$
Since $q\ge1$ and $q\le T^2$, we have $T\ge1$, hence $T^{4\eta}\ge1$.

#### (b) Boundary $\Re z=\frac12$

On this line, $|t^{z-1}|=t^{-1/2}$ for $t>0$. Consequently,
$$|\mathcal M f(z)|\le I_{j,\chi\mu}(T^{-1}),\qquad
|\Gamma_j(z)L(z,\chi)|=|\mathcal M\Theta_\chi(z)|
\le I_{j,\chi}(0).$$
I need the comparison $I_{j,\chi}(0)\le2I_{j,\chi}(T^{-1})$. To see it, write
$$I_{j,\chi}(0)=I_{j,\chi}(T^{-1})+
\int_0^{1/T}|\Theta_\chi(t)|t^{-1/2}\,dt.$$
In the short integral put $u=(qt)^{-1}$. The functional equation gives
$$|\Theta_\chi(t)|=\sqrt q\,u\,|\Theta_\chi(u)|.$$
With $t=(qu)^{-1}$ and $|dt|=(qu^2)^{-1}du$, all factors of $q$ cancel:
$$|\Theta_\chi(t)|t^{-1/2}|dt|
 =|\Theta_\chi(u)|u^{-1/2}du.$$
The endpoint $t=1/T$ becomes $u=T/q\ge1/T$, because $q\le T^2$. Thus the short integral is at most $I_{j,\chi}(T^{-1})$, proving the comparison. This is exactly `thetaTailIntegral_zero_le_two_mul` (`MellinTheta.lean:166-178`), not an unproved Jensen-type assertion.

Now put $A=I_{j,\chi}(T^{-1})$ and $B=I_{j,\chi\mu}(T^{-1})$. Then
$$\begin{aligned}
|F(z)|
&\le G^2+2AB\\
&\le G^2+A^2+B^2\\
&\le G^2+(A+B)^2\\
&\le G^2+T^{4\eta}\le a,
\end{aligned}$$
where the second inequality is $2AB\le A^2+B^2$, and the last uses $J=A+B\le T^{2\eta}$ and $T^{4\eta}\ge1$. This accounts for the chain at `ZeroFreeTwist.lean:49-55`.

#### (c) Boundary $\Re z=2$

For $\Re z>1$, the Dirichlet series inverse of $L(z,\chi)$ has coefficients $\chi(n)\mu(n)$. Hence
$$L(z,\chi)L(z,\chi\mu)=1,$$
and termwise Mellin integration (`mellin_gaussianTheta`, lines 67-78) yields
$$\Gamma_j(z)^2=(\mathcal M\Theta_\chi)(z)
                     (\mathcal M\Theta_\chi^\mu)(z).$$
Subtracting the tail Mellin transform therefore gives the exact identity
$$F(z)=(\mathcal M\Theta_\chi)(z)
 \int_0^{1/T}\Theta_\chi^\mu(t)t^{z-1}\,dt.$$
This is the content of the rewriting at lines 56-66; it is not an approximation with an omitted error term.

For coefficients bounded by $1$ and $\Re z=2$,
$$|\theta_{j,c}(t)t^{z-1}|
 \le \frac{3e^{-t}}t\cdot t=3e^{-t}.$$
Therefore
$$|\mathcal M\Theta_\chi(z)|\le3\int_0^\infty e^{-t}dt=3,$$
and
$$\left|\int_0^{1/T}\Theta_\chi^\mu(t)t^{z-1}dt\right|
 \le3\int_0^{1/T}e^{-t}dt
 =3(1-e^{-1/T})\le\frac3T,$$
using $1-e^{-u}\le u$ for $u\ge0$. Hence
$$|F(z)|\le\frac9T\le b,$$
because $b=(9+G^2)T^{4\eta-1}$ and $T^{4\eta}\ge1$.

#### (d) Interpolation and the reason for $9\eta$

Hadamard's three-lines theorem, applied on $[\frac12,2]$, gives at $r=\Re s$
$$|\Gamma_j(s)|^2=|F(s)|
 \le a^{1-\lambda}b^\lambda=aT^{-\lambda},
 \qquad
 \lambda=\frac{r-1/2}{2-1/2}=\frac{2r-1}{3}.$$
(The library statement is `norm_le_interp_of_mem_verticalClosedStrip'` in `Mathlib/Analysis/Complex/Hadamard.lean:608-612`.) Since $r\ge\frac12+9\eta$,
$$\lambda\ge\frac{2(1/2+9\eta)-1}{3}=6\eta.$$
Thus
$$4\eta-\lambda\le-2\eta,$$
and, because $T\ge1$,
$$aT^{-\lambda}=(9+G^2)T^{4\eta-\lambda}
 \le(9+G^2)T^{-2\eta}.$$
This completes the three-lines estimate and explains the otherwise opaque $9\eta$: it is exactly what makes $\lambda\ge6\eta$.

### 3.2 Jacobi character sums

The next input is
$$\left|\sum_{v=1}^X J(-v\mid m)\right|
 \le2\sqrt m\,(1+\log m)$$
whenever $m\ge1$ and neither $m$ nor $2m$ is a square (`norm_sum_jacobiSym_le`, lines 71-87).

The proof constructs a Dirichlet character $\psi_m$ modulo $m$ with $\psi_m(v)=J(v\mid m)$. Multiplicativity in the denominator permits this construction prime by prime. Since $\psi_m(-v)$ differs from $\psi_m(v)$ by the fixed sign $\psi_m(-1)$, the two initial sums have the same modulus.

The character is nonprincipal under precisely the stated nonsquare hypotheses. Indeed, write $m=a c^2$ with $a$ squarefree. If $a=1$, then $m=c^2$; if $a=2$, then $2m=(2c)^2$. Higher powers of $2$ cannot occur in squarefree $a$. Otherwise an odd prime $p$ divides $a$; writing $a=pb$ with $\gcd(p,b)=1$, the quadratic character coming from $p$ is nonprincipal, and a change-of-level argument shows that $\psi_a$, and hence $\psi_m$, is nonprincipal. This is the case split at lines 80-87. Pólya–Vinogradov now gives the displayed bound. The exact inequality and its nonprincipal hypothesis are in `PolyaVinogradov.lean:26-30`; its proof is at lines 31-63.

If $m$ or $2m$ is a square, no such cancellation is asserted; the proof uses only the trivial bound
$$\left|\sum_{v=1}^XJ(-v\mid m)\right|\le X.$$
This split is essential to the next subsection.

### 3.3 The smoothed Jacobi mean-square

Fix $\eta>0$. There is $C_0=C_0(j,\eta)$, independent of $T,t,X$, and the coefficients $c$, with the following property. Whenever $T>0$, $t\ge1/T$, $X\in\mathbb N$ satisfies $X\le T^2$, and $|c(n)|\le1$ for all $n$, define for $1\le v\le X$
$$\Theta_v(t)=\theta_{j,c_v}(t),\qquad
 c_v(n)=c(n)J(-v\mid n).$$
Then
$$\boxed{\sum_{v=1}^X|\Theta_v(t)|^2
 \le C_0T^2t^{-1-2\eta}.}$$
This is lines 89-127. Here is the double-sum computation, including the exceptional terms.

#### (a) Gaussian polynomial majorants

For every $\ell>0$ there is $C_\ell>0$ such that
$$|g_j(x)|\le C_\ell x^{-\ell}\qquad(x>0).$$
The source takes $C_\ell=3\ell^\ell$ (`R` at lines 95-98). This follows, for example, from $|g_j(x)|\le3e^{-2x}$ and the elementary maximum $x^\ell e^{-2x}\le(\ell/(2e))^\ell\le\ell^\ell$.

Choose the two exponents and constants
$$\alpha=\frac12+\eta,\qquad A=C_\alpha,$$
$$\beta=\frac32+\eta,\qquad B=C_\beta.$$
The two choices are not interchangeable: $\alpha$ is used in the square case, and $\beta$ supplies enough decay after applying Pólya–Vinogradov in the nonsquare case.

Expand the square as an absolutely convergent double sum. Using multiplicativity of the Jacobi symbol in its denominator,
$$J(-v\mid n)J(-v\mid m)=J(-v\mid nm),$$
so
$$\sum_{v\le X}|\Theta_v(t)|^2$$
is controlled by the sum over $n,m\ge1$ of
$$|c(n)c(m)g_j(nt)g_j(mt)|\,
 \left|\sum_{v\le X}J(-v\mid nm)\right|.$$
The absolute convergence needed to exchange the sums is supplied by the Gaussian majorant. Let $E$ be the set of pairs $(n,m)$ for which $nm$ or $2nm$ is a square.

#### (b) Exceptional square pairs

On $E$, use the trivial character-sum bound $X\le T^2$ and the $\alpha$ Gaussian bound. The resulting majorant is
$$A^2T^2t^{-1-2\eta}
 \sum_{(n,m)\in E}(nm)^{-1/2-\eta}.$$
It remains to prove that the last double sum is finite, uniformly in $T,t,X$.

For each $(n,m)\in E$, choose $k\in\{1,2\}$ with $knm$ square. There are positive integers $a,b,u$ such that
$$kn=ab^2,\qquad m=au^2.$$
One way to see this is to write $m=au^2$ with $a$ squarefree. If $knm=r^2$, then $u\mid r$ and $kna=(r/u)^2$; squarefreeness of $a$ now gives $kn=ab^2$. Since $n$ is an integer, $k\mid ab^2$. Hence
$$n=\frac{ab^2}{k},\qquad nm=\frac{a^2b^2u^2}{k}.$$
Overcounting pairs by all such triples $(k,a,b,u)$ is acceptable for an upper bound. It gives
$$\begin{aligned}
\sum_{(n,m)\in E}(nm)^{-1/2-\eta}
&\le W_\eta\sum_{k=1}^2k^{1/2+\eta},\\
W_\eta&:=\sum_{a,b,u\ge1}a^{-1-2\eta}b^{-1-2\eta}u^{-1-2\eta}
 =\zeta(1+2\eta)^3<\infty.
\end{aligned}$$
This is precisely the fiberwise triple majorant described at lines 102-106 and constructed at lines 116-123. Thus the exceptional contribution is at most
$$K_{j,\eta}T^2t^{-1-2\eta},\qquad
K_{j,\eta}=A^2W_\eta\sum_{k=1}^2k^{1/2+\eta}.$$

#### (c) Nonsquare pairs

For $(n,m)\notin E$, Pólya–Vinogradov gives
$$\left|\sum_{v\le X}J(-v\mid nm)\right|
 \le2(nm)^{1/2}(1+\log(nm))
 =2(nm)^{1/2}\log(e\,nm).$$
The identity is just $1+\log(nm)=\log(e\,nm)$. For every $x>0$,
$$\log x\le\frac{x^{\eta/2}}{\eta/2},$$
so
$$\log(e\,nm)\le\frac2\eta e^{\eta/2}(nm)^{\eta/2}.$$
Combining this with the $\beta$ Gaussian bound yields the pair majorant
$$\frac{4B^2e^{\eta/2}}\eta\,
 t^{-3-2\eta}(nm)^{-1-\eta/2},$$
because the exponent arithmetic is
$$-\left(\frac32+\eta\right)+\frac12+\frac\eta2
 =-1-\frac\eta2.$$
Summing over **all** $n,m$ only enlarges the majorant and produces
$$Z_\eta^2=\left(\sum_{n\ge1}n^{-1-\eta/2}\right)^2
 =\zeta(1+\eta/2)^2<\infty.$$
Finally, from $t\ge1/T$,
$$t^{-3-2\eta}=t^{-1-2\eta}t^{-2}
 \le T^2t^{-1-2\eta}.$$
Since $e^{\eta/2}\le e^\eta$, the nonsquare contribution is bounded by
$$L_{j,\eta}T^2t^{-1-2\eta},\qquad
L_{j,\eta}=\frac{4B^2e^\eta}\eta Z_\eta^2.$$
Adding the exceptional and nonsquare bounds proves the claim with $C_0=K_{j,\eta}+L_{j,\eta}$. The constants here are explicit admissible majorants; I do not claim definitional equality with the existential constants chosen by Lean.

### 3.4 Integrating the mean-square

Now let $C_0$ be the constant just obtained. Cauchy–Schwarz and $X\le T^2$ give
$$\begin{aligned}
\left(\sum_{v\le X}|\Theta_v(t)|\right)^2
&\le X\sum_{v\le X}|\Theta_v(t)|^2\\
&\le T^2\cdot C_0T^2t^{-1-2\eta}
 =C_0T^4t^{-1-2\eta}.
\end{aligned}$$
Therefore
$$\sum_{v\le X}|\Theta_v(t)|
 \le\sqrt{C_0}\,T^2t^{-1/2-\eta}.$$
Dividing by $\sqrt t$ and integrating from $1/T$ to $\infty$ gives
$$\begin{aligned}
\sum_{v\le X}I_{j,c_v}(T^{-1})
&\le\sqrt{C_0}T^2\int_{1/T}^\infty t^{-1-\eta}dt\\
&=\frac{\sqrt{C_0}}\eta T^2T^\eta
 =C T^{2+\eta},\qquad C:=\frac{\sqrt{C_0}}\eta.
\end{aligned}$$
The integral is finite because $\eta>0$, and its value is exactly $(1/T)^{-\eta}/\eta=T^\eta/\eta$. This is lines 129-140. No logarithmic factor has been lost or added.

### 3.5 From tail sums to the zero-density count

#### (a) Primitive reduction and constants

Choose $M\mid N$ and a primitive character $\psi$ modulo $M$ inducing $\xi$:
$$\xi=\psi^{(N)}.$$
This is `exists_isPrimitive_changeLevel_eq` (`ZeroSymmetry.lean:19-23`). Choose $j\in\{0,1\}$ with
$$\psi(-1)=-(-1)^j.$$
Let $K$ be the three-lines constant, $C$ the integrated mean-square constant, and choose $c>0$ such that
$$c\le|\Gamma_j(s)|$$
on the compact rectangle
$$\frac12\le\Re s\le1,\qquad -y\le\Im s\le y.$$
Such a $c$ exists because $\Gamma_j$ is continuous and zero-free in $\Re s>0$ (`exists_pos_le_norm_gaussianMellin`, `MellinTheta.lean:103-108`). If the imaginary interval is empty, the bad set is empty and the lower-bound statement is vacuous.

For $x>0$ set
$$T=\sqrt{Mx},\qquad\text{so }T^2=Mx.$$
Since $M\ge1$, $x\le T^2$, allowing the mean-square theorem to be applied with $X=x$. For each prime $d$ in the bad set, write
$$\chi_d=\operatorname{quadTwist}(\psi,d),$$
a character modulo $Md$, and
$$J_d=I_{j,\chi_d}(T^{-1})+I_{j,\chi_d\mu}(T^{-1}).$$

#### (b) The twist is primitive and nonprincipal

The source proves primitive at lines 181-187; the following is the mathematical content. Since $d\equiv7\pmod8$, $d$ is odd. Since $d$ is coprime to $N$ and $M\mid N$, it is coprime to $M$. `quadTwist_ne_one` (`PolarLandau.lean:24-29`) shows that $\chi_d$ and the pure Legendre twist $\ell_d$ are nonprincipal.

Let $Q$ be the conductor of $\chi_d$, and let $\bar\psi$ be $\psi$ viewed at level $Md$. Thus $\chi_d=\bar\psi\ell_d$. The general conductor estimate for a product, applied to the two identities
$$\chi_d\ell_d^{-1}=\bar\psi,\qquad
 \chi_d\bar\psi^{-1}=\ell_d,$$
gives respectively
$$M\mid Qd,\qquad d\mid QM.$$
Here $\ell_d$ has conductor $d$: its conductor divides the prime $d$, and it is not $1$ because $\ell_d$ is nonprincipal. Coprimality of $M$ and $d$ turns the two divisibilities into $M\mid Q$ and $d\mid Q$, hence $Md\mid Q$. But $Q\mid Md$ because $\chi_d$ has level $Md$. Therefore $Q=Md$, i.e. $\chi_d$ is primitive. In particular $Q\le Mx=T^2$ whenever $d\le x$, exactly the hypothesis needed by the three-lines lemma.

For $n\ge1$, `quadTwist_apply` gives
$$\chi_d(n)=\psi(n)(n/d),$$
where $(n/d)$ is the Legendre symbol. At $-1$, the congruence $d\equiv7\pmod8$ gives $(-1/d)=-1$, hence
$$\chi_d(-1)=-\psi(-1)=(-1)^j,$$
which is the parity required by three lines.

#### (c) Quadratic reciprocity identifies the two tail sums

For every $n\ge1$,
$$\boxed{(n/d)=J(-d\mid n).}$$
To verify the signs, write $n=2^km$ with $m$ odd. Since $d\equiv7\pmod8$,
$$(2/d)=1,\qquad J(-d\mid2)=1.$$
For the odd part, quadratic reciprocity and $d\equiv3\pmod4$ give
$$(m/d)(d/m)=(-1)^{(m-1)/2}.$$
Also $J(-1\mid m)=(-1)^{(m-1)/2}$. Multiplying these signs yields
$$J(-d\mid m)=J(-1\mid m)(d/m)=(m/d),$$
which proves the boxed identity. This is the computation at lines 174-180.

Consequently,
$$\chi_d(n)=\psi(n)J(-d\mid n),\qquad
\chi_d(n)\mu(n)=\psi(n)\mu(n)J(-d\mid n).$$
Thus $J_d$ is the sum of the two tail integrals at $v=d$ obtained by applying the integrated mean-square first with coefficients $\psi(n)$ and then with $\psi(n)\mu(n)$. Both coefficient systems are bounded by $1$ (`norm_mul_moebius_le_one`, lines 18-19). Summing over **all** integers $1\le v\le x$, not just primes, and discarding no nonnegative terms therefore gives
$$\boxed{\sum_{1\le d\le x}J_d\le2CT^{2+\eta}.}$$

#### (d) Every bad prime contributes at least $T^{2\eta}$

Assume henceforth that
$$x^\eta>\frac K{c^2}.$$
For a bad prime $d$, a zero at level $N$ first descends to a zero of $L(s,\chi_d)$. Indeed, the twist of the induced character is the change of level of $\chi_d$, and `LFunction_changeLevel` multiplies the primitive-level $L$-function by finitely many Euler factors. Each factor $1-\chi_d(p)p^{-s}$ is nonzero when $\Re s>0$: it is $1$ if $\chi_d(p)=0$, and otherwise $|\chi_d(p)p^{-s}|=p^{-\Re s}<1$. This is the simplification at lines 168-170. Nonprincipality also identifies `entireL` with `LFunction`.

Since $\Re s\ge\frac12+9\eta>0$, these factors are nonzero. Also $\Re s<1$, for otherwise `entireL_ne_zero` (`PolarLandau.lean:55-56`) would contradict the zero. Hence $s$ belongs to the rectangle on which $c\le|\Gamma_j(s)|$.

If $J_d<T^{2\eta}$, then all hypotheses of the three-lines estimate hold. It would imply
$$c^2\le|\Gamma_j(s)|^2\le\frac K{T^{2\eta}},$$
so $T^{2\eta}\le K/c^2$. But $T^2=Mx\ge x$ and $\eta>0$ imply $x^\eta\le T^{2\eta}$; together these contradict $x^\eta>K/c^2$. Therefore
$$\boxed{J_d\ge T^{2\eta}\quad\text{for every bad }d.}$$
For $d$ not in the bad set, the corresponding indicator contribution is zero while $J_d$ is nonnegative. Summing gives
$$T^{2\eta}\#\mathcal B_\xi(x;\eta,y)
 \le\sum_{d\le x}J_d\le2CT^{2+\eta}.$$

#### (e) Final scale simplification

Divide by $T^{2\eta}>0$:
$$\#\mathcal B_\xi(x;\eta,y)\le2CT^{2-\eta}.$$
Finally, since $T^2=Mx$ and all bases are positive,
$$T^{2-\eta}=(T^2)^{(2-\eta)/2}
 =(Mx)^{1-\eta/2}=M^{1-\eta/2}x^{1-\eta/2}.$$
This proves the explicit eventual bound advertised in §2.1 and hence the big-O statement. Lines 159-163 perform exactly this sum, division, and real-power simplification.

## 4. Exact source map

| Mathematical step | Exact declaration and lines |
|---|---|
| $|\chi(n)\mu(n)|\le1$ | `norm_mul_moebius_le_one`, `ZeroFreeTwist.lean:18-19` |
| Three-lines function, boundary estimates, interpolation | `three_lines_bound_of_LFunction_eq_zero`, `ZeroFreeTwist.lean:25-69`; setup 29-47, left boundary 49-55, right boundary 56-67, exponent endgame 68-69 |
| Gaussian, theta, tail, gamma definitions | `MellinTheta.lean:15-27` |
| Mellin holomorphy/boundedness | `mellin_differentiableOn_and_bounded`, `MellinTheta.lean:31-43` |
| Absolute convergence and $|\theta|\le3e^{-t}/t$ | `summable_and_norm_gaussianTheta_le`, `MellinTheta.lean:50-59` |
| Gamma formula and $\Gamma_j$ nonzero | `gaussianMellin_eq`, `MellinTheta.lean:61-65`; `exists_pos_le_norm_gaussianMellin`, lines 103-108 |
| Termwise Mellin identities | `mellin_gaussianTheta`, `MellinTheta.lean:67-78`; `mellin_gaussianTheta_char`, lines 156-164 |
| Theta functional equation | `norm_gaussianTheta_functional_equation`, `MellinTheta.lean:135-143`; Poisson input at lines 88-97 and 118-133 |
| Character theta decay | `norm_gaussianTheta_char_le`, `MellinTheta.lean:145-154` |
| $I(0)\le2I(1/T)$ | `thetaTailIntegral_zero_le_two_mul`, `MellinTheta.lean:166-178` |
| Hadamard interpolation | `norm_le_interp_of_mem_verticalClosedStrip'`, `Mathlib/Analysis/Complex/Hadamard.lean:608-612` |
| Jacobi sum bound and nonsquare cases | `norm_sum_jacobiSym_le`, `ZeroFreeTwist.lean:71-87` |
| Pólya–Vinogradov input | `polya_vinogradov`, `Lib/Analytic/PolyaVinogradov/PolyaVinogradov.lean:26-63` |
| Smoothed mean-square | `sum_sq_gaussianTheta_jacobiSym_le`, `ZeroFreeTwist.lean:89-127`; Gaussian majorants 94-101, triple majorant 102-106, square expansion 108-114, square/nonsquare split 115-127 |
| Integrated tail estimate | `sum_thetaTailIntegral_le`, `ZeroFreeTwist.lean:129-140` |
| Exact zero-density statement | `zero_density_quadTwist`, `ZeroFreeTwist.lean:142-149` |
| Primitive reduction, parity, constants | `ZeroFreeTwist.lean:150-154`; primitive-induction source `ZeroSymmetry.lean:19-23` |
| Large-$x$ threshold and $T^2=Mx$ | `ZeroFreeTwist.lean:155-158` |
| Sum comparison and final exponent | `ZeroFreeTwist.lean:159-164` |
| Bad-prime argument and zero descent | `ZeroFreeTwist.lean:165-173`; nonvanishing source `PolarLandau.lean:55-56` |
| Reciprocity | `ZeroFreeTwist.lean:174-180` |
| Primitivity of the twist | `ZeroFreeTwist.lean:181-187` |
| `quadTwist`, `entireL` definitions | `QuadField.lean:24-31`; evaluation/nonprincipality `PolarLandau.lean:18-29` |

The saved accepted Lean 4.33.1 snapshot
`.scratch/rh-grh-readable/selected-proofs/c90c58ac-80d4-564b-8707-3a3b84be87d4.solution.lean`
contains the same three-lines, mean-square, integrated-tail, zero-density, and final-good-prime declarations (its stored JSON field `content` is 25,204 bytes). I read that snapshot for statement comparison. I did **not** replay it or the compact Lean 4.35.0 project in this run.

## 5. Literature status, checks, and remaining gaps

### Literature status

The locally saved Jutila paper is `work/phase2/w4/sources/jutila.pdf` (five page images, SHA-256 `a2bb1b4b57ad60f569f0ae55a6c92c5abfb5c2e235df4654c67a7c798f0fb4c3`). The saved citation audit identifies Theorem 2 on page 193 as a bound for a sum over real primitive Kronecker characters, with a different exponent and family from `zero_density_quadTwist`. That comparison is consistent with what the Lean proof actually does: the source constructs its own fixed-base-character, Gaussian-smoothed argument. **No application of Jutila Theorem 2 is needed in the derivation above.** I did not independently re-read the scanned theorem pages in this pass, so I make no new page-level claim beyond the saved audit.

The standard analytic inputs that remain named inputs in this exposition are precisely identified in §4: Hadamard three lines, the Gaussian theta functional equation/Mellin identities, and Pólya–Vinogradov. Their source statements and local proof locations were checked. They are not replaced by an unverified literature citation.

### Checks performed here

- Checked the pinned compact commit and read the exact declarations and line ranges above.
- Reconstructed the exceptional-pair parameterization and all exponent calculations, rather than treating the `grw`/`nlinarith` calls as explanations.
- Ran `python3 scale_checks.py`; the output is saved in `scale-checks.txt`. It checks symbolically that $\lambda=6\eta$ at $r=1/2+9\eta$, that the nonsquare pair exponent is $-1-\eta/2$, that each triple variable has exponent $-1-2\eta$, that the tail integrand is $t^{-1-\eta}$, and that the final powers are $T^{2-\eta}$ and $x^{1-\eta/2}$. These are algebra checks, not a kernel replay or numerical zero-density evidence.
- Ran `lean Check.lean` successfully against the active Lean 4.33.1 environment. It checks the shapes of `Summable.mul_norm`, `HasSum.tsum_fiberwise`, `Real.log_le_rpow_div`, `Real.log_le_self`, and the active `LFunction_changeLevel` formula. This is a statement check only, not evidence of compact compilation.

### Remaining gap

There is no remaining mathematical gap in the **specific blocker** `zero_density_quadTwist`: the three-lines argument, both mean-square cases, the tail integration, primitive/conductor preparation, reciprocity signs, and final scale chain are expanded above. A direct Jutila theorem/page match is not a residual requirement, because the proof does not cite that theorem as an input.

The following broader verification limits remain and must not be confused with a gap in this prose derivation:

1. I did not compile the pinned compact Lean 4.35.0 development or replay its accepted 4.33.1 snapshot.
2. Jutila's scanned proof was not re-verified; no direct applicability is claimed.
3. This report covers the zero-density blocker. It does not independently re-audit every theorem in the imported Mellin/Pólya–Vinogradov libraries or the rest of the RH/GRH project.

## 6. Recommendation

**Recommend `CHECKED` for `ch1-quad-twist`, with the scope expressly including `zero_density_quadTwist` and its two local analytic inputs.**

The previous blocker was the absence of a human derivation of lines 25-188, not an identified mathematical error. Sections 3.1-3.5 supply that derivation and preserve the exact hypotheses, quantifier order, normalizations, reciprocity conditions, and scales. The recommendation does not assert a new kernel check, a new proof of RH/GRH, or a direct Jutila citation match. No smaller residual remains at the granularity of the Phase 4 blocker.
