# Phase 4 report: `spine-data`

## 1. Chosen label and exact blocker

**Label:** `spine-data` (`exists_data`).

**Blocker analyzed:** the constructor obligations in
`src/New/Data/DataExist.lean:90-108` of the pinned compact source, together with
the preparatory scale estimates on which they depend (lines 52-89). In
particular, this report expands:

* the rank intervals and $s\le 32\log X$;
* the five `Data.scale` inequalities;
* the modulus and interval conditions for both uses of the prime-window theorem;
* the order condition for the Behrend construction;
* the exact logarithm normalizations in the conclusion; and
* the final $\operatorname{towerDeg}(s)/\log b$ cardinality estimate.

The commit was checked locally as
`72fead102f663d5c7a407964a13dc0cf9d977207`. This is source/exposition analysis,
not a new proof of RH or GRH and not a replay of the compact Lean 4.35.0
project.

## 2. Corrected plain statement and notation

### 2.1 The actual compact statement

For a parameter record $P$, the source assumes
`e0 : 0 < ε / 6` and `e1 : ε < 1 / 100`, equivalently
$0<\varepsilon<1/100$. It proves, for **real** $X$ tending to infinity,
$$
\forall^{\mathrm{ev}}X,\quad \exists D:\mathrm{Data}\ P,
$$
such that
$$
D.x=X,\qquad \log D.x_1=X^{\varepsilon/6},\qquad
(10^6\log X)^2\le \log D.x_1,
$$
$$
\log\log D.b=\varepsilon\log X,\qquad
\frac{\operatorname{towerDeg}(D.s)}{\log D.b}\le \#D.thick.
$$
Here the last line has the customary coercions from naturals to reals. There is
a fixed choice of the dimensional parameter $n$ before the eventual quantifier;
there is no claimed explicit numerical threshold for $X$, because the analytic
prime-window input also supplies only an eventual threshold.

The compact `Data P` does **not** store integer scales $X,X_1,b$. It stores real
logarithms `logX`, `logX₁`, `logB`, and defines
$$
D.x=e^{D.logX},\qquad D.x_1=e^{D.logX_1},\qquad D.b=e^{D.logB}
$$
(`AdmissibleData.lean:22-25,51-58`). This matters for a literal reading of the
proof and distinguishes it from the different data model in the less compressed
source tree.

Put, at a fixed sufficiently large $X$,
$$
y=\log X,\qquad a=\varepsilon/6,\qquad W=e^{ay}=X^a.
$$
The construction below sets
$$
D.logX=y,\qquad D.logX_1=W,\qquad D.logB=W^6.
$$
Consequently $D.x_1=e^W$, $D.b=e^{W^6}$, $\log D.b=W^6$, and
$\log\log D.b=6ay=\varepsilon y$.

For the remaining notation, write
$$
Q=N_0d,\qquad h=\operatorname{classNumber}(K),\qquad
A=3^{\lfloor\log_3s\rfloor+5},
$$
where `Nat.log 3 s` is the natural logarithm, so
$$
\operatorname{towerDeg}(s)=A2^s,\qquad N_1(s)=N_0\operatorname{towerDeg}(s),
\qquad M_\omega(s)=Q^{s+6}
$$
(`Different.lean:41-44,68`). Also put $H=2^k$ once $k$ has been chosen. Powers
with a real exponent are real `rpow`; all other displayed powers below are
ordinary natural or real powers as indicated by their bases.

Two small corrections to the earlier prose are important:

* `exists_nat_pow_near` is a bracketing lemma, not a theorem asserting a
  uniquely "nearest" power: for $z\ge1$ and $q>1$ it returns
  $q^o\le z<q^{o+1}$.
* In the compact proof, $P.c$ is the fixed real constant defined in
  `AdmissibleData.lean:15-17`. In the accepted 4.33.1 port, `Data P κ` instead
  takes an explicit $\kappa$ and the hypothesis
  $64,N_0,d,\varphi(N_0)\le\kappa$. These statements are parallel, not textually
  identical.

### 2.2 Quantifier order of the analytic input used below

For completeness, the exact statement of
`exists_prime_modEq_one_log_mem` (`AuxiliaryPrimes.lean:69-71`) is
$$
\forall^{\mathrm{ev}}W,\ \forall k>1,\ M^k\le W^B\longrightarrow
\forall U\in[W,W^B],\ \exists p\ \text{prime},
$$
with
$$
p\equiv1\pmod{M^k},\qquad \log p\in[U,U+W].
$$
The modulus $M$ is positive and divisible by $4$. Thus one eventual statement
supports all the windows at a fixed large $W$; no further asymptotic quantifier
is hidden inside the constructor.

## 3. Step-by-step derivation

### 3.1 Fix $n$ and list the eventual numerical hypotheses

At `DataExist.lean:52`, choose a natural $n$ with
$$
n>\max\{99Q/a,6\}.
$$
Hence
\[
 n\ge7,\qquad 99Q<na. \tag{N}
\]
This is fixed independently of $X$.

For a natural $k$, `tendsto_exp_mul_div_rpow_atTop k a e0` says
$e^{ay}/y^k\to\infty$. Therefore, for every fixed $C$, eventually
$Cy^k\le e^{ay}=W$ (lines 53-60). The rewrite through `map_exp_atTop` replaces
$X$ by $e^y$. After the indicated simplifications, the hypotheses used at the
constructor are exactly:
$$
\begin{aligned}
10^{12}y^2&\le W &&(h3),\\
(8019N_0+2)10368^n\,y^{n+1}&\le W &&(hL),\\
y&\ge2 &&(\text{also }y\ge1,\ y>0),\\
2h+10^6&\le W &&(h5),\\
10^{12}P.c&\le ay &&(hf),\\
8019\,2^n\,n\,y&\le W &&(hC).
\end{aligned}
\tag{E}
$$
For example, $hC$ comes from exponent $k=1$, while $h3$ comes from $k=2$. The
bound $hf$ is obtained by taking logarithms of
$e^{10^{12}P.c}\le W=e^{ay}$. Since $W\ge10^6$ by $h5$,
$$
W>1,\qquad W^i\le W^j\quad(i\le j). \tag{W}
$$
The source names this monotonicity fact `Y` at line 69. Also
$a>0$ and $a<1/600$.

Composing the prime-window statement with its window exponent parameter $B$
set to $n$ and with $W=e^{ay}$ gives,
eventually, a theorem `hg` for this same $W$ (lines 56 and 73-74). Its two uses
are expanded below.

### 3.2 The ranks $m,r$, their intervals, and the bound on $s$

At lines 61-62, apply `exists_nat_pow_near` twice. It returns $o,e$ such that
$$
2^o\le e^{y/2}<2^{o+1},\qquad
3^e\le e^{5y}<3^{e+1}.
$$
Define
$$
m=2^{o+1},\qquad r=3^{e+1},\qquad s=22(o+1).
$$
Then immediately
$$
e^{y/2}\le m\le2e^{y/2},\qquad e^{5y}\le r\le3e^{5y}.
$$
For instance, $m=2\cdot2^o\le2e^{y/2}$ proves the upper $m$ bound. These are
exactly `m_mem` and `r_mem`, discharged at line 101. The power fields
`m_pow` and `r_pow` are the definitions of $m,r,s$; in particular
$2^s=m^{22}$.

To derive `s_le`, take logarithms in $2^o\le e^{y/2}$:
$$
o\log2\le y/2.
$$
The source uses `log_two_gt_d9`; the weaker explicit consequence $\log2>2/3$
suffices. Hence $o\le3y/4$. Since $y\ge2$ gives $22\le11y$,
$$
s=22(o+1)\le22\left(\frac34y+1\right)
 \le\frac{33}{2}y+11y=\frac{55}{2}y\le32y,
$$
which is the assertion `s8` at lines 63-64.

I also need $W\le2^s$. Since $a<1/600<1/2$ and $y>0$,
$$
W=e^{ay}<e^{y/2}<m\le m^{22}=2^s;
$$
the middle inequality $m\le m^{22}$ uses $m\ge2$. This is precisely the
side condition needed to apply the next power-near construction.

### 3.3 The Behrend side length, modulus bound, and $H<W$

At lines 65-68, apply `exists_nat_pow_near` to $2^s/W\ge1$ with base $2^n>1$.
After the source's field simplification, the resulting $k$ and $H=2^k$ satisfy
$$
H^n\le\frac{2^s}{W},\qquad
\frac{2^s}{W}<2^nH^n,
$$
or, equivalently,
$$
H^nW\le2^s<W2^nH^n. \tag{K}
$$
These are `k1` and `k2` (lines 66-67,74).

Next, `s6` (lines 70-71) is the real inequality
$$
Q^{2(s+6)}\le W^n. \tag{M}
$$
To see it without tactic notation, take logarithms. Using
$\log Q\le Q$ (for $Q>0$), $s\le32y$, and $y\ge2$, we get
$$
2(s+6)\le64y+12\le70y<99y,
$$
and therefore
$$
\log(Q^{2(s+6)})=2(s+6)\log Q
 \le2(s+6)Q<99Qy<nay=n\log W,
$$
where (N) supplied $99Q<na$. Applying
`Real.pow_le_of_le_log` proves (M). The parameters satisfy $Q>2$, so also
$2^s\le Q^{2(s+6)}$; together with (M), this yields `s5`:
$$
2^s\le W^n. \tag{S}
$$
Finally, (K), $W>1$, and (S) give
$$
H^n\le\frac{2^s}{W}<2^s\le W^n.
$$
Taking nonnegative $n$-th roots yields $H<W$. Only $H\le W$ is needed later,
but the strict form at line 107 is justified as well.

### 3.4 Instantiate the prime-window theorem: the two principal-level primes

Since $M_\omega(s)^2=Q^{2(s+6)}$, (M) is exactly the modulus hypothesis for the
prime-window input with modulus exponent $2(s+6)>1$. Thus, for every
$U\in[W,W^n]$, there is a prime $p$ with
$$
p\equiv1\pmod{M_\omega(s)^2},\qquad \log p\in[U,U+W]. \tag{PW}
$$
This is the normalized content of `hg`; the other saved hypothesis is
$$
W^2\le W^6. \tag{w2}
$$

For $i\in\operatorname{Fin}(h+1)$, choose the disjoint starts
$$
U_i=10W^6+2iW.
$$
The source's preliminary inequality at lines 75-77 is
$$
2(i+1)W\le W^2.
$$
Indeed $i\le h$, and $h5$ gives
$$
2(i+1)\le2h+2\le2h+10^6\le W.
$$
Consequently
$$
U_i+W\le10W^6+2(i+1)W\le11W^6\le W^7\le W^n,
$$
using (w2), $W\ge11$, and $n\ge7$. Also $U_i\ge W$. Hence (PW) applies to every
$U_i$ and yields $p_i$. The congruence modulus immediately gives
`dvd_g_sub_one`; it also gives $p_i\equiv1\pmod{N_1(s)d}$, because
$N_1(s)d\mid M_\omega(s)\mid M_\omega(s)^2$.

The logarithm bounds imply the required size interval. Since
$0\le 2iW$ and $2(i+1)W\le W^2\le W^6$,
$$
10W^6\le U_i\le\log p_i\le U_i+W\le11W^6. \tag{G}
$$
Exponentiating proves
$e^{10W^6}\le p_i\le e^{11W^6}$, exactly `g_mem` with
$\log D.b=W^6$.

If $i<j$, then $j\ge i+1$, so
$$
\log p_i\le10W^6+(2i+1)W
 <10W^6+2(i+1)W\le U_j\le\log p_j.
$$
Thus $p_i<p_j$; in particular all the $p_i$ are distinct. This proves
`g_injective` for the two primes ultimately selected.

For each $i$, the congruence modulo $N_1(s)d$ makes the quadratic character
$\chi_K(p_i)$ equal to $1$. The local splitting alternative therefore cannot be
inert: it supplies finite places $I_i,J_i$ of norms $p_i$ with
$(p_i)=I_iJ_i$ (lines 79-82). Among these $h+1$ pairs,
`exists_mul_principal` selects $i\ne j$ such that $I_iJ_j$ is principal
(lines 41-45 and 83). A generator $\alpha$ satisfies, by multiplicativity of
absolute ideal norm,
$$
\alpha\bar\alpha=N(I_iJ_j)=p_ip_j,
$$
which is the `norm_piG` field. The distinctness argument above supplies the two
distinct primes $p_i,p_j$. This is the arithmetic content behind the concise
constructor simplification at lines 92-99; the separate class-group entry
already gives the pigeonhole proof itself.

### 3.5 The second prime-window use (`exists_prime_window`)

The `Data` field asks: for every
$$
U\in[100\log D.b,2^s]=[100W^6,2^s],
$$
find a prime congruent to $1$ modulo $M_\omega(s)^2$ whose logarithm lies in
$[U,U+\sqrt{W^6}]$. Since $W^6\ge W$ and $2^s\le W^n$ by (S), such a $U$ belongs
to $[W,W^n]$. Apply (PW). It only remains to enlarge the upper window endpoint:
$$
W^2\le W^6,\quad W\ge0\quad\Longrightarrow\quad W\le\sqrt{W^6}.
$$
Hence $U+W\le U+\sqrt{W^6}$. This is precisely the argument at lines 102-103;
no square-root identity stronger than this monotonicity statement is needed.

### 3.6 The order condition and the Behrend set

Let
$$
\mathcal M=N_0A,\qquad L=324s.
$$
The generator used at lines 84-91 is the place attached to $\mathcal M+1$, and
the Behrend side length is $H=2^k$. First note the elementary estimate
$$
A=3^5\,3^{\lfloor\log_3s\rfloor}\le243(s+1).
$$
Combining this with $s\le32y$ and $y\ge1$ gives the source's constant:
$$
A\le243(32y+1)=7776y+243\le8019y. \tag{A}
$$
Similarly,
$$
L=324s\le324\cdot32y=10368y.
$$

The order input is `two_pow_le_of_pow_eq_one`
(`QuadFieldSplitting.lean:86-88`): if $q\in\mathbb Z$, $|q|>1$, and
$q^o=1$ in $\mathbb Z/2^{s+1}\mathbb Z$, then
$2^s\le(|q|+1)o$. Here $q=\mathcal M+1$, so $|q|+1=\mathcal M+2$.
The defining property of `orderOf` and
`Parameters.placeClass_placeOfInt` supply the modular power equality.
Thus it is enough to prove
$$
(\mathcal M+2)(LH)^n\le2^s. \tag{B}
$$
From (A) and $y\ge1$,
$$
\mathcal M+2\le8019N_0y+2\le(8019N_0+2)y.
$$
Multiplying by $L^n$ and using the second part of (E) gives
$$
(\mathcal M+2)L^n
 \le(8019N_0+2)10368^n\,y^{n+1}\le W.
$$
Multiplication by $H^n$ and the first half of (K) now prove (B):
$$
(\mathcal M+2)(LH)^n=(\mathcal M+2)L^nH^n\le WH^n\le2^s.
$$
After cancelling the positive factor $\mathcal M+2$, the order lemma gives
$(LH)^n\le\operatorname{ord}(\varphi g)$, exactly the hypothesis of
`exists_three_term_free` at lines 86-91. Also $L>0$, since
$s=22(o+1)>0$.

That lemma returns a finite $T$ with the required three-term relation and
$$
\frac{H^n}{nH^2}\le\#T \tag{T}
$$
as real numbers. Its elements have the form $(-1)(\mathcal M+1)^e$ after being
read through `placeOfInt`. Reducing modulo a divisor of $\mathcal M$ therefore
gives class $-1$, proving `thick_eq_neg_one_mod`; this is the witness-level
content at lines 93-94, not a vacuous quantification over an unspecified set.

### 3.7 The five `Data.scale` inequalities and the four outer identities

Substitute $D.logX=y$, $D.logX_1=W$, $D.logB=W^6$. The scale fields at
`AdmissibleData.lean:29-30` follow one by one:

1. **The fixed parameter constant.** Since $\log W=ay$ and $ay\ge0$, (E) gives
   $$
   10^{12}P.c\le ay\le6ay=\log(W^6)=\log\log D.b.
   $$
2. **The comparison with $\log X$.** Since $6a=\varepsilon$,
   $100\varepsilon<1$, and $y\ge0$,
   $$
   100\log\log D.b=100(6ay)=100\varepsilon y\le y=\log X.
   $$
3. **From $y$ to $W$.** From $h3$ and $y\ge2$,
   $$
   10^6y\le10^{12}y^2\le W=D.logX_1.
   $$
4. **From $W$ to $W^6$.** Since $W\ge10^6$ and $W\ge1$,
   $$
   10^6W\le W\cdot W\le W^6=D.logB
   $$
   (indeed $10^6\le W\le W^5$).
5. **The iterated logarithm.** Because $\log D.x_1=W$,
   $$
   6\log\log D.x_1=6\log W=6ay=\log(W^6)=\log\log D.b,
   $$
   so the required inequality is actually an equality.

The outer requested identities/inequalities are equally direct:

* $D.x=e^y=X$;
* $\log D.x_1=W=X^{\varepsilon/6}$ by $X=e^y$ and the `rpow` law;
* $(10^6\log X)^2=10^{12}y^2\le W=\log D.x_1$, exactly $h3$;
* $\log\log D.b=6ay=\varepsilon y=\varepsilon\log X$.

The rank bounds and all the prime fields were proved above. Lines 92-104 are
therefore an explicit witness, not an assertion that `grind` has chosen data
abstractly.

### 3.8 The final thick-place density estimate

All terms below are read in $\mathbb R$. From (K),
$$
\operatorname{towerDeg}(s)=A2^s\le AW2^nH^n. \tag{D0}
$$
By (A) and $hC$,
$$
An2^n\le8019y\,n2^n\le W. \tag{D1}
$$
Also $H^2\le W^2$ and, by (W), $W^4\le W^6$ (the source's
`Y 3 5`, multiplied by $W$). Define
$$
q=\frac{H^n}{nH^2}.
$$
We have $n>0$ and $H>0$, so the field identity
$$
AW2^nH^n=q\,(An2^nWH^2) \tag{D2}
$$
is justified by explicitly cancelling the nonzero $nH^2$. Now use (T), (D1),
and $H^2\le W^2$, with every factor nonnegative:
$$
\begin{aligned}
\operatorname{towerDeg}(s)
&\le q\,(An2^nWH^2)\\
&\le(\#T)(W\cdot W\cdot W^2)\\
&=(\#T)W^4\\
&\le(\#T)W^6.
\end{aligned}
\tag{D3}
$$
The first inequality is (D0) followed by (D2). The second simultaneously uses
$q\le\#T$, $An2^n\le W$, and $H^2\le W^2$. Since
$\log D.b=W^6>0$, dividing (D3) by $W^6$ gives
$$
\frac{\operatorname{towerDeg}(s)}{\log D.b}\le\#T,
$$
which is the final conclusion at lines 105-108. Since `towerDeg` and $W^6$ are
positive, (D3) also forces this particular $T$ to be nonempty.

## 4. Exact source map

Paths under the compact source are relative to
`.scratch/grh-lean/grh-compact/`.

| Mathematical step | Exact declaration and source range |
|---|---|
| Stored logarithms and all constructor fields | `Data`, `src/New/Data/AdmissibleData.lean:22-45`; scale definitions at lines 51-58 |
| Fixed compact constant | `Parameters.c`, `src/New/Data/AdmissibleData.lean:15-17` |
| $N_1$, `towerDeg`, $M_\omega$ | `src/New/Data/Different.lean:39-44,67-72` |
| Reduction of a named place and the power-of-two divisor | `Parameters.placeClass_placeOfInt`, `Parameters.two_pow_dvd_N₁`, `src/New/Data/Different.lean:192-202` |
| Power-bracketing input | `exists_nat_pow_near`; used at `src/New/Data/DataExist.lean:61-62,66-67` (Mathlib's statement is $y^o\le z<y^{o+1}$) |
| Eventual exponential dominance | `tendsto_exp_mul_div_rpow_atTop`; instantiated at `DataExist.lean:52-60` |
| Ranks and $s\le32y$ | `exists_data`, `DataExist.lean:61-64`; fields packaged at lines 92,101 |
| $W,H$, $H^nW\le2^s<W2^nH^n$ | `DataExist.lean:65-69,74` |
| Modulus $Q^{2(s+6)}\le W^n$ and $2^s\le W^n$ | `s6`, `s5`, `DataExist.lean:70-72` |
| Exact prime-window input | `exists_prime_modEq_one_log_mem`, `src/Lib/Analytic/Primes/AuxiliaryPrimes.lean:65-71`; its subsequent source proof is lines 72-119 |
| Specialization to modulus $M_\omega^2$ | `DataExist.lean:73-74`, using `s6`; $W^2\le W^6$ is `w2` at line 73 |
| $h+1$ separated prime windows, splitting, principal product | `DataExist.lean:75-83,92-99`; norm and interval obligations at lines 95-99 |
| Class-group pigeonhole | `exists_mul_principal`, `DataExist.lean:38-45`; application at line 83 |
| General $U$ prime-window field | `Data.exists_prime_window`, `AdmissibleData.lean:44-45`; proof at `DataExist.lean:102-103` |
| Order lower bound $2^s\le(|q|+1)o$ | `two_pow_le_of_pow_eq_one`, `src/Lib/General/NumberTheory/QuadFieldSplitting.lean:86-88` |
| Behrend room and order condition | `DataExist.lean:84-91`; the arithmetic uses `k1`, `hL`, `s8`, and $y\ge1$ |
| Thick-set statement | `exists_three_term_free`, `DataExist.lean:16-36`; application at lines 86-91 and packaging at lines 92-99 |
| Five scale inequalities and rank intervals | `DataExist.lean:100-101` |
| Outer logarithm normalizations | `exists_data` statement at lines 47-51; construction and simplification at lines 92-104 |
| Final density | `DataExist.lean:105-108`, using `t2`, `towerDeg`, `k2`, `s8`, `hC`, `Y 3 5`, and $W^6=\log D.b$ |

I also checked the less compressed local file
`.scratch/grh-lean/grh/src/New/Reduction/Data/Existence.lean`. Its independent,
named `Parameters.exists_isSparse` at lines 244-270 displays the same
$H$-power-near and five-factor density calculation used in Section 3.8. Its
surrounding data model is different, so it is corroborating source analysis,
not a substitute for the compact derivation above.

The saved accepted 4.33.1 file
`.scratch/rh-grh-readable/selected-proofs/f5346a24-7ff5-5fad-9fb2-b6877bb2067f.solution.lean`
is JSON with a `content` field. After decoding that field, its
`exists_data_oai` is at decoded lines 996-1056. I compared it with the compact
proof: the scale, window, Behrend, and density steps are the same, but it uses
`Data P κ`, takes the explicit lower-bound hypothesis on $\kappa$, and inserts
that hypothesis in the constructor (decoded line 1046). It should not be cited
as though compact `Data P` itself had a $\kappa$ parameter.

### Local symbolic/Lean check

`arithmetic_checks.lean` in this member directory checks, using the active Lean
4.33.1/Mathlib environment:

* $A\le243(s+1)$ and $s\le32y$ imply $A\le8019y$;
* $2(s+6)\le99y$ when $y\ge2$;
* the $\mathcal M+2$ and $324s$ constant comparisons;
* the full density field identity and chain (D0)-(D3); and
* $\log(W^6)=6\log W$ and $\log W=ay$.

Command run: `lean arithmetic_checks.lean`. Exit status: **0**, with no output
after cleanup. This is a check of the displayed elementary mathematics, not a
kernel replay of `exists_data`.

## 5. Remaining gaps and external inputs

There is **no remaining arithmetic gap in the recorded lines 90-108 blocker**.
The following limitations remain explicit and should not be erased by a status
change:

1. **Analytic input, not here re-derived.** I verified the statement and every
   hypothesis normalization of `exists_prime_modEq_one_log_mem`, but did not
   expand its analytic proof at `AuxiliaryPrimes.lean:72-119`. The source cites
   Montgomery--Vaughan Corollary 11.19. The locally saved audit does not supply
   a checked theorem statement/page match for that attribution, so I make no
   such literature-identification claim. The input used here is the exact local
   Lean declaration in Section 2.2.
2. **Behrend literature caveat.** The application above is to the fully
   quantified local `exists_three_term_free`, not directly to Shapira's
   asymptotic theorem. The saved citation audit says those formulations differ;
   this report does not invent a theorem/page equivalence. The local sphere proof
   is the separately mapped `ch1-behrend` exposition entry.
3. **No compact build replay.** The pinned source requests Lean 4.35.0, whereas
   the standalone checks used Lean 4.33.1. The accepted 4.33.1 source was read as
   corroboration, not treated as a compact build.
4. **Version/data-model caveat.** The less compressed source and the accepted
   $\kappa$-port must not be silently substituted for compact `Data P`.

None of these is an unresolved step in the elementary constructor blocker; they
are provenance, literature, and verification-scope limitations.

## 6. Recommendation

**Recommend `CHECKED` for `spine-data`'s recorded Phase 4 exposition blocker.**
The corrected statement, quantifier order, all rank/prime/scale inequalities,
the Behrend order condition, both prime-window applications, the logarithm
normalizations, and the final $\operatorname{towerDeg}/\log b$ chain are now
derived explicitly and mapped to source lines. The recommendation relies on the
clearly stated local analytic and Behrend declarations as inputs; it does **not**
claim independent verification of their literature attributions, a compact Lean
4.35.0 replay, or a new proof of RH/GRH.
