# STYLE.md: house style for the section reviews

This file governs every section review of the guided reading of the compact proof
([`lsernau/grh-lean`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact) at commit
`72fead102f663d5c7a407964a13dc0cf9d977207`). It applies to the reproduced Sections 1 and 2 and to every later section.
It was written on 16 December 2026 by Claude Code. Every Lean location in it was read in a local
checkout at that commit.

The base standard is the *AMS Style Guide: Journals* (Letourneau and Sharp, American Mathematical
Society, 2017; [ams.org/arc/styleguide](https://www.ams.org/arc/styleguide/index.html)). Where
this file and that guide differ, this file governs.

## 1. Register

1. Write as for a refereed journal in number theory. The reader is a research mathematician who
   does not read Lean.
2. State results in `theorem`, `proposition`, `lemma` or `corollary` environments, and prove them
   in `proof` environments. Use `definition` for definitions and `remark` for commentary. Number
   them by section (Theorem 3.2, Lemma 3.3). Do not use the words "Claim", "Fact" or "Observation"
   as environments.
3. Put no metaphors in statements, titles or step names. A step is named by what it asserts
   (Section 5 gives the names).
4. Do not abbreviate informally: no WLOG, iff, s.t., resp. in running text, w.r.t., RHS or LHS. Write
   "without loss of generality", "if and only if", "such that", "with respect to", "right-hand
   side".
5. Do not use em dashes or en dashes. For ranges, write "Theorems A to C" or use a mathematical
   interval.
6. Use the first person plural ("we") in proofs. Keep exposition separate from proof: heuristic
   explanation goes in a `remark` headed "Heuristic", never inside a proof.

## 2. Status of every claim

Every mathematical assertion has exactly one of the following four forms. An assertion with none of
them does not belong in the text.

| Form | How it appears |
|---|---|
| Proved here | A `proof` environment that is complete relative to earlier numbered results. |
| Cited | Author, title, year, and the exact theorem, proposition or equation number. A textbook result cites the edition and the numbered statement. Until the numbered statement has been checked in the book, use the form *Open dependency* instead. |
| Verified in Lean | The Lean declaration name with its file and line at commit `72fead1`, for example [`src/New/Main.lean:121`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121). Reproduce the Lean statement in mathematical notation. A `remark` headed "Faithfulness" then says whether the prose statement and the Lean statement agree in both directions, and names any hypothesis that one has and the other lacks. |
| Open dependency | An environment `opendep`, numbered like a lemma, stating the precise result that is used and not established here, and where it is used. |

A Lean companion file (such as `section-01.lean`) proves only what it states. Its theorems are
cited as "verified in the companion, Theorem `Section01.name`". A companion theorem whose hypotheses
abstract a source fact does not establish that fact. The fact remains an open dependency unless it
is verified in Lean or proved in the text.

## 3. Notation fixed by the source

Use these symbols with these meanings throughout, and do not reuse them for anything else.

| Symbol | Meaning | Source |
|---|---|---|
| $x$, $x_1$, $b$ | the scales $x = e^{\mathrm{logX}}$, $x_1 = e^{\mathrm{logX_1}}$, $b = e^{\mathrm{logB}}$ of the admissible data | [`src/New/Data/AdmissibleData.lean:22`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/AdmissibleData.lean#L22) and the abbreviations that follow it |
| $s$, $m$, $r$ | the exponent and the two integers of the admissible data, with $m \in [x^{1/2}, 2x^{1/2}]$ and $r \in [x^5, 3x^5]$ | [`src/New/Data/AdmissibleData.lean:25`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/AdmissibleData.lean#L25) |
| $g_0$, $g_1$ | the two distinct primes of the admissible data, $g_i \in [b^{10}, b^{11}]$ | [`src/New/Data/AdmissibleData.lean:27`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/AdmissibleData.lean#L27) |
| $d$ | the row dimension | [`src/New/Main.lean:125`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L125) |
| $L$ | $\log b$ times the budget | [`src/New/Main.lean:126`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L126) |
| $h$ | main height minus $m$ times the remainder, plus $L$ | [`src/New/Main.lean:127`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L127) |
| $\varepsilon$ | the exponent in the zero-free region $\operatorname{Re} s > 1/2 + 8\varepsilon$ | the paper, Section 4 |

Any further symbol is introduced in a `definition` environment before its first use.

## 4. Defined terms

The following words name objects of the Lean development. Each may be used in prose only after a
`definition` environment that states it in mathematical notation and cites its Lean definition.
Terms not in this list and not standard in the literature need their own definition at first use.

| Term | Lean definition | Location |
|---|---|---|
| admissible data | structure `Data` | [`src/New/Data/AdmissibleData.lean:22`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/AdmissibleData.lean#L22) |
| place class | `Parameters.placeClass` | [`src/New/Data/Different.lean:139`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/Different.lean#L139) |
| thick place | field `Data.thick`; see also `Data.thick_eq_neg_one_mod` | [`src/New/Data/AdmissibleData.lean:26`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/AdmissibleData.lean#L26) |
| prime error | `primeError` | [`src/New/Endgame/PrimeError.lean:38`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean#L38) |
| polar (of an error function) | `IsPolar` | [`src/Lib/Analytic/Landau/PolarLandau.lean:34`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/Landau/PolarLandau.lean#L34) |
| main height | `Data.mainHeight` | [`src/New/Endgame/ShortAndEnough.lean:32`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L32) |
| remainder | `Data.remainder` | [`src/New/Endgame/ShortAndEnough.lean:42`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L42) |
| budget | `Data.budget` | [`src/New/Data/AdmissibleData.lean:143`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/AdmissibleData.lean#L143) |
| row dimension | `rowDim` | [`src/New/Trace/GoodIdempotent.lean:121`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Trace/GoodIdempotent.lean#L121) |
| height bound (`HeightLe`) | `HeightLe` | [`src/New/Heights/Heights.lean:21`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L21) |
| lift volume | `liftVolume` | [`src/New/Rows/RowVolume.lean:23`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/RowVolume.lean#L23) |
| jet exponent | `jetExponent` | [`src/New/Columns/JetExponentBound.lean:115`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/JetExponentBound.lean#L115) |
| Kummer chart; jump | `KummerChart` | [`src/New/Lift/ExponentTheorems.lean:44`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/ExponentTheorems.lean#L44) |
| fit family | `IsFitFamily` | [`src/New/Selmer/FitTwists.lean:256`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/FitTwists.lean#L256) |
| entire L-function | `entireL` | [`src/Lib/General/NumberTheory/QuadField.lean:31`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/General/NumberTheory/QuadField.lean#L31) |

Standard terms of the literature (Dirichlet character, Hecke character, theta lift, Selmer group,
cup product, Siegel-Weil formula, Poisson summation, height, product formula) need no definition. On
first use, cite a standard reference for the convention adopted.

## 5. Step names

Each step is referred to by the name below, together with its label in the form "Lemma 3.4
(`ch1-height-row`)". The third column gives the phase 7 title where the name has changed. The fourth
and fifth give the Lean declaration and the line where it is declared.

| Label | Name to use | Phase 7 title, where changed | Lean declaration | Declared at |
|---|---|---|---|---|
| `ch1-behrend` | Behrend's construction of a set without three-term arithmetic progressions | Behrend-free set | `exists_three_term_free` | [`src/New/Data/DataExist.lean:20`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L20) |
| `ch1-class-group` | A pigeonhole argument in the ideal class group | Class-group pigeonhole | `exists_mul_principal` | [`src/New/Data/DataExist.lean:41`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L41) |
| `ch1-place-thick` | The place class of a thick place equals −1 | Thick places have residue class minus one | `Data.placeClass_of_thick` | [`src/New/Data/Magnitudes.lean:34`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/Magnitudes.lean#L34) |
| `ch1-height-row` | Height bound per row | The level prime pays the lift excess | `Data.heightPerRow_le` | [`src/New/Endgame/ShortAndEnough.lean:48`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L48) |
| `ch1-moments` | Moment bounds for polar error functions | Moments of a polar error | `IsPolar.eventually_moment_le` | [`src/New/Endgame/OneSidedCriterion.lean:41`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L41) |
| `ch1-quad-twist` | Existence of a quadratic twist with nonvanishing entire L-function | A good quadratic twist | `exists_entireL_quadTwist_ne_zero` | [`src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L193) |
| `spine-polar` | Polarity of the prime error | The prime error is polar | `isPolar_primeError` | [`src/New/Endgame/PrimeError.lean:69`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean#L69) |
| `ch2-seesaw` | Seesaw duality and proportionality of periods | Seesaw transfers period proportionality | `seesaw_periods` | [`src/Lib/Weil/CompactLift/RallisFormula.lean:148`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/CompactLift/RallisFormula.lean#L148) |
| `ch2-root` | The root lemma and Stepanov's counting bound | Root lemma and the Stepanov count | `TwistingData.root_lemma` | [`src/New/TwistedHecke/RootLemma.lean:88`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/TwistedHecke/RootLemma.lean#L88) |
| `ch2-jet-size` | Monotonicity of the jet size, with error term | Stirling monotonicity with error | `Data.jetSize_le_add` | [`src/New/Columns/SizeEstimates.lean:55`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/SizeEstimates.lean#L55) |
| `ch2-poisson` | One-sided Poisson induction |  | `Filling.one_sided_poisson` | [`src/New/Filling/GlobalSieve.lean:92`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L92) |
| `spine-crude` | Elementary bound for the main height and the remainder | Crude bound for main height and remainder | `Data.abs_mainHeight_add_remainder_le` | [`src/New/Endgame/ShortAndEnough.lean:74`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L74) |
| `ch3-exchange` | Exchange of theta integrals |  | `exchange_theorem` | [`src/New/Exchange/ExchangeTheorem.lean:16`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/ExchangeTheorem.lean#L16) |
| `ch3-ribet` | Ribet's method to first order |  | `ribet_first_order` | [`src/New/Selmer/RibetFirstOrder.lean:91`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/RibetFirstOrder.lean#L91) |
| `ch3-low-jumps` | Bound on the number of low jumps | Few low jumps | `Lift.KummerChart.few_low_jumps` | [`src/New/Lift/ExponentTheorems.lean:69`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/ExponentTheorems.lean#L69) |
| `ch3-one-determinant` | A determinant inequality | One determinant inequality | `one_determinant` | [`src/New/Heights/OneDeterminant.lean:129`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean#L129) |
| `spine-product-formula` | The product formula over the finite places of ℚ | Finite rational product formula | `log_product_formula` | [`src/New/Heights/Heights.lean:28`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L28) |
| `spine-data` | Existence of admissible data at every sufficiently large scale | Admissible data exist at every large scale | `exists_data` | [`src/New/Data/DataExist.lean:49`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L49) |
| `ch2-jet-exponent` | Local lower bound for the jet exponent | Local jet-exponent lower bound | `Data.le_jetExponent` | [`src/New/Columns/JetExponentBound.lean:168`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/JetExponentBound.lean#L168) |
| `spine-window` | Existence of a second scale in every sufficiently long interval | A good second scale exists in every long window | `IsPolar.exists_window_sub_mul_le` | [`src/New/Endgame/OneSidedCriterion.lean:73`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L73) |
| `spine-landau` | Landau-type criterion: a one-sided prime bound implies a zero-free half-plane | One-sided prime bounds give a zero-free half-plane | `entireL_ne_zero_of_primeError_le` | [`src/New/Endgame/OneSidedCriterion.lean:28`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L28) |
| `ch2-short-span` | Short ramified columns span |  | `Data.span_short_ramifiedColumns` | [`src/New/Columns/ChainValuation.lean:251`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/ChainValuation.lean#L251) |
| `ch2-sieve` | A sieve with positive kernel | Positive-kernel sieve | `Filling.sieve` | [`src/New/Filling/GlobalSieve.lean:172`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L172) |
| `ch3-one-square` | Square relation between lift and descent | Lift-descent square law | `one_square` | [`src/New/Exchange/OneSquare.lean:59`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/OneSquare.lean#L59) |
| `ch3-sparse-cups` | Cup-product bounds when thick letters are sparse | Sparse thick letters bound cup products | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick` | [`src/New/Lift/SparseThickLetters.lean:253`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/SparseThickLetters.lean#L253) |
| `ch3-height-nonneg` | Nonnegativity of heights from the product formula | Product formula nonnegativity | `HeightLe.nonneg` | [`src/New/Heights/Heights.lean:65`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L65) |
| `spine-A` | Theorem A (short forms) | Theorem A: short forms | `Data.short_forms` | [`src/New/Endgame/ShortAndEnough.lean:138`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L138) |
| `ch2-energy` | Energy bound for the main term | Main-term energy bound | `Filling.energy_fixingSet_le` | [`src/New/Filling/Moments.lean:105`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/Moments.lean#L105) |
| `spine-volume` | Factorisation of the chain volume into lift volumes | Chain volume is a product of lift volumes | `Data.volume_iota_eq_prod_liftVolume` | [`src/New/Rows/RowVolume.lean:37`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/RowVolume.lean#L37) |
| `spine-crude-rows` | Spanning lemma for crude rows | Crude rows span | `Data.crude_rows` | [`src/New/Exchange/CrudeRows.lean:191`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/CrudeRows.lean#L191) |
| `ch3-twist` | Existence of a twist bounding the length of every Selmer group | One twist makes all Selmer groups short | `exists_mFoldTwist_selmerLengthLe` | [`src/New/Selmer/TwistForRows.lean:14`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/TwistForRows.lean#L14) |
| `spine-B` | Theorem B (enough forms) | Theorem B: enough forms | `Data.enough_forms` | [`src/New/Endgame/ShortAndEnough.lean:173`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L173) |
| `ch3-volume-rows` | Height bound for the twisted row determinant | Height of the twisted row determinant | `Data.heightLe_volume_rows` | [`src/New/Endgame/LongForms.lean:39`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L39) |
| `spine-fit` | Existence of fit families of twists | Fit families of twists exist | `exists_isFitFamily` | [`src/New/Selmer/FitTwistsExist.lean:24`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/FitTwistsExist.lean#L24) |
| `spine-family` | Family lemma (Theorems A and B combined) | Family lemma: Theorems A and B together | `Data.exists_family_covolumeSq_le` | [`src/New/Endgame/LongForms.lean:78`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L78) |
| `ch3-lift-ratio` | Height bound for the ratio of lift volumes | Cost of one lift | `Data.heightLe_liftVolume_ratio` | [`src/New/Rows/LiftVolumeHeight.lean:103`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LiftVolumeHeight.lean#L103) |
| `spine-ratio-sq` | Height bound for the squared volume ratio | Height of the squared volume ratio | `Data.heightLe_volume_ratio_sq` | [`src/New/Endgame/LongForms.lean:19`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L19) |
| `spine-C` | Theorem C (integral forms are long) | Theorem C: integral forms are long | `Data.integral_forms_long` | [`src/New/Endgame/LongForms.lean:63`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L63) |
| `spine-star` | The main inequality (⋆) | The main inequality $(\star)$ | `star_inequality` | [`src/New/Main.lean:121`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121) |
| `spine-one-sided` | One-sided bound for the prime error |  | `eventually_primeError_le_rpow` | [`src/New/Main.lean:149`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L149) |
| `spine-grh` | Dirichlet GRH in zero-free half-plane form | GRH in zero-free half-plane form | `New.grh` | [`src/New/Main.lean:174`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L174) |
| `spine-grh-line` | Zeros of Dirichlet L-functions in the critical strip lie on the critical line | Dirichlet zeros lie on the critical line | `New.zeros_on_line` | [`src/New/Main.lean:194`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L194) |
| `spine-rh-transfer` | Half-plane nonvanishing for Dirichlet L-functions implies the Riemann hypothesis | Half-plane nonvanishing implies RH | `New.zeta_zeros_on_line` | [`src/New/Main.lean:200`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L200) |
| `spine-rh-full` | The Riemann hypothesis as stated in Mathlib | Mathlib’s Riemann Hypothesis | `riemannHypothesis` | [`src/Main.lean:4`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L4) |
| `spine-rh` | Every zero of ζ other than −2, −4, … and s = 1 has real part 1/2 | Critical-strip Riemann Hypothesis | `riemannZeta_eq_zero_re` | [`src/Main.lean:6`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L6) |

Note on `spine-rh`. The phase 7 title "Critical-strip Riemann Hypothesis" does not match the Lean.
`riemannZeta_eq_zero_re` ([`src/Main.lean:6`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L6)) proves `RiemannZetaZerosOnLine`
([`src/Statements.lean:3`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Statements.lean#L3)): every $s$ with $\zeta(s) = 0$, $s \neq 1$ and $s$ not of the form
$-2(n+1)$ has real part $1/2$. There is no hypothesis $0 < \operatorname{Re} s < 1$. Section reviews
must state it in this form.

## 6. Replace these phrases

| Do not write | Write instead |
|---|---|
| "sound", "passes", "holds up" (of a section) | "is correct, conditional on Open dependencies n.1 to n.k", or "contains no error that we have found" |
| "honest", "genuine", "crucially", "it is worth noting", "interestingly" | Delete. State the fact. |
| "pays", "costs", "budget" used figuratively | The inequality itself, for example "contributes at most $\ldots$" |
| "spine", "landmine", "gate", "toy" | "main line of the proof", "point requiring care", "check", "model case" |
| "the Lean shows", "Lean proves" | "is verified in Lean ({declaration}, {file}:{line})" |
| "clearly", "obviously", "trivially" | A one-line reason, or nothing |
| grades EXPLAINED, CHECKED or INFERRED inside mathematics | Keep the grades in the status tables only |

## 7. Check before delivery

1. Every `theorem`, `lemma` and `proposition` either has a `proof`, a citation with a number, or a
   Lean location, or is an `opendep`.
2. Every Lean location opens at the stated line at commit `72fead1`.
3. No word from Section 6's left column, and no em or en dash, appears in the extracted PDF text.
4. Every term from Section 4 has a `definition` before its first use.
5. The companion file compiles, and `#print axioms` reports only `propext`, `Classical.choice` and
   `Quot.sound` for every theorem.
6. The section's README lists every open dependency by number.
