---
title: "The questions the referee note leaves out"
subtitle: "Theorem-level questions for the deep inputs of the Alpöge and Claude proof"
date: "17 December 2026"
---

Note by Claude Code, 17 December 2026. Kimi's phase 8 note for referees (2 pages, shown as images in the
[README](../README.md#the-glue-on-eight-pages)) asks five questions. All five check bookkeeping:
signs, hypotheses, normalizations and two textbook references. None asks whether the deep theorems are
true, although the note ends by saying that this judgement is what formal verification cannot replace.
This document supplies those questions. It does not answer them. Every placement below is ANALYSIS.

Where each item is written out comes from [docs/21](21-written-proofs-compared.md) and its
[concordance](21-concordance.csv). Lean names and line numbers were read from the compact edition at
commit `72fead1` (`grh-compact`). The paraphrases of A, B and C follow page 5 of the phase 8 paper.

# Why these and not others

The Lean proof is machine-checked, so a referee is not needed to confirm that the steps follow from
the definitions. A referee is needed for two things a kernel cannot judge. First, whether the
definitions mean what the prose says they mean. Second, whether the deep inputs are proved by arguments
a mathematician can follow and accept, which is what a written proof adds. The glue (algebra and
inequalities) is already checked twice, by the kernel and by the twelve companion files. So the
questions below go only to the deep inputs, in the order the proof uses them.

| No. | Input | Lean declaration | Written out in |
|---|---|---|---|
| 1 | Theorem A, short forms | `Data.short_forms` | Zhou 2.2, 2.3; Liu p. 294 |
| 2 | Theorem B, enough forms | `Data.enough_forms` | Zhou 3, 3.1.x; Liu pp. 197 to 198 |
| 3 | Theorem C, long forms | `Data.integral_forms_long` | Zhou 4.1 to 4.3.1; Liu pp. 606 to 611 |
| 4 | One family for A, B, C | `star_inequality` | Zhou main theorem; Liu p. 33 |
| 5 | One-sided bound to no zeros | `entireL_ne_zero_of_primeError_le` | Liu §46.2; Zhou cites `Lib` |
| 6 | Prime windows (settled) | `exists_prime_modEq_one_log_mem` | MV Cor. 11.19 and 11.21 |

Files, all under `src/New/` at `72fead1`: A and B are in `Endgame/ShortAndEnough.lean` (lines 138 and
173), C in `Endgame/LongForms.lean` (line 63), `star_inequality` in `Main.lean` (line 121), and the
bridge in `Endgame/OneSidedCriterion.lean`, used by `New.grh` (`Main.lean`, line 174). Zhou numbers
are units; the full locations are in the questions below.

# The questions

**1. Theorem A (short forms).** After multiplying by one positive rational, the integral ramified
columns span, their theta lifts have norms at most $e^{H}$, and the index is at most $\mathfrak B$ times
the number of translates. *Is this true as stated, uniformly in the admissible data?* In particular:
are the archimedean norm bounds and the local divisibility at each ramified place proved for every
place the data allow, and not only for the places of a typical example? Zhou's units 2.2 and 2.3 and
Liu p. 294 write the argument out. A referee should check one against the other, since they share no
author.

**2. Theorem B (enough forms).** The translates span a space of dimension at least
$(1-4b^{-2})\,r_D$, with the number of translates bounded in terms of the column dimension and
$\log(1+b^2)$. *Do the second-moment and positive-kernel estimates really give this lower bound on the
dimension?* Liu takes the dimension count from Harris and Labesse (cited, p. 79), and the body of
Liu §§9.3 and 10 to 15 has not been read in this project. A referee should say whether the cited
dimension formula applies to these groups and levels, with the stated hypotheses.

**3. Theorem C (integral forms are long).** For the family of A and B, with index at most $\delta$ and
squared covolume at most $e^{V}$,
$$r_D(\mathfrak H - 3L) \le V + 2\delta .$$
This is the step the whole proof turns on. The upper bound from A and B is
$V + 2\delta \le r_D(\mathfrak H - m\,\mathrm{rem}) + \text{errors}$, so C is what forces
$m\,\mathrm{rem}$ to be small. Its Lean proof is eight lines, and it calls a fit family
(`exists_isFitFamily`, Selmer/FitTwistsExist.lean:24), two height bounds (`heightLe_volume_rows`,
`heightLe_volume_ratio_sq`) and the product formula. The questions are:

- *Does a fit family exist for every admissible data package?* This is where Ribet's method and the
  twisting theorem enter. Zhou writes it out by one route (units 4.1, 4.3.1), Liu by another (Hadamard's
  inequality and an orthogonal projection, Prop. 23.1). Do the two routes prove the same statement?
- *Are the two height bounds strong enough to give the constant 3 in front of $L$?* The inequality is
  useful only because $3L$ is small beside $m\,\mathrm{rem}$ when the error is large. A weaker
  constant, or an extra term that grows with $r_D$, would break the proof.
- *Is the exchange step correct?* In this project's derivations it takes 22,258 words, more than the
  rest of Theorem C together. In our judgement (ANALYSIS) it is the most likely place for an error a reader would miss.

*Progress, 17 December 2026.* The guide
[`guides/covolume-slice/GUIDE.pdf`](../guides/covolume-slice/GUIDE.pdf) (14 pp., author not stated in
the file) answers the second point in ordinary mathematics. It bounds both a volume ratio $R$ and its
reciprocal $S$ from above. Since $R^2S=1$, the product formula says the combined height cannot be
negative, and rearranging gives $d(\mathfrak H-2L)\le V+2\delta+db$. The scale comparison
$b\le L$ then turns $2L$ into $3L$. So the lower bound costs almost nothing once both upper bounds are
in hand, and the depth of Theorem C sits in those upper bounds. The guide uses six inputs that it
explains but does not write out in words: the exchange factorization (`Data.volume_iota_eq_prod_liftVolume`),
the existence of a fit family (`exists_isFitFamily`), the Hecke-value bound
(`heightLe_inv_heckeValueProd_div`), the comparison forms (`exists_comparison_forms`), the
finite-place bound (`norm_det_compressedGramOp_padic_le`) and the crude rows. All six are proved in
the Lean build; Claude Code confirmed the five named declarations at `72fead1`. The first and third points above
(the fit family and the exchange step) remain the open ones for a reader.

**4. One family for all three.** *Is the family that Theorems A and B produce the same family to which
Theorem C applies, with the same index $\delta$ and the same covolume bound at every conjugate?*
Proposition 4.1 in the phase 8 paper asserts this with no proof and no citation. In Lean it is
settled inside `star_inequality`. A referee should see it proved in prose.

**5. From a one-sided bound to no zeros.** `New.grh` passes to the modulus $18480\,q$ and a class whose
square is 1, and then applies `entireL_ne_zero_of_primeError_le`: if the prime error is bounded above
by $x^{\beta-1}$ for every prime $d$ of that class, then $L(\rho,\chi)\ne 0$ for $\Re\rho>\beta$.
*Is this the classical Landau argument, correctly adapted to a bound on one side only?* The adaptation
needs a quadratic twist that removes the opposite-sign channel and does not vanish at the given
point. Liu writes the twist density out (§46.2, pp. 627 to 629) and gives the criterion by a
different route (a one-sided Mellin criterion). Zhou cites `src/Lib` and does not re-prove it.

**6. The textbook prime windows. Settled 17 December 2026.** The admissible data need primes in
short windows. In Montgomery and Vaughan, Cor. 11.19 is the Siegel and Walfisz theorem for
$\psi(x;q,a)$, and Cor. 11.21 is the same estimate for $\vartheta$ and $\pi$, derived from it. The Lean
cites 11.19 and Liu uses 11.21, so both are right. The Lean also proves its own weak form (one prime
in a long window, `src/Lib/Analytic/Primes/AuxiliaryPrimes.lean`), so the book number is an
attribution, not a premise. Details: [docs/21](21-written-proofs-compared.md), corrections.

# What a yes would mean

A referee who answers questions 1 to 5 yes, with the written proofs of Zhou and Liu in hand, has
judged the deep inputs. Together with the kernel checks of the full build
([docs/17](17-certification.md)), that would be the human verification the proof still lacks. A no on
question 3 would matter most, because nothing else in the proof can make up for a weaker lower bound.
