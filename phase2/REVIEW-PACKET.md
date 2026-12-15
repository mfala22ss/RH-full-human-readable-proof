# Review packet for Phase 2

Status: AI-drafted, Lean-linked, not refereed. This is a self-audit, not independent review. The authoritative compact source is commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

Each page states one yes/no reviewer question. `INFERRED` means prose not fully checked; it never means the Lean theorem is unproved.

## Page 1. May `one_square` have zero scalar?

**Lean statement.** `OneSquare.lean:69-70` concludes `∃ C κ` with nonzero `c`, but no condition `κ ≠ 0`. The sequential construction is at lines 80-86.

**Prose claim.** The theorem provides an exchange constant that might be zero. It must not be described as a nonzero proportionality.

**Evidence checked.** `SquareLawFourier.lean:69-72` shows the partner identity has the constant on its right-hand side. At zero this identity asserts that a partner-weighted sum vanishes and gives no comparison. The equivariance fields still exist.

**Reviewer question.** Do you agree that the whole `SquareLaw` structure is not logically empty, but its exchange conclusion has no nonzero-route content when κ equals zero, and that no proof of `κ ≠ 0` was found?

**Audit assessment.** Yes to both parts.

<div style="page-break-after: always;"></div>

## Page 2. Is later nonvanishing merely inherited from `one_square`?

**Lean statement.** `volume_iota_eq_prod_liftVolume` at `RowVolume.lean:37-57` separately proves `D.𝔷 ϑ ≠ 0` and the determinant product formula.

**Prose claim.** Nonvanishing must not be manufactured from `one_square`.

**Evidence checked.** Row 50-56 uses kernels, determinant nonvanishing and bilinear determinant identities. `OneDeterminant.lean:137` independently uses `det_gram_ne_zero_iff_linearIndependent`. Neither proof identifies its determinant with the sequential κ.

**Reviewer question.** Do you agree that these are independent nonvanishing arguments and not a missing proof that the `one_square` scalar is nonzero?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 3. Are universal claims over admissible data vacuous?

**Lean statement.** `exists_data` at `DataExist.lean:49-51` has `e0 : 0 < ε / 6`, `e1 : ε < 1 / 100`, and an eventual-in-x existential conclusion with explicit scale and thick-place properties.

**Prose claim.** Universal statements over `Data P` are meaningful only after supplying a witness in the regime where they are used.

**Evidence checked.** `AdmissibleData.lean:22-38` contains actual arithmetic and scale obligations. `DataExist.lean:52-108` constructs data, but its final arithmetic constructor inequalities remain INFERRED in `spine-data`.

**Reviewer question.** Do you agree that vacuity is excluded only in the stated large-x and epsilon regime, not unconditionally for every scale or parameter?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 4. Do the main predicates have nontrivial witnesses?

**Lean statement.** `IsPolar` is defined at `PolarLandau.lean:34-36`, `Data.IsFitFamily` at `FitTwists.lean:256-263`, and tidy grid data at `GridMove.lean:73-76`.

**Prose claim.** These are not just convenient empty predicates.

**Evidence checked.** `isPolar_primeError` supplies a polar witness under `d % 8 = 7`, primality and coprimality. `exists_isFitFamily` supplies a fit family for each admissible D. `exists_isTidy_integral_eq_gridPeriod` constructs tidy grid data with an integral identity. The third does not assert that all grid data are tidy or nontrivial.

**Reviewer question.** Do you agree that these witnesses settle existence only with the hypotheses and scope shown, while their readable proof expansions remain incomplete where marked INFERRED?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 5. Is `rowDim > 0` just a naming convention?

**Lean statement.** `Data.enough_forms` proves `0 < D.rowDim` at `ShortAndEnough.lean:173-178`.

**Prose claim.** The main squeeze divides by a genuinely positive row dimension.

**Evidence checked.** The positivity comes from `D.finrank_rows_ne_zero.pos`. Its supporting theorem is `Data.finrank_rows_ne_zero` at `FillingTheorem.lean:45-48`, derived from `ramifiedColumns_fill_rows`, not from the definition name.

**Reviewer question.** Do you agree that positivity is a theorem with a proof path and not a decorative assumption that could be dropped?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 6. Are the choice-based objects canonical?

**Lean statement.** `Data.scaledInclusion` at `ShortAndEnough.lean:116` uses `D.seesaw.choose.1`. `Isotypic.galRep` at `BaseLevel.lean:52-53` is `epsilon (Attached ...)`.

**Prose claim.** These objects must be used only through their specification lemmas. They are not canonical choices unless canonicality is separately proved.

**Evidence checked.** `D.seesaw.choose_spec` gives the required nonzero scalar and good-datum identity. In contrast, `epsilon (Attached ...)` alone supplies no representation property when no `Attached` witness is available. No unconditional nontrivial witness was found by this definitional inspection.

**Reviewer question.** Do you agree that the seesaw choice is legitimate through its specification, while `Isotypic.galRep` requires an explicit `Attached` witness before it can be described as a Galois representation?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 7. Does `finsum` prove that intended supports are finite?

**Lean statement.** `classSum` is a `finsum` at `PartialDerivComm.lean:135-136`. `covolumeSq` is a matrix determinant norm at `LevelForms.lean:204-206`.

**Prose claim.** Finite-support assertions must be proved at each definition, not inferred from the notation or from Lean returning zero on infinite support.

**Evidence checked.** `HasFiniteCosets` at `HeckeBasic.lean:13` explicitly encodes finite support, and line 26 rewrites a Hecke sum using it. `isBiInvariant_doubleCoset` provides compact-open finiteness. `covolumeSq` itself is a finite matrix determinant, but the support behavior of class sums inside it still uses their own definitions and instances.

**Reviewer question.** Do you agree that there is no blanket finiteness theorem covering every norm and covolume, and that future prose must name the finite instance used at each step?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 8. Does every unmatched graph edge represent a Lean call?

**Lean statement.** The original 59-edge comparison has 19 selected accepted-source routes and 34 routes through some accepted decomposition, leaving 25 unmatched.

**Prose claim.** The unmatched edges are now classified rather than forced into the platform graph.

**Evidence checked.** `blueprint/edge-kinds.json` records 9 source-backed transitive paths, 2 module-internal calls, and 14 explanatory-only edges. Every one of the other 34 edges is labeled by its selected-import or alternative-decomposition status. The two original graph counts remain unchanged.

**Reviewer question.** Do you agree that dashed explanatory edges must not be described as Lean dependencies and that the platform and source graphs should remain distinct?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 9. Are all eight background citations theorem-level matches?

**Lean statement.** Relevant ranges include `ZeroFreeTwist.lean:147-188`, `PolarLandau.lean:88-141`, `EqualRankValue.lean:97-145` and `Heights.lean:21-77`.

**Prose claim.** The citations support background but do not uniformly match the custom Lean statements.

**Evidence checked.** `paper/citation-audit.json` records theorem, page, edition and comparison for every item. Jutila has a different character family and bound from the Lean custom zero-density development. Montgomery-Vaughan exposes only front matter here. Gross has no accessible full text. Davenport is not needed as a source for the direct finite `primeError_eq_sum` manipulation, but its prime-window attribution remains unverified.

**Reviewer question.** Do you agree that bibliography verification is incomplete and that no theorem-number claim should be inferred from DOI metadata alone?

**Audit assessment.** Yes.

<div style="page-break-after: always;"></div>

## Page 10. Was the compact proof rebuilt locally?

**Lean statement.** The pinned compact project requires Lean 4.35.0 and Mathlib `56a00585`. This VM has Lean 4.33.1 and Mathlib `0df444a`.

**Prose claim.** No full compact replay is claimed.

**Evidence checked.** Only the three W2 drafts and their Lean 4.33.1 GRHLean preambles were compiled, separately, by `lake env lean`. Their axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. No full `lake build` was run.

**Reviewer question.** Do you agree that these are checks of the accepted port and its three extracted proof bodies, not a replay of compact Lean 4.35.0, and that MIT's build report is external evidence only?

**Audit assessment.** Yes.
