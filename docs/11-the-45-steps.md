---
title: "The 45 steps: what was mapped, how, why and where"
date: "16 December 2026"
---

# 1. What this table is

The compact Lean proof (lsernau/grh-lean, commit 72fead1, folder `grh-compact`, 112,827 lines in 794
files) was cut into **45 steps**. Each step is one Lean declaration that a human can read in one
sitting. For every step this table gives its number in the paper, Kimi's short label, its title,
the Lean declaration and file, its Prove2Me node, and its current grade.

Grades as of phase 6 (Kimi's records, 15 Dec 2026 14:48 UTC): **11 EXPLAINED, 27 CHECKED, 7 INFERRED**.
Source of the grades: Kimi's own tool output at record 49524 of the exported chat
(`openmath-chats/pathway-rh-continuation-raw.json`). Source of labels, declarations, files and
node ids: the correspondence table in `phase2/rh-grh-readable-proof.pdf`. Titles: `phase2/blueprint.pdf`.
All grades are Kimi reviewing Kimi; none is a human verdict.

Lean files are as recorded in Kimi's tables: some give the line, some only the file, and some only the folder. Twelve declaration names end in a bare `_`: the source table cut them off at the column edge. Finding the full name and line for those is a small open task (search the folder for the prefix).
"Words" is the length of the step's proof text in Kimi's entry file. It shows where the long
derivations are. A short entry is not necessarily weak (some point to a separate report), but see
section 4.

Prove2Me links: `https://prove2.me/theorems/<node id>`. Every node listed is an existing Proved
GRHLean node uploaded by other accounts; nothing here was newly proved on Prove2Me.

# Chapter 3. The data and the analytic inputs

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 3.1 | `ch1-behrend` | Behrend-free set | `exists_three_term_free` | `src/New/Data/DataExist.lean:20` | 5eceebf2 | CHECKED | 78 |
| 3.2 | `ch1-class-group` | Class-group pigeonhole | `exists_mul_principal` | `src/New/Data/DataExist.lean:41` | 048dd4fc | CHECKED | 46 |
| 3.3 | `ch1-place-thick` | Thick places have residue class minus one | `Data.placeClass_of_thick` | `src/New/Data/Magnitudes.lean` | 250ca818 | CHECKED | 55 |
| 3.4 | `ch1-height-row` | The level prime pays the lift excess | `Data.heightPerRow_le` | `src/New/Endgame/ShortAndEnough` | ddca6928 | CHECKED | 80 |
| 3.5 | `ch1-moments` | Moments of a polar error | `IsPolar.eventually_moment_le` | `src/New/Endgame/OneSidedCriterion.lean` | 697ec108 | CHECKED | 73 |
| 3.6 | `ch1-quad-twist` | A good quadratic twist | `exists_entireL_quadTwist_ne_` | `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist` | c90c58ac | CHECKED | 3,081 |
| 3.7 | `spine-polar` | The prime error is polar | `isPolar_primeError` | `src/New/Endgame/PrimeError.lean:69` | 1b7c4067 | CHECKED | 350 |
| 3.8 | `spine-data` | Admissible data exist at every large scale | `exists_data` | `src/New/Data/DataExist.lean` | f5346a24 | EXPLAINED | 2,150 |
| 3.9 | `spine-window` | A good second scale exists in every long window | `IsPolar.exists_window_sub_` | `src/New/Endgame/` | 0a504b13 | CHECKED | 241 |
| 3.10 | `spine-landau` | One-sided prime bounds give a zero-free half-plane | `entireL_ne_zero_of_` | `src/New/Endgame/` | 4cd11fc3 | CHECKED | 2,398 |

# Chapter 4. Theorems A and B (the upper bound)

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 4.1 | `ch2-seesaw` | Seesaw transfers period proportionality | `seesaw_periods` | `src/Lib/Weil/CompactLift/` | f3534e94 | CHECKED | 223 |
| 4.2 | `ch2-root` | Root lemma and the Stepanov count | `TwistingData.root_lemma` | `src/New/TwistedHecke/RootLemma` | db4a2f38 | INFERRED | 170 |
| 4.3 | `ch2-jet-size` | Stirling monotonicity with error | `Data.jetSize_le_add` | `src/New/Columns/SizeEstimates` | 6e092f29 | EXPLAINED | 61 |
| 4.4 | `ch2-poisson` | One-sided Poisson induction | `Filling.one_sided_poisson` | `src/New/Filling/GlobalSieve.lean:92` | 371ffcd2 | CHECKED | 71 |
| 4.5 | `spine-crude` | Crude bound for main height and remainder | `Data.abs_mainHeight_add_` | `src/New/Endgame/ShortAndEnough` | 76029a30 | CHECKED | 69 |
| 4.6 | `ch2-jet-exponent` | Local jet-exponent lower bound | `Data.le_jetExponent` | `src/New/Columns/JetExponentBound` | b2619632 | CHECKED | 218 |
| 4.7 | `ch2-short-span` | Short ramified columns span | `Data.span_short_` | `src/New/Columns/ChainValuation.lean` | b2d623d2 | CHECKED | 60 |
| 4.8 | `ch2-sieve` | Positive-kernel sieve | `Filling.sieve` | `src/New/Filling/GlobalSieve.lean:172` | 749a62a5 | CHECKED | 179 |
| 4.9 | `spine-A` | Theorem A: short forms | `Data.short_forms` | `src/New/Endgame/ShortAndEnough.lean:138` | 3a093d8d | EXPLAINED | 262 |
| 4.10 | `ch2-energy` | Main-term energy bound | `Filling.energy_fixingSet_le` | `src/New/Filling/Moments.lean:105` | 90c783f1 | CHECKED | 3,245 |
| 4.11 | `spine-B` | Theorem B: enough forms | `Data.enough_forms` | `src/New/Endgame/ShortAndEnough.lean` | aa0a3624 | EXPLAINED | 65 |
| 4.12 | `spine-family` | Family lemma: Theorems A and B together | `Data.exists_family_` | `src/New/Endgame/LongForms.lean` | bfe6c85f | EXPLAINED | 68 |

# Chapter 5. Theorem C (the lower bound)

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 5.1 | `ch3-exchange` | Exchange of theta integrals | `exchange_theorem` | `src/New/Exchange/ExchangeTheorem` | 7c297f4d | CHECKED | 31,741 |
| 5.2 | `ch3-ribet` | Ribet’s method to first order | `ribet_first_order` | `src/New/Selmer/RibetFirstOrder.lean` | 24472fde | CHECKED | 2,888 |
| 5.3 | `ch3-low-jumps` | Few low jumps | `Lift.KummerChart.few_low_` | `src/New/Lift/ExponentTheorems.lean:69` | 6f7ea6e2 | INFERRED | 82 |
| 5.4 | `ch3-one-determinant` | One determinant inequality | `one_determinant` | `src/New/Heights/OneDeterminant.lean` | 87a5698a | CHECKED | 76 |
| 5.5 | `spine-product-formula` | Finite rational product formula | `log_product_formula` | `src/New/Heights/Heights.lean:28` | ac82d1c6 | EXPLAINED | 58 |
| 5.6 | `ch3-one-square` | Lift and descent square law | `one_square` | `src/New/Exchange/OneSquare.lean:59` | 5ef8d20c | CHECKED | 2,594 |
| 5.7 | `ch3-sparse-cups` | Sparse thick letters bound cup products | `Lift.KummerChart.` | `src/New/Lift/SparseThickLetters` | e1118882 | INFERRED | 75 |
| 5.8 | `ch3-height-nonneg` | Product formula nonnegativity | `HeightLe.nonneg` | `src/New/Heights/Heights.lean:65` | 1c70778f | CHECKED | 77 |
| 5.9 | `spine-volume` | Chain volume is a product of lift volumes | `Data.volume_iota_eq_prod_` | `src/New/Rows/RowVolume.lean` | 98ca9da9 | EXPLAINED | 2,682 |
| 5.10 | `spine-crude-rows` | Crude rows span | `Data.crude_rows` | `src/New/Exchange/CrudeRows.lean:191` | 29498202 | INFERRED | 72 |
| 5.11 | `ch3-twist` | One twist makes all Selmer groups short | `exists_mFoldTwist_` | `src/New/Selmer/TwistForRows.lean` | 53bc5a8b | INFERRED | 72 |
| 5.12 | `ch3-volume-rows` | Height of the twisted row determinant | `Data.heightLe_volume_rows` | `src/New/Endgame/LongForms.lean` | b33cb29e | CHECKED | 64 |
| 5.13 | `spine-fit` | Fit families of twists exist | `exists_isFitFamily` | `src/New/Selmer/FitTwistsExist.lean:24` | 4172b7be | INFERRED | 60 |
| 5.14 | `ch3-lift-ratio` | Cost of one lift | `Data.heightLe_liftVolume_` | `src/New/Rows/LiftVolumeHeight.lean:103` | 81dd0917 | INFERRED | 70 |
| 5.15 | `spine-ratio-sq` | Height of the squared volume ratio | `Data.heightLe_volume_ratio_` | `src/New/Endgame/LongForms.lean` | 5f9bb54e | CHECKED | 68 |
| 5.16 | `spine-C` | Theorem C: integral forms are long | `Data.integral_forms_long` | `src/New/Endgame/LongForms.lean` | 7e9d17b1 | EXPLAINED | 87 |

# Chapter 6. The endgame: from the main inequality to RH and GRH

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 6.1 | `spine-star` | The main inequality (star) | `star_inequality` | `src/New/Main.lean:121` | 4bd299e1 | EXPLAINED | 529 |
| 6.2 | `spine-one-sided` | One-sided bound for the prime error | `eventually_primeError_le_` | `src/New/Main.lean:149` | 87ce1f5d | EXPLAINED | 94 |
| 6.3 | `spine-grh` | GRH in zero-free half-plane form | `New.grh` | `src/New/Main.lean:174` | 64487008 | CHECKED | 95 |
| 6.4 | `spine-grh-line` | Dirichlet zeros lie on the critical line | `New.zeros_on_line` | `src/New/Main.lean:194` | 4bcb146e | CHECKED | 80 |
| 6.5 | `spine-rh-transfer` | Half-plane nonvanishing implies RH | `New.zeta_zeros_on_line` | `src/New/Main.lean:200` | 10f3fb9e | CHECKED | 72 |
| 6.6 | `spine-rh-full` | Mathlib’s Riemann Hypothesis | `riemannHypothesis` | `src/Main.lean:4` | f1eccbd4 | CHECKED | 93 |
| 6.7 | `spine-rh` | Critical-strip Riemann Hypothesis | `riemannZeta_eq_zero_re` | `src/Main.lean:6` | 91a06865 | EXPLAINED | 52 |

# 2. How the 45 were chosen

1. **Start at the top.** Kimi began at the final theorems in `src/Main.lean` (Mathlib's
   `RiemannHypothesis`) and `src/New/Main.lean` (GRH, zeros on the line) and walked backward
   through what each proof calls.
2. **Follow the author's own split.** The source's `GUIDE.md` organises the proof around one
   main inequality (step 6.1) fed by Theorems A, B and C. Each of those became a chapter.
3. **Stop where textbook material begins.** Each chapter stops at `src/Lib` (69% of the lines:
   standard analysis, number theory and representation theory). Those results are cited, not
   re-explained, as a journal paper would. Only 2 of the 45 steps sit in `Lib`
   (the quadratic twist and the seesaw).
4. **One step per load-bearing declaration.** A declaration became a step if the argument
   visibly depends on it: the outer chain (the "spine", 21 steps) plus the key lemmas behind
   Theorems A, B and C (24 steps, labels `ch1-`, `ch2-`, `ch3-`).
5. **Link each step twice.** Every step records its Lean location at the pinned commit and the
   matching node on Prove2Me, found by walking the platform graph from `Riemann_hypothesis`.
6. **Record the arrows.** The 59 "uses" arrows between steps were classified by checking real
   calls in the code: 19 platform-import, 15 platform-decomposition, 9 transitive, 2
   module-internal, 14 expository-only (`phase2/edge-kinds.json`, explained in docs/07).

# 3. Why it was cut this way

- **Size.** 112,827 lines cannot be translated line by line into something a person reads.
  The spine is 1,917 lines (1.7%); the rest is the machinery behind A, B and C and the library.
- **Checkability.** One step equals one Lean location, so a referee can check each paragraph
  of prose against one piece of code, and the grade says whether anyone has.
- **Reuse of what is standard.** Stopping at `src/Lib` keeps the paper about the new argument,
  not about re-proving textbook results.
- **A known worklist.** Every step not yet CHECKED is a named, located task (section 4).

# 4. What is still open, step by step

**INFERRED (no full derivation yet), 7 steps:**

- 4.2 `ch2-root`: Root lemma and the Stepanov count (`src/New/TwistedHecke/`)
- 5.3 `ch3-low-jumps`: Few low jumps (`src/New/Lift/`)
- 5.7 `ch3-sparse-cups`: Sparse thick letters bound cup products (`src/New/Lift/`)
- 5.10 `spine-crude-rows`: Crude rows span (`src/New/Exchange/CrudeRows.`)
- 5.11 `ch3-twist`: One twist makes all Selmer groups short (`src/New/Selmer/TwistForRows.`)
- 5.13 `spine-fit`: Fit families of twists exist (`src/New/Selmer/`)
- 5.14 `ch3-lift-ratio`: Cost of one lift (`src/New/Rows/`)

**EXPLAINED, 11 steps.** Seven of them have a stored entry under 100 words:
- 4.3 `ch2-jet-size` (61 words)
- 4.11 `spine-B` (65 words)
- 4.12 `spine-family` (68 words)
- 5.5 `spine-product-formula` (58 words)
- 5.16 `spine-C` (87 words)
- 6.2 `spine-one-sided` (94 words)
- 6.7 `spine-rh` (52 words)

An eight-part explanation (docs/06) cannot fit in under 100 words, so either the explanation
lives in a separate file or the grade is too generous. ANALYSIS: to be checked when the phase 6
files are downloaded; until then treat these 7 as CHECKED at best.

**Largest derivations (the hard parts, closed in phases 4 and 5):**

- 5.1 `ch3-exchange`: 31,741 words
- 4.10 `ch2-energy`: 3,245 words
- 3.6 `ch1-quad-twist`: 3,081 words
- 5.2 `ch3-ribet`: 2,888 words
- 5.9 `spine-volume`: 2,682 words
- 5.6 `ch3-one-square`: 2,594 words
- 3.10 `spine-landau`: 2,398 words
- 3.8 `spine-data`: 2,150 words
