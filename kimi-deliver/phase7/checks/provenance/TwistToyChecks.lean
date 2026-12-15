import Mathlib

/-!
Module-independent checks for the ch3-twist report.
Compiled with the installed Lean 4.33.1 toolchain, not as a compact 4.35 replay.
-/

open Real

noncomputable section

/-- The logarithmic step in `TwistForRows.lean:41-43`, with the norm of the
Hecke value isolated as one nonnegative real variable. -/
lemma inverse_le_exp_of_rpow_le {ell : ℕ} {c : NNReal} {r : ℝ}
    (hell : 0 < (ell : ℝ))
    (h : (ell : ℝ) ^ (-(9 * c).toReal) ≤ r) :
    r⁻¹ ≤ Real.exp (9 * (c : ℝ) * Real.log ell) := by
  have hlog := Real.le_log_of_rpow_le hell h
  have hneg := neg_le_neg hlog
  apply Real.le_exp_of_log_le
  simpa [Real.log_inv] using hneg

/-- Adding the `eventually_isBalanced` bound to `η = crudeUnit` gives
exactly the coefficient in `SelmerLengthLe`. -/
lemma selmer_constant_normalisation {f n : ℕ} {c A B : NNReal}
    (hB : B ≤ 10 * f * n * c) (hA : A ≤ B + c) :
    A ≤ (10 * f * n + 1) * c := by
  calc
    A ≤ B + c := hA
    _ ≤ 10 * f * n * c + c := add_le_add hB le_rfl
    _ = (10 * f * n + 1) * c := by ring

/-- The character-power normalisation used before constructing `powTwist`. -/
example {G A : Type*} [Group G] [CommGroup A] (chi : G →* A) (n : ℕ) (g : G) :
    (chi ^ n) g = (chi g) ^ n := by simp

/-- Exact toy constant: nine times five quarters is forty-five quarters. -/
example : (9 * (5 / 4 : NNReal)).toReal = 45 / 4 := by norm_num

/-- Exact toy Selmer constants for `f = 3`, `n = 2`, `c = 5/4`. -/
example : (10 * (3 : NNReal) * 2 * (5 / 4)) = 75 := by norm_num
example : ((10 * (3 : NNReal) * 2 + 1) * (5 / 4)) = 305 / 4 := by norm_num
