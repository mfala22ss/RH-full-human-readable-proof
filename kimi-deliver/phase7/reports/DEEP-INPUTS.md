# Outside and deeper inputs at the selected dependency boundary

## Status

Every EXPLAINED grade is local. The following are the named deeper declarations used rather than newly re-proved in ordinary prose. They are existing Lean declarations at compact commit `72fead102f663d5c7a407964a13dc0cf9d977207`, not independent Lean 4.35.0 replays or new independent proof approval. Each row states the interface actually used and where it is used. The full eight-part reports add the technical assumptions inside the relevant automorphic and p-adic structures. Two primary textbook comparisons remain separately pending below.

The source's own mathematical content is not replaced by a reference to "standard theory". No unsupported external axiom was introduced. An ancestor not expanded here remains a task for a later ordinary-mathematical exposition, not a hidden INFERRED grade for the current entry.

## Analytic and progression inputs

| Input and exact declaration | Interface or fact actually used | Used by |
|---|---|---|
| Prime-window estimate, `exists_prime_modEq_one_log_mem`, `src/Lib/Analytic/Primes/AuxiliaryPrimes.lean:69-71` | For `NeZero M`, $4\mid M$, eventually in $W$ all $k>1$ with $M^k\le W^A$ and every $U\in[W,W^A]$ have a prime $p\equiv1\pmod{M^k}$ with $\log p\in[U,U+W]$. | `spine-data`, short primes in `DataExist`. |
| Right-half-plane completed-function facts, `analyticAt_entireL`, `entireL_ne_zero`, `src/Lib/Analytic/Landau/PolarLandau.lean:52-56`; and logarithmic-derivative pole limit, `tendsto_sub_mul_logDeriv_entireL`, lines 64-73 | Analyticity and nonvanishing for $\Re s\ge1$; at a punctured pole, $(z-\rho)\,\logDeriv(\operatorname{entireL}\chi)$ tends to the analytic order. These are identities and meromorphic limits, not a zero-free claim in the critical strip. | `spine-polar`, `spine-landau`, `spine-grh`. |
| von Mangoldt Dirichlet series, `LSeriesHasSum_mul_vonMangoldt`, `PolarLandau.lean:58-62` | For $\Re s>1$, the character-weighted prime-power series is $\mathbf 1_{\chi=1}/(s-1)-\logDeriv(\operatorname{entireL}\chi,s)$. The principal correction is explicit. | Both channels in `spine-polar`. |
| Partial summation and Laplace integrals, `LSeries_eq_mul_integral'`, `laplace_pow`, used at `PrimeError.lean:95-98` and `PolarLandau.lean:47-50` | Convergence, coefficient partial-sum big-O hypotheses, and $\int_0^\infty v^ke^{-\lambda v}dv=k!/\lambda^{k+1}$ are supplied by earlier Lean results, not assumed from symbol patterns. | `spine-polar`, `spine-window`, `ch1-moments`. |
| Polar positive-measure Landau mechanism, `IsPolar.landau`, `PolarLandau.lean:88-136` | With $\beta>0$, nonnegative real residues at real $x>\beta$ and eventual one-sided error, a positive measure's moment generating function has no pole with $\Re\rho>\beta$. Its synthesis of meromorphic continuation, abscissa, Taylor coefficients and poles is not newly re-proved. | `spine-landau`, then `spine-grh`. |
| Quadratic-twist zero-density choice, `exists_entireL_quadTwist_ne_zero`, `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193-206` | Given $\beta>1/2$ and the unit class, chooses a prime in the class so that all required completed quadratic twists avoid the rectangle. Exact character and congruence hypotheses are the source's, not another zero-density theorem's. | `ch1-quad-twist`, `spine-landau`, `spine-grh`. |
| Level-change finite product, `DirichletCharacter.LFunction_changeLevel`, pinned Mathlib at `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:149-152`; principality at `DirichletCharacter/Basic.lean:88-90` | For $M\mid N$ with nonzero types, $L(\chi_N,s)=L(\chi,s)\prod_{p\mid N}(1-\chi(p)p^{-s})$, with the principal-pole hypothesis stated. It is used in the zero-preserving direction. | `spine-grh`. |

## Forms, dimensions and volume inputs

| Input and declaration | Interface or fact actually used | Used by |
|---|---|---|
| Short integral basis, `span_isShort_eq_top`, `src/New/Columns/ChainValuation.lean:105-147`, with transference `exists_short_basis_stdSpace`, `src/Lib/Adelic/Transference/MassBasic.lean:98-107` | Requires exact level, box/rank, different and archimedean cutoff conditions; gives the spanning development for the resulting constructing forms. | `ch2-short-span`, `spine-crude-rows`. |
| Poisson/second-moment filling package, `Filling.one_sided_poisson`, `Filling.energy_fixingSet_le`, `src/New/Filling/Moments.lean:105`, and `Data.ramifiedColumns_fill_rows`, `src/New/Filling/FillingTheorem.lean:22-47` | Supplies the induced spread property and subsequent almost-span dimension. Exact packet, local Hecke and cardinal normalizations are separate earlier input facts. | `ch2-poisson`, `ch2-energy`, `spine-B`. |
| Abstract spread-to-translates selection, `exists_few_translates`, `src/New/Heights/OneDeterminant.lean:97-111` | With `IsSpread` and finite-dimensional spaces, produces finite translates satisfying both cardinal cost and almost-span dimension. | `spine-B`, `spine-family`. |
| Exchange/product volume, `exchange_theorem`, `src/New/Exchange/ExchangeTheorem.lean:16`; `Data.volume_iota_eq_prod_liftVolume`, `src/New/Rows/RowVolume.lean:37-58` | The latter gives nonzero total volume and factors it as $\|c(\vartheta)\|^d\prod_{j=1}^m\lambda_j(\vartheta)$ with a controlled common scalar; the sequential `one_square` scalar may separately be zero. | `spine-volume`, `spine-ratio-sq`, `spine-C`. |
| Common comparison forms, `Data.exists_comparison_forms`, `src/New/Rows/ComparisonForms.lean:200-227` | Gives nonzero $\gamma_\vartheta$, adjoint relation, surjective detector $A$, tested/integral comparison lifts and an archimedean norm estimate, with all six output parts named in `ch3-lift-ratio`. | The archimedean and p-adic determinant bounds, `ch3-lift-ratio`. |
| Inverse-Hecke height, `Data.heightLe_inv_heckeValueProd_div`, `src/New/Rows/HeckeValueHeight.lean:223-237` | For a fit twist family the inverse Hecke-value ratio has height at most $10mx^{999}+k(6B_0-\mathsf U)$. | `ch3-lift-ratio`, then `spine-ratio-sq`. |
| Auerbach and tested projection, `exists_auerbach`, `src/Lib/General/LinearAlgebra/CommonEigenvectors.lean:19-35`; `AuxPair.normSqAt_starProjection_le`, `src/New/Selmer/FitTwists.lean:96-111` | Supplies dual-basis coordinates and norm-one scalar tests under the common-zero finiteness, and a nonincrease of squared norm after tested projection, under the exact subgroup/place hypotheses. | `ch3-lift-ratio`. |
| Grid period and denominator, `Data.exists_mul_endPeriod_mem_embValRing`, `src/New/Exchange/CrudeRows.lean:118-151`; archimedean bound `Data.endPeriod_le`, lines 153-184 | Gives $N\ne0$ with $N\le\exp(x^{99}b^2)$ and the finite-place denominator under tidiness, fixed level and coprimality, plus $\|\sigma P\|\le\exp(x^{200}b^2)\sqrt{B_{false}}\sqrt{B_{true}}$. | `spine-crude-rows`. |
| Short-step route through the grid, `Data.gridPeriod_climb`, `src/New/Exchange/CrudeRows.lean:106-114`, with `Data.hasRoute_succ`, lines 49-104 | Produces a common unit family and exact $2m^2$ cost, with route-period inverse normalization $T/(dc)$. No nonvanishing of the sequential square-law scalar is inferred. | `spine-crude-rows`. |
| Dual Weyl representation data, `exists_dual_pairing_of_isHCParam`, `src/Lib/GLn/Dual/DualWeights.lean:11-40` | Supplies the integer matrix $A$, invariance and class-integral evaluation, $CA=hI$, and the norm-preserving dual isometry used for period-to-coordinate comparisons. | `spine-crude-rows`. |

## Galois, crystalline and global fit inputs

| Input and declaration | Interface or fact actually used | Used by |
|---|---|---|
| Row balancing, `IsRow.eventually_isBalanced`, `src/New/Selmer/RowBalanced.lean:120-129` | For each row, gives eventual lattice $u_i$, $\gamma_i,\beta_i$ with augmented determinant bound and `IsBalanced`; finite intersection yields one common coefficient ring before the twist. | `ch3-twist`, `spine-fit`. |
| Common anticyclotomic twist, `exists_anticyclotomic_twist`, `src/New/Selmer/TwistTheorem.lean:103-111` | Given balanced representations, finite Hecke families, finite budgets and local inertia conditions, gives common $I,\psi$ for every $d\in[1,m]$, auxiliary bounds and eventual Selmer bounds. The proof components at lines 112-195 are not claimed rederived. | `ch3-twist`, then `spine-fit`. |
| Representation rows, `exists_row_for_all_twists`, `src/New/Selmer/RowsExist.lean:29-55`; `exists_hasRow_auxPair`, lines 61-89 | Supplies `HasRow` for the untwisted rank-one and good-eigensystem inputs respectively, with the characteristic and trace/weights hypotheses in `spine-fit`. | `spine-fit`. |
| Denominator conversion, `denominatorLe_rowBudget`, `src/New/Selmer/DenominatorBound.lean:47-166` | Converts the same auxiliary twist and `SelmerLengthLe` at common modulus into the `DenominatorLe` estimate with coefficient `rowBudget * log l`. | Both channels of `spine-fit`; `ch3-lift-ratio` assumes its output. |
| Odd-class length estimate, `exists_length_shaOdd_le`, `src/Lib/Cyclotomic/OddSha/OddShaBound.lean:69-134` | For the specified cyclotomic CM field gives nonzero $X$ with explicit factor $2^{4(N+t+3)^{27}}h_E$ and $\operatorname{length}_O(shaOdd)\le addVal(O,X)$, subject to roots-of-unity and coefficient ring hypotheses. | The odd-class part of `spine-fit`. |
| Crude class number and field normalization, `classNumber_le`, `src/Lib/General/NumberTheory/ClassNumberBound.lean:10-24`; `finrank_eq_two_mul_card_infinitePlace`, `abs_discr_eq_rootDiscr_pow`, `src/Lib/General/Analysis/ZpowSum.lean:34-42` | $h_E\le(2^{[E:\mathbb Q]}|\operatorname{disc}E|)^{[E:\mathbb Q]+1}$, plus $[E:\mathbb Q]=2f$ and $|\operatorname{disc}E|=rootDisc^{2f}$. | Global budget in `spine-fit`. |
| Cut-window and safe pairing walk, `SidePairing.scaledCupBounds_of_cut_windows`, `SparseThickLetters.lean:199-243`; `scaledCupBounds_of_points_at_cuts`, `src/New/Lift/LongGap.lean:273-309` | The first supplies the cut/deep-point input at every packing/sign requirement, the second turns nearby strict exponent inequalities and cost sum into `ScaledCupBounds`. | `ch3-sparse-cups`, `ch3-low-jumps`. |
| Depth operators and multiplicity relations, `exists_reaches_depth_succ`, `exists_reaches_deep`, `src/New/Lift/LongGap.lean:161-191`; `exists_comb_of_jumpMultiplicity_le`, lines 361-404 | Produces the explicit-depth Galois operator with bounded cost on finite intervals, and a unimodular relation from jump multiplicity under strict old-depth ordering. | `ch3-low-jumps`. |
| Cokernel-to-points and no-gap conversion, `pointsOver_nonempty_of_killsCokernel`, `LongGap.lean:150-159`; `pointsOver_nonempty_of_noMultipleNear`, lines 314-323 | Supplies points with initial and deep exponents and the improved-exponent conversion, at explicit different/cost charges. Unramifiedness makes the stated charge zero. | `ch3-sparse-cups`, `ch3-low-jumps`. |
| Stepanov/ Gauss product calculation, `stepanov_count`, `aeval_sub_mem_of_gaussFiltration`, `RootLemma.lean:24-34,70-81` | Local residue-class coprime factors give degree lower bounds. The substitution induction returns main and cross-filtration memberships. | `ch2-root`. |

## Algebraic-height inputs

- `isAlgebraic_of_padic`, `src/Lib/CM/Genus/QuadraticZeta.lean:15-24`: uniform 2-adic boundedness gives `IsAlgebraic ℚ H`. Its analytic-countability proof remains a named input to `ch3-height-nonneg`.
- `exists_ringEquiv_extend`, `src/Lib/General/LinearAlgebra/CommonEigenvectors.lean:35-47`: supplies global ring isomorphisms extending finite-generated embeddings needed for conjugate norms.
- `mk_complex_eq_mk_padicAlgCl`, `src/Lib/PadicHodge/PeriodRings/Ainf.lean:16-18`, `PadicAlgCl.norm_extends`, `Padic.eq_padicNorm`: cardinal comparison and the two exact norm identifications used at every finite prime in the product formula.
- `Algebra.norm_eq_prod_embeddings`, `AlgHom.card`, `Nat.prod_pow_prime_padicValNat`: finite separable norm/embedding count and rational prime factorization used to normalize by positive field degree. The source proof and nonzero divisor are explicitly expanded in `ch3-height-nonneg`; the underlying library facts are not replayed.

## Literature comparisons separate from formal interfaces

- Shapira Theorem 1 and Jutila Theorem 2 were read and compared with respective compact constructions. Their formulations, family and normalizations differ, so they remain comparison background rather than dropped-in premises. Exact details are in the retained Phase 5/6 attribution records.
- Davenport, Behrend's original argument, Gross, Gan-Qiu-Takeda, Bost-Gaudron and additional source bibliography were not uniformly available at exact hypothesis level. They are not treated as replacements for the compact declarations. No guessed theorem/page is inserted here.

## Two outstanding primary comparisons

1. **PENDING.** Montgomery and Vaughan Corollary 11.19 to `exists_prime_modEq_one_log_mem`. Required exact hypotheses are given in `ATTRIBUTION.md`.
2. **PENDING.** Montgomery and Vaughan Lemma 15.1 to `IsPolar.landau`. Required meromorphic/residue/growth normalization is given there.

The official 58-page preview contains metadata and the Section 15.1 contents entry at page 463 but neither required statement. Do not upgrade either status without obtaining and comparing the primary text.
