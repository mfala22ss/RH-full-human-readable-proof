# Rubinstein zeta v2: extraction and comparison of H0 through H12

## Status, scope, and exact versions

**Result: 0 CLOSED BY COMPACT, 5 PARTIAL, 8 OPEN.** This is a statement about term-by-term correspondence with the 45-entry compact ledger, not about the truth of any hypothesis and not a kernel verdict. Every grade remains self-review.

Sources read locally:

- Michael O. Rubinstein, zeta paper v2 working draft, dated 22 November 2026 and revised 9 December 2026, official URL `https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf`. The local TeX is the statement authority; the attached 265-page PDF supplies the displayed pages.
- Part III, Section III.11, Section 4 and Section 7. H0 begins on PDF page 203; H1, H2, H3 on 204; H4, H5, H6, H7 on 205; H8 on 206; H9 on 206; H10 and H11 on 207; H12 on 213. These pages were found in the attached PDF text, not remembered.
- The compact source is `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`. Compact paths below omit the leading `src/`.

The v2 text says in its introduction and Section III.11.9 that no numbered hypothesis is proved outright there. Its own dependency map uses the original `lean/src/` files `MeanBoundSecondForm.lean`, `QuotientSlopeBoundsWith.lean`, `LevelOfCongruence.lean`, and related modules, not the pinned compact `src/New/` modules. The map is evidence for roles in the original development, not a declaration-level match to the compact rewrite.

Verdicts are strict. CLOSED BY COMPACT requires the same data and common witnesses, all quantifiers, the same dependence on constants and scales, and definitions expanded far enough to compare normalization. PARTIAL records a narrower common component. Thematic or dependency-chain resemblance alone is not a match.

## Quantifier frame shared by H0 through H11

The source fixes $\varepsilon$, a scale $x$, and one translate $u\in H$. It assumes the Section III.10 parameter, lattice, chain-map, word, and pairing data for that $u$. For each word $\mathsf w\in\mathsf W_u$ it has a glued lattice in $U_{\mathsf w}$, its rank $d_{\mathsf w}$, a pairing map $\beta_{\mathsf w}$, a real $h_{\mathsf w}$, a level prime $\mathrm{Lv}(\mathsf w)$, a first chain lattice $\Lambda^0_{\mathsf w}$, local errors $E_{\mathrm{err},j}(\mathsf w)$, and a target lattice $\mathcal R^\vee$ of rank $D_{\mathrm r}$. It also fixes $G_{\mathrm{top}}$, $F_0$, $I_u$, $\delta_{\mathrm p}$, and nonnegative $c_1,\dots,c_7,C_{\mathrm{abs}},e_L,C_H,e_K$, independent of $x,u,\mathsf w$ on the source route. Definitions of $S,\ell_g,\Omega_E,s_u,\mathrm{sp}_u,\mu_{\mathrm{CC}},\mu^{\min}_{\mathrm{CC}}$ are those in Section III.11.4. A single $h_{\mathsf w}$ is shared by H1, H3, H9, and statement (8b); a single $\beta_{\mathsf w}$ is shared by H6(i), (8b), and (8c).

## H0, sizes

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H0) (sizes)`, PDF 203, TeX 10215-10243.

**Full statement.** $m\ge1$ and $n\ge1$ are integers, $T\ne\varnothing$, and all of the following hold, with the displayed conditions on $t\in T$ understood for every such $t$:

1. $x\ge1$, $0<\varepsilon\le1$, $b\ge1$, $a=xb$, $\log x\le x^\varepsilon$.
2. $m\le x^{1/2+\varepsilon/2}$, $xm\le k$, $3\le k\le a$, $k\le x^{e_K}$.
3. $0\le a_t\le2a$.
4. $0\le L_a\le2x^\varepsilon$, $b'\ge0$, $kb'\le a$, $0\le X''\le a$.
5. $w_{u,j}(v,s)>0$ for all cells and lifts, and $\mathrm{rd}_E>0$.
6. $B_0=2nmbx^\varepsilon$ and $N_c=|T_2|kbx^{2\varepsilon}/n^2$.
7. $1\le|\mathsf W_u|$ and $\log|\mathsf W_u|\le(k-3)\log2$.
8. $|T_2|\ge x^{-\varepsilon}n$ and $|T|\ge\tfrac12x^{-\varepsilon/8}n$.

**v2 proof status.** Direct checks for most clauses from Hypothesis O23 for large $x$; the density clauses use Section III.3; the nonempty-word clause uses quoted `tr:side`. Data existence itself remains unproved. No hypothesis is proved outright with no named external input.

**Compact comparison.** Relevant entries are `spine-data`, `ch1-behrend`, `ch1-class-group`, `ch1-place-thick`, `ch1-height-row`, `ch2-jet-size`, `spine-A`, and `spine-B`.

- `New/Data/AdmissibleData.lean:22-45,51-58,80-88,100-109,129-150` defines the compact logarithmic scales, $m,k,a,b$, weights, prime sum, and budget. In particular, compact $a$ is a rounded-up multiple of $N_1$, not literally $xb$; compact $m$ lies in $[\exp(L_x/2),2\exp(L_x/2)]$ for $\log x=L_x$; compact $k=r+1-m$; compact $b_1,b_2$ replace the unrounded nominal weights.
- `New/Data/DataExist.lean:49-108` constructs compact data.
- `New/Data/DataExist.lean:20-36` supplies the compact cyclic-coset condition, but not the v2 density estimates for the same $T_2,T$.
- `New/Columns/SizeEstimates.lean:55-60` estimates `Data.jetSize`; it does not establish H0.
- `New/Endgame/ShortAndEnough.lean:138-168,173-178` gives short forms and enough translates, not this eight-part parameter conjunction.

**Verdict: PARTIAL.** The compact proof supplies a complete admissible-data package with analogous scale bookkeeping, but v2 has different conventions, the additional factors $1+1/(kx^{13})$, a different role for $n=2^e$, word multiplicity and two sets with their simultaneous density conditions. There is no declaration asserting H0 as a whole. In particular, an isolated `towerDeg` estimate is not an equality with $|T_2|kbx^{2\varepsilon}/n^2$.

## H1, size of the pairing

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H1) (the size of the pairing)`, PDF 204, TeX 10246-10268.

**Full statement.** For every word $\mathsf w$,

$$
\mu_{\mathrm{CC}}+h_{\mathsf w}-F_0\le
S-A\log\mathrm{Lv}(\mathsf w)
+c_1|T|aL_a+c_1m(B_0+N_c)x^{C_{\mathrm{abs}}\varepsilon},
$$

where $S=\sum_{t\in T}m\bigl(a_t\log a_t-a_t-a_t\log\Omega_E\bigr)$. Here $h$ has the shared meaning stated in the common frame.

**v2 proof status.** Derived for $C_{\mathrm{abs}}\ge2$ from Section III.7 under its quoted inputs (S1)-(S8), (W1), (W2), (G), subject to the unverified object dictionary. The exact final value of $C_{\mathrm{abs}}$ was not determined in v2.

**Compact comparison.** It is relevant to `ch1-height-row`, `ch2-jet-size`, `ch2-jet-exponent`, `spine-star`, and `spine-one-sided`.

- `New/Endgame/ShortAndEnough.lean:48-70` proves $D.\mathrm{heightPerRow}\le D.\mathrm{mainHeight}-mD.\mathrm{remainder}+D.\mathrm{budget}$. Its identity at 62-65 uses $a\log N$ and its level Window inequality is at 60-61.
- `New/Endgame/ShortAndEnough.lean:30-42,145-151` defines $h_{\rm main}$, `mainAsk`, `remainder`, `jetSize`, and `dirCost`. Compact `jetSize` is $\log j!-j\log(\Omega/(g_0g_1))$; this explains the related Stirling and period terms.
- `New/Main.lean:121-146` cancels $h_{\rm main}$ after upper and lower family bounds. It does not state H1.

**Verdict: PARTIAL.** The compact displays a level-dependent size inequality and the same broad Stirling-minus-prime-sum mechanism. It has no v2 glued-lattice mean $\mu_{\mathrm{CC}}$, word-specific shared $h_{\mathsf w}$, $F_0$, or the loss $m(B_0+N_c)x^{C_{\mathrm{abs}}\varepsilon}$. Arbitrary nonnegative constants cannot hide these unmatched objects.

## H2, level correction

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H2) (the level correction)`, PDF 204, TeX 10271-10278.

**Full statement.** For every word and every lift $j$,

$$
|E_{\mathrm{err},j}(\mathsf w)-A\ell_g|\le c_2B_0,
$$

and consequently $|E_{\mathrm{err}}(\mathsf w)-mA\ell_g|\le c_2mB_0$, where $E_{\mathrm{err}}(\mathsf w)=\sum_{j=1}^mE_{\mathrm{err},j}(\mathsf w)$.

**v2 proof status.** Assumed from the Lean development; no section supplies its local level-prime exponent calculation.

**Compact comparison.** Relevant entries are `ch1-height-row`, `ch2-jet-exponent`, `ch2-poisson`, and `spine-A`.

- `New/Columns/JetExponentBound.lean:113-118` defines `Data.jetExponent` with local boxes, coupling counts, and a cubic error.
- `New/Columns/JetExponentBound.lean:168-204` bounds this quantity below by a gain, a collision sum, a marked-top contribution, and $f(\log b)^2a/(pm)$. It is not an absolute error comparison with $A\log(g_0g_1)$.
- `New/Seesaw/IndexTypes.lean:131-162` and `New/Endgame/ShortAndEnough.lean:60-61` compare $\log N$ with a target containing $(m-1)\log(g_0g_1\mathrm{rd}_E/2\pi)$. This is a level-window identity, not the per-word $E_{\mathrm{err},j}$ hypothesis.

**Verdict: OPEN.** No compact declaration in the 45-entry ledger establishes the required per-word, per-lift absolute bound or its shared constant normalization. The role of the neighboring level calculation does not fill the identified source gap.

## H3, heights of two words

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H3) (the heights of two words)`, PDF 204, TeX 10280-10289.

**Full statement.** For all words $\mathsf w,\mathsf w'$,

$$
\bigl|(h_{\mathsf w}+A\log\mathrm{Lv}(\mathsf w))-
(h_{\mathsf w'}+A\log\mathrm{Lv}(\mathsf w'))\bigr|
\le c_3\bigl(|T|aL_a+mB_0\bigr).
$$

**v2 proof status.** Assumed from the Lean development; v2 says it did not read the proof of this explicit-formula comparison.

**Compact comparison.** Candidate roles are `ch1-height-row`, `ch2-short-span`, and `ch2-jet-size`, especially `New/Endgame/ShortAndEnough.lean:48-70`. That calculation concerns one compact admissible record and its level prime. It contains no pair of v2 words and no common $c_3$ estimate for their heights and level primes.

**Verdict: OPEN.** The quantifier over a pair of words, their simultaneous height definition, and the comparison of levels are absent. Matching only the symbols $h$ and $\log$ would lose the hypothesis.

## H4, level prime and count of forms

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H4) (the level prime and the count of forms)`, PDF 205, TeX 10291-10305.

**Full statement.** For all words $\mathsf w,\mathsf w'$,

$$
\sum_{j=1}^m\Bigl(\langle\log w_{u,j}\rangle+\log\frac{\mathrm{rd}_E}{2\pi}\Bigr)
+m\ell_g-c_4\Bigl(L_a+\frac{m^2L_a}{k}\Bigr)
\le\log\mathrm{Lv}(\mathsf w)\le c_4mx^\varepsilon,
$$

and $|\log\mathrm{Lv}(\mathsf w)-\log\mathrm{Lv}(\mathsf w')|\le c_4\log k$.

**v2 proof status.** Mixed. The lower shape comes from a quoted mass-formula/count argument, its exact allowance is assumed, the upper bound is an O23 condition, and the final cross-word bound is assumed.

**Compact comparison.** Relevant entries are `ch1-height-row`, `ch2-jet-size`, `ch2-short-span`, and `spine-data`.

- `New/Seesaw/IndexTypes.lean:131-146` defines $\lambda=m\langle\log w\rangle+(m-1)\log(g_0g_1\mathrm{rd}_E/2\pi)-\tfrac{15}{2}\log b$ and chooses $N$ with $\log N$ in $[\lambda,\lambda+\sqrt{\log b}]$.
- `New/Seesaw/IndexTypes.lean:157-162` proves this window and also $m\log b\le\log N\le30m\log b$.
- `New/Endgame/ShortAndEnough.lean:56-67` uses the corresponding level-weight and factorial-size cancellation.

**Verdict: PARTIAL.** Compact reproduces a precise single-record level-weight window and a level-size bound. The count-of-forms hypothesis, the v2 allowance $c_4(L_a+m^2L_a/k)$, the word-indexed level family, and its cross-word bound are not present. It is not an exact match either in normalization or in common witnesses.

## H5, first lattice of the chain

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H5) (the first lattice of the chain)`, PDF 205, TeX 10307-10315.

**Full statement.** For every word,

$$
-c_5|T|aL_a\left(1+\frac mk\right)\le\mu(\Lambda^0_{\mathsf w}),
\qquad
\mu_{\max}(\Lambda^0_{\mathsf w})\le c_5|T|aL_a.
$$

**v2 proof status.** Assumed from the Lean development, with the count-of-forms calculation described as deep.

**Compact comparison.** Candidate roles are `ch3-one-determinant`, `ch2-short-span`, `ch3-volume-rows`, and `spine-volume`. `New/Heights/OneDeterminant.lean:90-111,129-146` handles determinant and basis comparisons. `New/Rows/RowVolume.lean:37-58` factors compact determinant volumes. `New/Endgame/LongForms.lean:39-58` controls a completed determinant family. None supplies both v2 lattice-slope inequalities for $\Lambda^0_{\mathsf w}$ with the displayed scale.

**Verdict: OPEN.** A determinant upper bound is neither the required lowest-slope lower bound nor the maximal-slope upper bound without the missing normalization and object identification.

## H6, glued lattice

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H6) (the glued lattice)`, PDF 205, TeX 10317-10338.

**Full statement.** For every word:

1. $\beta_{\mathsf w}(\Lambda^{\rm gl}_{\mathsf w})\subset\mathcal R^\vee$;
2. $\mu(\Lambda^{\rm gl}_{\mathsf w})\ge\mu(\Lambda^0_{\mathsf w})+G_{\rm top}+F_0-E_{\rm err}(\mathsf w)-\mathrm{Lo}_{\mathsf w}$, where
   $$\mathrm{Lo}_{\mathsf w}=c_6I_u+c_6|T|m\left(\frac ak+b'\right)\log\mathrm{Lv}(\mathsf w)+c_6X''+1;$$
3. $\mu_{\max}(\Lambda^{\rm gl}_{\mathsf w})\le\mu_{\max}(\Lambda^0_{\mathsf w})+G_{\rm top}+F_0-E_{\rm err}(\mathsf w)+c_6mB_0$.

**v2 proof status.** (i) is Section III.6, Theorem L4(i), conditional on (Val). (ii) is from (Lat) plus at least eight quoted source statements. (iii) is derived in Lemma M10 from (Lat) and two further source statements. No part is proved outright.

**Compact comparison.** Relevant roles are `ch2-jet-exponent`, `ch2-poisson`, `ch2-seesaw`, `ch3-one-determinant`, and `ch3-volume-rows`.

- `New/Columns/JetExponentBound.lean:168-204` supplies a prime-by-prime lower bound on `jetExponent` but no mean slope of the v2 glued lattice.
- `New/Heights/OneDeterminant.lean:90-111,129-146` and `New/Endgame/LongForms.lean:39-58` give compact determinant/basis identities under a different architecture.
- The compact `Data.scaledInclusion`, required at `New/Endgame/ShortAndEnough.lean:116-121`, is part of compact `projectedPoincare`. It is not identified with v2's integrality inclusion merely because both involve maps of lattices.

**Verdict: OPEN.** The compact rewrite uses Gram determinants where v2 states Harder-Narasimhan-style lowest- and maximal-slope estimates. No proof of inclusion, either slope formula, or its exact $I_u,b',X''$ losses is furnished by the cited entries.

## H7, losses

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H7) (the losses)`, PDF 205, TeX 10340-10351.

**Full statement.**

$$
P_u-G_{\rm top}\le\mathrm{LoP},
\qquad I_u\le\mathrm{LoP},
\qquad
\mathrm{LoP}=c_7|T|mbx^{e_L\varepsilon}.
$$

**v2 proof status.** Quoted as `lt:loss`; three estimates plus splitting are treated in Section III.6, but the identity between $P_u$ and the sum in the source uses an unread statement.

**Compact comparison.** Relevant entries are `ch2-jet-exponent`, `ch2-poisson`, `spine-data`, `spine-crude`, and `spine-star`.

- `New/Data/AdmissibleData.lean:136-150` gives compact `primeSum` and the finite sums that form `dirCost`.
- `New/Endgame/ShortAndEnough.lean:39-42,86-111` defines prime remainders, but `Data.remainder` subtracts a per-top mean `mainAsk`.
- `New/Columns/JetExponentBound.lean:126-151,168-204` bounds collision losses and local exponent losses separately. `New/Endgame/ShortAndEnough.lean:74-82` is a crude size bound, not H7.

**Verdict: PARTIAL.** Compact has a prime-main-term reorganization and explicit collision/local losses. It does not supply the same $G_{\rm top}$, $I_u$, common $\mathrm{LoP}$, or the conjunction of the two source inequalities. Combining different entries in prose would require a new bridge proof.

## H8, mean-slope inequality

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H8) (the mean-slope inequality)`, PDF 206, TeX 10353-10406.

**Full statement.** There are $\eta_u,\mathsf e_u\ge0$ with $(\eta_u+4\sqrt{\mathsf e_u})x^{C_H}\le6$ such that for every $\mathsf R>0$ satisfying $s_u-\mu^{\min}_{\rm CC}\le\mathsf R$,

$$
\mu_{\rm CC}\ge s_u-\log|\mathsf W_u|-
\frac1{1-\delta_{\rm p}}\left(
4\mathrm{sp}_u\log\left(1+\frac{\mathsf R}{\mathrm{sp}_u}\right)
+(\eta_u+4\sqrt{\mathsf e_u})\mathsf R\right).
$$

All objects are as in the shared frame, including the use of $s_u,\mathrm{sp}_u$ as weighted means over words.

**v2 proof status.** Derived from Proposition M4, H6(i), statement (8b), rank bound Corollary T2, their quoted inputs, identification of three maps, side conditions, and cited (C6). The v2 map identification itself is unverified and its proof is not the original source route. It is not proved outright.

**Compact comparison.** Relevant roles are `ch2-energy`, `ch2-poisson`, `ch2-sieve`, `spine-B`, `ch3-one-determinant`, `spine-C`, and `spine-star`.

- `New/Endgame/ShortAndEnough.lean:173-178` and `New/Endgame/LongForms.lean:63-71,78-92` give enough-forms, lower-height, and family estimates with dimensions $(1-4/b^2)D$.
- `New/Main.lean:121-146` uses them to cancel the common main term.
- None has the v2 weighted word means $s_u,\mathrm{sp}_u$ or the inequality $(C^H,\eta_u,\mathsf e_u)$ on the radius and the logarithmic integral. The similar $4$ in $4/b^2$ is not a match to $4\sqrt{\mathsf e_u}$.

**Verdict: OPEN.** Compact uses a different Gram-determinant route. No declaration in the ledger supplies the exact mean-slope assertion or its auxiliary witnesses.

## H9, slope range

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H9) (the range of the slopes)`, PDF 206, TeX 10409-10415.

**Full statement.**

$$
s_u-\mu^{\min}_{\rm CC}\le x^{C_H}b.
$$

**v2 proof status.** Assumed from the Lean development. In the original source it relies on denominator bounds and the input behind H2.

**Compact comparison.** Relevant roles are `spine-crude`, `ch3-volume-rows`, `spine-ratio-sq`, and `spine-C`. `New/Endgame/ShortAndEnough.lean:74-82` bounds $|h_{\rm main}|+m|\mathrm{rem}|$ by $b^2x^{99}$. `New/Endgame/LongForms.lean:19-32,39-58,63-71` estimates compact height ratios and the final lower bound. Neither is a one-sided bound on the v2 slope gap with parameter $C_H$.

**Verdict: OPEN.** A rough main-height power bound cannot be converted to this slope-range statement without definitions and a new comparison proof.

## H10, denominator parameter

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H10)`, PDF 207, TeX 10417-10420.

**Full statement.**

$$
0\le\delta_{\rm p}\le\frac12.
$$

**v2 proof status.** Follows from quoted Statement (I), `tr:I`, for $x$ above its threshold $x_0$, not automatically for every $x$.

**Compact comparison.** Candidate entries are `ch2-energy`, `ch2-sieve`, `spine-B`, `ch3-volume-rows`, and `spine-C`. `New/Endgame/LongForms.lean:13-14` uses different real parameters $\delta,V$ with the compact `IndexLe` and covolume bounds. Its negative-dimensional/codimension coefficient $1-4/b^2$ is not $\delta_{\rm p}$. The denominator field in `New/Main.lean:121-146` is an index bound, again a different quantity.

**Verdict: OPEN.** No exact $\delta_{\rm p}$ or its thresholded quoted Statement (I) is identified in the compact ledger. Elementarily similar-looking notation cannot be treated as a definition match.

## H11, positive ranks

**Location:** Part III, Section III.11, Section 4, `Hypothesis (H11)`, PDF 207, TeX 10422-10433.

**Full statement.** For every word,

$$
d_{\mathsf w}\ge1.
$$

**v2 proof status.** Follows from the lower bound in `tr:proviso` and side condition `tr:side`, with $\alpha_{\rm ram}<1$, which are already used for H8. It is proved from named statements, not outright.

**Compact comparison.** Relevant roles are `ch2-short-span`, `spine-family`, `spine-C`, and `spine-star`. Compact positively proves `Data.finrank_rows_ne_zero` at `New/Filling/FillingTheorem.lean:45-47`; it is used for `d>0` at `New/Main.lean:123` and at `New/Endgame/ShortAndEnough.lean:176-178`. `New/Endgame/LongForms.lean:78-92` extracts an independent family and a large dimension.

**Verdict: OPEN.** The compact target-row dimension is positive, but H11 quantifies over each word rank in the v2 word model. Neither a word bijection nor the needed ramified-dimension comparison is supplied. Only a narrower positive-target-dimension analogue is present, not the clause itself.

## H12, supply on windows

**Location:** Part III, Section III.11, Section 7, `Hypothesis (H12) (supply on windows; assumed here, from the Lean development)`, PDF 213, TeX 10824-10848.

**Full statement.** There are $C_{\rm abs}\ge0$, $e_L\ge0$, and $0<\varepsilon_1\le1/52$ such that for every $0<\varepsilon<\varepsilon_1$ there are $K\ge0$, $C_H\ge0$, $e_K\ge0$, $J\ge1$ satisfying: for every real $y$ there is $Z\ge y$ such that for every real $x$ with $Z\le x\le Z^{3/2}$ the following exist.

1. $Y$ with $x^{1/J}\le Y\le x$.
2. Primes $q,d$ satisfying properties (a), (b), (c), and (e) of Theorem `thm:pair` for $M=1$ at this $\varepsilon,Y$, and property (d) with $M=1$ at all $y'\in[Y,x]$. Thus for $\chi\in\{\chi_q,\chi_d,\chi_q\chi_d\}$,
   $$
   |G_\chi(y')|\le y'^{\,1/2+\varepsilon/2},\qquad
   |(L'/L)(1,\chi)|\le4\log y',\qquad Y\le y'\le x.
   $$
3. Section III.10 data for this $\varepsilon$, these $x,q,d$: $n=2^e$ with $e\ge2$ and $x^{2+8\varepsilon}\le n\le2x^{2+8\varepsilon}$; the field $E$ and group $H$ of order $n$ formed from $q,d,n$; and for every $u\in H$ all Section III.11.4 objects. The scalars $b,m,k$, sets $T,T_2$, and orders $a_t$ do not vary with $u$, and $T_2$ is regarded as a set of columns in $H$.
4. H0-H11 for every $u\in H$ with these $C_{\rm abs},e_L,C_H,e_K$ and with $c_1,\dots,c_7\le K$.
5. $b=\exp(x^\varepsilon)$; $a_t>0$ and $|a_t/b-x|\le1$ for $t\in T$; $m\ge x^{1/2-\varepsilon}$ and $k\le n^2x^{1/2-\varepsilon}$; for every $u,j$ and $s\in uT_2$, $b\le w_{u,j}(1,s)\le b(1+1/(nx^2))$; for every other cell $(v,s)$ and every $t\in T$, $a_t/w_{u,j}(v,s)\ge\tfrac13\exp(x^{\varepsilon/3})$.

The constants before $\forall x$ do not vary with $x$ or $u$ or a word. The primes $q,d$ can vary with $x$, and $Y$ need not equal $Z$.

**v2 proof status.** Assumed. Section III.1 proves pairs with the relevant properties, and Section III.2 proves Estimate C for them, but v2 does not establish that Section III.10 uses those pairs, H0-H11 for all the resulting data, uniform constants, or the window intervals. Clause (e) follows from O23 for large $x$.

**Compact comparison.** Relevant entries are `spine-data`, `ch1-quad-twist`, `spine-one-sided`, `spine-window`, `spine-landau`, `spine-grh`, `spine-grh-line`, `spine-rh-transfer`, `spine-rh-full`, and `spine-rh`.

- `New/Data/DataExist.lean:49-108` constructs data for every sufficiently large `logX` under the compact parameters. `New/Data/AdmissibleData.lean:22-45` includes two primes $g_0,g_1$ and short prime windows, and compact $m=2^{e+1}$ is recovered at 33. These do not by themselves show $q,d,n$ satisfy the v2 pairing hypotheses simultaneously.
- `New/Main.lean:149-167` starts with any sufficiently large $X$ and creates a compact window datum $D'$ with $t_0=10^6\log X$ and attached second scale. This is eventual supply, not the explicit nested windows $[Z,Z^{3/2}]$ with H0-H11.
- `New/Endgame/OneSidedCriterion.lean:73-105` is a conditional polar-window construction, not simultaneous data supply.
- `New/Main.lean:174-190` and `src/Main.lean:4-8` give the compact analytic conclusions. They do not restate or discharge H12.

**Verdict: PARTIAL.** Compact has a complete large-scale existence route and final GRH/RH chain. Its eventual quantifier and parameter choices are not H12's nested existence of windows, and no 45-entry result certifies that the entire compact data set translates to H0-H11 with the original constants and pairs. Coverage of all three final claims in compact is not a naive pointwise match to this hypothesis.

## Compact-source conclusion

No hypothesis is CLOSED BY COMPACT. Although compact is a formal development that concludes RH/GRH, v2's H0-H12 package describes the original lattice architecture. The compact route replaces several slope packages with determinant and explicit-data packages. That substitution can be genuine mathematics, but it is not an authorization to report a termwise match.

The five PARTIAL verdicts are H0, H1, H4, H7, and H12. H2, H3, H5, H6, H8, H9, H10, H11 are OPEN for this comparison. No proof status assigned to a compact theorem was thereby revoked, and no v2 hypothesis was promoted to a proof on the strength of role resemblance.
