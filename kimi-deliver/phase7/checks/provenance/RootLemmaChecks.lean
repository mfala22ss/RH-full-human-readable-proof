import Mathlib

/-!
Module-independent checks for the scalar calculations in compact `RootLemma.lean`.
These use the installed Lean 4.33.1 and are not a replay of compact Lean 4.35.0.
-/

open Set

lemma root_output_normalization (E M q : ℝ) (hq : q ≠ 0) :
    E / q - M / q ^ 2 = (E * q - M) / q ^ 2 := by
  field_simp

lemma root_output_nonpos (E M q : ℕ) (hq : 0 < q) (hEM : E * q ≤ M) :
    (E : ℝ) / q - (M : ℝ) / (q : ℝ) ^ 2 ≤ 0 := by
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  rw [root_output_normalization _ _ _ hqR.ne']
  apply div_nonpos_of_nonpos_of_nonneg
  · exact sub_nonpos.mpr (by exact_mod_cast hEM)
  · positivity

lemma root_cross_inequalities (Delta Delta_i P q : ℝ)
    (hDelta : Delta ∈ Set.Icc 0.4 1.6) (hDelta_i : Delta_i ∈ Set.Icc 0.4 1.6)
    (hP : 5 ≤ P) (hPq : 5 * P ≤ q) (hq : 0 < q) :
    Delta + 20⁻¹ ≤ P * Delta_i ∧
      20⁻¹ ≤ Delta - P * Delta_i / q ∧
      Delta ≤ P * Delta_i ∧
      0 ≤ Delta - P * Delta_i / q := by
  have hPi : P * Delta_i ≤ (q / 5) * 1.6 := by
    have hq5 : 0 < q / 5 := by positivity
    have hP' : P ≤ q / 5 := by linarith
    exact mul_le_mul hP' hDelta_i.2 (by linarith [hDelta_i.1]) (by positivity)
  have hPi_lower : 2 ≤ P * Delta_i := by nlinarith [hDelta_i.1]
  have hquotient : P * Delta_i / q ≤ 0.32 := by
    rw [div_le_iff₀ hq]
    nlinarith
  have hquotient_nonneg : 0 ≤ P * Delta_i / q := by
    apply div_nonneg <;> nlinarith [hDelta_i.1]
  constructor
  · linarith [hDelta.2]
  constructor
  · linarith [hDelta.1]
  constructor
  · linarith [hDelta.2]
  · linarith [hDelta.1]

lemma root_error_inequalities (Delta Delta_i P q : ℝ)
    (hDelta : Delta ∈ Set.Icc 0.4 1.6) (hDelta_i : Delta_i ∈ Set.Icc 0.4 1.6)
    (hPq : 5 * P ≤ q) (hq : 0 < q) (hP0 : 0 ≤ P) :
    Delta ≤ 2 ∧ P * Delta_i / q ≤ 2 ∧ P * Delta_i / q ≤ Delta + 2 := by
  have hPi : P * Delta_i ≤ (q / 5) * 1.6 := by
    have hP' : P ≤ q / 5 := by linarith
    exact mul_le_mul hP' hDelta_i.2 (by linarith [hDelta_i.1]) (by positivity)
  have hquotient : P * Delta_i / q ≤ 0.32 := by
    rw [div_le_iff₀ hq]
    nlinarith
  have hquotient_nonneg : 0 ≤ P * Delta_i / q := by
    apply div_nonneg <;> nlinarith [hDelta_i.1]
  exact ⟨by linarith [hDelta.2], by linarith, by linarith [hDelta.1]⟩

example : 30 * 25 ≤ 875 := by norm_num
example : (30 : ℝ) / 25 - 875 / 25 ^ 2 = -1 / 5 := by norm_num
example : (0.4 : ℝ) - (5 * 1.6 / 25) = 0.08 := by norm_num
example : (25 * 5 * ((0.4 : ℝ) / 25)) = 2 := by norm_num
