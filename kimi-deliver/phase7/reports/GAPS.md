# Current gaps and review limits after Step 3

## Current mathematical exposition status

**24 EXPLAINED / 21 CHECKED / 0 INFERRED**, all self-review. Every former INFERRED residual was expanded and independently reread against the compact code by this agent. There remain meaningful CHECKED entries whose current prose does not meet every part of the eight-part standard. EXPLAINED does not mean every deep ancestor theorem has been reproved in this project.

No new proof of RH or GRH is claimed by this prose work. Compact source remains `72fead102f663d5c7a407964a13dc0cf9d977207`. No compact Lean 4.35.0 replay or source axiom printout was run.

## Every entry not EXPLAINED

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

These are not claims that Lean declarations have holes. They are the exact expenses remaining for a complete eight-part prose presentation.

## Rubinstein v2 hypotheses

All thirteen were extracted and compared. The status is **0 CLOSED BY COMPACT, 5 PARTIAL, 8 OPEN**. Only H0, H1, H4, H7 and H12 are PARTIAL. This comparison is not a claim that v2's hypotheses are false, and none is added as a new compact theorem. See `RUBINSTEIN-V2-13.md` for full quantified statements, pages and exact declaration comparisons. The v2 dependency map uses the original lattice-based development, not the compact short rewrite, so slope and common-witness shorthand cannot silently be identified.

## Unresolved textbook attribution

`spine-data` needs the exact primary statement of Montgomery and Vaughan Corollary 11.19 compared with `exists_prime_modEq_one_log_mem`, `AuxiliaryPrimes.lean:69-71`: eventual uniformity, $k>1$, $M^k\le W^A$, $4\mid M$, and $\log p\in[U,U+W]$ with $U\in[W,W^A]$.

`spine-landau` needs the exact primary statement of Lemma 15.1 compared with `IsPolar.landau`, `PolarLandau.lean:88-89`, including the residue signs, meromorphic continuation, growth and endpoint normalization, and the source's $Ke^{\beta v}-E(v)e^v$ measure correction. Only the 58-page official preview was obtained; it contains metadata and a contents entry for Section 15.1 at page 463, not either required exact statement. Both remain PENDING, not inferred from secondary literature.

## Named deep and computational inputs not expanded here

The current EXPLAINED grade is local. It does not imply every cited ancestor was proved in a complete new exposition. `DEEP-INPUTS.md` names the families, including the anticyclotomic theorem, the general cut-window cup constructor, comparison-form detection, grid/end-period bounds, the unramified crystalline-depth operators, the Ribet denominator bound, the odd-Sha estimate, and the major analytic continuation and determinant calculations. Each row names the exact declaration used and its actual application, rather than saying "standard theory".

Known formulation cautions remain:

- The sequential scalar in `one_square` can be zero. It is not used for chain nonvanishing.
- Membership in $\mathbb C^\times$ is not a modulus-one assertion.
- `Data.projectedPoincare` retains `Data.scaledInclusion`, `ShortAndEnough.lean:116-121`.
- One-sided normalization is by `maT`, not only by `m`. The second-scale window is attached with $t_0=10^6\log x$ and with $D'.x_1=e^u$, `New/Main.lean:149-167`.
- The toy data example has $ay=200$, not 16. The density check is $AZ=20\le1600\le10^8\le10^{12}$, not an equality of tower degree and a set-times-power quantity.
- The linearly independent family must not be conflated with every word index or induced class; no nonzero sequential scalar is used instead.
- The finite-support correction at pole one has a separate proof. Lean's division-by-zero convention is not used as the mathematical justification of that proof.

## Global verification unavailable

The pinned source requests Lean 4.35.0 and Mathlib `56a00585`. The installed small-check toolchain is Lean 4.33.1, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. No Lean 4.35 setup was installed in this phase. The compact README's full-build instruction allows 24 GB RAM; this VM has about 15 GiB total and no swap. Therefore global `lake build`, `#print axioms riemannHypothesis`, and `#print axioms New.grh` were **not done**. Any such commands, citations to external build reports, or isolated small Lean checks would have different semantics from a global replay and are not mixed in the totals.

`chktex` is unavailable, not passed. PDF structural checks do not validate mathematical correctness. No independent referee, external author, or other model supplied proof approval. No local arithmetic check is represented as a compact source replay. No Prove2Me writes or authentication imports occurred.
