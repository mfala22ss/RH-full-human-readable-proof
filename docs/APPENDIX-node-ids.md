# Appendix: every node, with its Prove2Me id (read from the API on 2026-12-15)

Theorem pages: search the name at [prove2.me](https://prove2.me) or call `GET https://prove2.me/api/v1/theorems/<id>` with an API token.

Search by namespace also returns nodes by other accounts where names overlap (for example `GlobalTheory.*` under ExplicitFormula); only the namespaces named in `03-uploads.md` are attributed to this account.

Mission links follow the site's own path rule (name with spaces as `_`, URL-encoded), read from its JavaScript bundle on 2026-12-05.

## Missions

| Mission | Link |
|---|---|
| Riemann (1859): the xi function and nontrivial zeros (`067836c4`) | [067836c4-6227-4967-92f7-f38851f3a138](https://prove2.me/missions/Riemann_%281859%29%3A_the_xi_function_and_nontrivial_zeros) |
| The compact Lean edition of the Alpöge and Claude proof of GRH for Dirichlet L-functions: a guided formal reading ([`16fb55a5`](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading)) | [16fb55a5-4130-485a-990e-6d9ff3e1c9cd](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) |
| The last-digit sieve and the zeta function: Euler factors, characters mod 10 and L-functions (`8abc38b1`) | [8abc38b1-2735-4f78-8d66-e83508df6b42](https://prove2.me/missions/The_last-digit_sieve_and_the_zeta_function%3A_Euler_factors%2C_characters_mod_10_and_L-functions) |
| Verifying the Alpöge–Claude Proof of the Riemann Hypothesis (`ce25d912`) | [ce25d912-08b4-4dac-a478-10c0c4203587](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis) |

## `Riemann1859` (11 nodes)

| Name | Status | Id |
|---|---|---|
| `Riemann1859.critical_strip` | Proved | [`737e76d5-0a85-5ab0-affb-21e5e9981877`](https://prove2.me/theorems/737e76d5-0a85-5ab0-affb-21e5e9981877) |
| `Riemann1859.euler_product` | Proved | [`a3e941c5-3bba-5a86-b038-0739bf868b40`](https://prove2.me/theorems/a3e941c5-3bba-5a86-b038-0739bf868b40) |
| `Riemann1859.rh_iff_xi` | Proved | [`efef6321-d2fa-5153-8218-190e916ffbd5`](https://prove2.me/theorems/efef6321-d2fa-5153-8218-190e916ffbd5) |
| `Riemann1859.xi_at_zero` | Proved | [`651ad8b1-4719-573d-9507-f9aafb7313b0`](https://prove2.me/theorems/651ad8b1-4719-573d-9507-f9aafb7313b0) |
| `Riemann1859.xi_entire` | Proved | [`d2997d63-36ba-5972-9b62-a3444ea03b2d`](https://prove2.me/theorems/d2997d63-36ba-5972-9b62-a3444ea03b2d) |
| `Riemann1859.xi_formula` | Proved | [`0dc61208-3f87-5960-bc2b-d00210ed33ee`](https://prove2.me/theorems/0dc61208-3f87-5960-bc2b-d00210ed33ee) |
| `Riemann1859.xi_functional_equation` | Proved | [`7a5e084b-a60f-526c-bda5-ec1c0507474b`](https://prove2.me/theorems/7a5e084b-a60f-526c-bda5-ec1c0507474b) |
| `Riemann1859.xi_zeros` | Proved | [`9f9d15f6-c40a-5133-b64e-d7b19b713b08`](https://prove2.me/theorems/9f9d15f6-c40a-5133-b64e-d7b19b713b08) |
| `Riemann1859.zero_conj` | Proved | [`bc2311ee-c766-547a-9329-cf03a3393925`](https://prove2.me/theorems/bc2311ee-c766-547a-9329-cf03a3393925) |
| `Riemann1859.zero_reflection` | Proved | [`750b816a-98de-5850-8eb7-acf204f731cd`](https://prove2.me/theorems/750b816a-98de-5850-8eb7-acf204f731cd) |
| `Riemann1859.zeros_finite` | Proved | [`c71f90d0-f3b4-56e8-868e-699b3ed4074b`](https://prove2.me/theorems/c71f90d0-f3b4-56e8-868e-699b3ed4074b) |

## `ZetaMap` (8 nodes)

| Name | Status | Id |
|---|---|---|
| `ZetaMap.L_mod10_ne_zero` | Proved | [`9fa72030-0673-5b80-8d88-ab846a0ddac7`](https://prove2.me/theorems/9fa72030-0673-5b80-8d88-ab846a0ddac7) |
| `ZetaMap.coprime10_series` | Proved | [`d30c1089-57aa-5431-bca1-f0f64e35894d`](https://prove2.me/theorems/d30c1089-57aa-5431-bca1-f0f64e35894d) |
| `ZetaMap.lastDigit_filter` | Proved | [`3011feba-94cb-5407-ac32-843210e96943`](https://prove2.me/theorems/3011feba-94cb-5407-ac32-843210e96943) |
| `ZetaMap.lastDigit_primes_LSeries` | Proved | [`b8eb4f14-786a-5666-85bd-68d9768070e3`](https://prove2.me/theorems/b8eb4f14-786a-5666-85bd-68d9768070e3) |
| `ZetaMap.lastDigit_primes_infinite` | Proved | [`05f80264-f269-54ec-8ef2-8b9b0a2bb4e7`](https://prove2.me/theorems/05f80264-f269-54ec-8ef2-8b9b0a2bb4e7) |
| `ZetaMap.primes_to_zeta` | Proved | [`a15afce9-9383-5123-b296-e2f9c7e9bd07`](https://prove2.me/theorems/a15afce9-9383-5123-b296-e2f9c7e9bd07) |
| `ZetaMap.sieve_eulerProduct` | Proved | [`27d03645-84ed-597c-85b7-91b858cb06dc`](https://prove2.me/theorems/27d03645-84ed-597c-85b7-91b858cb06dc) |
| `ZetaMap.trivChar10_eq` | Proved | [`933b06ba-75bf-5ba9-9aae-f5e8cfcb915f`](https://prove2.me/theorems/933b06ba-75bf-5ba9-9aae-f5e8cfcb915f) |

## `ZetaBridge` (7 nodes)

| Name | Status | Id |
|---|---|---|
| `PrimeEndings.ZetaBridge.R43_real_char_values` | Proved | [`8138b730-e1c8-5be4-a56b-fdc58656e2a6`](https://prove2.me/theorems/8138b730-e1c8-5be4-a56b-fdc58656e2a6) |
| `PrimeEndings.ZetaBridge.R44_neg_not_square` | Proved | [`eb02d8e2-5957-54a4-b78c-2811d35b33ca`](https://prove2.me/theorems/eb02d8e2-5957-54a4-b78c-2811d35b33ca) |
| `PrimeEndings.ZetaBridge.card_chars_mod_ten` | Proved | [`88adebfe-f97a-57ba-b4a4-acdd48c9e168`](https://prove2.me/theorems/88adebfe-f97a-57ba-b4a4-acdd48c9e168) |
| `PrimeEndings.ZetaBridge.char_cofactor_inv` | Proved | [`ecba7b74-0c60-5417-884c-094d17d7860c`](https://prove2.me/theorems/ecba7b74-0c60-5417-884c-094d17d7860c) |
| `PrimeEndings.ZetaBridge.char_pow_four` | Proved | [`1cff5c2f-fa86-51c2-aeb8-9964ee9f3c66`](https://prove2.me/theorems/1cff5c2f-fa86-51c2-aeb8-9964ee9f3c66) |
| `PrimeEndings.ZetaBridge.real_char_neg_not_square` | Proved | [`cb16a248-3fe1-571b-b1d3-1bbab4c3c37c`](https://prove2.me/theorems/cb16a248-3fe1-571b-b1d3-1bbab4c3c37c) |
| `PrimeEndings.ZetaBridge.real_char_values` | Proved | [`05597a5e-0f79-589f-a49e-31ae2a03179c`](https://prove2.me/theorems/05597a5e-0f79-589f-a49e-31ae2a03179c) |

## `GRHLean.Data.short_forms` (20 nodes)

| Name | Status | Id |
|---|---|---|
| `GRHLean.Data.abs_mainHeight_add_remainder_le` | Proved | [`76029a30-aa0c-544c-bc5c-2a045338fe6e`](https://prove2.me/theorems/76029a30-aa0c-544c-bc5c-2a045338fe6e) |
| `GRHLean.Data.finrank_ker_one_sub_centralGen_le` | Proved | [`9149f317-7f68-5fb7-b01f-f99ae9728485`](https://prove2.me/theorems/9149f317-7f68-5fb7-b01f-f99ae9728485) |
| `GRHLean.Data.heightPerRow_le` | Proved | [`ddca6928-285d-5a5f-b59c-cb808c767e3c`](https://prove2.me/theorems/ddca6928-285d-5a5f-b59c-cb808c767e3c) |
| `GRHLean.Data.ramifyingOp_finrank_comap_and_short` | Proved | [`f3ad255b-e4db-5be9-99ad-828d1050442b`](https://prove2.me/theorems/f3ad255b-e4db-5be9-99ad-828d1050442b) |
| `GRHLean.Data.short_forms` | Proved | [`3a093d8d-9319-5834-814e-bc6beaf20ebb`](https://prove2.me/theorems/3a093d8d-9319-5834-814e-bc6beaf20ebb) |
| `GRHLean.Data.span_short_ramifiedColumns` | Proved | [`b2d623d2-4051-5e19-90f2-fe314862ea84`](https://prove2.me/theorems/b2d623d2-4051-5e19-90f2-fe314862ea84) |
| `GRHLean.Data.sum_allowedLoss_mul_log_le` | Proved | [`f419759c-b52f-5765-bcd7-fb3650ecdb31`](https://prove2.me/theorems/f419759c-b52f-5765-bcd7-fb3650ecdb31) |
| `GRHLean.Data.sum_height_mul_kappa_le` | Proved | [`3887dd30-8066-5417-aaf0-433f392354e4`](https://prove2.me/theorems/3887dd30-8066-5417-aaf0-433f392354e4) |
| `GRHLean.DiscreteModule.FiniteKilledFixedInj.isHigmanProjective_of_coprime` | Proved | [`8017513d-a097-5157-a63e-e36fc257afba`](https://prove2.me/theorems/8017513d-a097-5157-a63e-e36fc257afba) |
| `GRHLean.DiscreteModule.devissage_induction` | Proved | [`ccb0f620-20f5-5a52-a396-30a7ec0384ed`](https://prove2.me/theorems/ccb0f620-20f5-5a52-a396-30a7ec0384ed) |
| `GRHLean.IndexDvd.comap` | Proved | [`f15b2b3d-ce22-5f68-83b1-cd542211423c`](https://prove2.me/theorems/f15b2b3d-ce22-5f68-83b1-cd542211423c) |
| `GRHLean.IndexDvd.sup` | Proved | [`dcdcf644-160c-5546-a56f-5515107f5592`](https://prove2.me/theorems/dcdcf644-160c-5546-a56f-5515107f5592) |
| `GRHLean.IndexDvd.trans` | Proved | [`b03cf689-c836-58b8-a86a-017f06820306`](https://prove2.me/theorems/b03cf689-c836-58b8-a86a-017f06820306) |
| `GRHLean.IsShort.sub_translate` | Proved | [`ca8bf321-5230-519d-97f4-d5bce2259991`](https://prove2.me/theorems/ca8bf321-5230-519d-97f4-d5bce2259991) |
| `GRHLean.exists_data` | Proved | [`f5346a24-7ff5-5fad-9fb2-b6877bb2067f`](https://prove2.me/theorems/f5346a24-7ff5-5fad-9fb2-b6877bb2067f) |
| `GRHLean.exists_prime_modEq_one_log_mem` | Proved | [`5af00052-c958-42e5-8a87-2ff7d6052115`](https://prove2.me/theorems/5af00052-c958-42e5-8a87-2ff7d6052115) |
| `GRHLean.exists_rat_log_eq_and_padic_norm_eq` | Proved | [`a318a17c-ab8c-54c5-b839-a85fc58c6214`](https://prove2.me/theorems/a318a17c-ab8c-54c5-b839-a85fc58c6214) |
| `GRHLean.firstMinimum_mul_le_hom` | Proved | [`8964b79e-9d40-57dc-b77c-e7408dc5098e`](https://prove2.me/theorems/8964b79e-9d40-57dc-b77c-e7408dc5098e) |
| `GRHLean.span_isShort_eq_top` | Proved | [`499b8a34-f766-5a4f-be75-2482fafc2ef0`](https://prove2.me/theorems/499b8a34-f766-5a4f-be75-2482fafc2ef0) |
| `GRHLean.two_pow_le_of_pow_eq_one` | Proved | [`14761eb3-e8d0-5b03-b075-f4685ddfbdeb`](https://prove2.me/theorems/14761eb3-e8d0-5b03-b075-f4685ddfbdeb) |

## `GRHLean.Data.integral_forms_long` (9 nodes)

| Name | Status | Id |
|---|---|---|
| `GRHLean.Data.abs_mainHeight_add_remainder_le` | Proved | [`76029a30-aa0c-544c-bc5c-2a045338fe6e`](https://prove2.me/theorems/76029a30-aa0c-544c-bc5c-2a045338fe6e) |
| `GRHLean.Data.heightLe_volume_rows` | Proved | [`b33cb29e-4075-517b-b683-d9a56940b23a`](https://prove2.me/theorems/b33cb29e-4075-517b-b683-d9a56940b23a) |
| `GRHLean.Data.integral_forms_long` | Proved | [`7e9d17b1-6b8c-5db6-8aed-cf23a29bda50`](https://prove2.me/theorems/7e9d17b1-6b8c-5db6-8aed-cf23a29bda50) |
| `GRHLean.HeightLe.mono` | Proved | [`f81f5bdf-e3a1-5279-af50-095e977874c9`](https://prove2.me/theorems/f81f5bdf-e3a1-5279-af50-095e977874c9) |
| `GRHLean.HeightLe.mul` | Proved | [`6955b75c-f2c8-5b69-bde8-139647a7c637`](https://prove2.me/theorems/6955b75c-f2c8-5b69-bde8-139647a7c637) |
| `GRHLean.HeightLe.nonneg` | Proved | [`1c70778f-fd28-5163-a39a-27db9300cbec`](https://prove2.me/theorems/1c70778f-fd28-5163-a39a-27db9300cbec) |
| `GRHLean.HeightLe.pow` | Proved | [`6d9396c4-7d7f-5197-9f6c-c0dbd0c43a27`](https://prove2.me/theorems/6d9396c4-7d7f-5197-9f6c-c0dbd0c43a27) |
| `GRHLean.exists_forall_star_inequality` | Proved | [`4bd299e1-877a-5037-a78f-35924d1c0c69`](https://prove2.me/theorems/4bd299e1-877a-5037-a78f-35924d1c0c69) |
| `GRHLean.letterPoly_highestVector_holomorphic` | Proved | [`19f7d745-7858-5e0e-b785-dd2c67c40c95`](https://prove2.me/theorems/19f7d745-7858-5e0e-b785-dd2c67c40c95) |

## `TaoToy` (2 nodes)

| Name | Status | Id |
|---|---|---|
| `TaoToy.coefficient_bound` | Proved | [`d5d295c2-d3c3-5519-9288-4d43e3cb6ede`](https://prove2.me/theorems/d5d295c2-d3c3-5519-9288-4d43e3cb6ede) |
| `TaoToy.positivity_needed` | Proved | [`fc6c72be-56da-5835-be32-dfe496f9b640`](https://prove2.me/theorems/fc6c72be-56da-5835-be32-dfe496f9b640) |

## `SpeyerVandermonde` (3 nodes)

| Name | Status | Id |
|---|---|---|
| `SpeyerVandermonde.det_eq_superFactorial` | Proved | [`7b2bad42-c947-53de-883e-073ab18a72f9`](https://prove2.me/theorems/7b2bad42-c947-53de-883e-073ab18a72f9) |
| `SpeyerVandermonde.literal_N_sq_bound_fails` | Proved | [`bdb515a1-730b-5167-8b1f-31858f1ef696`](https://prove2.me/theorems/bdb515a1-730b-5167-8b1f-31858f1ef696) |
| `SpeyerVandermonde.padicVal_det_ge` | Proved | [`0b262c08-abc4-5483-831a-f6e97583add5`](https://prove2.me/theorems/0b262c08-abc4-5483-831a-f6e97583add5) |

## `ZeroCriteria` (19 nodes)

| Name | Status | Id |
|---|---|---|
| `ZeroCriteria.changeLevel_factor_ne_zero` | Proved | [`0b883794-cb65-54cd-91e3-827b5c16ccd2`](https://prove2.me/theorems/0b883794-cb65-54cd-91e3-827b5c16ccd2) |
| `ZeroCriteria.completedLFunction_eq_zero_iff` | Proved | [`37e4060c-fb1b-5767-b07d-9d52a5bea1b7`](https://prove2.me/theorems/37e4060c-fb1b-5767-b07d-9d52a5bea1b7) |
| `ZeroCriteria.dirichletGRH_iff_noRightRectangleZeros` | Proved | [`d9c63436-85c1-53a8-80c5-8fa935cf2e73`](https://prove2.me/theorems/d9c63436-85c1-53a8-80c5-8fa935cf2e73) |
| `ZeroCriteria.dirichlet_LFunction_conj` | Proved | [`c1a6f1b1-d85d-5ac5-b978-791df8c543f3`](https://prove2.me/theorems/c1a6f1b1-d85d-5ac5-b978-791df8c543f3) |
| `ZeroCriteria.dirichlet_LFunction_conj_of_one_lt_re` | Proved | [`3d274cd9-afc9-59ae-8241-2e9f8d83fcfb`](https://prove2.me/theorems/3d274cd9-afc9-59ae-8241-2e9f8d83fcfb) |
| `ZeroCriteria.dirichlet_inv_apply_nat` | Proved | [`a1e8e075-8b4e-540c-9bc8-0b2d61206747`](https://prove2.me/theorems/a1e8e075-8b4e-540c-9bc8-0b2d61206747) |
| `ZeroCriteria.gammaFactor_ne_zero_of_re_pos` | Proved | [`551c87eb-7347-528f-8929-da0c1b6e9aa6`](https://prove2.me/theorems/551c87eb-7347-528f-8929-da0c1b6e9aa6) |
| `ZeroCriteria.noRightRectangleZeros_of_onCriticalLine` | Proved | [`983e87de-deb9-568a-82e1-e50719cf9d34`](https://prove2.me/theorems/983e87de-deb9-568a-82e1-e50719cf9d34) |
| `ZeroCriteria.onCriticalLine_of_noRightRectangleZeros` | Proved | [`e4371c6e-5f05-5c45-b211-04d7ff913dc6`](https://prove2.me/theorems/e4371c6e-5f05-5c45-b211-04d7ff913dc6) |
| `ZeroCriteria.onCriticalLine_of_noRightRectangleZerosConjugate` | Proved | [`888a7fa4-b7f8-5bd8-9ab2-79cba759bc2e`](https://prove2.me/theorems/888a7fa4-b7f8-5bd8-9ab2-79cba759bc2e) |
| `ZeroCriteria.onCriticalLine_of_riemannHypothesis` | Proved | [`b9d77d5d-6022-5a1d-925e-f9abb53d77c2`](https://prove2.me/theorems/b9d77d5d-6022-5a1d-925e-f9abb53d77c2) |
| `ZeroCriteria.place_zero_in_rectangle` | Proved | [`a712fc0a-a379-5d26-99bf-31275935ef62`](https://prove2.me/theorems/a712fc0a-a379-5d26-99bf-31275935ef62) |
| `ZeroCriteria.real_one_sub` | Proved | [`e8a240d4-6d8f-5494-bfdc-93fa178b7cdd`](https://prove2.me/theorems/e8a240d4-6d8f-5494-bfdc-93fa178b7cdd) |
| `ZeroCriteria.reflects_dirichlet_zeros_conj` | Proved | [`4bf19b86-ef72-5bda-a338-d56588ad8cc8`](https://prove2.me/theorems/4bf19b86-ef72-5bda-a338-d56588ad8cc8) |
| `ZeroCriteria.reflects_primitive_zeros_conj` | Proved | [`951014fa-4506-57d6-87f8-1be1011246a4`](https://prove2.me/theorems/951014fa-4506-57d6-87f8-1be1011246a4) |
| `ZeroCriteria.reflects_zeta_zeros` | Proved | [`80001d77-dfae-5aaf-abef-6236e020a029`](https://prove2.me/theorems/80001d77-dfae-5aaf-abef-6236e020a029) |
| `ZeroCriteria.riemannHypothesis_iff_noRightRectangleZeros` | Proved | [`afb67cc1-bff1-5291-8d36-f3bfd1835745`](https://prove2.me/theorems/afb67cc1-bff1-5291-8d36-f3bfd1835745) |
| `ZeroCriteria.rootNumber_ne_zero_of_primitive` | Proved | [`bbae66ce-98c5-5826-a2ea-c762392f1b01`](https://prove2.me/theorems/bbae66ce-98c5-5826-a2ea-c762392f1b01) |
| `ZeroCriteria.zeta_zero_in_open_strip` | Proved | [`891846a9-97a4-5004-9866-685c9ce90a50`](https://prove2.me/theorems/891846a9-97a4-5004-9866-685c9ce90a50) |

## `UniversalVanishing` (60 nodes)

| Name | Status | Id |
|---|---|---|
| `UniversalVanishing.ContourBounds.D40_continuation_contour_norm_le` | Proved | [`8e21a2a8-1acb-5601-97c0-d4f2e7de1215`](https://prove2.me/theorems/8e21a2a8-1acb-5601-97c0-d4f2e7de1215) |
| `UniversalVanishing.ContourBounds.boundary_compact` | Proved | [`c272d756-f49e-5cd5-af55-590f4e75f3e5`](https://prove2.me/theorems/c272d756-f49e-5cd5-af55-590f4e75f3e5) |
| `UniversalVanishing.ContourBounds.continuousOn_rectangleBoundary_of_residue` | Proved | [`bbe2cc4e-006b-5a7a-b281-7ab1ce262351`](https://prove2.me/theorems/bbe2cc4e-006b-5a7a-b281-7ab1ce262351) |
| `UniversalVanishing.ContourBounds.exists_D40_contour_bound` | Proved | [`684e73ca-4b4e-5b64-a7e7-cfc3c94e3e1b`](https://prove2.me/theorems/684e73ca-4b4e-5b64-a7e7-cfc3c94e3e1b) |
| `UniversalVanishing.ContourBounds.norm_integral_horizontal_le` | Proved | [`0e328c36-af9d-50b8-bfa6-c17bdff103ce`](https://prove2.me/theorems/0e328c36-af9d-50b8-bfa6-c17bdff103ce) |
| `UniversalVanishing.ContourBounds.norm_integral_vertical` | Proved | [`2c5fa7bf-5cb8-5964-894b-9e3bde3ceca8`](https://prove2.me/theorems/2c5fa7bf-5cb8-5964-894b-9e3bde3ceca8) |
| `UniversalVanishing.ContourBounds.normalized_rectangleIntegral_norm_le` | Proved | [`046ad98d-340f-5caa-9f2e-9766a1a8d55e`](https://prove2.me/theorems/046ad98d-340f-5caa-9f2e-9766a1a8d55e) |
| `UniversalVanishing.ContourBounds.rectangleIntegral_norm_le` | Proved | [`7c5caae7-2c9d-50ca-85ae-8fa2f6a61b6d`](https://prove2.me/theorems/7c5caae7-2c9d-50ca-85ae-8fa2f6a61b6d) |
| `UniversalVanishing.ExplicitFormula.exists_zeroWindowFinset_mem` | Proved | [`8138c65b-f8f5-5d6b-84be-b02a0460e076`](https://prove2.me/theorems/8138c65b-f8f5-5d6b-84be-b02a0460e076) |
| `UniversalVanishing.ExplicitFormula.external_explicit_formula` | Proved | [`540252a9-d2c3-5d2e-b772-3cce9ebc7b6c`](https://prove2.me/theorems/540252a9-d2c3-5d2e-b772-3cce9ebc7b6c) |
| `UniversalVanishing.ExplicitFormula.external_truncated_explicit_tail` | Open | [`17fae6ed-7226-518b-84d8-349cb51bd183`](https://prove2.me/theorems/17fae6ed-7226-518b-84d8-349cb51bd183) |
| `UniversalVanishing.ExplicitFormula.finite_zeroWindow` | Proved | [`84fb91e6-244e-5509-bac5-da127db0a1a6`](https://prove2.me/theorems/84fb91e6-244e-5509-bac5-da127db0a1a6) |
| `UniversalVanishing.ExplicitFormula.hasSum_negativeEvenZeroTerm` | Proved | [`df3e2527-de56-5904-b6ee-5a86e26f51de`](https://prove2.me/theorems/df3e2527-de56-5904-b6ee-5a86e26f51de) |
| `UniversalVanishing.ExplicitFormula.mem_zeroWindowFinset` | Proved | [`59a877d6-bc10-5981-be17-f07c13f19651`](https://prove2.me/theorems/59a877d6-bc10-5981-be17-f07c13f19651) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula` | Proved | [`72203873-b29a-53d5-8f3f-52202efaee34`](https://prove2.me/theorems/72203873-b29a-53d5-8f3f-52202efaee34) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula_alt` | Proved | [`8ef4f03a-722a-519f-8153-f566694983fe`](https://prove2.me/theorems/8ef4f03a-722a-519f-8153-f566694983fe) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula_alt_parametric` | Proved | [`1a45057c-958e-5eda-8842-34884304cf86`](https://prove2.me/theorems/1a45057c-958e-5eda-8842-34884304cf86) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula_parametric` | Proved | [`46810e1a-78d0-583a-a476-4e3673cfc2b7`](https://prove2.me/theorems/46810e1a-78d0-583a-a476-4e3673cfc2b7) |
| `UniversalVanishing.ExplicitFormula.summable_negativeEvenZeroTerm` | Proved | [`bdd84134-621a-5314-bcf4-0a42a0145ca9`](https://prove2.me/theorems/bdd84134-621a-5314-bcf4-0a42a0145ca9) |
| `UniversalVanishing.ExplicitFormula.tail_constant_pos` | Proved | [`f66258ca-9e2e-5ce6-96fd-c61fbb8b39e2`](https://prove2.me/theorems/f66258ca-9e2e-5ce6-96fd-c61fbb8b39e2) |
| `UniversalVanishing.ExplicitFormula.truncated_explicit_tail_bound` | Open | [`02c539e5-c7fd-5e9c-8f2f-b023f43ec6e1`](https://prove2.me/theorems/02c539e5-c7fd-5e9c-8f2f-b023f43ec6e1) |
| `UniversalVanishing.ExplicitFormula.tsum_negativeEvenZeroTerm` | Proved | [`04cf6bcd-e041-5aea-8aba-3cafd4aba9f1`](https://prove2.me/theorems/04cf6bcd-e041-5aea-8aba-3cafd4aba9f1) |
| `UniversalVanishing.ExplicitFormula.zeroSeries_tendsto` | Proved | [`0d56ba54-2bbc-529e-b8b2-97b47e1bf1fa`](https://prove2.me/theorems/0d56ba54-2bbc-529e-b8b2-97b47e1bf1fa) |
| `UniversalVanishing.ExplicitFormula.zeroSeries_tendsto_parametric` | Proved | [`0fd7f47a-2020-5311-bacc-77d6ec0ce5c0`](https://prove2.me/theorems/0fd7f47a-2020-5311-bacc-77d6ec0ce5c0) |
| `UniversalVanishing.ExplicitFormula.zeroTerm_norm` | Proved | [`5b742163-f46e-569b-a403-f0e7f8d900f6`](https://prove2.me/theorems/5b742163-f46e-569b-a403-f0e7f8d900f6) |
| `UniversalVanishing.ExplicitFormula.zeroWindowFinset_subset` | Proved | [`2f14208b-31bb-5174-8ede-d3c2cb7091a5`](https://prove2.me/theorems/2f14208b-31bb-5174-8ede-d3c2cb7091a5) |
| `UniversalVanishing.ExplicitFormula.zeroWindow_mono` | Proved | [`217f2a16-0bf1-5c42-b44a-7b759b933add`](https://prove2.me/theorems/217f2a16-0bf1-5c42-b44a-7b759b933add) |
| `UniversalVanishing.Normalization.normalizedPsi_of_nat_not_primePower` | Proved | [`bcf7cc2c-3700-5928-841c-6934fabf8824`](https://prove2.me/theorems/bcf7cc2c-3700-5928-841c-6934fabf8824) |
| `UniversalVanishing.Normalization.normalizedPsi_of_not_integer` | Proved | [`1e23ce6a-0412-50da-a2f2-b4663cbeede4`](https://prove2.me/theorems/1e23ce6a-0412-50da-a2f2-b4663cbeede4) |
| `UniversalVanishing.Normalization.normalizedPsi_sub_psi_abs_le_log` | Proved | [`9ed1481d-137f-50fa-8e4d-72fc9504b1b2`](https://prove2.me/theorems/9ed1481d-137f-50fa-8e4d-72fc9504b1b2) |
| `UniversalVanishing.Normalization.zeroTerm_norm_le_sqrt_of_riemannHypothesis` | Proved | [`cb8a08f9-e296-557e-96a1-30d633d4c066`](https://prove2.me/theorems/cb8a08f9-e296-557e-96a1-30d633d4c066) |
| `UniversalVanishing.PrimeConnections.D10_eq_sum_four_residueD` | Proved | [`2b5bcef4-7597-5c5c-9612-c0d6579081d7`](https://prove2.me/theorems/2b5bcef4-7597-5c5c-9612-c0d6579081d7) |
| `UniversalVanishing.PrimeConnections.D40_corrected_logDeriv` | Proved | [`067f22ce-1b52-530a-b259-4d9f9c84f830`](https://prove2.me/theorems/067f22ce-1b52-530a-b259-4d9f9c84f830) |
| `UniversalVanishing.PrimeConnections.LSeries_vonMangoldt_eq_logDeriv` | Proved | [`a9aca352-ce25-5ab8-a153-39cfbb6431d8`](https://prove2.me/theorems/a9aca352-ce25-5ab8-a153-39cfbb6431d8) |
| `UniversalVanishing.PrimeConnections.coprimePsi_eq_four_residuePsi` | Proved | [`07b26dcb-65e3-56b0-9abf-07292635cfd0`](https://prove2.me/theorems/07b26dcb-65e3-56b0-9abf-07292635cfd0) |
| `UniversalVanishing.PrimeConnections.coprime_indicator_eq_four_residue_indicators` | Proved | [`6b2f1cd9-45fa-5347-926a-c92b0582b444`](https://prove2.me/theorems/6b2f1cd9-45fa-5347-926a-c92b0582b444) |
| `UniversalVanishing.PrimeConnections.pi_eq_theta_div_log_add_integral` | Proved | [`99131bb8-4a10-53cf-8826-512ad12ae4fb`](https://prove2.me/theorems/99131bb8-4a10-53cf-8826-512ad12ae4fb) |
| `UniversalVanishing.PrimeConnections.psiSelect_partition` | Proved | [`2c3cdd72-e4fd-5602-b0de-00c531546677`](https://prove2.me/theorems/2c3cdd72-e4fd-5602-b0de-00c531546677) |
| `UniversalVanishing.PrimeConnections.psiSelect_true` | Proved | [`aff167c0-0e71-57f8-9714-5c60557c89cb`](https://prove2.me/theorems/aff167c0-0e71-57f8-9714-5c60557c89cb) |
| `UniversalVanishing.PrimeConnections.psi_eq_coprime_add_nonCoprime` | Proved | [`c13d8155-a630-597c-bb3a-06925154275d`](https://prove2.me/theorems/c13d8155-a630-597c-bb3a-06925154275d) |
| `UniversalVanishing.PrimeConnections.psi_eq_prime_power_log_sum` | Proved | [`ffbebf87-f53f-52ee-80bf-2f004e7bbcfa`](https://prove2.me/theorems/ffbebf87-f53f-52ee-80bf-2f004e7bbcfa) |
| `UniversalVanishing.PrimeConnections.psi_sub_theta_eq_not_prime` | Proved | [`eb626407-bf04-5382-86ac-4351bcaccbc5`](https://prove2.me/theorems/eb626407-bf04-5382-86ac-4351bcaccbc5) |
| `UniversalVanishing.PrimeConnections.summable_residue_coefficients` | Proved | [`3f0f3636-4f15-5690-b8de-c483a09ad996`](https://prove2.me/theorems/3f0f3636-4f15-5690-b8de-c483a09ad996) |
| `UniversalVanishing.PrimeConnections.survivor_count_real` | Proved | [`218b8f9a-20df-5a8f-99e6-c58c6750e41a`](https://prove2.me/theorems/218b8f9a-20df-5a8f-99e6-c58c6750e41a) |
| `UniversalVanishing.PrimeConnections.theta_eq_pi_mul_log_sub_integral` | Proved | [`2795e785-a770-59f6-ab26-2dc3186f7312`](https://prove2.me/theorems/2795e785-a770-59f6-ab26-2dc3186f7312) |
| `UniversalVanishing.PrimeConnections.truncatedD10_zero` | Proved | [`5802c00b-4567-5db9-84dd-2a2694d46346`](https://prove2.me/theorems/5802c00b-4567-5db9-84dd-2a2694d46346) |
| `UniversalVanishing.dirichletGRH_iff_universalDirichletCountVanishing` | Proved | [`2fdaf096-5181-52dc-b151-54512719a5da`](https://prove2.me/theorems/2fdaf096-5181-52dc-b151-54512719a5da) |
| `UniversalVanishing.dirichlet_hasFiniteRectangleZeroData` | Proved | [`69868349-31d8-57e1-a24d-59951d0cca32`](https://prove2.me/theorems/69868349-31d8-57e1-a24d-59951d0cca32) |
| `UniversalVanishing.exists_standard_rectangle` | Proved | [`03e33faf-9aa7-5d53-ac90-1d8b67580155`](https://prove2.me/theorems/03e33faf-9aa7-5d53-ac90-1d8b67580155) |
| `UniversalVanishing.hasFiniteRectangleZeroData_of_awayFromOne` | Proved | [`9dd086ce-c8f3-556b-9ba2-56210c1b60b3`](https://prove2.me/theorems/9dd086ce-c8f3-556b-9ba2-56210c1b60b3) |
| `UniversalVanishing.noRightRectangleZeros_of_universalCountVanishing` | Proved | [`67b510f4-bc48-5cb6-9be9-db4e33175a03`](https://prove2.me/theorems/67b510f4-bc48-5cb6-9be9-db4e33175a03) |
| `UniversalVanishing.noRightRectangleZeros_of_universalD40MomentVanishing` | Proved | [`7dc69ff9-c406-5d4f-9598-4fd72ba05350`](https://prove2.me/theorems/7dc69ff9-c406-5d4f-9598-4fd72ba05350) |
| `UniversalVanishing.positiveNontrivialZeroOrders_of_awayFromOne` | Proved | [`b4fbe6c6-8188-5c52-adba-41c8e62bd495`](https://prove2.me/theorems/b4fbe6c6-8188-5c52-adba-41c8e62bd495) |
| `UniversalVanishing.rectangleZeroCount_eq_zero_iff` | Proved | [`bbf116e3-7ae9-5092-a687-dc143fd760cf`](https://prove2.me/theorems/bbf116e3-7ae9-5092-a687-dc143fd760cf) |
| `UniversalVanishing.riemannHypothesis_iff_universalCountVanishing` | Proved | [`46d51354-2b9f-50ed-9394-43d045622257`](https://prove2.me/theorems/46d51354-2b9f-50ed-9394-43d045622257) |
| `UniversalVanishing.riemannHypothesis_iff_universalD40MomentVanishing` | Proved | [`f6540565-ea73-5bb9-80bb-397921530148`](https://prove2.me/theorems/f6540565-ea73-5bb9-80bb-397921530148) |
| `UniversalVanishing.universalCountVanishing_of_noRightRectangleZeros` | Proved | [`81ec3c18-7644-525b-b1a0-c964c80b3d60`](https://prove2.me/theorems/81ec3c18-7644-525b-b1a0-c964c80b3d60) |
| `UniversalVanishing.universalD40MomentVanishing_of_noRightRectangleZeros` | Proved | [`e9643dc5-09d7-5933-b062-65597e23268f`](https://prove2.me/theorems/e9643dc5-09d7-5933-b062-65597e23268f) |
| `UniversalVanishing.zeta_hasFiniteRectangleZeroData` | Proved | [`2c0c1c21-e3eb-5cb6-8334-b7c403dec190`](https://prove2.me/theorems/2c0c1c21-e3eb-5cb6-8334-b7c403dec190) |
| `UniversalVanishing.zeta_positiveNontrivialZeroOrders` | Proved | [`1d40b86d-8fb2-54c2-8c54-c6ef1b10739b`](https://prove2.me/theorems/1d40b86d-8fb2-54c2-8c54-c6ef1b10739b) |

## `ExplicitFormula` (31 nodes)

| Name | Status | Id |
|---|---|---|
| `GlobalTheory.ExplicitFormula.truncated_explicit_formula` | Proved | [`e6a1a3fd-c3a1-5d62-b1ed-372964e8adc9`](https://prove2.me/theorems/e6a1a3fd-c3a1-5d62-b1ed-372964e8adc9) |
| `GlobalTheory.ExplicitFormulaClosed.exists_open_eq_closed` | Proved | [`2b44df38-e5a8-5aec-999f-6ab92f2d0bf5`](https://prove2.me/theorems/2b44df38-e5a8-5aec-999f-6ab92f2d0bf5) |
| `GlobalTheory.ExplicitFormulaClosed.explicit_formula_closed` | Proved | [`b9f4eeb4-3414-54a2-b510-153a0ac11a8d`](https://prove2.me/theorems/b9f4eeb4-3414-54a2-b510-153a0ac11a8d) |
| `GlobalTheory.ExplicitFormulaRight.box_subset` | Proved | [`be14f73d-a459-5f7f-82cd-8a4efb0ffd6f`](https://prove2.me/theorems/be14f73d-a459-5f7f-82cd-8a4efb0ffd6f) |
| `GlobalTheory.ExplicitFormulaRight.combine` | Proved | [`f6893e66-5c02-5a13-b92a-2edb53390696`](https://prove2.me/theorems/f6893e66-5c02-5a13-b92a-2edb53390696) |
| `GlobalTheory.ExplicitFormulaRight.explicit_formula_right` | Proved | [`d4de2eea-fd6a-5849-9900-754dfbbbe196`](https://prove2.me/theorems/d4de2eea-fd6a-5849-9900-754dfbbbe196) |
| `GlobalTheory.ExplicitFormulaRight.left_zeros` | Proved | [`4dc99a01-b9ac-4296-9e6d-8181165663f6`](https://prove2.me/theorems/4dc99a01-b9ac-4296-9e6d-8181165663f6) |
| `GlobalTheory.ExplicitFormulaRight.logs` | Proved | [`28702f9b-029a-5e1c-93fe-6f961606a6de`](https://prove2.me/theorems/28702f9b-029a-5e1c-93fe-6f961606a6de) |
| `GlobalTheory.ExplicitFormulaRight.recip_bound` | Proved | [`7f64cc53-22d4-5757-a323-dea63d819684`](https://prove2.me/theorems/7f64cc53-22d4-5757-a323-dea63d819684) |
| `GlobalTheory.ExplicitFormulaRight.zsumR_eq` | Proved | [`fe64739f-bca4-5730-bae3-c86b24d0bb87`](https://prove2.me/theorems/fe64739f-bca4-5730-bae3-c86b24d0bb87) |
| `UniversalVanishing.ExplicitFormula.exists_zeroWindowFinset_mem` | Proved | [`8138c65b-f8f5-5d6b-84be-b02a0460e076`](https://prove2.me/theorems/8138c65b-f8f5-5d6b-84be-b02a0460e076) |
| `UniversalVanishing.ExplicitFormula.external_explicit_formula` | Proved | [`540252a9-d2c3-5d2e-b772-3cce9ebc7b6c`](https://prove2.me/theorems/540252a9-d2c3-5d2e-b772-3cce9ebc7b6c) |
| `UniversalVanishing.ExplicitFormula.external_truncated_explicit_tail` | Open | [`17fae6ed-7226-518b-84d8-349cb51bd183`](https://prove2.me/theorems/17fae6ed-7226-518b-84d8-349cb51bd183) |
| `UniversalVanishing.ExplicitFormula.finite_zeroWindow` | Proved | [`84fb91e6-244e-5509-bac5-da127db0a1a6`](https://prove2.me/theorems/84fb91e6-244e-5509-bac5-da127db0a1a6) |
| `UniversalVanishing.ExplicitFormula.hasSum_negativeEvenZeroTerm` | Proved | [`df3e2527-de56-5904-b6ee-5a86e26f51de`](https://prove2.me/theorems/df3e2527-de56-5904-b6ee-5a86e26f51de) |
| `UniversalVanishing.ExplicitFormula.mem_zeroWindowFinset` | Proved | [`59a877d6-bc10-5981-be17-f07c13f19651`](https://prove2.me/theorems/59a877d6-bc10-5981-be17-f07c13f19651) |
| `UniversalVanishing.ExplicitFormula.mem_zeroWindowFinset_sdiff` | Proved | [`f3a0646b-bcb6-59ca-8323-fe1178ca0a74`](https://prove2.me/theorems/f3a0646b-bcb6-59ca-8323-fe1178ca0a74) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula` | Proved | [`72203873-b29a-53d5-8f3f-52202efaee34`](https://prove2.me/theorems/72203873-b29a-53d5-8f3f-52202efaee34) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula_alt` | Proved | [`8ef4f03a-722a-519f-8153-f566694983fe`](https://prove2.me/theorems/8ef4f03a-722a-519f-8153-f566694983fe) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula_alt_parametric` | Proved | [`1a45057c-958e-5eda-8842-34884304cf86`](https://prove2.me/theorems/1a45057c-958e-5eda-8842-34884304cf86) |
| `UniversalVanishing.ExplicitFormula.normalized_explicit_formula_parametric` | Proved | [`46810e1a-78d0-583a-a476-4e3673cfc2b7`](https://prove2.me/theorems/46810e1a-78d0-583a-a476-4e3673cfc2b7) |
| `UniversalVanishing.ExplicitFormula.summable_negativeEvenZeroTerm` | Proved | [`bdd84134-621a-5314-bcf4-0a42a0145ca9`](https://prove2.me/theorems/bdd84134-621a-5314-bcf4-0a42a0145ca9) |
| `UniversalVanishing.ExplicitFormula.tail_constant_pos` | Proved | [`f66258ca-9e2e-5ce6-96fd-c61fbb8b39e2`](https://prove2.me/theorems/f66258ca-9e2e-5ce6-96fd-c61fbb8b39e2) |
| `UniversalVanishing.ExplicitFormula.truncated_explicit_tail_bound` | Open | [`02c539e5-c7fd-5e9c-8f2f-b023f43ec6e1`](https://prove2.me/theorems/02c539e5-c7fd-5e9c-8f2f-b023f43ec6e1) |
| `UniversalVanishing.ExplicitFormula.tsum_negativeEvenZeroTerm` | Proved | [`04cf6bcd-e041-5aea-8aba-3cafd4aba9f1`](https://prove2.me/theorems/04cf6bcd-e041-5aea-8aba-3cafd4aba9f1) |
| `UniversalVanishing.ExplicitFormula.zeroSeries_tendsto` | Proved | [`0d56ba54-2bbc-529e-b8b2-97b47e1bf1fa`](https://prove2.me/theorems/0d56ba54-2bbc-529e-b8b2-97b47e1bf1fa) |
| `UniversalVanishing.ExplicitFormula.zeroSeries_tendsto_parametric` | Proved | [`0fd7f47a-2020-5311-bacc-77d6ec0ce5c0`](https://prove2.me/theorems/0fd7f47a-2020-5311-bacc-77d6ec0ce5c0) |
| `UniversalVanishing.ExplicitFormula.zeroTerm_norm` | Proved | [`5b742163-f46e-569b-a403-f0e7f8d900f6`](https://prove2.me/theorems/5b742163-f46e-569b-a403-f0e7f8d900f6) |
| `UniversalVanishing.ExplicitFormula.zeroWindowFinset_subset` | Proved | [`2f14208b-31bb-5174-8ede-d3c2cb7091a5`](https://prove2.me/theorems/2f14208b-31bb-5174-8ede-d3c2cb7091a5) |
| `UniversalVanishing.ExplicitFormula.zeroWindowSum_add_sdiff` | Proved | [`56e29bd8-c5d3-54bd-b903-f6988c45b56f`](https://prove2.me/theorems/56e29bd8-c5d3-54bd-b903-f6988c45b56f) |
| `UniversalVanishing.ExplicitFormula.zeroWindow_mono` | Proved | [`217f2a16-0bf1-5c42-b44a-7b759b933add`](https://prove2.me/theorems/217f2a16-0bf1-5c42-b44a-7b759b933add) |
