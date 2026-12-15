import Mathlib

example : (0 : ℝ) < (10 : ℝ) := by norm_num

example : (1 - 4 * ((10 : ℝ) ^ 2)⁻¹) * 20 = (19.2 : ℝ) := by norm_num

example : 100 * Real.log 101 < 500 := by
  have he : (101 : ℝ) < Real.exp 5 := by
    calc
      (101 : ℝ) < 2.7 ^ 5 := by norm_num
      _ < (Real.exp 1) ^ 5 := by
        gcongr
        exact Real.exp_one_gt_d9.trans_le' (by norm_num)
      _ = Real.exp 5 := by rw [← Real.exp_nat_mul]; norm_num
  have hl := (Real.log_lt_iff_lt_exp (show (0 : ℝ) < 101 by norm_num)).mpr he
  nlinarith
