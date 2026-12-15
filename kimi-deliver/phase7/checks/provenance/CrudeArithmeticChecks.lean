import Mathlib

/-!
Module-independent arithmetic checks for the `spine-crude` exposition.
This file does not import or replay the pinned compact development.
-/

open Real

namespace CrudeArithmeticChecks

variable {X X₁ B L C : ℝ}

/-- The final exponent comparison, using only the stated scale inequalities. -/
theorem final_exponent_comparison
    (hC : 64 ≤ C) (hCL : 1e12 * C ≤ L) (hLX : 100 * L ≤ X) :
    2 * B + (35 / 2 : ℝ) * X + L / 5 + C + 11 < 2 * B + 99 * X := by
  have hC0 : 0 < C := by linarith
  have hCL' : C < L := by nlinarith
  have hX11 : 11 < X := by nlinarith
  nlinarith

/-- The scale chain gives the positivity and size comparisons used below. -/
theorem scale_auxiliaries
    (hC : 64 ≤ C) (hCL : 1e12 * C ≤ L) (hLX : 100 * L ≤ X)
    (hXX₁ : 1e6 * X ≤ X₁) (hX₁B : 1e6 * X₁ ≤ B) :
    0 < L ∧ 11 < X ∧ X ≤ X₁ ∧ X₁ ≤ B ∧ X₁ < 2 * B + 1 := by
  have hC0 : 0 < C := by linarith
  have hL0 : 0 < L := by nlinarith
  have hX0 : 0 < X := by nlinarith
  have hX11 : 11 < X := by nlinarith
  have hXX₁' : X ≤ X₁ := by nlinarith
  have hX₁0 : 0 < X₁ := by linarith
  have hX₁B' : X₁ ≤ B := by nlinarith
  have hB0 : 0 < B := by linarith
  exact ⟨hL0, hX11, hXX₁', hX₁B', by nlinarith⟩

/-- The raw maximum in the logarithm-of-`a` instance simplifies as stated. -/
theorem log_a_max
    (hC : 64 ≤ C) (hCL : 1e12 * C ≤ L) (hLX : 100 * L ≤ X)
    (hXX₁ : 1e6 * X ≤ X₁) (hX₁B : 1e6 * X₁ ≤ B) :
    max (99 + L) (max (B + X + 1) (-(B + X)) - 99 * B) = 99 + L := by
  obtain ⟨hL0, hX11, hXX₁', hX₁B', hX₁B2⟩ := scale_auxiliaries (X := X) (X₁ := X₁) (B := B) (L := L) (C := C) hC hCL hLX hXX₁ hX₁B
  have hX0 : 0 < X := by linarith
  have hXB : X ≤ B := hXX₁'.trans hX₁B'
  rw [max_eq_left (show -(B + X) ≤ B + X + 1 by linarith), max_eq_left]
  nlinarith

/-- The two raw maxima for logarithms of nominal and actual weights simplify. -/
theorem log_weight_maxes
    (hC : 64 ≤ C) (hCL : 1e12 * C ≤ L) (hLX : 100 * L ≤ X)
    (hXX₁ : 1e6 * X ≤ X₁) (hX₁B : 1e6 * X₁ ≤ B) :
    max (99 + L) (max (B + 1) (X₁ - B) - 99 * B) = 99 + L ∧
    max (99 + L) (max (B + 2) (X₁ - B) - 99 * B) = 99 + L := by
  obtain ⟨hL0, hX11, hXX₁', hX₁B', hX₁B2⟩ := scale_auxiliaries (X := X) (X₁ := X₁) (B := B) (L := L) (C := C) hC hCL hLX hXX₁ hX₁B
  constructor
  · rw [max_eq_left (show X₁ - B ≤ B + 1 by linarith), max_eq_left]
    nlinarith
  · rw [max_eq_left (show X₁ - B ≤ B + 2 by linarith), max_eq_left]
    nlinarith

/-- The raw maximum for the period-ratio logarithm simplifies as stated. -/
theorem log_period_ratio_max
    (hC : 64 ≤ C) (hCL : 1e12 * C ≤ L) (hLX : 100 * L ≤ X)
    (hXX₁ : 1e6 * X ≤ X₁) (hX₁B : 1e6 * X₁ ≤ B) :
    max (99 + L) (max (-20 * B) (13 * X + 22 * B) - 99 * B) = 99 + L := by
  obtain ⟨hL0, hX11, hXX₁', hX₁B', hX₁B2⟩ := scale_auxiliaries (X := X) (X₁ := X₁) (B := B) (L := L) (C := C) hC hCL hLX hXX₁ hX₁B
  have hX0 : 0 < X := by linarith
  have hB0 : 0 < B := by linarith
  rw [max_eq_right (show -20 * B ≤ 13 * X + 22 * B by nlinarith), max_eq_left]
  nlinarith

/-- The maxima in the direction-cost, main-ask, remainder, and total bounds. -/
theorem subsequent_maxes
    (hC : 64 ≤ C) (hCL : 1e12 * C ≤ L) (hLX : 100 * L ≤ X)
    (hXX₁ : 1e6 * X ≤ X₁) (hX₁B : 1e6 * X₁ ≤ B) :
    max (B + L + 103) (2 * B + X + 4) = 2 * B + X + 4 ∧
    max (102 + L) (C + (6 / 5 : ℝ) * L + 100) = C + (6 / 5 : ℝ) * L + 100 ∧
    max (2 * B + 2 * X + 4) (B + X + C + (6 / 5 : ℝ) * L + 102) = 2 * B + 2 * X + 4 ∧
    max (2 * B + (35 / 2 : ℝ) * X + L / 5 + C + 10)
      (2 * B + (27 / 2 : ℝ) * X + L / 5 + C + 7) =
        2 * B + (35 / 2 : ℝ) * X + L / 5 + C + 10 := by
  obtain ⟨hL0, hX11, hXX₁', hX₁B', hX₁B2⟩ := scale_auxiliaries (X := X) (X₁ := X₁) (B := B) (L := L) (C := C) hC hCL hLX hXX₁ hX₁B
  have hX0 : 0 < X := by linarith
  have hX100 : 100 < X := by nlinarith
  have hXB : X ≤ B := hXX₁'.trans hX₁B'
  have hCL' : C < L := by nlinarith
  refine ⟨max_eq_right ?_, max_eq_right ?_, max_eq_left ?_, max_eq_left ?_⟩
  · nlinarith
  · nlinarith
  · nlinarith
  · nlinarith

/-- Toy real arithmetic only: these values are not asserted to define admissible data. -/
theorem toy_exponents :
    (2 * 1000 + (35 / 2 : ℝ) * 8 + 1 / 5 + 1 + 11) = 10761 / 5 ∧
    (2 * 1000 + (27 / 2 : ℝ) * 8 + 1 / 5 + 1 + 7) = 10581 / 5 ∧
    (2 * 1000 + 99 * 8 : ℝ) = 2792 ∧
    (2 * 1000 + (35 / 2 : ℝ) * 8 + 1 / 5 + 1 + 11) <
      2 * 1000 + 99 * 8 := by
  norm_num

/-- Toy finite-sum coefficient calculation, not a witness of `Data` or `lambdaClass`. -/
theorem toy_prime_sum : (2 * (6 - 1) + 4 * (3 - 1) + 6 * (2 - 1) : ℝ) = 24 ∧
    24 ≤ 3 * |2 * (6 : ℝ)| := by
  norm_num

/-- Toy failure of the final exponent comparison without scale separation. -/
theorem toy_no_scale_separation :
    ¬ (2 * 1 + (35 / 2 : ℝ) * (1 / 10) + 1 / 5 + 1 + 11 <
      2 * 1 + 99 * (1 / 10)) := by
  norm_num

end CrudeArithmeticChecks
