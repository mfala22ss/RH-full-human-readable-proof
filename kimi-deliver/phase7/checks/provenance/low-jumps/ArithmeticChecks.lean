/-
Module-independent arithmetic checks under installed Lean 4.33.1.
This file does not import or replay any compact Lean 4.35 module.
All examples are finite arithmetic, not witnesses for the cohomology theorem.
-/
import Mathlib

example (a W n r : ℕ) :
    (8 * a + 1) * n + 3 * (W + 1) * r ≤
      11 * ((a + 1) * n + (W + 1) * r) := by
  have hn : 8 * a + 1 ≤ 11 * (a + 1) := by omega
  have hr : 3 * (W + 1) ≤ 11 * (W + 1) := by omega
  calc
    (8 * a + 1) * n + 3 * (W + 1) * r
        ≤ 11 * (a + 1) * n + 11 * (W + 1) * r :=
      Nat.add_le_add (Nat.mul_le_mul_right n hn) (Nat.mul_le_mul_right r hr)
    _ = 11 * ((a + 1) * n + (W + 1) * r) := by ring

example : (11 * 5 * (4 * (3 + 1) + 7 * (2 + 1)) : ℕ) = 2035 := by
  norm_num

example : (2035 * 6 : ℕ) = 12210 := by
  norm_num

example : (12000 : ℝ) ≤ 2035 * 6 := by
  norm_num

example : (12000 : ℝ) / 2 ≤ 2035 * 3 := by
  norm_num

example : ((12000 : ℝ) / 2) * (1 / 8 : ℝ) = 750 := by
  norm_num

example : ((2035 * 3 : ℕ) : ℝ) * (1 / 8 : ℝ) = 763.125 := by
  norm_num

example : (750 : ℝ) ≤ 763.125 := by
  norm_num
