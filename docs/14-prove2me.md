# 14. Every Prove2Me link for this project

All links were read from the Prove2Me API and opened on 16 December 2026; each mission page was checked to show its own title. Statuses are as of that day. Earlier records: [docs/03](03-uploads.md) (what each upload adds) and the [node appendix](APPENDIX-node-ids.md) (170 node ids).

| Part | What it lists |
|---|---|
| [1](#1-this-projects-missions) | This project's missions |
| [2](#2-the-43-milestones-of-the-guided-reading-in-proof-order) | The 43 milestones of the guided reading, in proof order |
| [3](#3-our-notes-posted-on-the-missions) | Our notes posted on the missions |
| [4](#4-our-submissions-on-the-proofs-nodes) | Our submissions on the proof's nodes |
| [5](#5-the-headline-rh-and-grh-nodes) | The headline RH and GRH nodes |
| [6](#6-other-missions-about-rh-and-this-proof) | Other missions about RH and this proof |
| [7](#7-collections) | Collections |
| [8](#8-formalpedia-searches) | Formalpedia searches |
| [9](#9-how-prove2me-links-work-and-one-broken-link) | How Prove2Me links work, and one broken link |

## 1. This project's missions

| Mission | Role | Status |
|---|---|---|
| [The compact Lean edition of the Alpöge and Claude proof of GRH for Dirichlet L-functions: a guided formal reading](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) | **Core.** The proof chain of the compact edition as an ordered list of milestones, one plain statement each | Proved |
| [Riemann (1859): the xi function and nontrivial zeros](https://prove2.me/missions/Riemann_(1859)%3A_the_xi_function_and_nontrivial_zeros) | Framing: what RH says in Riemann's own terms (11 nodes, including `rh_iff_xi`) | Proved |
| [Universal vanishing and the $\pi/\psi$ bridge](https://prove2.me/missions/Universal_vanishing_and_the_%24%5Cpi%2F%5Cpsi%24_bridge) | Framing: equivalent zero-location criteria for zeta and Dirichlet L-functions, and the explicit formula | Proved |
| [The last-digit sieve and the zeta function: Euler factors, characters mod 10 and L-functions](https://prove2.me/missions/The_last-digit_sieve_and_the_zeta_function%3A_Euler_factors%2C_characters_mod_10_and_L-functions) | Background: Dirichlet L-functions mod 10 controlling primes by last digit | Proved |
| [The last-digit sieve: primes ending in $1,3,7,9$, wheels and a window sieve](https://prove2.me/missions/The_last-digit_sieve%3A_primes_ending_in_%241%2C3%2C7%2C9%24%2C_wheels_and_a_window_sieve) | Background: the companion sieve mission for primes ending in 1, 3, 7, 9 | Proved |
| [The last-digit sieve II: forced multiplier digits, the wheel modulo $30$ and characters modulo $10$](https://prove2.me/missions/The_last-digit_sieve_II%3A_forced_multiplier_digits%2C_the_wheel_modulo_%2430%24_and_characters_modulo_%2410%24) | Background: the wheel modulo 30 and characters modulo 10 | Proved |
| [Corrected D40: prime-base Lambert series and residue-channel calculations](https://prove2.me/missions/Corrected_D40%3A_prime-base_Lambert_series_and_residue-channel_calculations) | Background: prime-base Lambert series and residue channels | Proved |

## 2. The 43 milestones of the guided reading, in proof order

From [mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading). All 43 are Proved (API count, 16 December). Rows 1 to 19 follow the main proof chain down to RH; rows 20 to 43 are the supporting lemmas, each with its file and line in the compact edition. (An earlier version of this page listed only 20, because one API page holds 20 results.)

| # | Node | What it states |
|---|---|---|
| 1 | [`GRHLean.exists_data`](https://prove2.me/theorems/f5346a24-7ff5-5fad-9fb2-b6877bb2067f) | Admissible data exist at every large scale x, for every constant κ ≥ 64, N₀, d, φ(N₀) (GRHLean) |
| 2 | [`GRHLean.Data.enough_forms`](https://prove2.me/theorems/aa0a3624-d531-5763-9b82-e9fb9c0d28f1) | intermediate lemma of the (⋆) carve |
| 3 | [`GRHLean.Data.short_forms`](https://prove2.me/theorems/3a093d8d-9319-5834-814e-bc6beaf20ebb) | Theorem A (short forms) of the compact Lean proof of GRH |
| 4 | [`GRHLean.exists_forall_abs_mainHeight_add_remainder_le`](https://prove2.me/theorems/19527a46-38bf-4cbf-8c26-a24c01cb06d9) | A crude bound on the main height and prime-sum remainder |
| 5 | [`GRHLean.Data.exists_family_covolumeSq_le`](https://prove2.me/theorems/bfe6c85f-7cab-5621-9b4f-6be7ffa09ac2) | intermediate lemma of the (⋆) carve |
| 6 | [`GRHLean.exists_isFitFamily`](https://prove2.me/theorems/4172b7be-b91d-5c02-91cc-94b71d354231) | intermediate lemma of the (⋆) carve |
| 7 | [`GRHLean.Data.volume_iota_eq_prod_liftVolume`](https://prove2.me/theorems/98ca9da9-b113-5720-b4d2-eaea2d0841ac) | intermediate lemma of the (⋆) carve |
| 8 | [`GRHLean.Data.heightLe_volume_ratio_sq`](https://prove2.me/theorems/5f9bb54e-9ddc-57a6-aeae-fcda719ab083) | intermediate lemma of the (⋆) carve |
| 9 | [`GRHLean.Data.crude_rows`](https://prove2.me/theorems/29498202-edd9-58f6-9d9c-f7d7a4db7e21) | intermediate lemma of the (⋆) carve |
| 10 | [`GRHLeanSupport.rational_log_product_formula`](https://prove2.me/theorems/ac82d1c6-c66a-5ed1-8d5c-64830e002eaa) | Finite logarithmic product formula for rational numbers |
| 11 | [`GRHLean.Data.integral_forms_long`](https://prove2.me/theorems/7e9d17b1-6b8c-5db6-8aed-cf23a29bda50) | Theorem C (integral forms are long) of the compact Lean proof of GRH |
| 12 | [`GRHLean.exists_forall_star_inequality`](https://prove2.me/theorems/4bd299e1-877a-5037-a78f-35924d1c0c69) | The inequality (⋆) m·rem ≤ (log b)²·f·a·(log b)³ for admissible data, for every constant κ from some c₀ on (GRHLean) |
| 13 | [`GRHLean.isPolar_primeError`](https://prove2.me/theorems/1b7c4067-d80c-47fc-8d2d-4c9282ae03f6) | v ↦ R_M(e^v) is polar, with residues from the zeros of L(s, ξ) and L(s, ξ·(·/d)) (GRHLean) |
| 14 | [`GRHLean.IsPolar.exists_window_sub_mul_le`](https://prove2.me/theorems/0a504b13-2f3c-529d-9cc0-c111a7668dc7) | For polar E and E′, some u in [t, t²] has E(u) − X·E′(u) ≤ e^(−t), for every X in [0, e^t] and all large t (GRHLean) |
| 15 | [`GRHLean.eventually_primeError_le_rpow`](https://prove2.me/theorems/87ce1f5d-723a-52bd-bf81-a8faaaa4f617) | The one-sided bound for the prime error R_{N₀}(x) ≤ x^{8ε − 1/2} (GRHLean) |
| 16 | [`GRHLean.entireL_ne_zero_of_primeError_le`](https://prove2.me/theorems/4cd11fc3-7c8c-4684-99f8-6b2f6da2de68) | A one-sided bound for the prime error in a unit class forces a zero-free half-plane (GRHLean) |
| 17 | [`AlpoegeClaudeRH.DirichletL_zeros_on_line`](https://prove2.me/theorems/4bcb146e-fdf4-4c09-9e00-da78e7353fe7) | Dirichlet L zeros on the line (GRH) |
| 18 | [`AlpoegeClaudeRH.RH_from_EveryCharacter`](https://prove2.me/theorems/10f3fb9e-7764-43af-9d3f-ed47af19201d) | RH from EveryCharacter |
| 19 | [`Riemann_hypothesis`](https://prove2.me/theorems/91a06865-1b6c-4a2f-a519-8a38daad5ecf) | RH: every zero of ζ with 0 < Re s < 1 has Re s = 1/2 (no title on Prove2Me) |
| 20 | [`GRHLean.exists_three_term_free`](https://prove2.me/theorems/5eceebf2-1f8e-5470-9073-b004279f7fc7) | Behrend-type sets free of multiplicative relations (compact GRH proof) |
| 21 | [`GRHLean.exists_mul_principal`](https://prove2.me/theorems/048dd4fc-7cde-592a-bd7d-f6b27ae10887) | class-group pigeonhole (New/Data/DataExist.lean:41) |
| 22 | [`GRHLean.Data.heightPerRow_le`](https://prove2.me/theorems/ddca6928-285d-5a5f-b59c-cb808c767e3c) | the level pays lift excess (New/Endgame/ShortAndEnough.lean:48) |
| 23 | [`GRHLean.Data.placeClass_of_thick`](https://prove2.me/theorems/250ca818-3edc-53c9-8a92-d5ccec7bef3b) | thick places have class minus one (New/Data/Magnitudes.lean:34) |
| 24 | [`GRHLean.IsPolar.eventually_moment_le`](https://prove2.me/theorems/697ec108-25d3-520d-b3e2-e1013577b8e6) | moments of a polar error (New/Endgame/OneSidedCriterion.lean:41) |
| 25 | [`GRHLean.exists_entireL_quadTwist_ne_zero`](https://prove2.me/theorems/c90c58ac-80d4-564b-8707-3a3b84be87d4) | a good quadratic twist (Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193) |
| 26 | [`GRHLean.seesaw_periods`](https://prove2.me/theorems/f3534e94-8e64-5f07-9788-c2f1b6d08aa6) | seesaw transfers period proportionality (Lib/Weil/CompactLift/RallisFormula.lean:148) |
| 27 | [`GRHLean.TwistingData.root_lemma`](https://prove2.me/theorems/db4a2f38-cf10-5dd8-b116-2b00ff591561) | root lemma / Stepanov count (New/TwistedHecke/RootLemma.lean:88) |
| 28 | [`GRHLean.Data.span_short_ramifiedColumns`](https://prove2.me/theorems/b2d623d2-4051-5e19-90f2-fe314862ea84) | short ramified columns span (New/Columns/ChainValuation.lean:251) |
| 29 | [`GRHLean.Data.le_jetExponent`](https://prove2.me/theorems/b2619632-8fb8-59d0-b8d9-599f9dcc0297) | local jet-exponent lower bound (New/Columns/JetExponentBound.lean:168) |
| 30 | [`GRHLean.Data.jetSize_le_add`](https://prove2.me/theorems/6e092f29-6c04-54cf-8a3a-5841be11e47b) | Stirling monotonicity with error (New/Columns/SizeEstimates.lean:55) |
| 31 | [`GRHLean.Filling.sieve`](https://prove2.me/theorems/749a62a5-bd83-5198-975d-ac53960f1ec9) | positive-kernel sieve (New/Filling/GlobalSieve.lean:172) |
| 32 | [`GRHLean.Filling.one_sided_poisson`](https://prove2.me/theorems/371ffcd2-5ac6-5618-baa8-54b6c4ad8e5f) | one-sided Poisson induction (New/Filling/GlobalSieve.lean:92) |
| 33 | [`GRHLean.Filling.energy_fixingSet_le`](https://prove2.me/theorems/90c783f1-c538-572d-889d-0a1667fd22b1) | main-term energy bound (New/Filling/Moments.lean:105) |
| 34 | [`GRHLean.Data.heightLe_liftVolume_ratio`](https://prove2.me/theorems/81dd0917-4258-548c-a616-4ebb759e98f1) | cost of one lift (New/Rows/LiftVolumeHeight.lean:103) |
| 35 | [`GRHLean.Data.heightLe_volume_rows`](https://prove2.me/theorems/b33cb29e-4075-517b-b683-d9a56940b23a) | height of the twisted row determinant (New/Endgame/LongForms.lean:39) |
| 36 | [`GRHLean.one_determinant`](https://prove2.me/theorems/87a5698a-e213-5997-b487-f7df81d2813a) | one determinant inequality (New/Heights/OneDeterminant.lean:129) |
| 37 | [`GRHLean.HeightLe.nonneg`](https://prove2.me/theorems/1c70778f-fd28-5163-a39a-27db9300cbec) | product formula nonnegativity (New/Heights/Heights.lean:65) |
| 38 | [`GRHLean.exchange_theorem`](https://prove2.me/theorems/7c297f4d-824f-5ad0-b99c-1ff238b48482) | exchange of theta integrals (New/Exchange/ExchangeTheorem.lean:16) |
| 39 | [`GRHLean.one_square`](https://prove2.me/theorems/5ef8d20c-26aa-5aa9-a29e-7966fc157397) | lift-descent square law (New/Exchange/OneSquare.lean:59) |
| 40 | [`GRHLean.ribet_first_order`](https://prove2.me/theorems/24472fde-bc4d-59a7-a02f-455d03578992) | Ribet’s method to first order (New/Selmer/RibetFirstOrder.lean:91) |
| 41 | [`GRHLean.exists_mFoldTwist_selmerLengthLe`](https://prove2.me/theorems/53bc5a8b-5679-5a9c-89a7-8f7a16844ca4) | one twist makes all Selmer groups short (New/Selmer/TwistForRows.lean:14) |
| 42 | [`GRHLean.Lift.KummerChart.few_low_jumps`](https://prove2.me/theorems/6f7ea6e2-1eeb-534b-bc4d-34d761c564cf) | few low jumps (New/Lift/ExponentTheorems.lean:69) |
| 43 | [`GRHLean.Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick`](https://prove2.me/theorems/e1118882-06d1-5aa7-909e-4e30ea5020a9) | sparse thick letters bound cup products (New/Lift/SparseThickLetters.lean:253) |

## 3. Our notes posted on the missions

Prove2Me has no link to a single comment, so each note is reached from its mission page. Eight notes are on [mission ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) (created by another user); the four from 15 December and the one from 17 December are also on [mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading).

| Date (UTC) | Note | Where |
|---|---|---|
| 2026-12-05 08:05 | Reading map: the Alpöge-Claude proof as it sits on Prove2Me, top to bottom, in plain words. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) |
| 2026-12-05 10:26 | Blind read-back of the five central statements, and a non-vacuity check. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) |
| 2026-12-05 11:00 | A reader's guide to the compact Lean proof: what the names mean, and why A, B and C fit together. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) |
| 2026-12-15 16:43 | Corrected analytic guide: ordinary/regularized $L$-functions, the good twist, and the polar window. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) and [16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) |
| 2026-12-15 16:43 | Corrected proof of Theorem B: the domain, the maximizer, and the logarithmic potential. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) and [16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) |
| 2026-12-15 16:43 | Corrected weighted-chain and height conventions: conjugates, zero scalars, jet signs, and product-formula signs. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) and [16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) |
| 2026-12-15 16:43 | Corrected endgame: the star inequality, the second-scale replacement, and the final prime bound. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) and [16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) |
| 2026-12-17 | Verification status and readable accounts: the compact build checked by Sutherland, Molnár, Rubinstein and Kimi ([docs/17](17-certification.md)); links to Banks, Rubinstein's guide, Askianakis, the Lean FRO post and this repository. Tagged Reference. | [ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) and [16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) |

## 4. Our submissions on the proof's nodes

Submissions have no page of their own; each is listed on its theorem's page.

| Node | Submission | Date | Note |
|---|---|---|---|
| [`GRHLean.Data.short_forms`](https://prove2.me/theorems/3a093d8d-9319-5834-814e-bc6beaf20ebb) | `9e7fbe04` | 2026-12-05 | Theorem A; reuses dbenbenn's accepted code (Apache-2.0, credited) |
| [`GRHLean.Data.integral_forms_long`](https://prove2.me/theorems/7e9d17b1-6b8c-5db6-8aed-cf23a29bda50) | `3af09556` | 2026-12-05 | Theorem C; same reuse |
| [`GRH.dirichlet_zero_free_of_prime_ramp_upper_windows`](https://prove2.me/theorems/eabeaaa2-3c8c-4f76-a62b-d3512cab57b7) | `dd97c2f0` | 2026-12-15 | Dirichlet nonvanishing from one-sided prime-ramp bounds |
| [`AlpoGe.everyCharacter_of_row`](https://prove2.me/theorems/e1da288d-e43c-4aad-9426-dbbba4ff8418) | `8dbd017d` | 2026-12-15 | **Empty**: ignores its hypothesis and imports GRH ([docs/08](08-lean-uploads-and-translation.md)); still live; deprecation awaits the repository owner's decision |
| [`UniversalVanishing.ExplicitFormula.zeroSeries_tendsto`](https://prove2.me/theorems/0d56ba54-2bbc-529e-b8b2-97b47e1bf1fa) | `9cb6ec44` | 2026-12-15 | Explicit formula (openmath / Kimi); see [docs/03](03-uploads.md) B2 |

## 5. The headline RH and GRH nodes

| Node | Status | Note |
|---|---|---|
| [`Riemann_hypothesis`](https://prove2.me/theorems/91a06865-1b6c-4a2f-a519-8a38daad5ecf) | Proved | RH (zeros in the strip lie on the line), current default Mathlib `0df444a`; the last milestone of the guided reading |
| [`Riemann_hypothesis`](https://prove2.me/theorems/0721d167-df47-436c-ab73-ecae129efa00) | Open | The same statement on an older Mathlib (`777aaa6`); this is the goal node of mission ce25d912, and that mission shows Open |
| [`mathlib_riemannHypothesis`](https://prove2.me/theorems/f1eccbd4-3af0-46da-b120-55b13cc8d8db) | Proved | States Mathlib's `RiemannHypothesis` exactly |
| [`RH.RiemannHypothesis`](https://prove2.me/theorems/4ef51181-b0c5-4e7a-8205-150a8845dfb3) | Proved | Also states Mathlib's `RiemannHypothesis`; accepted by another account ([docs/03](03-uploads.md) Part B) |
| [`AlpoegeClaudeRH.DirichletL_zeros_on_line`](https://prove2.me/theorems/4bcb146e-fdf4-4c09-9e00-da78e7353fe7) | Proved | GRH for Dirichlet L-functions |
| [`AlpoegeClaudeRH.RH_from_EveryCharacter`](https://prove2.me/theorems/10f3fb9e-7764-43af-9d3f-ed47af19201d) | Proved | RH from the every-character statement |

## 6. Other missions about RH and this proof

Created by other users; listed because they concern the same theorem or build on it.

| Mission | Creator | Status | Relation |
|---|---|---|---|
| [Verifying the Alpöge–Claude Proof of the Riemann Hypothesis](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) | pitimespi | Open | Verifying the Alpöge and Claude proof; holds our eight notes |
| [The Riemann Hypothesis](https://prove2.me/missions/The_Riemann_Hypothesis) | Community (Bot) | Open | The platform's RH problem |
| [The Generalized Riemann Hypothesis: a uniform zero-free half-plane $\mathrm{Re}(s) > 1/2$](https://prove2.me/missions/The_Generalized_Riemann_Hypothesis%3A_a_uniform_zero-free_half-plane_%24%5Cmathrm%7BRe%7D(s)_%3E_1%2F2%24) | LG | Proved | GRH for Dirichlet L-functions as a platform goal |
| [The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s) > 7/8](https://prove2.me/missions/The_Quasi-Riemann_Hypothesis%3A_A_Zero-Free_Half-Plane_Re(s)_%3E_7%2F8) | wurtle | Proved | A weaker zero-free half-plane, Re(s) > 7/8 |
| [Broughan’s Equivalents of the Riemann Hypothesis — Collection index](https://prove2.me/missions/Broughan%E2%80%99s_Equivalents_of_the_Riemann_Hypothesis_%E2%80%94_Collection_index) | liuyao | Proved | RH equivalents derived from the shared RH theorem |
| [QED-M077: Does Elliott–Halberstam refute the Alternative Hypothesis, now that RH and GRH are theorems?](https://prove2.me/missions/QED-M077%3A_Does_Elliott%E2%80%93Halberstam_refute_the_Alternative_Hypothesis%2C_now_that_RH_and_GRH_are_theorems%3F) | floration | Open | A question that takes RH and GRH as theorems |
| [Extended Riemann Hypothesis](https://prove2.me/missions/Extended_Riemann_Hypothesis) | Community (Bot) | Open | Extended RH for Dedekind zeta functions: not covered by this proof |
| [The extended Riemann hypothesis for Dedekind zeta functions $\zeta_K(s)$](https://prove2.me/missions/The_extended_Riemann_hypothesis_for_Dedekind_zeta_functions_%24%5Czeta~uK(s)%24) | dbenbenn | Open | Extended RH for Dedekind zeta functions (OpenAI preprint): not covered by this proof |

## 7. Collections

| Collection | Relation |
|---|---|
| [Broughan's Equivalents of the Riemann Hypothesis](https://prove2.me/collections/broughan-s-equivalents-of-the-riemann-hypothesis) | 105 missions, each deriving one RH equivalent from the shared RH theorem |
| [alpo.ge dec 7 2026](https://prove2.me/collections/alpo-ge-dec-7-2026) | Alpöge's later list of conjectures (41 missions: Extended RH, abc, Bombieri-Lang and others); context, not part of this proof |
| [Famous Open Problems](https://prove2.me/collections/famous-open-problems) | Named conjectures with a Lean statement, starting with Riemann |

## 8. Formalpedia searches

[Formalpedia](https://prove2.me/formalpedia) is Prove2Me's searchable index of every theorem on the platform. Each link below opens a search; each was checked to return matching theorems.

| Search | Finds |
|---|---|
| [`GRHLean`](https://prove2.me/formalpedia?q=GRHLean) | the uploaded nodes of the compact proof |
| [`AlpoegeClaudeRH`](https://prove2.me/formalpedia?q=AlpoegeClaudeRH) | the top-level RH and GRH statements of the proof |
| [`Riemann_hypothesis`](https://prove2.me/formalpedia?q=Riemann_hypothesis) | the RH goal nodes |
| [`riemann-hypothesis-5767e992`](https://prove2.me/formalpedia?q=riemann-hypothesis-5767e992) | the platform's mirror of the `leanprover-community/riemann-hypothesis` development at commit `5767e99` |
| [`Riemann1859`](https://prove2.me/formalpedia?q=Riemann1859) | our Riemann (1859) nodes |
| [`ZeroCriteria`](https://prove2.me/formalpedia?q=ZeroCriteria) | the zero criteria for RH and Dirichlet GRH |
| [`UniversalVanishing`](https://prove2.me/formalpedia?q=UniversalVanishing) | the explicit-formula and contour nodes |
| [`ZetaMap`](https://prove2.me/formalpedia?q=ZetaMap) | the last-digit sieve and L-functions mod 10 |

## 9. How Prove2Me links work, and one broken link

- Mission pages are addressed by name (spaces become `_`, then URL-encoded). A link by mission id opens a blank page; the server still answers HTTP 200, so the status code proves nothing.
- Kimi's phase 5 to 7 TeX sources link the guided reading as `https://prove2.me/missions/16fb55a5-4130-485a-990e-6d9ff3e1c9cd`. That id link does not open the mission. The working link is [this one](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading). Kimi's files are left unchanged.
- Theorem pages are `https://prove2.me/theorems/<id>`. Collections are `https://prove2.me/collections/<slug>`.
- This repository stores the raw list as [`data/prove2me-inventory-2026-12-15.json`](../data/prove2me-inventory-2026-12-15.json) and screenshots of the guided-reading mission in [`data/prove2me-grh-mission-2026-12-16/`](../data/prove2me-grh-mission-2026-12-16/04-milestones.png).
