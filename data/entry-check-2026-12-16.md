# Entry check: the 45 steps against the pinned Lean source

Run on 16 Dec 2026 with [`scripts/check_entries.py`](../scripts/check_entries.py) on [`kimi-deliver/phase7/reports/entries.json`](../kimi-deliver/phase7/reports/entries.json) and a local checkout of [lsernau/grh-lean at commit 72fead1](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact) (Mathlib `56a00585`). It checks locations and names only, not meaning. How to read the last column: [docs/12](../docs/12-verification.md), section 2.1.

| Label | Declaration | Given location | Found at given line | Unresolved names in text |
|---|---|---|---|---|
| `ch1-behrend` | `exists_three_term_free` | `src/New/Data/DataExist.lean:20` | yes | none |
| `ch1-class-group` | `exists_mul_principal` | `src/New/Data/DataExist.lean:41` | yes | none |
| `ch1-place-thick` | `Data.placeClass_of_thick` | `src/New/Data/Magnitudes.lean:34` | yes | Data.thick |
| `ch1-height-row` | `Data.heightPerRow_le` | `src/New/Endgame/ShortAndEnough.lean:48` | yes | none |
| `ch1-moments` | `IsPolar.eventually_moment_le` | `src/New/Endgame/OneSidedCriterion.lean:41` | yes | none |
| `ch1-quad-twist` | `exists_entireL_quadTwist_ne_zero` | `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193` | yes | none |
| `spine-polar` | `isPolar_primeError` | `src/New/Endgame/PrimeError.lean:69` | yes | none |
| `ch2-seesaw` | `seesaw_periods` | `src/Lib/Weil/CompactLift/RallisFormula.lean:148` | yes | none |
| `ch2-root` | `TwistingData.root_lemma` | `src/New/TwistedHecke/RootLemma.lean:88` | yes | none |
| `ch2-jet-size` | `Data.jetSize_le_add` | `src/New/Columns/SizeEstimates.lean:55` | yes | none |
| `ch2-poisson` | `Filling.one_sided_poisson` | `src/New/Filling/GlobalSieve.lean:92` | yes | none |
| `spine-crude` | `Data.abs_mainHeight_add_remainder_le` | `src/New/Endgame/ShortAndEnough.lean:74` | yes | none |
| `ch3-exchange` | `exchange_theorem` | `src/New/Exchange/ExchangeTheorem.lean:16` | yes | IntegralFrame.blocks_spec.2.1, Modulus.not_le_star, Set.Operations, c_w, exists_hasPrimeDensity.1, f.realEquiv, h.le_schwartzBruhat, m.2.2, normalization_check.status |
| `ch3-ribet` | `ribet_first_order` | `src/New/Selmer/RibetFirstOrder.lean:91` | yes | A_e, A_i, E_e, I_e, X_i, a_sc, b_e, d_e, i_e, linear_combination, q_0, q_e |
| `ch3-low-jumps` | `Lift.KummerChart.few_low_jumps` | `src/New/Lift/ExponentTheorems.lean:69` | yes | none |
| `ch3-one-determinant` | `one_determinant` | `src/New/Heights/OneDeterminant.lean:129` | yes | none |
| `spine-product-formula` | `log_product_formula` | `src/New/Heights/Heights.lean:28` | yes | none |
| `spine-data` | `exists_data` | `src/New/Data/DataExist.lean:49` | yes | dvd_g_sub_one, exists_prime_window, g_injective, g_mem, m_mem, m_pow, norm_piG, r_mem, s_le, thick_eq_neg_one_mod |
| `ch2-jet-exponent` | `Data.le_jetExponent` | `src/New/Columns/JetExponentBound.lean:168` | yes | none |
| `spine-window` | `IsPolar.exists_window_sub_mul_le` | `src/New/Endgame/OneSidedCriterion.lean:73` | yes | add_le_add_three |
| `spine-landau` | `entireL_ne_zero_of_primeError_le` | `src/New/Endgame/OneSidedCriterion.lean:28` | yes | ne_of_gt |
| `ch2-short-span` | `Data.span_short_ramifiedColumns` | `src/New/Columns/ChainValuation.lean:251` | yes | none |
| `ch2-sieve` | `Filling.sieve` | `src/New/Filling/GlobalSieve.lean:172` | yes | IsAdmissible.prod_band_le_inv_deg, k_le_b, rd_le_b |
| `ch3-one-square` | `one_square` | `src/New/Exchange/OneSquare.lean:59` | yes | none |
| `ch3-sparse-cups` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick` | `src/New/Lift/SparseThickLetters.lean:253` | yes | none |
| `ch3-height-nonneg` | `HeightLe.nonneg` | `src/New/Heights/Heights.lean:65` | yes | none |
| `spine-A` | `Data.short_forms` | `src/New/Endgame/ShortAndEnough.lean:138` | yes | none |
| `ch2-energy` | `Filling.energy_fixingSet_le` | `src/New/Filling/Moments.lean:105` | yes | Filling.le_levelPrime, Fin.val_rev, IsAdmissible.besselEnergy_le, card_chosenPlaces, numerical_sieve_comparison, packetConst_mul_mass_le, pow_chain, small_exponent_bound, sum_prod_type, tail_power_bound, tsum_subtype_support |
| `spine-volume` | `Data.volume_iota_eq_prod_liftVolume` | `src/New/Rows/RowVolume.lean:37` | yes | none |
| `spine-crude-rows` | `Data.crude_rows` | `src/New/Exchange/CrudeRows.lean:191` | yes | none |
| `ch3-twist` | `exists_mFoldTwist_selmerLengthLe` | `src/New/Selmer/TwistForRows.lean:14` | yes | none |
| `spine-B` | `Data.enough_forms` | `src/New/Endgame/ShortAndEnough.lean:173` | yes | none |
| `ch3-volume-rows` | `Data.heightLe_volume_rows` | `src/New/Endgame/LongForms.lean:39` | yes | none |
| `spine-fit` | `exists_isFitFamily` | `src/New/Selmer/FitTwistsExist.lean:24` | yes | none |
| `spine-family` | `Data.exists_family_covolumeSq_le` | `src/New/Endgame/LongForms.lean:78` | yes | none |
| `ch3-lift-ratio` | `Data.heightLe_liftVolume_ratio` | `src/New/Rows/LiftVolumeHeight.lean:103` | yes | none |
| `spine-ratio-sq` | `Data.heightLe_volume_ratio_sq` | `src/New/Endgame/LongForms.lean:19` | yes | none |
| `spine-C` | `Data.integral_forms_long` | `src/New/Endgame/LongForms.lean:63` | yes | none |
| `spine-star` | `star_inequality` | `src/New/Main.lean:121` | yes | none |
| `spine-one-sided` | `eventually_primeError_le_rpow` | `src/New/Main.lean:149` | yes | none |
| `spine-grh` | `New.grh` | `src/New/Main.lean:174` | yes | none |
| `spine-grh-line` | `New.zeros_on_line` | `src/New/Main.lean:194` | yes | none |
| `spine-rh-transfer` | `New.zeta_zeros_on_line` | `src/New/Main.lean:200` | yes | none |
| `spine-rh-full` | `riemannHypothesis` | `src/Main.lean:4` | yes | none |
| `spine-rh` | `riemannZeta_eq_zero_re` | `src/Main.lean:6` | yes | MasulloRH.zero_free_right, Riemann_hypothesis |

Entries: 45. Location mismatches: 0. Entries with unresolved names: 9.
