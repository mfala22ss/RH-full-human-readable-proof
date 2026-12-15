import Mathlib

/-!
Module-independent arithmetic checks for the `spine-ratio-sq` exposition.
This is not a compact-source or pinned Lean 4.35 replay.
-/

open Finset

namespace RatioSqToy

example : ∑ _j ∈ Icc 1 (2 : ℕ), (160 : ℝ) = 320 := by
  norm_num

example : (2 : ℝ) * (2 * (5 * (2 * (100 / (2 * 5)) - 4))) = 320 := by
  norm_num

example : 2 * (2 * (2 * 100 - 2 * 5 * 4)) + 2 * (2 * (2 * 100)) =
    2 * 2 * (2 * (2 * 100) - 2 * 5 * 4) := by
  norm_num

example : (2 : ℝ) * (2 * (2 * 100 - 2 * 5 * 4)) + 2 * (2 * (2 * 100)) = 1440 := by
  norm_num

example : ((2 * 2 : ℝ) * (2 * 1 * (1 : ℝ) ^ 999)) ≤ 2 * (2 * 100) := by
  norm_num

example (C₀ C₁ P₀ P₁ : ℝ) (r : ℕ) :
    (C₀ ^ r * P₀) ^ 2 / (C₁ ^ r * P₁) ^ 2 =
      (P₀ / P₁) ^ 2 * (((C₁ / C₀) ^ 2)⁻¹) ^ r := by
  simp [mul_pow, div_pow, ← pow_mul]
  ring

example : (2 * 3 : ℝ) ^ 2 * (((4 / 2) ^ 2)⁻¹) ^ 2 = 9 / 4 := by
  norm_num

example : ((2 ^ 2 * 6 : ℝ) ^ 2 / (4 ^ 2 * 1) ^ 2) = 9 / 4 := by
  norm_num

example (C₀ C₁ P₀ P₁ : ℂ) (r : ℕ) :
    (C₀ ^ r * P₀) ^ 2 / (C₁ ^ r * P₁) ^ 2 =
      (P₀ / P₁) ^ 2 * (((C₁ / C₀) ^ 2)⁻¹) ^ r := by
  simp [mul_pow, div_pow, ← pow_mul]
  ring

end RatioSqToy
