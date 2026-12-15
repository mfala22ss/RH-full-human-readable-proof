# Phase 2 W5 definition review

Status: AI-drafted, Lean-linked, not refereed. This is a source inspection, not an independent referee report.

Source: compact commit `72fead102f663d5c7a407964a13dc0cf9d977207`. The proof environment was not rebuilt.

## Zero scalar in `one_square`

The formal conclusion at `src/New/Exchange/OneSquare.lean:69-70` is:

```lean
∃ C κ, ∀ i, ∃ c ≠ 0, ‖c‖ ^ 2 = C * lValueProd (𝔪 i).places (ν i) e ∧
  ∀ f (l : _ →ₗ[ℂ] ℂ), SquareLaw (χ i) σ (κ / c) (l <| u i · f) (l <| v i · f)
```

No conjunct says `κ ≠ 0`. The theorem constructs κ as a limit in the closed span of integrals at lines 80-86, not as a determinant or as a nonzero unit.

`SquareLaw`, at `src/New/Exchange/SquareLawFourier.lean:69-72`, has two determinant-equivariance fields and a partner identity:

```lean
partners Φ Ψ : IsPartner ⊤ σ χ Φ Ψ →
  ∑ y, Ψ y * L' y = c * ∑ x, Φ x * L x
```

If the constant c is zero, the right side is zero. The equivariance fields do not disappear, but the partner identity carries no comparison between nonzero route data. Calling the whole structure logically empty would be too strong; calling its exchange content nontrivial at zero would also be wrong.

`Data.volume_iota_eq_prod_liftVolume`, at `src/New/Rows/RowVolume.lean:37-57`, separately proves `D.𝔷 ϑ ≠ 0` and the product formula. Its line 50 uses kernel and determinant nonvanishing. The one-determinant proof at `src/New/Heights/OneDeterminant.lean:137` separately obtains nonvanishing of a Gram determinant from linear independence. Neither identifies its nonzero determinant with the sequential κ of `one_square`. No source-backed proof of `κ ≠ 0` was found, and none should be added to the exposition.

## Vacuity and witness table

| object | meaning in the source | nontrivial witness or limitation |
|---|---|---|
| `Data P` | A large structure of scales, primes, congruences and geometric hypotheses at `AdmissibleData.lean:22-38`, not a bare tuple of convenient parameters. | `exists_data` at `DataExist.lean:49-108` supplies data only eventually in x, with `0 < ε/6` and `ε < 1/100`, and with the stated second-scale, logarithm and thick-place conclusions. There is no unconditional witness for all x or all ε. |
| `IsPolar E r` | Measurability and exponential growth of E, a Laplace integral continuing meromorphically, analyticity after multiplication by `s-1`, and specified simple-pole residues at `PolarLandau.lean:34-36`. | `isPolar_primeError` at `PrimeError.lean:69-127` supplies a nontrivial example when d is prime, `d % 8 = 7` and M is coprime to d. The conditions are part of the witness, not optional syntax. |
| `Data.IsFitFamily θ` | Coprimality, a uniform denominator budget and height bounds for ramified pair ratios at `FitTwists.lean:256-263`. | `exists_isFitFamily` at `FitTwistsExist.lean:24-65` supplies θ for each admissible D. This is an existence statement over already admissible D. Its prose expansion remains INFERRED. |
| Tidy grid data | Equivariance under admissible families and a short-sum condition at `GridMove.lean:73-76`. | `Data.exists_isTidy_integral_eq_gridPeriod` at `CrudeRows.lean:23-27` constructs tidy Φ on `D.path 0` plus the integral identity. It does not prove every grid datum is tidy or nontrivial. |
| `covolumeSq` | Norm of a determinant of a matrix of conjugated inner products at `LevelForms.lean:204-206`. | The determinant is finite-dimensional. This particular use is not merely an infinite `finsum`. Constraints on the class sums inside the pairing matrix still require the finite-coset theories used by those definitions. |
| `classSum` | A `finsum` over double-coset representatives with inverse finite stabilizer weights at `PartialDerivComm.lean:135-136`. | `HasFiniteCosets` is an explicit finiteness predicate. `HeckeBasic.lean:13-26` uses it to rewrite the sum, and `isBiInvariant_doubleCoset` supplies compact-open support. These are witnesses for finite cases, not a proof that every `finsum` has finite support. |
| Choice seesaw scalar | `Data.scaledInclusion := D.seesaw.choose.1 • D.ramifiedColumns.subtype` at `ShortAndEnough.lean:116`. | `D.seesaw.choose_spec` supplies the scalar and the `IsGoodDatum` equality used at lines 146-151. It is a selected witness of an existence theorem, not a canonical normalization. |
| `Isotypic.galRep` | `epsilon (Attached ...)` at `Lib/Adelic/CuspForms/BaseLevel.lean:52-53`. | No unconditional representation property follows from `epsilon`. A source proof would need an `Attached` witness and the corresponding specification lemma. An arbitrary default object otherwise carries no mathematical content. |

## Finite sums

Lean defines `finsum` to be zero if the support is infinite. This cannot be used in prose as a proof that an intended analytic sum is finite. The source provides different, legitimate finite cases, including `finsum_eq_sum_of_fintype` at `Rows/ComparisonForms.lean:119` and `HasFiniteCosets` at `Lib/Adelic/Hecke/HeckeBasic.lean:13`. Each future expansion must name its actual finite-support instance or hypothesis. No blanket support theorem was found for every norm, integral, or covolume on the route.

## Positivity and nonvanishing

`D.rowDim` is not positive by notation. The proof is `Data.finrank_rows_ne_zero` at `FillingTheorem.lean:45-48`, used as `D.finrank_rows_ne_zero.pos` by `Data.enough_forms` at `ShortAndEnough.lean:175-178`.

The chain-volume proof gives nonzero `D.𝔷 ϑ`, independently of the square constant. It does not by itself turn the possibly-zero sequential κ into a unit.

## Platform and compact differences

The compact source has `Data P`. Prove2Me uses a parameterized `Data P κ`, usually with κ equal to `P.c`. Same names do not justify definitional equality across compact Lean 4.35.0 and platform Lean 4.33.1. W2 verified the accepted port, not the compact build.

The accepted-import graph and the source graph are distinct. W3 classifies all 59 prose edges in `blueprint/edge-kinds.json`. Fourteen unmatched edges are explanatory only and must not be drawn or described as Lean dependencies.
