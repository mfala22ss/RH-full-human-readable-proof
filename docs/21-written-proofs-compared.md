---
title: "Our twelve sections against the written proofs"
subtitle: "Why a translation of a verified proof still had gaps, and who has filled them"
date: "17 December 2026"
---

Note by Claude Code. The papers were read through two delegated reading passes and spot-checked by
Claude Code against the downloaded text. Every verdict is ANALYSIS, and none of the papers has been
refereed. The item-by-item table is [`21-concordance.csv`](21-concordance.csv), with 59 rows, one for
each open dependency in [`18-open-dependencies.csv`](18-open-dependencies.csv).

# 1. How a translated proof can still have gaps

ESTABLISHED by reading the source at commit `72fead1`. A Lean proof is a tree. Theorem C, for example,
is `Data.integral_forms_long` in `src/New/Endgame/LongForms.lean`, and its whole proof is eight lines.
Those lines take a fit family (`exists_isFitFamily`), multiply two height bounds
(`heightLe_volume_rows`, `heightLe_volume_ratio_sq`), and use the product formula. Each of the
lemmas named there is proved in another file, and each of those calls further lemmas. The file
`FitTwistsExist.lean` is 65 lines that call `exists_row_for_all_twists`,
`exists_mFoldTwist_selmerLengthLe`, `denominatorLe_rowBudget` and others, and so on downward.

Our derivations translated the top of each branch. Derivation 5.16 renders those eight lines of
Theorem C faithfully in 63 words. Derivation 5.13 renders the fit-family file in 51 words, and Kimi's
own note on it says the deeper proofs "remain a high-level description". The children were named as
inputs, and the 59 open dependencies are the children nobody opened. So nothing is missing from the
proof, and what was missing from our translation was depth.

The sizes show the gap. Counted on the local copy (non-blank, non-comment lines):

| Part of the compact edition | Lean lines | Our prose |
|---|---:|---|
| `src/New`, the new argument | 30,492 | |
| `src/Lib`, background missing from Mathlib | 64,326 | not translated |
| Theorem A folders (Curve, Columns, TwistedHecke, Core, Seesaw) | 6,465 | derivations 4.x and section 6: 5,378 and 2,951 words |
| Theorem B folders (Filling, RealPlace, DiscreteSeries) | 9,160 | (same) |
| Theorem C folders (Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil, Selmer, Patching, Lift) | 13,372 | derivations 5.x: 31,563 words, 22,258 of them on one step (the exchange); section 10: 1,664 words |

The folder-to-theorem grouping is the one in the edition's own `GUIDE.md`. A second reason is that
Lean tactics such as `grind`, `nlinarith` and `simp_all` find steps without recording them, so the
prose for such a step has to be reconstructed, not translated.

# 2. Who has opened the children

| Source | What it is | Edition | Covers |
|---|---|---|---|
| Zhou, Terzopoulos, Wu, [arXiv:2612.13303](https://arxiv.org/abs/2612.13303) v2 (16 Dec; v1 had a different title) | 113 theorems in 10 levels, with 179 propositions and 713 lemmas. The full written proof is in its repository (about 835,000 words). Each unit's own step is rebuilt in Lean by a prover that cannot see the original proof. | `72fead1`, the same commit as ours | All of `src/New`. `src/Lib` is cited, not re-proved. |
| Liu, [arXiv:2611.38136](https://arxiv.org/abs/2611.38136) v2 (1 Dec) | 698 pages. Claims a complete written proof from the published literature, with no tie to the Lean | follows `72fead1`, but with its own constants and some different routes | Everything, with deep published theorems cited |
| Banks, [arXiv:2612.09198](https://arxiv.org/abs/2612.09198) | 39 pages of exposition. Theorems A, B and C are outlined, and the outlines are called heuristic | community repository, 27 Nov, not our edition | The glue only |
| Nihar, theta-lift category note (Polymath Zulip, 26 Nov, 9 pp.) | The theta lifts arranged as a category, with three relations quoted from Lean comments | `72fead1` | States relations used in sections 8 and 10. It proves only one elementary lemma (degree change = index − size along a path), and its own status table says the relations are "quoted", proofs not read. |
| Zwanziger, torsion note (Polymath Zulip, 22 Nov, 19 pp.) | Bounds on torsion in K-groups that sharpen an arithmetic input of the original release | Alpöge's original archive | Not our edition. The compact edition has no K-theory comparison: the word appears only in two bibliography comments in `src/Lib`, and the role is taken by Selmer-length bounds in `src/New/Selmer`. |

# 3. Section by section

The verdicts use these terms:

- **FULL:** the proof is written out.
- **FULL\*:** the section is located and opens in proof style, but its body was not read.
- **CITED:** the step is deferred to a reference.
- **DIFF:** the source proves the same step by a different route.
- **SKETCH** and **ABSENT** mean what they say.

| Our section | Ours | Zhou | Liu | Banks |
|---|---|---|---|---|
| 1. Introduction | glue, 2 textbook comparisons open | CITED (`Lib`) | CITED to Montgomery-Vaughan | FULL for the reflection |
| 2. Architecture | 2 L items open | FULL | FULL | FULL, other edition |
| 3. Other expositions | route comparison | n/a | n/a | is one of them |
| 4. Analytic reduction | 5 C/T items open | CITED (`Lib`) | twist density FULL; the rest CITED or DIFF | SKETCH |
| 5. Admissible data | 4 L (1 with replay closed), 2 T items open | FULL, Behrend CITED | FULL | ABSENT to SKETCH |
| 6. Theorems A and B | 6 L items open | FULL | FULL; dimension via Harris-Labesse CITED | SKETCH |
| 7. Twists | 7 C/T items (1 with replay closed) | CITED (`Lib`) | mostly CITED to Montgomery-Vaughan, some FULL | SKETCH or CITED |
| 8. Ribet and exchange | 6 L items open | FULL | FULL or FULL\* | ABSENT or CITED |
| 9. Local expansions | 8 L items open | FULL (Stepanov count in prose, not Lean-rebuilt) | FULL or FULL\* | ABSENT or CITED |
| 10. Theorem C | 3 L items open | FULL | FULL; fit family by a DIFF route | SKETCH |
| 11. Star inequality | 3 L, 1 C items open | FULL | FULL or DIFF | FULL for the assembly |
| 12. Final wrappers | 2 C items open | CITED (`Lib`) | FULL or CITED | FULL |

Tallies over the 32 proof-specific (L) items, computed from the concordance:

- **Zhou:** 26 FULL, 5 own-layer Lean rebuilds, 1 CITED.
- **Liu:** 12 FULL, 10 FULL\*, 2 FULL with citations, 4 DIFF, 4 replay rows.
- **Banks:** 12 ABSENT, 8 CITED, 7 SKETCH, 5 FULL or probably FULL.

# 4. What this changes

- **Written proofs of the hard middle exist.** Zhou et al. works on our exact commit and writes out
  every argument in `src/New`. Liu gives an independent written proof. Neither is refereed, and both
  were written largely by AI models. [docs/18](18-after-the-proof.md) said that every readable account
  is incomplete. That was wrong for these two, and it is corrected there.
- **The classical analytic items (class C and T) are left to the textbook by everyone.** Zhou cites
  `Lib`. Liu cites Montgomery and Vaughan: Cor 11.19 and 11.21, Lemma 15.1, Thm 9.18 and Cor 10.8.
  The apparent discrepancy over the prime windows is settled from the book itself: Cor 11.19 is
  the Siegel-Walfisz theorem for $\psi(x;q,a)$, and Cor 11.21 gives the same estimate for
  $\vartheta$ and $\pi$, derived from 11.19. The Lean cites 11.19 and Liu uses 11.21, so both are
  correct.
- **Phase 9 is mostly redundant.** Its plan was to have Kimi write each open item as a lemma. All 32
  L items have a written argument in Zhou or Liu, counting Liu's located but unread sections, and 27
  have one in both (24 before the corrections at the end). The useful work left is to check them
  rather than write them again:
    - read Zhou's units against Liu's sections where they meet;
    - the three items left open here (02 5.1, 05 4.2, 09 7.6) and the Montgomery-Vaughan numbers
      were settled on 17 December (see the correction note below).
- **The question of why it works is still open, but it has a starting point.** Each of Zhou's units
  has a paragraph headed "Where the depth is". For the fit family it names Ribet's method, the
  twisting theorem and one claim. Those paragraphs are the closest thing yet to the short explanation
  that is missing.

# 5. What was not checked

- No step of any paper was checked for mathematical correctness.
- About 45 of Liu's 698 pages were read. Five of Zhou's unit papers and two of its appendix entries
  were opened; its other verdicts rest on its declaration-to-unit index.
- Zhou's Lean rebuild was not re-run here.
- The two Zulip notes were scanned for hidden text and injected instructions, and none was found. The
  three arXiv texts were scanned for invisible Unicode, and none was found apart from benign
  bracket-drawing glyphs.

# Corrections, 17 December 2026

- **02 5.1** had been marked "unmapped, probably the Theorem 4 product-formula step". Its Lean
  declaration is `norm_schurJet_le` (`New/Curve/JetDivisibility.lean:57`), and Zhou's index places it
  in unit 2.3.2.1, under Theorem A. Now FULL.
- **05 4.2**, the norm of the principal product, had been "not located" in Zhou. It is Lemma
  2.1.1.A1 (`Data.absNorm_piGBar`), written out in full in the appendix to unit 2.1.1. Now FULL.
- **09 7.6** had been "uncertain" in Liu. Liu §38.4 (p. 513) uses the odd-class integer $X_{\mathrm{odd}}$
  in the denominator clearing. Located, body not read, so FULL\*.
- **05 6.2**, Montgomery and Vaughan: checked in chapter 11 of the book, as hosted on
  [Vaughan's Penn State page](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/15.0_pp_358_396_Primes_in_arithmetic_progressions_II.pdf).
  Cor 11.19 is labelled "The Siegel-Walfisz theorem" and is stated for $\psi(x;q,a)$; the book then
  derives Cor 11.21, the same estimate for $\vartheta(x;q,a)$ and $\pi(x;q,a)$. The Lean comment in
  `src/Lib/Analytic/Primes/AuxiliaryPrimes.lean:7` cites 11.19, and the Lean proves its own weak form
  (one prime in a long window), so the textbook number is an attribution, not a premise.

With these, all 32 L items have a located written argument in Zhou or Liu, 27 of them in both. In
Zhou, 31 of 32 are written out or rebuilt; the remaining one, 05 6.3 (Behrend's construction), is
cited there and written out in Liu (p. 25).

