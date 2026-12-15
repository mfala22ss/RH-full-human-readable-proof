import Mathlib

example : (0 : ℝ) < (1 / 200 : ℝ) / 6 := by norm_num

example : (1 / 200 : ℝ) < 1 / 100 := by norm_num

example : 8 * (1 / 200 : ℝ) + 2⁻¹ - 1 = -0.46 := by norm_num

example : 6 * (1 / 200 : ℝ) - 1 / 2 = -0.47 := by norm_num

example (X : ℝ) (h : 1 < X) : X ^ (6 * (1 / 200 : ℝ) - 1 / 2) < X ^ (8 * (1 / 200 : ℝ) - 1 / 2) := by
  rw [show 6 * (1 / 200 : ℝ) - 1 / 2 = -0.47 by norm_num,
      show 8 * (1 / 200 : ℝ) - 1 / 2 = -0.46 by norm_num]
  exact Real.rpow_lt_rpow_of_exponent_lt h (by norm_num)
