import Mathlib

/-!
Module-independent arithmetic checks for the toy in `ch3-lift-ratio.report.md`.
This file imports no compact module and is not a Lean 4.35 compact replay.
-/

open Real

example : (16 : ℂ) * (1 / 2) = 2 * (2 : ℂ) ^ 2 := by norm_num

example : (32 : ℂ) * 1 = 2 * (4 : ℂ) ^ 2 := by norm_num

example : ((1 / (1 / 2) : ℂ) * (4 : ℂ)⁻¹) = 16 / 32 := by norm_num

example : (1 / 2 : ℝ) ≤ Real.exp 2 :=
  (by norm_num : (1 / 2 : ℝ) ≤ 1).trans (Real.one_le_exp (by norm_num))

example : (2 : ℝ) ≤ Real.exp 1 := by
  have h := Real.add_one_le_exp (1 : ℝ)
  norm_num at h ⊢
  exact h

example : (3 * 10 + 10 * (1 / 10 : ℝ) + 6 * 10 ≤ 10 * 12) := by norm_num

example {U : ℝ} :
    3 * 1 * 10 * 1 + (10 * 1 * (1 / 10 : ℝ) + 10 * (6 * 1 - U)) ≤
      1 * 10 * (12 * 1 - U) := by
  ring_nf
  norm_num
