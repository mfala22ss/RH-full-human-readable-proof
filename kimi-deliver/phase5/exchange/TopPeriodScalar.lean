import Mathlib

/-! Small independent checks for the scalar/rank algebra in
`stdExchange_of_periods`. These do not import or replay the compact project. -/

example (N B : ℕ) (hN : 2 ∣ N) :
    ((B + N : ℕ) : ℤ) - (((N + 2 * B : ℕ) : ℤ) / 2) = (N : ℤ) / 2 := by
  omega

lemma scalar_normalization (R κ ε a l : ℂ) (hRκ : R * κ ≠ 0)
    (hε : ‖ε‖ = 1) (ha : ‖a‖ = 1) :
    (‖R * κ‖⁻¹) ^ 2 * ‖R * (κ * ε * a * l)‖ ^ 2 = ‖l‖ ^ 2 := by
  have hR : ‖R‖ ≠ 0 := norm_ne_zero_iff.mpr (left_ne_zero_of_mul hRκ)
  have hκ : ‖κ‖ ≠ 0 := norm_ne_zero_iff.mpr (right_ne_zero_of_mul hRκ)
  simp only [norm_mul, hε, ha, mul_one]
  field_simp

example (R κ ε a l : ℂ) (Λ : ℝ) (hRκ : R * κ ≠ 0)
    (hε : ‖ε‖ = 1) (ha : ‖a‖ = 1) (hΛ : Λ ≠ 0) :
    (‖R * κ‖⁻¹) ^ 2 * ‖R * (κ * ε * a * l)‖ ^ 2 =
      Λ * (‖l‖ ^ 2 / Λ) := by
  rw [scalar_normalization R κ ε a l hRκ hε ha]
  field_simp

example (N K q μ : ℤ) (hN : N = 2 * K) (h2q : 2 * q ≤ N)
    (hμ : 0 < μ) : K - μ < N - q := by
  omega
