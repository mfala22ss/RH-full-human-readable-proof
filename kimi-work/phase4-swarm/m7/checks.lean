import Mathlib

open Complex

/-- The two signs in the Taylor coefficients of the Laplace transform cancel. -/
example (σ z v : ℝ) (k : ℕ) :
    (σ - z) ^ k * (-v) ^ k = ((z - σ) * v) ^ k := by
  rw [← mul_pow]
  congr 1
  ring

/-- The real-part formula used in the final prime-error residue contradiction. -/
example (z : ℂ) :
    ((z * (1 - z))⁻¹).re =
      (z.re * (1 - z.re) + z.im ^ 2) / (z * (1 - z)).normSq := by
  rw [Complex.inv_re]
  congr 1
  simp [Complex.mul_re]
  ring

/-- The exponential change of variables has exactly the exponent assumed by `IsPolar.landau`. -/
example (β v : ℝ) :
    (Real.exp v) ^ (β - 1) = Real.exp ((β - 1) * v) := by
  rw [Real.rpow_def_of_pos (Real.exp_pos v), Real.log_exp]
  congr 1
  ring
