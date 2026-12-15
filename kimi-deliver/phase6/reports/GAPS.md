# Gaps in the readable RH/GRH proof

This is a required audit artifact, not an assumption of completeness. Paths are relative to pinned `grh-compact` unless stated otherwise. CHECKED and INFERRED describe this article's prose, never kernel status.

**Current status after Phase 5:** 15 EXPLAINED, 21 CHECKED, and 9 INFERRED entries. Phase 2 W1 through W5 are complete. Phase 4 reports and all three Phase 5 residuals are integrated. `spine-data`, `spine-volume`, and the star inequality have complete eight-part explanations. No new Prove2Me node, proof, or milestone was created. All output is AI-drafted, Lean-linked, not refereed, and Phase 4/5 verdicts are self-review.

## (a) The original 17 INFERRED entries

Each has an existing Proved node and a per-entry call map under `work/phase2/`. Three source-reading passes were made per entry. The following exact blockers remain and must not be weakened merely because their final assembly is short.

| label | exact Lean blocker and knowledge still needed |
|---|---|
| `ch1-quad-twist` | **RESOLVED.** `ZeroFreeTwist.lean:25-188` is expanded. The three-lines estimate, square/nonsquare Jacobi mean square, integrated tail estimate, primitive and conductor preparation, reciprocity, and scale chain are derived in `deliver/phase5/ch1-quad-twist.report.md`. Jutila is compared background, not a direct application. |
| `ch2-root` | `RootLemma.lean:121-143`, especially `hj` in `V` and the final use of `D`. The actual multivariable-polynomial and filtration calculation is still needed. |
| `ch3-exchange` | **RESOLVED in Phase 5.** `ExchangeTheorem.lean:16-46`, `LowRankIdentity.lean:107-205`, `RealPair.lean:19-132`, and `EqualRankValue.lean:97-209` are expanded. The six component reports under `work/phase5/exchange/` cover the top standard exchange, one-plane descent, and equal-rank value, with compiled scalar checks. The custom proof is used directly, so Gan--Qiu--Takeda is background, not a required input. Promoted to CHECKED after self-review. |
| `ch3-ribet` | **RESOLVED in Phase 5.** The Phase 4 report expands lines 91-245. `work/phase5/ribet-k/RESOLUTION.md` derives the normaliser `K` at lines 178-180 and proves the module and nonunit identities at lines 181-184. `NormaliserModel.lean` compiles under Lean 4.33.1 with no placeholders. Promoted to CHECKED after self-review. |
| `ch3-low-jumps` | `FewLowJumps.lean:35-163`, used at `ExponentTheorems.lean:76-86`. Per-letter depth and cup-product bounds are still required. |
| `spine-data` | **RESOLVED and upgraded to EXPLAINED.** `DataExist.lean:52-108` is expanded, including ranks, modulus and prime-window bounds, Behrend order, all five scale fields, and the final tower-degree density chain. Attribution to Montgomery and Vaughan Corollary 11.19 remains PENDING with the exact hypotheses listed in `work/phase5/ATTRIBUTION.md`. |
| `spine-landau` | **RESOLVED mathematically as CHECKED with attribution PENDING.** `PolarLandau.lean:34-136`, `PrimeError.lean:69-111`, `OneSidedCriterion.lean:28-36`, and `ZeroFreeTwist.lean:193-206` are fully expanded in `deliver/phase5/spine-landau.report.md`. The only remaining item is primary comparison with Montgomery and Vaughan Lemma 15.1; exact Lean hypotheses to match are recorded in `work/phase5/ATTRIBUTION.md`. |
| `ch3-one-square` | **RESOLVED.** `OneSquare.lean:22-134` is expanded: the sequential scalar-line limit, polynomial approximation, both equivariance fields, support-dependent integrability, finite-sum Fubini, and division only by nonzero `c`. The sequential scalar may still vanish. |
| `ch3-sparse-cups` | Cut packing and geometric-sum normalization at `SparseThickLetters.lean:261-271`. |
| `ch2-energy` | **RESOLVED in Phase 5.** Phase 4 resolves the outer decomposition through `Moments.lean:130`. `work/phase5/energy/RESOLUTION.md` supplies packet hypotheses, correlation/head-density normalization, and the numerical sieve comparison at `Moments.lean:131-182`, including the tail. `EnergyChecks.lean` compiles the polynomial, tail-power, and abstract numerical bounds under Lean 4.33.1. Promoted to CHECKED after self-review. |
| `spine-volume` | **RESOLVED and upgraded to EXPLAINED.** `TriangleNorms.lean:20-66` and `RowVolume.lean:37-58` are expanded, including both inductions, the beta=0 injectivity branch, Hecke determinant product, cost recurrence, and normalization. No nonzero `one_square` scalar is inferred. |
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

1. The following 9 INFERRED entries still require detailed proofs: `ch2-root`, `ch3-low-jumps`, `ch3-sparse-cups`, `spine-crude-rows`, `ch3-twist`, `spine-B`, `spine-fit`, `ch3-lift-ratio`, and `spine-one-sided`.
2. The three compact sublemmas have only local draft verification, no exact separate platform links. This is unchanged and is separate from the Phase 5 source-exposition promotions.
3. The platform graph is a coarser object than the source dependency graph. This is now classified, not eliminated.
4. Three required background works have no full theorem-level verification here, and the other required references have explicit hypothesis or normalization differences.
5. An expert referee must check the remaining arithmetic and automorphic blocks and the definition-layer cautions above.
6. The full compact build was not replayed locally. The required source environment differs from this VM and documented source requirements include 24 GB RAM, while this VM has 16.4 GB. MIT's external verification is cited evidence only.

The final plasTeX log reports 17 unresolved-label warnings. The generated native graph contains all 45 nodes and all 59 classified edges, and all 208 internal HTML links resolve. The warnings remain recorded rather than being described as a warning-free build.

## Phase 5 closure record

### Residuals closed in order

1. `ch3-ribet`: first attempt closed the normaliser and module equality at `RibetFirstOrder.lean:171-184`; `NormaliserModel.lean` compiles.
2. `ch2-energy`: first attempt closed packet hypotheses, correlation/head-density normalization, and the numerical sieve comparison at `Moments.lean:131-182`; `EnergyChecks.lean` compiles.
3. `ch3-exchange`: all three sub-entries closed after one coordinated run. The top standard exchange (`LowRankIdentity.lean:107-205`, `RealPair.lean:19-132`), one-plane descent (`EqualRankValue.lean:44-87`), and equal-rank value (`EqualRankValue.lean:160-209`) are covered by six accepted component reports. One report required correction of an unsupported unit-modulus assertion before acceptance; the corrected version was re-reviewed and accepted.

No residual consumed three failed attempts. There is no three-failure stop to record.

### Step 5 EXPLAINED upgrades

- `spine-data`: eight-part explanation with constructor and numerical density/scale examples.
- `spine-volume`: eight-part explanation with recurrence, zero-scalar branch, and determinant examples.
- `spine-star`: proof expanded from `New/Main.lean:121-146`, with the family comparison, division by positive rowDim, and a numerical inequality check. Its grade was already EXPLAINED; the proof itself was upgraded in this step.

### Final counts and attribution

The three grades are counted separately: 15 EXPLAINED, 21 CHECKED, and 9 INFERRED. Attribution is PENDING only for `spine-data` and `spine-landau`. All Phase 5 acceptance verdicts are self-review. Small checks ran under Lean 4.33.1; the pinned compact Lean 4.35.0 project was not replayed locally.

## Phase 6 supplement

Current exposition ledger: **11 EXPLAINED / 27 CHECKED / 7 INFERRED**. These are presentation grades and self-review, not independent referee approval, not changes in Lean theorem status, and not a compact Lean 4.35.0 replay. Earlier grading tables remain unchanged for provenance. `work/phase6/GRADE-REAUDIT.md` and `work/phase6/RESIDUAL-WORK.md` are the corrected current records.

Six former EXPLAINED entries return to CHECKED because their decisive calculations were cited rather than written out: `spine-polar`, `spine-crude`, `spine-window`, `ch3-height-nonneg`, `spine-ratio-sq`, and `spine-grh`. Two residuals were then promoted after full local eight-part review: `spine-B` and `spine-one-sided`.

The remaining seven residuals are:

1. `ch2-root`: multivariable polynomial and filtration calculation at `RootLemma.lean:121-143`, especially `hj` in `V` and the final use of `D`.
2. `ch3-low-jumps`: per-letter depth and cup-product bounds at `FewLowJumps.lean:35-163`, used at `ExponentTheorems.lean:76-86`.
3. `ch3-sparse-cups`: cut packing and geometric-sum normalization at `SparseThickLetters.lean:261-271`.
4. `spine-crude-rows`: delta formula and period/rescaling interactions at `CrudeRows.lean:211-247`.
5. `ch3-twist`: hypothesis preparation for `exists_anticyclotomic_twist` at `TwistForRows.lean:20-44`; the global twisting theorem remains a named input.
6. `spine-fit`: representation-row existence, odd-class Selmer bound and the common budget at `FitTwistsExist.lean:27-65`.
7. `ch3-lift-ratio`: `norm_det_compressedGramOp_arch_le` and its p-adic analogue at `LiftVolumeHeight.lean:47-72,76-101`.

No new mathematical failed attempts were recorded against these entries in the final local-first stage. The numeric IEEE underflow and a rejected use of `native_decide` on a real logarithm are tooling failures documented in `work/phase6/checks/`, not closed proof failures. Subsequent local checks compiled under Lean 4.33.1. The compact 4.35.0 development was not replayed.

`spine-data` still requires the primary comparison with Montgomery and Vaughan Corollary 11.19. `spine-landau` still requires primary comparison with Lemma 15.1. Exact hypotheses and the corrected attribution ledger are now in `work/phase6/ATTRIBUTION.md`. The old Phase 5 attribution file lists exchange as pending even though the later accepted Phase 5 ledger expanded its compact proof; only the two textbook comparisons remain pending.

Rubinstein zeta v2 and outline v1.5.15 were unavailable. The earlier outline 1.5.14 and zeta v1 were obtained and their local hashes recorded. The thirteen hypotheses described for unavailable zeta v2 are **0 read, 0 audited, 13 not obtained**, not thirteen closed items. `docs/06` was absent. The supplied inline eight-part standard was used instead and is not represented as a reading of `docs/06`.

The current JustRH TeX has 21 numbered `hypothesis` environments plus branch assumptions in Corollary 17.19. All are compared in `work/phase6/LANDMINES-AUDIT.md`. No manuscript landmine is certified closed by this comparison. Its former mass-formula Hypothesis 15.3 is now Proposition 15.3 with a proof, and the finite-correction hypotheses have also changed form, so old triage numbering is not treated as the current proof status.

Earlier toy and projection-definition corrections are recorded in `work/phase6/ERRATA.md`, not hidden: the admissible-data toy needs $ay=200$ rather than 16, its density comparison is $20\le1600\le10^8\le10^{12}$, and `Data.projectedPoincare` includes `Data.scaledInclusion`. Phase 5 files themselves remain unchanged.

`chktex` is unavailable rather than passed. The response main and supplement PDFs have embedded fonts and no overfull boxes, unresolved references, missing characters or fatal LaTeX diagnostics. Seven and eight long-table shrinkage notices respectively remain ordinary page-break notices and are logged. The exact current limitations, including underfull warnings, are recorded in `work/phase6/VALIDATION.md`. No Prove2Me writes or auth imports occurred.
