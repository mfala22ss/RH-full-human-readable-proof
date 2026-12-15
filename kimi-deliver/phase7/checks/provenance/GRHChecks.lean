import Mathlib

/-!
Module-independent finite checks for the `spine-grh` exposition.
These use the installed Mathlib and do not import or replay any compact module.
-/

open ZMod

lemma grh_class_mul_self (q : ℕ) :
    (9240 * q - 1 : ZMod (18480 * q)) * (9240 * q - 1) = 1 := by
  have h : (18480 : ZMod (18480 * q)) * (q : ZMod (18480 * q)) = 0 := by
    simpa only [Nat.cast_mul, Nat.cast_ofNat] using ZMod.natCast_self (18480 * q)
  linear_combination (4620 * (q : ZMod (18480 * q)) - 1) * h

example (q : ℕ) : IsUnit (9240 * q - 1 : ZMod (18480 * q)) :=
  .of_mul_eq_one _ (grh_class_mul_self q)

lemma grh_epsilon_bounds {r : ℝ} (hr : 1 / 2 < r) :
    let ε := ((r ⊓ 1) - 2⁻¹) / 51
    0 < ε / 6 ∧ ε < 1 / 100 ∧ 1 / 2 < 8 * ε + 2⁻¹ ∧ 8 * ε + 2⁻¹ < r := by
  dsimp only
  have hlow : 1 / 2 < r ⊓ 1 := lt_min hr (by norm_num)
  have hur : r ⊓ 1 ≤ r := min_le_left _ _
  have hu1 : r ⊓ 1 ≤ 1 := min_le_right _ _
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

example : (((4 / 5 : ℝ) ⊓ 1 - 2⁻¹) / 51) = 1 / 170 := by norm_num

example : (8 * (1 / 170 : ℝ) + 2⁻¹) = 93 / 170 := by norm_num

example : (93 / 170 : ℝ) < 136 / 170 := by norm_num

example : (136 / 170 : ℝ) = 4 / 5 := by norm_num

example : (18479 : ℤ) ^ 2 = 36960 * 9239 + 1 := by norm_num

#print axioms grh_class_mul_self
#print axioms grh_epsilon_bounds
