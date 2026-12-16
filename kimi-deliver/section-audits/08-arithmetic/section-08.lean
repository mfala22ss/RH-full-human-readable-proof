/-
Section 8 companion: Ribet normalization and exchange constants.
Only algebraic models are proved. No compact module is imported.
Reference commit: 72fead102f663d5c7a407964a13dc0cf9d977207.
Local toolchain: Lean 4.33.1.
-/
import Mathlib

namespace Section08

/-- Integer arithmetic used for the equal-rank exchange exponent. -/
theorem exchange_index {N A B e : ℕ} (hN : N = A + B) (he : A = B + 2 * e) :
    A - N / 2 = e := by omega

/-- A nonzero constant is established before division, with the L-value factor positive. -/
theorem exchange_nonzero_before_division {A C L C₀ : ℝ} (hL : 0 < L)
    (hC₀ : C₀ ≠ 0) (h : A * C = C₀ * L) :
    A ≠ 0 ∧ C ≠ 0 ∧ C = (C₀ / A) * L := by
  have hprod : C₀ * L ≠ 0 := mul_ne_zero hC₀ hL.ne'
  have hA : A ≠ 0 := by
    intro ha
    rw [ha, zero_mul] at h
    exact hprod h.symm
  have hC : C ≠ 0 := by
    intro hc
    rw [hc, mul_zero] at h
    exact hprod h.symm
  refine ⟨hA, hC, ?_⟩
  calc
    C = A⁻¹ * (A * C) := by field_simp
    _ = A⁻¹ * (C₀ * L) := by rw [h]
    _ = (C₀ / A) * L := by field_simp

/-- The exact scalar identity from the Ribet normalizer. -/
theorem ribet_normalizer_evaluation {R : Type*} [CommRing R]
    (ξa ξg y p C r m w : R) (hC : C = (ξa - 1) * w) :
    (y - 1 - p * w * r) * (ξa - 1) * (ξg - 1) * m =
      -(((ξa - 1) * (1 - y) + p * C * r) * (ξg - 1) * m) := by
  rw [hC]
  ring

/-- A unit cannot annihilate a nonzero scalar factor by multiplication. -/
theorem zero_smul_of_unit_eq_zero {O M : Type*} [Ring O] [AddCommGroup M]
    [Module O M] {z : O} {m : M}
    (hz : IsUnit z) (h : z • m = 0) : m = 0 := by
  exact hz.smul_eq_zero.mp h

/-- Factoring a unit product gives a unit in each factor. -/
theorem unit_factor_of_mul {R : Type*} [CommMonoid R] {p q : R}
    (h : IsUnit (p * q)) : IsUnit p := by
  exact isUnit_of_dvd_unit ⟨q, rfl⟩ h

/-- Cancellation of the proven nonzero exchange constant does not divide by the sequential scalar. -/
theorem square_law_cancellation {κ c : ℂ} (hc : c ≠ 0) :
    (κ / c) * c = κ := by field_simp

/-- The two unit-modulus phases change no squared norm in the exchange normalization. -/
theorem exchange_unit_phases {c u d : ℂ} (hu : Complex.normSq u = 1)
    (hd : Complex.normSq d = 1) : Complex.normSq (c * u * d) = Complex.normSq c := by
  calc
    Complex.normSq (c * u * d) = Complex.normSq c * Complex.normSq u * Complex.normSq d := by
      rw [Complex.normSq_mul, Complex.normSq_mul]
    _ = Complex.normSq c := by rw [hu, hd]; ring

/-- With k = N/2 - q and N = 2q + 2μ, the source obtains k = μ. -/
theorem exchange_weight_identity {N q μ : ℕ} (hN : N = 2 * q + 2 * μ) :
    N / 2 - q = μ := by omega

#print axioms exchange_index
#print axioms exchange_nonzero_before_division
#print axioms ribet_normalizer_evaluation
#print axioms zero_smul_of_unit_eq_zero
#print axioms unit_factor_of_mul
#print axioms square_law_cancellation
#print axioms exchange_unit_phases
#print axioms exchange_weight_identity

end Section08
