import Mathlib

/-- Algebraic form of the scalar normalization in the one-plane descent.
`v = ‖vacuumFactor‖²`, `g = ‖γ‖²`, and `x = ‖c‖²`. -/
lemma descended_normalization
    {D C L₀ L₁ ℓ x v g : ℝ}
    (hv : v ≠ 0) (hg : g ≠ 0)
    (hc : D * x = L₁ * ℓ)
    (hγ : g * L₀ = C * L₁) :
    (D * C / v) * (x * v / g) = L₀ * ℓ := by
  calc
    (D * C / v) * (x * v / g) = (D * x) * (C / g) := by
      field_simp
    _ = (L₁ * ℓ) * (C / g) := by rw [hc]
    _ = (C * L₁ / g) * ℓ := by ring
    _ = (g * L₀ / g) * ℓ := by rw [hγ]
    _ = L₀ * ℓ := by field_simp

/-- The same calculation with the unit-modulus reindexing phase made explicit. -/
lemma descended_normalization_with_phase
    {D C L₀ L₁ ℓ x v g a : ℝ}
    (hv : v ≠ 0) (hg : g ≠ 0) (ha : a = 1)
    (hc : D * x = L₁ * ℓ)
    (hγ : g * L₀ = C * L₁) :
    (D * C / v) * (x * v * a / g) = L₀ * ℓ := by
  subst a
  simpa using descended_normalization hv hg hc hγ

/-- The rank exponent increases by exactly one when one hyperbolic plane is
removed from each side.  Division here is integer division. -/
lemma exponent_shift {n r : ℤ} (hn : 2 ∣ n) :
    (r + 2) - (n + 2) / 2 = (r - n / 2) + 1 := by
  obtain ⟨d, rfl⟩ := hn
  omega
