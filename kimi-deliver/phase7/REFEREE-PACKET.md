# Referee packet: compact RH/Dirichlet GRH exposition

**Current self-review: 24 EXPLAINED / 21 CHECKED / 0 INFERRED.** This packet is not an independent referee report. The compact project was not replayed at Lean 4.35.0, and all source readings and grade decisions here are by this model. No Prove2Me writes or authentication imports occurred.

## The theorem chain, one page

The following is the dependency spine, including the inputs needed to pass from local constructions to the final statements. Every name below points at the compact commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

| Step | Exact compact input or declaration | Established use |
|---|---|---|
| Data | `src/New/Data/DataExist.lean:49-108` | Eventual admissible data `exists_data`, including ranks, primes, class and weight scales. |
| Theorem A | `src/New/Endgame/ShortAndEnough.lean:138-168` | `Data.short_forms`: short lifted forms and index bounds. |
| Theorem B | `ShortAndEnough.lean:173-178` | `Data.enough_forms`: few translates nearly spanning row space. |
| Selected family | `src/New/Endgame/LongForms.lean:78-92` | Independent translated family, almost-span count, covolume/index bound. |
| Chain volume | `src/New/Rows/RowVolume.lean:37-58` | Nonzero total determinant, factorization into common scalar and one-lift volumes. |
| Fit family | `src/New/Selmer/FitTwistsExist.lean:24-65` | A common twist for all permitted powers with two denominator channels and ratio height. |
| Single ratio | `src/New/Rows/LiftVolumeHeight.lean:103-127` | Height of one lift-volume ratio from compressed determinant at finite and infinite places. |
| Squared reciprocal | `src/New/Endgame/LongForms.lean:19-32` | Sum of one-lift and common scalar costs, exact target coefficient. |
| Theorem C | `LongForms.lean:63-71` | Integral forms are long via reciprocal ratios and nonnegativity of the constant height. |
| Product formula | `src/New/Heights/Heights.lean:65-77` | `HeightLe.nonneg`, applied to constant family one with explicit field-degree normalization. |
| Star | `src/New/Main.lean:121-146` | Cancels shared main height, yields `m * remainder <= (log b)^2 * budget`. |
| Second scale | `src/New/Endgame/OneSidedCriterion.lean:73-99` | A point with signed error at most `exp(-t)` inside the required window. |
| One-sided estimate | `src/New/Main.lean:149-167` | Eventual prime-error upper bound with exact `maT`, `t0` and window normalization. |
| Polar transform | `src/New/Endgame/PrimeError.lean:69-111` | Finite-prime Laplace representation and both residue channels, including exceptional pole one. |
| Landau criterion | `src/New/Endgame/OneSidedCriterion.lean:28-36`, with `PolarLandau.lean:88-136` | Force residue zero under one-sided error and favorable twist zero region. |
| Twist choice | `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193-206` | Supplies the needed rectangle of nonvanishing quadratic twists. |
| Dirichlet half-plane | `src/New/Main.lean:174-190` | `New.grh`: change of finite level, self-inverse class, epsilon selection and pole exception. |
| Critical-line forms | `src/New/Main.lean:194-204` | Functional-equation reflection to the critical line. |
| RH wrappers | `src/Main.lean:4-10` | `riemannHypothesis` and `riemannZeta_eq_zero_re`, `LFunction_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`; no zero of the relevant function in the forbidden zone. |
| Proof checks | `src/lean-toolchain:1`, installed focused checks | Source requests Lean 4.35.0. Selected arithmetic files compiled at 4.33.1. No global `lake build` or global `#print axioms` was run. |
| Exact comparison | Rubinstein v2 Part III, Section III.11 | 0 CLOSED BY COMPACT / 5 PARTIAL / 8 OPEN among H0-H12. No formal comparison to the original lattice architecture is claimed beyond those verdicts. |

\clearpage
## Every entry not EXPLAINED

Each remaining CHECKED entry needs more than source-shaped prose to meet the eight-part standard. The status is presentation-only, not a defect in the underlying Lean statements.

| Entry | Exact declaration and remaining explanatory gap |
|---|---|
| `ch1-behrend` | `exists_three_term_free`, `src/New/Data/DataExist.lean:20-36`. Current prose verifies the cyclic mixed-radix map but does not exhibit the full sphere, wraparound and squared-distance calculation under a complete eight-part repair. |
| `ch1-class-group` | `exists_mul_principal`, `DataExist.lean:41-45`. The class-pigeonhole argument is translated, but its ideal-class multiplication, multiplicity choice and algebraic normalization are not expanded with all eight parts. |
| `ch1-place-thick` | `Data.placeClass_of_thick`, `Magnitudes.lean:34-35`. The field application `thick_eq_neg_one_mod` is stated, but the divisibility instantiations and class meaning are not given a complete eight-part explanation. |
| `ch1-height-row` | `Data.heightPerRow_le`, `ShortAndEnough.lean:48-70`. The level-weight identity is covered, but the Stirling estimate's local instantiation, total remainder scale conversion and background bounds are not fully expanded at this standard. |
| `ch1-moments` | `IsPolar.eventually_moment_le`, `OneSidedCriterion.lean:41-67`. The radius, analytic compact thickening, derivative induction and Taylor domination remain prior-input explanations rather than a full eight-part proof of the analytic engine. |
| `ch1-quad-twist` | `exists_entireL_quadTwist_ne_zero`, `ZeroFreeTwist.lean:193-206`. A long Phase 5 source expansion exists, but the complete eight-part integration of primitive-character preparation, integrated three-lines and zero-density comparison remains unfinished. Jutila is not a definition-and-family match. |
| `ch2-seesaw` | `seesaw_periods`, `RallisFormula.lean:148` and following source proof. The Rallis/seesaw pairing identity, measure normalization, exchange-scalar/projection and source equality chain have not been fully expanded in my exposition. |
| `ch2-poisson` | `Filling.one_sided_poisson`, `GlobalSieve.lean:92` and following proof. Repeated Poisson unfolding, local-test normalization and the majorant sum are only checked against selected parts, not a full local eight-part derivation. |
| `ch3-exchange` | `exchange_theorem`, `ExchangeTheorem.lean:16-46`, with `LowRankIdentity`, `RealPair` and `EqualRankValue`. The tower residue/exchange route is long and outline coverage is not a full replacement of all local pairing and equal-rank calculations. |
| `ch3-ribet` | `ribet_first_order`, `RibetFirstOrder.lean:91-245`. The normalizer and module identity were repaired, but the global Galois/crystalline-Selmer assembly with all matching row and norm data remains at named previous-input level. |
| `ch3-one-determinant` | `one_determinant`, `OneDeterminant.lean:129-148`. The abstract determinant identity is identified, but the p-adic integral-combination matrix, index normalization and full height calculation are not all given a new eight-part proof. |
| `ch2-jet-exponent` | `Data.le_jetExponent`, `JetExponentBound.lean:168-204`. The full `localAsk`/`collisionSum` summability arguments, periodic coupling count and exact collision normalization are not completely expanded. |
| `spine-landau` | `entireL_ne_zero_of_primeError_le`, `OneSidedCriterion.lean:28-36`. The local application is documented, but the large positive-measure continuation and Taylor-pole contradiction remain at prior-input level, and the attribution to Montgomery and Vaughan Lemma 15.1 is PENDING. |
| `ch2-short-span` | `Data.span_short_ramifiedColumns`, `ChainValuation.lean:251` and following sheets. The short-basis projection to ramified columns and the complete range/index normalization remain only source-matched in the current report. |
| `ch2-sieve` | `Filling.sieve`, `GlobalSieve.lean:172` and following. The full cutoff second-moment split, cardinalities and comparison with the final sieve total are not all reconstructed. |
| `ch3-one-square` | `one_square`, `OneSquare.lean:59-134`. The sequential scalar limit, polynomial approximation and affine normalizations still need full eight-part detail. The sequential scalar is not proved nonzero; chain-volume nonvanishing is separately from injectivity, not from this scalar. |
| `ch2-energy` | `Filling.energy_fixingSet_le`, `Moments.lean:105-182`. Packet-by-packet covariance, environmental normalization, local correlation treatments and cut-tail comparisons remain only partly integrated despite the Phase 5 normalization repair. |
| `ch3-volume-rows` | `Data.heightLe_volume_rows`, `LongForms.lean:39-58`. The full sparse-basis completion, one-index matrix map, covolume elementary estimates and determinant proof are not given a new complete eight-part repair. |
| `spine-grh-line` | `New.zeros_on_line`, `New/Main.lean:194-196`. The functional equation, gamma-factor nonvanishing cases, and ordinary/gamma-completed imprimitive character conversion are cited rather than fully expanded. |
| `spine-rh-transfer` | `New.zeta_zeros_on_line`, `New/Main.lean:200-204`. The zeta specialization and reflected-zero normalization are translated but not supplied with all eight proof components. |
| `spine-rh-full` | `riemannHypothesis`, `src/Main.lean:4`. Its final wrapper is identified, but this document does not promote a global replay or derive every specialized proposition in full explanatory form. |

## Outside and deeper inputs, with the declarations actually used

The table below lists the prior inputs cited by the new eight-part reports. A fuller interface and hypothesis ledger is in `DEEP-INPUTS.md`, and every report lists its exact remaining background. The declarations are existing source results, not newly replayed here and not independent theorem-approval citations.

| Family | Declaration and established output used in the reports |
|---|---|
| Prime windows | `src/Lib/Analytic/Primes/AuxiliaryPrimes.lean:69-71`, `exists_prime_modEq_one_log_mem`, supplies prime in each logarithmic arithmetic-progression window under `NeZero M`, `4 | M`, `M^k <= W^A`, `U ∈ [W,W^A]`. |
| Completed functions | `PolarLandau.lean:52-73`, `analyticAt_entireL`, `entireL_ne_zero`, `LSeriesHasSum_mul_vonMangoldt`, `tendsto_sub_mul_logDeriv_entireL`, supply analytic continuation, basic nonvanishing at Re s >= 1, principal pole correction, and pole-order limits. |
| Polar Landau | `PolarLandau.lean:88-136`, `IsPolar.landau`, builds nonnegative-measure continuation and rules out poles right of a one-sided threshold. Its full proof and primary book comparison are not newly reproved here. |
| Zero-density choice | `ZeroFreeTwist.lean:193-206`, `exists_entireL_quadTwist_ne_zero`, supplies the rectangle used for no zeros of quadratic twists, not a general free zero-density shortcut. |
| Finite level product | Pinned Mathlib `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:149-152`, `LFunction_changeLevel`, gives `L(chi_N,s) = L(chi,s) * finite Euler product` with its principal-pole premise. |
| Short bases and filling | `ChainValuation.lean:105-147`, `span_isShort_eq_top`; `Moments.lean:105-182`, `energy_fixingSet_le`; `FillingTheorem.lean:22-47`, `ramifiedColumns_fill_rows`; and `OneDeterminant.lean:97-111`, `exists_few_translates`, supply finite translates and spread under their exact local conditions. |
| Volume/exchange | `RowVolume.lean:37-58`, `volume_iota_eq_prod_liftVolume`, supplies nonzero total determinant and common-scalar/one-lift factorization. The sequential scalar in `one_square` is not asserted nonzero. |
| Comparison and Hecke inputs | `ComparisonForms.lean:200-227`, `exists_comparison_forms`, supplies adjoint/nonzero/surjective/tested/integral/norm data; `HeckeValueHeight.lean:223-237`, `heightLe_inv_heckeValueProd_div`, supplies inverse-Hecke height `10m x^999 + k(6B0-dirCost)`. |
| Gram bases and projection | `CommonEigenvectors.lean:19-35`, `exists_auerbach`, supplies a common dual basis and norm-bounded coordinates; `FitTwists.lean:96-111`, `normSqAt_starProjection_le`, supplies nonincrease under the hypotheses used in the lift ratio. |
| Periods and duality | `CrudeRows.lean:118-151`, `exists_mul_endPeriod_mem_embValRing`, supplies nonzero finite denominator and bound; `CrudeRows.lean:153-184`, `endPeriod_le`, supplies the two-square-root conjugate bound; `CrudeRows.lean:106-114`, `gridPeriod_climb`; and `DualWeights.lean:11-40`, `exists_dual_pairing_of_isHCParam`, supply the route, common unit and integral dual norm facts. |
| Rows and twisting | `RowBalanced.lean:120-129`, `IsRow.eventually_isBalanced`, eventual common lattice and balance; `TwistTheorem.lean:103-111`, `exists_anticyclotomic_twist`, common auxiliary character and eventual Selmer length; `RowsExist.lean:29-89`, supplies untwisted `HasRow` for both row channels. |
| Denominator and odd classes | `DenominatorBound.lean:47-166`, `denominatorLe_rowBudget`, turns matching spanning/Selmer data into the denominator bound; `OddShaBound.lean:69-134`, `exists_length_shaOdd_le`, gives nonzero odd-class integer and bounded length; `ClassNumberBound.lean:10-24`, the number-field class-number bound used in scale accounting. |
| Cup-product operators | `SparseThickLetters.lean:199-243`, `scaledCupBounds_of_cut_windows`; `LongGap.lean:161-191`, `exists_reaches_deep`; `LongGap.lean:273-309`, `scaledCupBounds_of_points_at_cuts`; `LongGap.lean:361-404`, `exists_comb_of_jumpMultiplicity_le`; and the corresponding no-gap point constructors. These supply the explicit local crystalline-depth, cup and unimodular relation data at their exact sign/window/cost constraints. |
| Root and Stepanov | `RootLemma.lean:24-34`, `stepanov_count`; `RootLemma.lean:70-81`, `aeval_sub_mem_of_gaussFiltration`. Coprime residue-class linear factors count roots, and substitution gives main/cross Gauss memberships. |
| Height algebraicity and conjugates | `QuadraticZeta.lean:15-24`, `isAlgebraic_of_padic`; `CommonEigenvectors.lean:35-47`, `exists_ringEquiv_extend`; `Ainf.lean:16-18`, `mk_complex_eq_mk_padicAlgCl`; `Algebra.norm_eq_prod_embeddings`, `AlgHom.card`, and the prime factorization in `Nat.prod_pow_prime_padicValNat`. These support the finite-degree conjugate products and nonzero normalization in `ch3-height-nonneg`. |

The odd-class spelling above is literal source terminology. The actual class-number statement and bound, not a guessed book attribution, are in `DEEP-INPUTS.md`.

## Pending attributions and verification limits

**Both primary textbook comparisons remain PENDING.** For `spine-data`, the exact primary statement of Montgomery and Vaughan Corollary 11.19 was unavailable, so eventual uniformity and logarithmic-window hypotheses could not be compared with `AuxiliaryPrimes.lean:69-71`. For `spine-landau`, the primary Lemma 15.1 was unavailable, so its residue, meromorphic continuity, growth and endpoint conventions could not be compared with `PolarLandau.lean:88-136`. The official 58-page preview contains the title and the contents line putting Section 15.1 at page 463, not the required exact statements. The outline's Lemma 1.1 is a secondary formulation only.

The pinned source requests Lean 4.35.0 and Mathlib `56a00585`. The installed focused-check toolchain is 4.33.1. No full compact Lean 4.35.0 replay was done: the source's own `README.md:25` allows 24 GB RAM and this VM had about 15 GiB total with no swap. Therefore neither `#print axioms riemannHypothesis` nor `#print axioms New.grh` was run. Fourteen module-independent arithmetic checks did run at 4.33.1. All source comparisons and promotions are self-review, not independent referee approval.

Rubinstein v2 has 0 CLOSED BY COMPACT, 5 PARTIAL and 8 OPEN. All thirteen hypotheses were extracted, but a similar shorthand is not a definition match. v1.5.15 identifies lighter classical routes without changing the formal code. Earlier Phase 6 claims that these sources and `docs/06` were unavailable are historical only. Current Phase 7 source availability and the exact quoted gate are in `SOURCE-REVISIONS.md`.

\clearpage
## Fifteen yes/no referee questions

These are deliberately factual, checkable questions, not a second proof or review-by-generation.

| Question | Answer and exact location |
|---|---|
| 1. Is the transported larger-level ordinary L-function zero redundant with the regularized principal-case zero? | **No.** Both cases are separated in `src/New/Main.lean:178-183`; principal `pole` is excluded by `src/Statements.lean:6-8`. |
| 2. Is $9240q-1$ a unit merely because the prose calls it one? | **No.** Source has `(IsUnit.of_mul_eq_one ... )`, and my report computes the square modulo `18480*q`, at `src/New/Main.lean:182-183`. |
| 3. Is every nonzero sequential `one_square` scalar needed for chain-volume nonvanishing? | **No.** It may be zero; `RowVolume.lean:37-58` separately supplies chain nonvanishing through the lift maps, and `OneSquare.lean:59-134` is not used as a nonzero-scalar theorem. |
| 4. Does membership in `C^x` mean modulus one? | **No.** The bounded common scalar and nonzero witnesses in `RowVolume.lean:37-58` and `CrudeRows.lean:191-247` are used without such a modulus assertion. |
| 5. Are both finite-prime Laplace identities written before taking the residue? | **Yes.** `(s-1)I0 = D` and `sI1 = D` are derived at `PrimeError.lean:91-102`, yielding `D/(s(s-1))`; both channels use `logDerivMean` and `LSeriesHasSum_mul_vonMangoldt`. |
| 6. Does the residue formula at point one simply substitute into denominator `s(1-s)`? | **No.** The analytic propagation of reality for `H=G/s-kappa` at `PrimeError.lean:78-83` and the separate punctured limit at lines 82-87 handle it. |
| 7. Is the polar-window integrand positive everywhere? | **No.** Inside `[t,t^2]` it uses the negated contradiction assumption; outside it uses the two auxiliary exponentials and tail growth. The exact split is `OneSidedCriterion.lean:85-99`. |
| 8. Is the crude inequality just the instruction "expand and absorb"? | **No.** It has the explicit finite ask bound, log/factorial/period exponents and the scale conversion at `ShortAndEnough.lean:74-82` and my corrected `spine-crude` report. |
| 9. Is `HeightLe.nonneg` an assertion that every local height term is nonnegative? | **No.** It only proves `0 <= c` for constant family one, via conjugate products and the finite product formula at `Heights.lean:65-77`. |
| 10. Does the twist preparation give each row its own coefficient ring? | **No.** The finite eventual intersection chooses one common ring before applying the anticyclotomic theorem, at `TwistForRows.lean:23-27`; powers and `invAvatar` are distinguished. |
| 11. Is the sparse thick-letter geometric bound only an asymptotic sum claim? | **No.** `sum_range_succ` and the strict sum `< 2p^J` give the center bound with the floor `3b/5`, at `SparseThickLetters.lean:266-270`. |
| 12. Is the archimedean eigenvalue cancellation division by an arbitrary nonzero field element? | **No.** The denominator is the table sum `Q`, whose positivity follows from the eigenvector and the positivity of the Weyl Gram form, at `LiftVolumeHeight.lean:84-101`. |
| 13. Does the crude-row square-root step require the norm to be nonzero? | **No.** It uses Lean's `div_sqrt`, handled at zero as well, at `CrudeRows.lean:246-247`. |
| 14. Are all thirteen Rubinstein v2 hypotheses closed by compact entries? | **No.** Only H0, H1, H4, H7 and H12 are PARTIAL. Per-word ranks, word heights, slope packages, and the common map/slope interfaces remain unmatched in the exact v2 statements (`zeta-paper_v2.tex:10215-10429,10824-10848`). |
| 15. Have two primary textbook comparisons or a full compact replay been completed? | **No.** `ATTRIBUTION.md` leaves both textbook matches pending; `src/lean-toolchain:1` pins 4.35.0, while only the selected 4.33.1 arithmetic checks were run. No global build nor global axiom printout was performed. |

## Remaining target for expert review

The most useful remaining check is an expert source replay and review of the named deep ancestors, not simply an increase in the local grade count. The two pending textbook proofs require the primary text before any attribution can be called verified. The 21 CHECKED ledger entries above state precisely which ordinary explanations have not yet met the eight-part standard.

