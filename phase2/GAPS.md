# Gaps in the readable RH/GRH proof

This is a required audit artifact, not an assumption of completeness. Paths are relative to pinned `grh-compact` unless stated otherwise. CHECKED and INFERRED describe this article's prose, never kernel status.

**Current status:** 28 CHECKED and 17 INFERRED entries. Phase 2 W1 is complete. W2 through W5 are completed with the limitations below. No new Prove2Me node, proof, or milestone was created. All output is AI-drafted, Lean-linked, not refereed.

## (a) The 17 remaining INFERRED entries

Each has an existing Proved node and a per-entry call map under `work/phase2/`. Three source-reading passes were made per entry. The following exact blockers remain and must not be weakened merely because their final assembly is short.

| label | exact Lean blocker and knowledge still needed |
|---|---|
| `ch1-quad-twist` | `zero_density_quadTwist` at `ZeroFreeTwist.lean:147-188`. The final contradiction is mapped, but Jutila's zero-density theorem, page and hypotheses do not match the fixed-character smoothed development directly. The three-lines and Jacobi mean-square proof needs expansion or a correct literature identification. |
| `ch2-root` | `RootLemma.lean:121-143`, especially `hj` in `V` and the final use of `D`. The actual multivariable-polynomial and filtration calculation is still needed. |
| `ch3-exchange` | `exchange_of_partners` at `EqualRankValue.lean:97-145`. The exact partner identity's hypotheses, quotient-measure normalization and L-value normalization are not fully expanded. W4 confirms that Gan--Qiu--Takeda Theorem 1.2(ii) is related but not a drop-in match. |
| `ch3-ribet` | `RibetFirstOrder.lean:167-245`. The block determinant, Fitting-ideal and Cramer-normaliser coefficient/valuation expansion is missing. |
| `ch3-low-jumps` | `FewLowJumps.lean:35-163`, used at `ExponentTheorems.lean:76-86`. Per-letter depth and cup-product bounds are still required. |
| `spine-data` | Final constructor inequalities at `DataExist.lean:90-108`: rank, prime, scale and `towerDeg/log b` bounds. Window, class-group and Behrend constructions are mapped, but these arithmetic obligations are not expanded in prose. |
| `spine-landau` | `IsPolar.landau` at `PolarLandau.lean:88-141`, plus comparison with Montgomery--Vaughan Lemma 15.1. The publisher front matter locates the lemma but does not supply its statement here. |
| `ch3-one-square` | Sequential limit at `OneSquare.lean:80-86` and integral-sum identification at lines 113-134. The sequentially defined scalar is allowed to vanish, so no nonzero proportionality may be inferred. The W5 definition issue is resolved; this proof expansion is not. |
| `ch3-sparse-cups` | Cut packing and geometric-sum normalization at `SparseThickLetters.lean:261-271`. |
| `ch2-energy` | `energy_le_of_linkEnergy_le` at `CrudeEnergy.lean:180-187` and pair-sum handling at `Moments.lean:121-130`. |
| `spine-volume` | The inner weighted-chain identity at `RowVolume.lean:44`, obtained as `K` by `choose _ k _ t K`. Determinant packaging is mapped, but the reason for this identity is not fully explained. |
| `spine-crude-rows` | The `delta` formula and final square-root cancellation at `CrudeRows.lean:211-247`, especially period/rescaling interactions. |
| `ch3-twist` | `exists_anticyclotomic_twist` and its hypothesis preparation at `TwistForRows.lean:20-44`. The Selmer twisting theorem itself is not expanded. |
| `spine-B` | `exists_few_translates`, with the missing second-moment proof at `CrudeEnergy.lean:180-187` and `Moments.lean:121-130`. |
| `spine-fit` | Representation rows, odd-class Selmer bound and common budget at `FitTwistsExist.lean:27-65`. |
| `ch3-lift-ratio` | `norm_det_compressedGramOp_arch_le` at `LiftVolumeHeight.lean:76-101` and `norm_det_compressedGramOp_padic_le` at lines 47-72. |
| `spine-one-sided` | Algebra at `Main.lean:151-167` is mapped, but it calls `exists_data`, so it shares the unresolved `DataExist.lean:90-108` obligations. |

The six Phase 2 upgrades to CHECKED are `spine-polar`, `ch2-seesaw`, `ch2-jet-exponent`, `spine-window`, `ch2-sieve`, and `spine-A`. The original 22 CHECKED entries are unchanged.

## (b) Exact-node omissions and graph correspondence

### B1. Three missing exact-name platform nodes

The following compact sublemmas still have no separate exact-name Prove2Me node. Publication is not authorized.

1. `Data.remainder_eq` at `ShortAndEnough.lean:86`.
2. `re_logDerivMean_one` at `PrimeError.lean:52`.
3. `primeError_eq_sum` at `PrimeError.lean:60`.

W2 found all three proofs inside the accepted Lean 4.33.1 source of `eventually_primeError_le_rpow`. Local draft files and logs are in `drafts/`. Each draft and each required preamble was compiled separately with `lake env lean`; all exits are zero. The axiom reports contain only `propext`, `Classical.choice`, and `Quot.sound`. These are successful checks of the accepted port, not a compact Lean 4.35.0 replay or new platform coverage.

### B2. The two graph models remain different

The original comparison is unchanged: 59 prose Uses edges, 19 selected accepted-source routes, and 34 routes through some accepted decomposition. `blueprint/edge-kinds.json` now classifies every edge:

- 19 `platform-import`;
- 15 `platform-decomposition`;
- 9 `transitive`, with explicit source paths;
- 2 `module-internal`;
- 14 `expository-only`, dashed and labeled explanatory, not a Lean dependency.

No expository-only edge was deleted because the prose still uses it for orientation. No edge was added to the platform graph to manufacture identity. Accepted solutions inline module-internal lemmas, so graph equality is neither expected nor claimed. The source graph and interactive graph contain all 59 classified edges.

## (c) Background citations after W4

`paper/citation-audit.json` now records editions, primary URLs, theorem/page locations, source statements and exact differences. The following limitations remain.

1. **Upstream self-audit.** The compact `REFERENCES.md:1-10` reports 57 compared places confirmed, 30 second-hand confirmations, 102 works found without a place, and 7 not compared. It excludes citations from 76 other files from that check, 43 of which give places. This is not an independent audit of all 196 citations.
2. **Behrend/Shapira.** Shapira Theorem 1 on pages 1-2 of the author PDF gives an asymptotic integer-set condition for bounded ternary equations. It differs from the fully quantified cyclic-coset homomorphism statement at `DataExist.lean:20-36`. The original 1946 Behrend PDF was inaccessible in this environment; a proof-of-work page and 403 responses were not worked around.
3. **Jutila.** The zero-density Theorem 2 on page 193 uses real primitive Kronecker characters and a different exponent and family from the fixed-character Lean development at `ZeroFreeTwist.lean:147-188`. It is relevant background, not a direct theorem match.
4. **Montgomery--Vaughan.** First publication in 2007 and the locations of Section 15.1 at page 463 and Section 15.2 at page 475 are confirmed by Cambridge front matter. The statement and hypotheses of Lemma 15.1 were not accessible, so the comparison remains `could-not-access`. Landau's complete 1906 article was read and supplies a different classical positive-series/integral packaging from `IsPolar.landau`.
5. **Davenport.** No full-text theorem or page was obtained. The local `primeError_eq_sum` and `re_logDerivMean_one` proofs are direct finite calculations, not identified theorems from the book. Prime-window and progression attributions remain unverified.
6. **Gan--Qiu--Takeda.** Theorem 1.2(ii), arXiv pages 5-6, has precise second-term-range, complementary-space, quotient and Tamagawa-measure conventions. It is related but not an exact match for the custom exchange and `one_square` normalizations. Its positive measure constant is distinct from the sequential scalar allowed to vanish in `one_square`.
7. **Gross.** Only bibliographic metadata and secondary descriptions were accessible. No exact theorem/page match is asserted for the Lean finite-coset, level, or Hecke-operator definitions.
8. **Bost and Gaudron.** Bost Section 4.1 gives normalized Arakelov slopes and Proposition 4.5 at page 199. Gaudron gives the global-place product formula at arXiv page 5 and develops adelic degree and slopes. Both differ from the Lean `HeightLe` family and determinant packaging, though they are appropriate background. No direct application is claimed.

## (d) Definition review and proof-status caveats

W5 is documented in `work/phase2/w5/definition-review.md` and `REVIEW-PACKET.md`.

1. **Zero square constant.** `one_square` does not prove `kappa != 0`. At zero, its partner identity gives no nonzero-route comparison. The whole `SquareLaw` structure is not logically empty, but the exchange content is degenerate. `volume_iota_eq_prod_liftVolume` and `one_determinant` give nonvanishing separately and do not identify the sequential scalar as nonzero. No source-backed proof of nonzero sequential scalar was found.
2. **Restricted nonvacuity.** `exists_data` excludes vacuity only in its large-x and epsilon regime. `rowDim > 0` follows from `Data.finrank_rows_ne_zero`, not notation. `IsPolar` and `IsFitFamily` have existence witnesses with explicit hypotheses, and tidy grid data have a construction with an integral identity.
3. **Finite-support obligation.** `finsum` returns zero on infinite support. This is not evidence of an intended finite analytic sum. `covolumeSq` is a finite matrix determinant, but class sums inside it need their own finite hypotheses. `HasFiniteCosets` and compact-open double-coset witnesses cover particular cases, not every use on the route.
4. **Choice.** `D.seesaw.choose_spec` is the correct way to use the chosen seesaw scalar. `Isotypic.galRep := epsilon (Attached ...)` cannot be called a Galois representation without an `Attached` witness and its specification. No such unconditional witness was supplied by this review.
5. **Version fidelity.** Compact `Data P` and platform `Data P κ`, usually at `P.c`, are not interchangeable by name. Compact Lean 4.35.0/Mathlib `56a00585` and platform Lean 4.33.1/Mathlib `0df444a` require statement-level comparison.

## (e) What still prevents a complete readable-proof verdict

1. The 17 INFERRED entries require the detailed proofs listed in section (a).
2. The three compact sublemmas have only local draft verification, no exact separate platform links.
3. The platform graph is a coarser object than the source dependency graph. This is now classified, not eliminated.
4. Three required background works have no full theorem-level verification here, and the other required references have explicit hypothesis or normalization differences.
5. An expert referee must check the remaining arithmetic and automorphic blocks and the definition-layer cautions above.
6. The full compact build was not replayed locally. The required source environment differs from this VM and documented source requirements include 24 GB RAM, while this VM has 16.4 GB. MIT's external verification is cited evidence only.

The final plasTeX log reports 17 unresolved-label warnings. The generated native graph contains all 45 nodes and all 59 classified edges, and all 208 internal HTML links resolve. The warnings remain recorded rather than being described as a warning-free build.
