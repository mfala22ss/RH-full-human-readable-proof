import Mathlib

open scoped ComplexConjugate
open Complex

/-- Abstract form of the per-place determinant/modulus calculation. Here `r` is the
complexification of `‖d‖`, so its square is `d * conj d`. -/
example (d r : ℂ) (hd : d ≠ 0) (hr : r ≠ 0)
    (hmod : r ^ 2 = d * (starRingEnd ℂ) d) (j m : ℕ) :
    ((starRingEnd ℂ) d) ^ (2 * m) =
      r ^ (2 * (j + m)) / (((d / r) ^ (2 * m)) * r ^ (2 * j)) := by
  rw [div_pow]
  field_simp
  rw [← mul_pow, mul_comm ((starRingEnd ℂ) d) d, ← hmod]
  rw [← pow_mul, ← pow_add]
  rw [← pow_add]
  congr 1
  omega

/-- The norm identity needed to specialize the abstract calculation to complex norms. -/
example (d : ℂ) : ((‖d‖ : ℝ) : ℂ) ^ 2 = d * (starRingEnd ℂ) d := by
  rw [← Complex.ofReal_pow, Complex.sq_norm]
  exact (Complex.mul_conj d).symm
