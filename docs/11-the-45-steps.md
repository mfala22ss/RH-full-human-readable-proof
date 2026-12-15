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
([`openmath-chats/pathway-rh-continuation-raw.json`](../openmath-chats/pathway-rh-continuation-raw.json)). Source of labels, declarations, files and
node ids: the correspondence table in [`phase2/rh-grh-readable-proof.pdf`](../phase2/rh-grh-readable-proof.pdf). Titles: [`phase2/blueprint.pdf`](../phase2/blueprint.pdf).
All grades are Kimi reviewing Kimi; none is a human verdict.

Every declaration name and file below was checked against the source at commit 72fead1 (16 Dec 2026): the named declaration is on the linked line. Kimi's tables had cut off 12 names and gave some files only as a folder; those were completed from the source and agree with the line numbers in the phase 2 paper. One Kimi label was wrong: step 5.7 is `SidePairing.scaledCupBounds_sparse_thick`, not a `Lift.KummerChart` lemma. Each file link opens the file on GitHub at that line.
"Words" is the length of the step's proof text in Kimi's entry file. It shows where the long
derivations are. A short entry is not necessarily weak (some point to a separate report), but see
section 4.

Prove2Me links: `https://prove2.me/theorems/<node id>`. Every node listed is an existing Proved
GRHLean node uploaded by other accounts; nothing here was newly proved on Prove2Me.

# Chapter 3. The data and the analytic inputs

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 3.1 | `ch1-behrend` | Behrend-free set | [`exists_three_term_free`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L20) | [src/New/Data/DataExist.lean:20](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L20) | [5eceebf2](https://prove2.me/theorems/5eceebf2-1f8e-5470-9073-b004279f7fc7) | CHECKED | 78 |
| 3.2 | `ch1-class-group` | Class-group pigeonhole | [`exists_mul_principal`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L41) | [src/New/Data/DataExist.lean:41](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L41) | [048dd4fc](https://prove2.me/theorems/048dd4fc-7cde-592a-bd7d-f6b27ae10887) | CHECKED | 46 |
| 3.3 | `ch1-place-thick` | Thick places have residue class minus one | [`Data.placeClass_of_thick`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/Magnitudes.lean#L34) | [src/New/Data/Magnitudes.lean:34](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/Magnitudes.lean#L34) | [250ca818](https://prove2.me/theorems/250ca818-3edc-53c9-8a92-d5ccec7bef3b) | CHECKED | 55 |
| 3.4 | `ch1-height-row` | The level prime pays the lift excess | [`Data.heightPerRow_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L48) | [src/New/Endgame/ShortAndEnough.lean:48](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L48) | [ddca6928](https://prove2.me/theorems/ddca6928-285d-5a5f-b59c-cb808c767e3c) | CHECKED | 80 |
| 3.5 | `ch1-moments` | Moments of a polar error | [`IsPolar.eventually_moment_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L41) | [src/New/Endgame/OneSidedCriterion.lean:41](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L41) | [697ec108](https://prove2.me/theorems/697ec108-25d3-520d-b3e2-e1013577b8e6) | CHECKED | 73 |
| 3.6 | `ch1-quad-twist` | A good quadratic twist | [`exists_entireL_quadTwist_ne_zero`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L193) | [src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L193) | [c90c58ac](https://prove2.me/theorems/c90c58ac-80d4-564b-8707-3a3b84be87d4) | CHECKED | 3,081 |
| 3.7 | `spine-polar` | The prime error is polar | [`isPolar_primeError`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean#L69) | [src/New/Endgame/PrimeError.lean:69](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean#L69) | [1b7c4067](https://prove2.me/theorems/1b7c4067-d80c-47fc-8d2d-4c9282ae03f6) | CHECKED | 350 |
| 3.8 | `spine-data` | Admissible data exist at every large scale | [`exists_data`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L49) | [src/New/Data/DataExist.lean:49](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L49) | [f5346a24](https://prove2.me/theorems/f5346a24-7ff5-5fad-9fb2-b6877bb2067f) | EXPLAINED | 2,150 |
| 3.9 | `spine-window` | A good second scale exists in every long window | [`IsPolar.exists_window_sub_mul_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L73) | [src/New/Endgame/OneSidedCriterion.lean:73](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L73) | [0a504b13](https://prove2.me/theorems/0a504b13-2f3c-529d-9cc0-c111a7668dc7) | CHECKED | 241 |
| 3.10 | `spine-landau` | One-sided prime bounds give a zero-free half-plane | [`entireL_ne_zero_of_primeError_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L28) | [src/New/Endgame/OneSidedCriterion.lean:28](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L28) | [4cd11fc3](https://prove2.me/theorems/4cd11fc3-7c8c-4684-99f8-6b2f6da2de68) | CHECKED | 2,398 |

# Chapter 4. Theorems A and B (the upper bound)

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 4.1 | `ch2-seesaw` | Seesaw transfers period proportionality | [`seesaw_periods`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/CompactLift/RallisFormula.lean#L148) | [src/Lib/Weil/CompactLift/RallisFormula.lean:148](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/CompactLift/RallisFormula.lean#L148) | [f3534e94](https://prove2.me/theorems/f3534e94-8e64-5f07-9788-c2f1b6d08aa6) | CHECKED | 223 |
| 4.2 | `ch2-root` | Root lemma and the Stepanov count | [`TwistingData.root_lemma`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/TwistedHecke/RootLemma.lean#L88) | [src/New/TwistedHecke/RootLemma.lean:88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/TwistedHecke/RootLemma.lean#L88) | [db4a2f38](https://prove2.me/theorems/db4a2f38-cf10-5dd8-b116-2b00ff591561) | INFERRED | 170 |
| 4.3 | `ch2-jet-size` | Stirling monotonicity with error | [`Data.jetSize_le_add`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/SizeEstimates.lean#L55) | [src/New/Columns/SizeEstimates.lean:55](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/SizeEstimates.lean#L55) | [6e092f29](https://prove2.me/theorems/6e092f29-6c04-54cf-8a3a-5841be11e47b) | EXPLAINED | 61 |
| 4.4 | `ch2-poisson` | One-sided Poisson induction | [`Filling.one_sided_poisson`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L92) | [src/New/Filling/GlobalSieve.lean:92](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L92) | [371ffcd2](https://prove2.me/theorems/371ffcd2-5ac6-5618-baa8-54b6c4ad8e5f) | CHECKED | 71 |
| 4.5 | `spine-crude` | Crude bound for main height and remainder | [`Data.abs_mainHeight_add_remainder_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L74) | [src/New/Endgame/ShortAndEnough.lean:74](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L74) | [76029a30](https://prove2.me/theorems/76029a30-aa0c-544c-bc5c-2a045338fe6e) | CHECKED | 69 |
| 4.6 | `ch2-jet-exponent` | Local jet-exponent lower bound | [`Data.le_jetExponent`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/JetExponentBound.lean#L168) | [src/New/Columns/JetExponentBound.lean:168](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/JetExponentBound.lean#L168) | [b2619632](https://prove2.me/theorems/b2619632-8fb8-59d0-b8d9-599f9dcc0297) | CHECKED | 218 |
| 4.7 | `ch2-short-span` | Short ramified columns span | [`Data.span_short_ramifiedColumns`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/ChainValuation.lean#L251) | [src/New/Columns/ChainValuation.lean:251](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/ChainValuation.lean#L251) | [b2d623d2](https://prove2.me/theorems/b2d623d2-4051-5e19-90f2-fe314862ea84) | CHECKED | 60 |
| 4.8 | `ch2-sieve` | Positive-kernel sieve | [`Filling.sieve`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L172) | [src/New/Filling/GlobalSieve.lean:172](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L172) | [749a62a5](https://prove2.me/theorems/749a62a5-bd83-5198-975d-ac53960f1ec9) | CHECKED | 179 |
| 4.9 | `spine-A` | Theorem A: short forms | [`Data.short_forms`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L138) | [src/New/Endgame/ShortAndEnough.lean:138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L138) | [3a093d8d](https://prove2.me/theorems/3a093d8d-9319-5834-814e-bc6beaf20ebb) | EXPLAINED | 262 |
| 4.10 | `ch2-energy` | Main-term energy bound | [`Filling.energy_fixingSet_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/Moments.lean#L105) | [src/New/Filling/Moments.lean:105](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/Moments.lean#L105) | [90c783f1](https://prove2.me/theorems/90c783f1-c538-572d-889d-0a1667fd22b1) | CHECKED | 3,245 |
| 4.11 | `spine-B` | Theorem B: enough forms | [`Data.enough_forms`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L173) | [src/New/Endgame/ShortAndEnough.lean:173](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L173) | [aa0a3624](https://prove2.me/theorems/aa0a3624-d531-5763-9b82-e9fb9c0d28f1) | EXPLAINED | 65 |
| 4.12 | `spine-family` | Family lemma: Theorems A and B together | [`Data.exists_family_covolumeSq_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L78) | [src/New/Endgame/LongForms.lean:78](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L78) | [bfe6c85f](https://prove2.me/theorems/bfe6c85f-7cab-5621-9b4f-6be7ffa09ac2) | EXPLAINED | 68 |

# Chapter 5. Theorem C (the lower bound)

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 5.1 | `ch3-exchange` | Exchange of theta integrals | [`exchange_theorem`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/ExchangeTheorem.lean#L16) | [src/New/Exchange/ExchangeTheorem.lean:16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/ExchangeTheorem.lean#L16) | [7c297f4d](https://prove2.me/theorems/7c297f4d-824f-5ad0-b99c-1ff238b48482) | CHECKED | 31,741 |
| 5.2 | `ch3-ribet` | Ribet’s method to first order | [`ribet_first_order`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/RibetFirstOrder.lean#L91) | [src/New/Selmer/RibetFirstOrder.lean:91](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/RibetFirstOrder.lean#L91) | [24472fde](https://prove2.me/theorems/24472fde-bc4d-59a7-a02f-455d03578992) | CHECKED | 2,888 |
| 5.3 | `ch3-low-jumps` | Few low jumps | [`Lift.KummerChart.few_low_jumps`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/ExponentTheorems.lean#L69) | [src/New/Lift/ExponentTheorems.lean:69](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/ExponentTheorems.lean#L69) | [6f7ea6e2](https://prove2.me/theorems/6f7ea6e2-1eeb-534b-bc4d-34d761c564cf) | INFERRED | 82 |
| 5.4 | `ch3-one-determinant` | One determinant inequality | [`one_determinant`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean#L129) | [src/New/Heights/OneDeterminant.lean:129](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean#L129) | [87a5698a](https://prove2.me/theorems/87a5698a-e213-5997-b487-f7df81d2813a) | CHECKED | 76 |
| 5.5 | `spine-product-formula` | Finite rational product formula | [`log_product_formula`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L28) | [src/New/Heights/Heights.lean:28](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L28) | [ac82d1c6](https://prove2.me/theorems/ac82d1c6-c66a-5ed1-8d5c-64830e002eaa) | EXPLAINED | 58 |
| 5.6 | `ch3-one-square` | Lift and descent square law | [`one_square`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/OneSquare.lean#L59) | [src/New/Exchange/OneSquare.lean:59](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/OneSquare.lean#L59) | [5ef8d20c](https://prove2.me/theorems/5ef8d20c-26aa-5aa9-a29e-7966fc157397) | CHECKED | 2,594 |
| 5.7 | `ch3-sparse-cups` | Sparse thick letters bound cup products | [`SidePairing.scaledCupBounds_sparse_thick`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/SparseThickLetters.lean#L253) | [src/New/Lift/SparseThickLetters.lean:253](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/SparseThickLetters.lean#L253) | [e1118882](https://prove2.me/theorems/e1118882-06d1-5aa7-909e-4e30ea5020a9) | INFERRED | 75 |
| 5.8 | `ch3-height-nonneg` | Product formula nonnegativity | [`HeightLe.nonneg`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L65) | [src/New/Heights/Heights.lean:65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L65) | [1c70778f](https://prove2.me/theorems/1c70778f-fd28-5163-a39a-27db9300cbec) | CHECKED | 77 |
| 5.9 | `spine-volume` | Chain volume is a product of lift volumes | [`Data.volume_iota_eq_prod_liftVolume`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/RowVolume.lean#L37) | [src/New/Rows/RowVolume.lean:37](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/RowVolume.lean#L37) | [98ca9da9](https://prove2.me/theorems/98ca9da9-b113-5720-b4d2-eaea2d0841ac) | EXPLAINED | 2,682 |
| 5.10 | `spine-crude-rows` | Crude rows span | [`Data.crude_rows`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/CrudeRows.lean#L191) | [src/New/Exchange/CrudeRows.lean:191](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/CrudeRows.lean#L191) | [29498202](https://prove2.me/theorems/29498202-edd9-58f6-9d9c-f7d7a4db7e21) | INFERRED | 72 |
| 5.11 | `ch3-twist` | One twist makes all Selmer groups short | [`exists_mFoldTwist_selmerLengthLe`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/TwistForRows.lean#L14) | [src/New/Selmer/TwistForRows.lean:14](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/TwistForRows.lean#L14) | [53bc5a8b](https://prove2.me/theorems/53bc5a8b-5679-5a9c-89a7-8f7a16844ca4) | INFERRED | 72 |
| 5.12 | `ch3-volume-rows` | Height of the twisted row determinant | [`Data.heightLe_volume_rows`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L39) | [src/New/Endgame/LongForms.lean:39](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L39) | [b33cb29e](https://prove2.me/theorems/b33cb29e-4075-517b-b683-d9a56940b23a) | CHECKED | 64 |
| 5.13 | `spine-fit` | Fit families of twists exist | [`exists_isFitFamily`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/FitTwistsExist.lean#L24) | [src/New/Selmer/FitTwistsExist.lean:24](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/FitTwistsExist.lean#L24) | [4172b7be](https://prove2.me/theorems/4172b7be-b91d-5c02-91cc-94b71d354231) | INFERRED | 60 |
| 5.14 | `ch3-lift-ratio` | Cost of one lift | [`Data.heightLe_liftVolume_ratio`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LiftVolumeHeight.lean#L103) | [src/New/Rows/LiftVolumeHeight.lean:103](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LiftVolumeHeight.lean#L103) | [81dd0917](https://prove2.me/theorems/81dd0917-4258-548c-a616-4ebb759e98f1) | INFERRED | 70 |
| 5.15 | `spine-ratio-sq` | Height of the squared volume ratio | [`Data.heightLe_volume_ratio_sq`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L19) | [src/New/Endgame/LongForms.lean:19](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L19) | [5f9bb54e](https://prove2.me/theorems/5f9bb54e-9ddc-57a6-aeae-fcda719ab083) | CHECKED | 68 |
| 5.16 | `spine-C` | Theorem C: integral forms are long | [`Data.integral_forms_long`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L63) | [src/New/Endgame/LongForms.lean:63](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L63) | [7e9d17b1](https://prove2.me/theorems/7e9d17b1-6b8c-5db6-8aed-cf23a29bda50) | EXPLAINED | 87 |

# Chapter 6. The endgame: from the main inequality to RH and GRH

| No. | Label | Step | Lean declaration | Lean file | Prove2Me node | Grade | Words |
|---|---|---|---|---|---|---|---:|
| 6.1 | `spine-star` | The main inequality (star) | [`star_inequality`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121) | [src/New/Main.lean:121](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121) | [4bd299e1](https://prove2.me/theorems/4bd299e1-877a-5037-a78f-35924d1c0c69) | EXPLAINED | 529 |
| 6.2 | `spine-one-sided` | One-sided bound for the prime error | [`eventually_primeError_le_rpow`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L149) | [src/New/Main.lean:149](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L149) | [87ce1f5d](https://prove2.me/theorems/87ce1f5d-723a-52bd-bf81-a8faaaa4f617) | EXPLAINED | 94 |
| 6.3 | `spine-grh` | GRH in zero-free half-plane form | [`New.grh`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L174) | [src/New/Main.lean:174](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L174) | [64487008](https://prove2.me/theorems/64487008-5d46-570d-90a2-6bfbb6e02bb9) | CHECKED | 95 |
| 6.4 | `spine-grh-line` | Dirichlet zeros lie on the critical line | [`New.zeros_on_line`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L194) | [src/New/Main.lean:194](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L194) | [4bcb146e](https://prove2.me/theorems/4bcb146e-fdf4-4c09-9e00-da78e7353fe7) | CHECKED | 80 |
| 6.5 | `spine-rh-transfer` | Half-plane nonvanishing implies RH | [`New.zeta_zeros_on_line`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L200) | [src/New/Main.lean:200](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L200) | [10f3fb9e](https://prove2.me/theorems/10f3fb9e-7764-43af-9d3f-ed47af19201d) | CHECKED | 72 |
| 6.6 | `spine-rh-full` | Mathlib’s Riemann Hypothesis | [`riemannHypothesis`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L4) | [src/Main.lean:4](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L4) | [f1eccbd4](https://prove2.me/theorems/f1eccbd4-3af0-46da-b120-55b13cc8d8db) | CHECKED | 93 |
| 6.7 | `spine-rh` | Critical-strip Riemann Hypothesis | [`riemannZeta_eq_zero_re`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L6) | [src/Main.lean:6](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L6) | [91a06865](https://prove2.me/theorems/91a06865-1b6c-4a2f-a519-8a38daad5ecf) | EXPLAINED | 52 |

# 2. How the 45 were chosen

1. **Start at the top.** Kimi began at the final theorems in [`src/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean) (Mathlib's
   [`RiemannHypothesis`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/RiemannZeta.html#RiemannHypothesis)) and [`src/New/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean) (GRH, zeros on the line) and walked backward
   through what each proof calls.
2. **Follow the author's own split.** The source's `GUIDE.md` organises the proof around one
   main inequality (step 6.1) fed by Theorems A, B and C. Each of those became a chapter.
3. **Stop where textbook material begins.** Each chapter stops at [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib) (69% of the lines:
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
   module-internal, 14 expository-only ([`phase2/edge-kinds.json`](../phase2/edge-kinds.json), explained in [docs/07](07-reading-the-graph.md)).

# 3. Why it was cut this way

- **Size.** 112,827 lines cannot be translated line by line into something a person reads.
  The spine is 1,917 lines (1.7%); the rest is the machinery behind A, B and C and the library.
- **Checkability.** One step equals one Lean location, so a referee can check each paragraph
  of prose against one piece of code, and the grade says whether anyone has.
- **Reuse of what is standard.** Stopping at [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib) keeps the paper about the new argument,
  not about re-proving textbook results.
- **A known worklist.** Every step not yet CHECKED is a named, located task (section 4).

# 4. What is still open, step by step

**INFERRED (no full derivation yet), 7 steps:**

- 4.2 `ch2-root`: Root lemma and the Stepanov count ([src/New/TwistedHecke/RootLemma.lean:88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/TwistedHecke/RootLemma.lean#L88))
- 5.3 `ch3-low-jumps`: Few low jumps ([src/New/Lift/ExponentTheorems.lean:69](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/ExponentTheorems.lean#L69))
- 5.7 `ch3-sparse-cups`: Sparse thick letters bound cup products ([src/New/Lift/SparseThickLetters.lean:253](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/SparseThickLetters.lean#L253))
- 5.10 `spine-crude-rows`: Crude rows span ([src/New/Exchange/CrudeRows.lean:191](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/CrudeRows.lean#L191))
- 5.11 `ch3-twist`: One twist makes all Selmer groups short ([src/New/Selmer/TwistForRows.lean:14](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/TwistForRows.lean#L14))
- 5.13 `spine-fit`: Fit families of twists exist ([src/New/Selmer/FitTwistsExist.lean:24](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/FitTwistsExist.lean#L24))
- 5.14 `ch3-lift-ratio`: Cost of one lift ([src/New/Rows/LiftVolumeHeight.lean:103](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LiftVolumeHeight.lean#L103))

**EXPLAINED, 11 steps.** Seven of them have a stored entry under 100 words:
- 4.3 `ch2-jet-size` (61 words)
- 4.11 `spine-B` (65 words)
- 4.12 `spine-family` (68 words)
- 5.5 `spine-product-formula` (58 words)
- 5.16 `spine-C` (87 words)
- 6.2 `spine-one-sided` (94 words)
- 6.7 `spine-rh` (52 words)

An eight-part explanation ([docs/06](06-what-understanding-means.md)) cannot fit in under 100 words, so either the explanation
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
