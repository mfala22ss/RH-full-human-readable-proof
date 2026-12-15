# Phase 4 report: `ch2-energy`

## 1. Chosen label and exact blocker

**Label:** `ch2-energy` (`Filling.energy_fixingSet_le`).

**Source checked:** the clean checkout `.scratch/grh-lean/grh-compact` at commit
`72fead102f663d5c7a407964a13dc0cf9d977207`, principally

- `src/New/Filling/CrudeEnergy.lean:180-191`, the reduction
  `energy_le_of_linkEnergy_le`;
- `src/New/Filling/Moments.lean:105-182`, the complete proof of
  `energy_fixingSet_le`, not merely lines 105-130.

I also compared the saved accepted source
`.scratch/rh-grh-readable/selected-proofs/90c783f1-c538-572d-889d-0a1667fd22b1.solution.lean`.
After decoding its JSON `content`, its `energy_fixingSet_le_oai` at decoded lines
801-878 has the same statement (apart from the `_oai` name) and the same argument
as compact lines 105-182. This was a source comparison, not a new compact build.

The blocker has two different parts. The first is the energy splitting and the
exact numerical accounting. The second is the analytic link-pair estimate,
including the finite-packet limit and sieve normalization. The saved guide's
statement that the factor involving `#Sg` comes from an induction over chosen
places is inaccurate: there is no such induction in this proof. Nor does
`1-b^{-4}` appear directly as a saving on each individual pair; it appears only
after the final aggregate coefficient comparison.

**Outcome.** I resolve below the complete `CrudeEnergy.lean:180-191` assembly,
the scale hypotheses and final coefficient comparison in `Moments.lean:108-120`,
and the support/determinant argument at lines 121-130. The remaining exposition
obstruction is the coset-limit/sieve composition and normalization at lines
131-182, made explicit in section 5. Consequently the recommendation remains
**INFERRED**.

## 2. Corrected plain statements and notation

Throughout, let `S` be admissible filling data over a CM field `E`; the main theorem also assumes `WeilData E`, while the intermediate energy lemmas use the source's `StablyUnram E` and local cut-side instance. Write

- $b=S.b>0$, $k=\mathfrak s.k$, $f=\operatorname{numInfPlaces}(E)$;
- $\nu=S.\mathrm{unipCovolume}>0$;
- $\mathfrak d=S.\mathrm{mainEnergy}
  =S.\mathrm{columnDim}^2/(S.\mathrm{besselDegree}\,\operatorname{mass}(E,\mathfrak s.r))$;
- $\mathfrak d_1=S.\mathrm{besselEnergy}
  =|\operatorname{reducedImage}(\mathrm{besselS})|\,S.\mathrm{columnDim}$;
- $\tau=S.\mathrm{tailScale}=b^{kf/4}$, so
  $\tau^4=b^{kf}$ (`NearTerms.lean:285-286`).

For a family $A(c,s,c')$ in a normed group, `SchurTest.lean:17-25` defines

$$
\mathcal E_\Omega(A)=\sum_{c,c'}\sum_{s\in\Omega}
  \frac{\lVert A(c,s,c')\rVert^2}{\nu^2},
$$

and, for the cut Bessel side,

$$
\operatorname{linkEnergy}(T,\Omega,R)
 =\sum_{c,c'}\sum_{s\in\Omega}\sum_{\Lambda\in R}
 \bigl\lVert A^{\mathrm{cut}}_{T\cap\operatorname{link}^{-1}\{\Lambda\}}
 (c,s,c')\bigr\rVert_e^2.
$$

The outer sums over $c,c'$ are finite; the inner sums are `tsum`s. This is a
weighted second-moment sum, not an assertion about an additional $L^2$-norm.

### 2.1 The intermediate link-energy statement

Lemma `energy_le_of_linkEnergy_le` has the following quantifier structure. Let
$T$ be stable, $C,w\in\mathbb R$ with $C,w\ge0$, $X\ne0$, and suppose

1. $\mathfrak d_1\le C$ and every $s\in\Omega$ satisfies
   `FixesNormAtLeast s X`;
2. if there are $\gamma\in T$, classes $c,c'$, and $s\in\Omega$ such that
   $\gamma$ lies over $(c,s,c')$ and is in normal form $0$, then
   $\tau^{20}\mathfrak d_1\le C$;
3. if $R$ omits a link, then
   $\tau^{12}X^{-k}\mathfrak d\le C$;
4. the nondegenerate link energy satisfies
   $$\operatorname{linkEnergy}(T\cap\{\gamma\mid
   \operatorname{termDisc}(\gamma)\ne0\},\Omega,R)
   \le\operatorname{ENNReal.ofReal}(w\nu^2).$$

Then the **full** amplitude energy satisfies

$$
\mathcal E_\Omega(A^{\mathrm{full}}_T)
 \le (1+b^{-4})^2w+b^{-12}C.
$$

`FixesNormAtLeast s X` means that some finite set of chosen/conjugate places has
product of prime norms at least $X$ and $s$ fixes a nonzero frame-line vector at
each of them (`CrudeBoundDefs.lean:31-34`).

### 2.2 The main statement

Let $Sg$ be a finite subset of `S.chosenPlaces 0`. For each $w$, $D(w)$ consists
of a Boolean (selecting the component or its inverse adjoint) and a nonzero
residue-field vector defining the required frame line. Put

$$
 m=\#Sg,\qquad y=(b^{6k})^{-m}=b^{-6km},\qquad
 \Omega=\operatorname{fixingSet}(Sg,D).
$$

Membership in $\Omega$ has two conjuncts (`CrudeBoundDefs.lean:36-39`): $s$
fixes the prescribed vector at every $w\in Sg$; and either $Sg$ consists of all
chosen places above $q_0$, or there is a chosen $w$ at which **every** leading
minor of $Z(s_w)$ is nonzero. The theorem is

$$
\boxed{\quad
 \mathcal E_\Omega(A^{\mathrm{full}}_{\mathrm{univ}})
 \le (1-b^{-4})(1+9b^{-4})\,\mathfrak d\,y.\quad}
$$

In particular, $y$ is introduced directly in the scale bookkeeping. The proof
does not multiply a saving independently from place to place by induction.

## 3. Step-by-step derivation

### 3.1 The two weighted-energy splits (`CrudeEnergy.lean:180-189`)

For every $\varepsilon>0$, `energy_add_le` (`SchurTest.lean:34-38`) follows from
the pointwise inequality

$$
\begin{aligned}
\|a+b\|^2
&\le(\|a\|+\|b\|)^2\\
&=\|a\|^2+2\|a\|\,\|b\|+\|b\|^2\\
&\le(1+\varepsilon)\|a\|^2+(1+\varepsilon^{-1})\|b\|^2.
\end{aligned}
$$

The last step is $2uv\le\varepsilon u^2+\varepsilon^{-1}v^2$. Division by
$\nu^2$ and summation preserve the inequality. In the source both applications
use $\varepsilon=b^4>0$.

Write $q=b^{-4}$. First decompose the full amplitude as its full-minus-cut part
plus its cut part. By `energy_sub_cut_le` (`SchurTest.lean:40-58`) and
$\mathfrak d_1\le C$,

$$
\mathcal E_\Omega(A^{\mathrm{full}}_T-A^{\mathrm{cut}}_T)
\le b^{-30}\mathfrak d_1\le b^{-30}C.
$$

Next split the cut terms into $D_0=\{\operatorname{termDisc}=0\}$ and
$D_1=\{\operatorname{termDisc}\ne0\}$ using `amplitudeSum_split`
(`SchurTest.lean:30-32`). Thus, if $E_0,E_1$ denote the two cut energies,

$$
\mathcal E_\Omega(A^{\mathrm{full}}_T)
\le(1+b^4)b^{-30}C+(1+q)\bigl((1+b^4)E_0+(1+q)E_1\bigr).
$$

The level inputs are:

- On $D_1$, `hasLevel_last` (`NearTerms.lean:230-231`) gives level
  $j=\mathrm{last}$. Hence `energy_le_of_level_pairs`
  (`CrudeEnergy.lean:108-160`), with exactly assumptions 1-4 above, yields
  $E_1\le w+C/(b^{30}4^{j.rev})=w+b^{-30}C$.
- On $D_0$, `CharsAgree.exists_hasLevel`
  (`CrudeEnergy.lean:67-82`) supplies a level whenever the characters agree.
  The last clause of `HasLevel` (`CrudeBoundDefs.lean:90-93`) says
  $\varrho<j\iff\operatorname{termDisc}\ne0$; since the discriminant is zero,
  that level is $<j_{last}$. `energy_le_of_level_lt`
  (`CrudeEnergy.lean:166-172`) therefore gives
  $E_0\le C/(b^{30}4^{n.rev})=b^{-30}C$ at $n=j_{last}$. Its induction also
  disposes of terms with disagreeing characters by
  `amplitudeSum_eq_zero_of_not_charsAgree`.
- $(\mathrm{last}\ \varrho).rev=0$ by `Fin.rev_last`, which explains both
  denominators $4^0=1$. Stability of the intersections and restriction of the
  normal-form hypothesis are the side conditions discharged at compact lines
  190-191; the relevant invariance is
  `frameDisc_frameGram_besselU_mul` and `isStable_hasLevel`.

Substitution therefore gives the precise aggregate estimate

$$
\mathcal E_\Omega(A^{\mathrm{full}}_T)
\le(1+q)^2w+B\,b^{-30}C,
$$

where

$$
B=(1+b^4)+(1+q)(1+b^4)+(1+q)^2.
$$

Since $q=b^{-4}$ and $b\ne0$,

$$
B=2b^4+4+3q+q^2.
$$

For $b\ge1000$, $q\le10^{-12}$, so $4+3q+q^2<5<b^4$ and $B<3b^4$.
Consequently

$$
Bb^{-30}C<3b^{-26}C\le b^{-12}C,
$$

because $3\le b^{14}$ and $C\ge0$. This proves the exact displayed conclusion
$(1+q)^2w+b^{-12}C$; no hidden positivity or summability assumption is used.

### 3.2 Scale bookkeeping in `Moments.lean:108-120`

Set $q_0=S.\mathrm{levelPrime}(0)$. The relevant source hypotheses are

$$
 m\le f,\qquad \tau^{44}\mathfrak d_1\le\mathfrak d,\qquad
 q_0\ge b^{10},
$$

from respectively `Sg.card_le_univ` plus `card_chosenPlaces`,
`IsAdmissible.besselEnergy_le`, and `Filling.le_levelPrime`
(`Setup.lean:32,38,310`). The `of_size_bounds` wrapper supplies $b\ge1000$,
$\tau\ge2$, and nonnegativity of $\mathfrak d,\mathfrak d_1$.

Apply section 3.1 with

$$
 X=q_0^m,\qquad C=y\mathfrak d,\qquad
 w=(1+q)y\mathfrak d,\qquad
 R=\{\Lambda\mid Sg\ne\mathrm{univ}\}.
$$

The hypotheses are checked as follows.

**(a) The normal-form and $\mathfrak d_1$ bounds.** Dividing
$\tau^{44}\mathfrak d_1\le\mathfrak d$ by $\tau^{24}>0$ gives

$$
\tau^{20}\mathfrak d_1\le\tau^{-24}\mathfrak d
 =(\tau^4)^{-6}\mathfrak d=b^{-6kf}\mathfrak d
 \le b^{-6km}\mathfrak d=y\mathfrak d=C.
$$

The last inequality uses $m\le f$, $b\ge1$, and $\mathfrak d\ge0$. This single
chain proves `hy`, hence implication 2 of section 2.1. Also
$\mathfrak d_1\le\tau^{20}\mathfrak d_1\le C$, because $\tau\ge2$.

**(b) The omitted-link alternative.** If $Sg\ne\mathrm{univ}$, then $R$ is all
links and the antecedent is false. If $Sg=\mathrm{univ}$, then $R=\varnothing$
and $m=f$. In that case

$$
\begin{aligned}
\frac{\tau^{12}}{X^k}\mathfrak d
&=\frac{b^{3kf}}{q_0^{kf}}\mathfrak d
 =\left(\frac{b^3}{q_0}\right)^{kf}\mathfrak d\\
&\le b^{-7kf}\mathfrak d
 \le b^{-6kf}\mathfrak d=y\mathfrak d=C.
\end{aligned}
$$

Here $q_0\ge b^{10}$ gives the first inequality and $b\ge1$ the second.
This is the actual use of the omitted-link assumption; it is not a generic tail
estimate independent of $Sg$.

**(c) Fixing the required prime norm.** Take the image of $Sg$ under

$$
 w\longmapsto ((0,w),(D w).1).
$$

It is injective, every listed prime is $q_0$, and its norm product is $q_0^m=X$.
For $s\in\Omega$, the first conjunct of `fixingSet` supplies the required fixed
nonzero vector at each place. Thus every $s\in\Omega$ satisfies
`FixesNormAtLeast s X`. Primality of $q_0$ gives $X\ne0$.

The remaining nonnegativity conditions follow from $b>0$, $y\ge0$, and
$\mathfrak d\ge0$. Apart from the link-energy inequality itself, section 3.1
now yields

$$
\mathcal E_\Omega(A^{\mathrm{full}}_{\mathrm{univ}})
\le(1+q)^2\bigl((1+q)y\mathfrak d\bigr)+b^{-12}y\mathfrak d
 =\bigl((1+q)^3+q^3\bigr)y\mathfrak d.
$$

### 3.3 The stated saving (`Moments.lean:120`)

There is an exact polynomial identity

$$
(1-q)(1+9q)-\bigl((1+q)^3+q^3\bigr)
 =q(5-12q-2q^2).
$$

For $0\le q\le1/16$ (much weaker than $q\le10^{-12}$), the last factor is
positive: $q^2\le q/16$, hence $12q+2q^2\le(193/16)q\le193/256<5$.
Since $y\mathfrak d\ge0$, this proves

$$
\bigl((1+q)^3+q^3\bigr)y\mathfrak d
\le(1-q)(1+9q)y\mathfrak d,
$$

which is exactly the boxed statement. The factor $1-b^{-4}$ is therefore an
aggregate algebraic consequence, not a separately established pairwise sieve
saving.

### 3.4 The remaining link-energy goal and pair support (`Moments.lean:121-130`)

The sole unproved input to section 3.2 is

$$
\operatorname{linkEnergy}(D_1,\Omega,R)
 \le\operatorname{ENNReal.ofReal}\bigl((1+q)y\mathfrak d\,\nu^2\bigr).
$$

Since

$$
D_1\cap\operatorname{link}^{-1}\{\Lambda\}
 =\operatorname{termsOfLink}(\Lambda)
 =\{\gamma\mid\operatorname{termDisc}(\gamma)\ne0,
 \ \operatorname{link}(\gamma)=\Lambda\},
$$

the summand is the squared extended norm of one link block
(`Setup.lean:402-404`). After combining the $s,\Lambda$ sums with
`ENNReal.tsum_prod`, `tsum_subtype_support` restricts **by equality** to the
support of this nonnegative summand. For `tsum`s in $\mathbb R_{\ge0}\cup\{\infty\}$,
`ENNReal.summable.tsum_le_of_sum_le` says that a uniform bound on every finite
partial sum implies the required `tsum` bound. This is why no separate
summability proof appears at line 122.

Fix such a finite set $F$ and a support point $j$. Its amplitude is nonzero. If
$Sg=\mathrm{univ}$, then $R=\varnothing$, so there are no such support points.
Otherwise the second disjunct in `fixingSet` gives $w$ and

$$
 z_l:\operatorname{leadingMinor}(Z(s_w),l)\ne0\qquad\text{for every }l.
$$

The required nonvanishing hypothesis of `exists_hasSum_cosetAmplitude` is proved
by transporting any alleged zero minor to $w$. More precisely, take
$\gamma\in\operatorname{termsOver}(c,s,c')$, with $k$ satisfying
$\operatorname{reduction}(k)=s$ and $k=\operatorname{termPosition}(c,c',\gamma)$.
If $D_l(\gamma)=\operatorname{leadingMinor}(\operatorname{frameProducts}(\gamma),l)=0$,
then:

1. `frameGram_termPosition` (`NearTerms.lean:262-266`) identifies the adelic
   frame Gram matrix of $k$ with the adelic matrix of `frameProducts γ`;
2. `map_splitGram_latMiddle` (`LevelBridge.lean:29-30`) makes applying
   `reduceAt w` to the Gram matrix agree with the Gram matrix of the reduction;
3. the ring homomorphism commutes with matrix multiplication, taking principal
   submatrices, and determinants (`Matrix.map_mul`, `submatrix_map`, and
   `RingHom.map_det`), exactly as used at lines 125-130.

Thus $D_l(\gamma)=0$ maps to $z_l=0$, a contradiction. This accounts for the
actual determinant calculation; the source is not merely asserting that
“incoherent pairs vanish.”

`exists_hasSum_cosetAmplitude` (`GlobalToLocal.lean:175-208`) now supplies, for
each nonzero block, $t\in E^\times$, $\sigma$, a lift $n$, and $L_p$ such that

- $\sigma\in GT_\varrho$ and its top frame product is $t$;
- $|t|_v^2>N^2$ at every infinite place, its reduction lifts $s$, and the link is
  $\operatorname{link}(w_1\sigma)$;
- $A_j=\sum_pL_{j,p}$ as a `HasSum`;
- for each $p$, finite-place coset amplitudes tend to $L_{j,p}$ as the finite
  place set tends to `atTop`.

### 3.5 Where the proof stands after the determinant step

At lines 131-139 the real finite sum of squared norms is converted with
`ENNReal.ofReal_sum_of_nonneg`, and the proof divides out the positive factor

$$
 r^2,\qquad
 r=\frac{\displaystyle
 \prod_v\left(\sqrt{c_G}\prod_{a\in\mathrm{Fin}\,n}
 \ell_{v,a}^{\,k+2a.rev}\right)}{|\mathrm{BesselCoord}|},
 \qquad \ell_{v,a}=\mathrm{frameScaleSq}(v,a).
$$

Here $n=\varrho+1$ and $c_G=\mathfrak s.openCellConst$. The numerator is
$(\sqrt{c_G})^f\mathrm{frameScaleProd}$. Positivity follows from
`openCellConst_pos`, `frameScaleSq_pos`, and nonemptiness of the Bessel-coordinate
index type. The source also writes $k=k'+1$; the impossible case $k=0$ is
excluded by `pow_chain`/the stronger `ϱ_le_k` estimates in `Setup.lean:42-50`.

There are then two limits. First, `HasSum` makes finite $p$-partial sums of
$L_{j,p}$ converge in squared norm to $\|A_j\|^2$. Second, for each fixed finite
$p$-sum, `H'` replaces each $L_{j,p}$ by a coset amplitude as the finite place
set $T$ grows. Lines 137-142 construct the finite set $T_0$ needed for uniformity
and invoke `exists_places_integralOff`. Multiplication by $r^2$ commutes with
these finite sums and limits. `le_of_tendsto_of_frequently` transfers a uniform
bound on the approximants to the limiting finite partial sum; the finite-support
criterion in section 3.4 then gives the full `tsum` bound.

This is the exact mathematical organization of lines 131-142. What remains is to
justify the uniform approximant bound and every scalar in it, rather than naming
the next two lemmas.

## 4. The two analytic inputs and the precise residual composition

For a packet grouped by a common $t$, `sum_blocks_le_topKernel`
(`FiniteSystem.lean:150-169`) has input hypotheses exactly matching the data in
section 3.4: injectivity of distinct $(c,c',\operatorname{reduction}(n),\sigma)$
labels, $\sigma\in GT_\varrho$, common top product $t$, $|t|_v^2>N^2$, membership
in the intermediate level, and integrality off $T$. Its conclusion, for all
sufficiently small compact open $L$ around $0$, has the schematic form

$$
 r^2\sum_i\Bigl\|\sum_p\operatorname{cosetAmp}_{i,p,T}\Bigr\|^2
 \le(1+b^{-6})\,\mathrm{packetConst}\,
 \Re\!\left(\sum_{p,q}R_{pq}K^L_{pq}\right),
$$

where $K^L$ includes division by $\operatorname{vol}(L)$ and `massRatio`, and
$R,\rho,r,G$ satisfy the two normalization identities at
`FiniteSystem.lean:160-169`. The source groups the support indices by $t$ before
using this fixed-$t$ lemma.

`exists_finite_sieveSystem` (`FiniteSystem.lean:229-242`) supplies the required
sieve system and, importantly, the lower-bound parameter

$$
 e=(1+b^{-6})b^{-6km}=(1+b^{-6})y.
$$

Its intermediate group also contains every lift reducing into $\Omega$. Then
`Filling.sieve` (`GlobalSieve.lean:166-179`) gives

$$
\Re\sum K^L\le
\mathscr V\left[
 \left(\prod_v\frac{1+b^{-10}}{\deg_v}\right)(1+b^{-6})y
 +\frac{1}{\mathrm{besselDegree}\,b^{6kf+10}}
\right],
$$

where $\deg_v=(S.besselSys\ v).deg$ and

$$
 \mathscr V=\prod_{a\in\mathrm{range}\,n}
 \frac{\mathrm{volÔ}(E)}{\prod_v\ell_{v,a}^2}.
$$

Consequently, after the exact identification of $R\,K^L$ with the sieve
integrand, the numerical obligation is the explicit inequality

$$
\begin{aligned}
&(1+b^{-6})\,\mathrm{packetConst}\,\mathscr V\\
&\quad{}\times\left[
 \left(\prod_v\frac{1+b^{-10}}{\deg_v}\right)(1+b^{-6})y
 +\frac{1}{\mathrm{besselDegree}\,b^{6kf+10}}\right]\\
&\qquad\le r^2(1+b^{-4})y\,\mathfrak d\,\nu^2.
 \tag{NC}
\end{aligned}
$$

The available normalization input is `IsAdmissible.packetConst_mul_mass_le`
(`Setup.lean:316-318`):

$$
\mathrm{packetConst}\le
 \frac{(1+b^{-9})\mathfrak d\,\mathrm{besselDegree}\,c_G^f}
 {\mathrm{volÔ}(E)^n}
 \left(\frac{\nu\,\mathrm{frameScaleProd}}
 {|\mathrm{BesselCoord}|}\right)^2.
$$

Lines 156-164 also use $(1+b^{-10})^f\le1+b^{-9}$ and $f\le b/1000$, via
$1+x\le e^x$ and `Real.exp_bound'`; lines 165-181 establish the two local
correlation/head-density identities needed to identify the sieve integrand.
These are the statements actually involved in (NC); broad references to
“positive kernels” or “the sieve” do not explain them.

## 5. Exact remaining gap

A complete human-readable derivation still needs the following, and no more of
the numerical assembly outside it:

1. Expand the grouping and small-$L$ passage at `Moments.lean:142-154`, proving
   that the hypotheses of `sum_blocks_le_topKernel`, including packet
   injectivity and all integrality conditions, hold for the chosen big-cell data.
2. Expand the matrix-entry calculations at lines 165-181. In particular, show
   how `normCorrelation`/`besselCorrelation` and `headDensity` transform the
   Gram matrix $R$ into exactly the local product in `Filling.sieve`, with no
   lost factor $r$, $\rho$, `massRatio`, or `frameScaleProd`.
3. Deduce (NC) from `packetConst_mul_mass_le`, the factor bound on
   $(1+b^{-10})^f$, and the scale inequalities. This includes separately
   accounting for the $\mathrm{besselDegree}^{-1}b^{-6kf-10}$ tail before the
   final cancellation by $r^2$.

Items 2 and 3 are the irreducible residual for the current report; item 1 is
partly structural but its hypothesis-by-hypothesis expansion was not completed
here. They are all within `Moments.lean:131-182`. The two-limit argument and the
finite-support reduction are already explained above, so neither should remain
as a separate vague gap.

Until this residual is filled, one may prove `energy_fixingSet_le` **conditionally
on the link-energy estimate** by sections 3.1-3.3, but may not label the whole
entry CHECKED.

## 6. Exact source map

| Compact source | Role in this report | What I verified |
|---|---|---|
| `Filling/SchurTest.lean:17-44` | `energy`, `linkEnergy`, disjoint amplitude split, weighted-energy inequality, full-minus-cut bound | Definitions and statements inspected; Young inequality re-derived |
| `Filling/Setup.lean:266-292` | $\mathfrak d,\mathfrak d_1,\tau$ and covolume conventions | Definitions inspected and used with the same normalization |
| `Filling/Setup.lean:301-318` | Admissibility, especially $\tau^{44}\mathfrak d_1\le\mathfrak d$ and `packetConst_mul_mass_le` | Exact hypotheses inspected; used explicitly |
| `Filling/CrudeBoundDefs.lean:27-39,90-93` | Fixers, `FixesNormAtLeast`, `fixingSet`, `HasLevel` | Quantifier order and nonvanishing disjunct inspected |
| `Filling/NearTerms.lean:230-231,285-293` | Top level, $\tau^4=b^{kf}$, standard size facts | Statements inspected; scale consequences re-derived |
| `Filling/CrudeEnergy.lean:24-82` | Zero contribution for disagreeing characters and level existence for degenerate terms | Statements inspected; their use re-derived, internal proofs not re-expanded |
| `Filling/CrudeEnergy.lean:108-172` | Level-pair and below-top-level energy bounds | Exact input statements and `rev=0` use inspected; internal weighted Schur/lattice proof not re-expanded |
| `Filling/CrudeEnergy.lean:180-191` | Full-minus-cut and degenerate/nondegenerate assembly | **Re-derived completely**, including error polynomial and all constants |
| `Filling/Moments.lean:105-120` | Main statement and scale choices | **Re-derived completely**, including $X,C,w,R$, `hy`, omitted-link case, and final saving |
| `Filling/Moments.lean:121-130` | Pair `tsum`, support, and nonzero-minor calculation | Support logic and determinant transport **re-derived** |
| `Filling/GlobalToLocal.lean:175-208` | Big-cell data and `HasSum`/coset-limit representation | Exact output statement inspected and mapped |
| `Filling/LevelBridge.lean:29-30`; `NearTerms.lean:262-266` | Reduction/Gram compatibility used in determinant transport | Exact equalities inspected |
| `Filling/Moments.lean:131-142` | $r$-normalization and two limits | Definitions inspected; filter-passage organization re-derived |
| `Filling/FiniteSystem.lean:150-169` | Packet energy bounded by top kernel | Exact statement inspected; detailed application remains residual |
| `Filling/FiniteSystem.lean:229-242` | Finite-place sieve system and parameter $e=(1+b^{-6})y$ | Statement and normalization inspected |
| `Filling/GlobalSieve.lean:172-179` | Sieve main term and error exponent $6kf+10$ | Exact statement inspected and written into (NC) |
| `Filling/BesselSystem.lean:47-50,64-77` | Correlation and normalized-correlation definitions | Definitions inspected; entrywise comparison remains residual |
| `Filling/Moments.lean:142-181` | Packet hypothesis preparation, sieve application, scalars, local identities | **Not fully re-derived; this is the remaining gap** |

The relevant saved exposition is `paper/rh-grh-readable-proof.tex:931-966` and
the JSON entry labelled `ch2-energy`; both currently stop short of the residual
above. The call map correctly identifies the link and pair stages but understates
the extent of the normalization work after line 130.

## 7. Checks performed and recommendation

I created `Checks.lean` in this member directory. Under the environment's Lean
4.33.1 it checks, with exit code 0, the following independent scalar facts:

- the exact expansion of $B$ used in section 3.1;
- the exact final coefficient-difference identity;
- nonnegativity of $q(5-12q-2q^2)$ for $0\le q\le1/16$;
- $(b^4)^{-1}\le1/16$ for $b\ge2$.

The log is `checks.log`. These are checks of the human algebra, not a replay of
`CrudeEnergy.lean` or `Moments.lean`. I did not compile compact Lean 4.35.0, did
not kernel-check the analytic residue, and did not treat the saved accepted
source as a human-readable proof.

No external literature theorem or page match is needed for the resolved scalar,
scale, and support calculations. The larger lemmas listed in sections 3 and 4
are internal compact-source inputs whose statements I inspected; this report
does not claim independent verification of their proofs or of the bibliographic
comments at the heads of the files.

**Recommendation: INFERRED.** The smallest precise residual is the
packet/sieve normalization and its application at `Moments.lean:131-182`, with
(NC) giving the exact numerical target. Promoting `ch2-energy` on the strength
of the verified outer algebra would overclaim. The saved prose should, when the
coordinator next edits it, remove the non-existent induction over `Sg` and use
the explicit decompositions above even before the residual is closed.
