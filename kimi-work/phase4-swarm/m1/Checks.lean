import Mathlib

open MeasureTheory Matrix Fintype Filter

/-- The finite-sum integration mechanism used at OneSquare.lean:22-27.
All sums are finite. Terms with zero coefficient need no integrability hypothesis. -/
lemma integral_integral_sum_eq_checked {ι X Y : Type*} [Fintype ι]
    [MeasurableSpace X] [MeasurableSpace Y] {μ : Measure X} {ν : Measure Y}
    [SFinite μ] [SFinite ν] {c G : ι → ℂ} {F : ι → X × Y → ℂ}
    (h : ∀ i, c i ≠ 0 → Integrable (F i) (μ.prod ν) ∧
      integral (μ.prod ν) (F i) = G i) :
    ∫ x, ∫ y, ∑ i, c i • F i (x, y) ∂ν ∂μ = ∑ i, c i • G i := by
  rw [integral_integral, integral_finsetSum] <;>
    (try apply integrable_finsetSum) <;>
    congr! <;> by_cases c ‹_› = 0 <;>
    simp [Integrable.const_mul, integral_const_mul, *]

/-- Abstract form of OneSquare.lean:79-86. If every approximant lies in
one complex line and the approximants converge componentwise, the limit lies
in the same line. No nonvanishing of the limiting scalar follows. -/
lemma exists_eq_mul_of_tendsto_line_checked {J : Type*} {A B : J → ℂ}
    {seq : ℕ → J → ℂ}
    (hmem : ∀ n, ∃ r : ℂ, ∀ j, seq n j = r * A j)
    (hlim : ∀ j, Tendsto (fun n ↦ seq n j) atTop (nhds (B j))) :
    ∃ κ : ℂ, ∀ j, B j = κ * A j := by
  let L := (LinearMap.toSpanSingleton ℂ (J → ℂ) A).range
  have hmemL : ∀ n, seq n ∈ L := by
    intro n
    obtain ⟨r, hr⟩ := hmem n
    refine ⟨r, funext fun j ↦ ?_⟩
    simpa [L] using (hr j).symm
  obtain ⟨κ, hκ⟩ := L.closed_of_finiteDimensional.isSeqClosed hmemL
    (tendsto_pi_nhds.2 hlim)
  refine ⟨κ, fun j ↦ ?_⟩
  simpa [L] using (congrFun hκ j).symm

/-- The final division uses c ≠ 0, not κ ≠ 0. -/
lemma scalar_division_checked {κ c S T : ℂ} (hc : c ≠ 0)
    (h : κ * S = c * T) : T = (κ / c) * S := by
  apply mul_left_cancel₀ hc
  calc
    c * T = κ * S := h.symm
    _ = c * ((κ / c) * S) := by field_simp

/-- At κ = 0 the scalar equation carries no nonzero comparison. -/
example {S T : ℂ} (h : (0 : ℂ) * S = 2 * T) : T = 0 := by
  simpa using h.symm

#print axioms integral_integral_sum_eq_checked
#print axioms exists_eq_mul_of_tendsto_line_checked
#print axioms scalar_division_checked
