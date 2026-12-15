import Mathlib

/-- The exact error polynomial produced by the two `energy_add_le` splits. -/
lemma crude_error_factor_expand {b : ℝ} (hb : b ≠ 0) :
    (1 + b ^ 4) + (1 + (b ^ 4)⁻¹) * (1 + b ^ 4) + (1 + (b ^ 4)⁻¹) ^ 2 =
      2 * b ^ 4 + 4 + 3 * (b ^ 4)⁻¹ + ((b ^ 4)⁻¹) ^ 2 := by
  field_simp
  ring

/-- Comparison of the assembled coefficient with the coefficient stated in `Moments.lean`. -/
lemma main_coefficient_difference (q : ℝ) :
    (1 - q) * (1 + 9 * q) - ((1 + q) ^ 3 + q ^ 3) =
      q * (5 - 12 * q - 2 * q ^ 2) := by
  ring

/-- The coefficient difference is nonnegative already for `0 ≤ q ≤ 1/16`. -/
lemma main_coefficient_nonneg {q : ℝ} (hq : 0 ≤ q) (hq16 : q ≤ (1 : ℝ) / 16) :
    0 ≤ q * (5 - 12 * q - 2 * q ^ 2) := by
  have hprod : 0 ≤ q * ((1 : ℝ) / 16 - q) := mul_nonneg hq (sub_nonneg.mpr hq16)
  have hbase : 0 ≤ 5 - 12 * q - 2 * q ^ 2 := by nlinarith
  exact mul_nonneg hq hbase

/-- At `b ≥ 2`, `q = b⁻⁴` satisfies the preceding elementary bound. -/
lemma inv_four_le_sixteenth {b : ℝ} (hb : 2 ≤ b) : (b ^ 4)⁻¹ ≤ (1 : ℝ) / 16 := by
  have hb0 : 0 < b := by linarith
  have hb4 : (16 : ℝ) ≤ b ^ 4 := by nlinarith [sq_nonneg (b ^ 2 - 4), sq_nonneg b]
  simpa only [one_div] using
    (inv_le_inv₀ (by positivity : (0 : ℝ) < b ^ 4) (by positivity : (0 : ℝ) < 16)).mpr hb4
