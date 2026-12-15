import Mathlib

open Complex

/-! Module-independent algebra checks for the local `spine-polar` exposition.
These use Lean 4.33.1 and Mathlib, not a replay of the pinned compact module. -/

lemma transform_combination (F s D G κ : ℂ)
    (hF : F ≠ 0) (hs : s ≠ 0) (hs1 : s - 1 ≠ 0)
    (hD : D = G + 1 / F + 1 / (F * (s - 1))) :
    D / (s * (s - 1)) - 1 / (F * (s - 1) ^ 2) - κ / (s - 1) =
      (G / s - κ) / (s - 1) := by
  rw [hD]
  field_simp
  ring

lemma residue_sign_combination (F ρ B : ℂ)
    (hF : F ≠ 0) (hρ : ρ ≠ 0) (hρ1 : ρ - 1 ≠ 0) :
    B / F / ρ / (ρ - 1) = (-B) / F / (ρ * (1 - ρ)) := by
  have h1ρ : 1 - ρ ≠ 0 := sub_ne_zero.mpr (sub_ne_zero.mp hρ1).symm
  field_simp
  ring

lemma principal_residue_formula_is_zero (F A : ℂ) :
    A / F / ((1 : ℂ) * (1 - 1)) = 0 := by
  simp

example :
    (15 / 4 : ℚ) - 5 / 2 - 1 / 4 - 1 / 2 = 1 / 2 := by
  norm_num

example :
    ((6 / 3 : ℚ) - 1) / (3 - 1) = 1 / 2 := by
  norm_num

example :
    (-1 : ℚ) / (1 / 2) / (1 / 2 - 1) = 4 := by
  norm_num

example :
    (1 : ℚ) / ((1 / 2) * (1 - 1 / 2)) = 4 := by
  norm_num
