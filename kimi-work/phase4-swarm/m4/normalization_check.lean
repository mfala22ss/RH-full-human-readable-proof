import Mathlib

/-- The integer rank index used by `exchange_of_partners`, specialized by
`ExchangeTheorem.lean:28`. -/
example (N A B e : ℤ) (hN : N = A + B) (hA : A = B + 2 * e) :
    N / 2 = B + e ∧ A - N / 2 = e := by
  omega

/-- The real scalar algebra used at `ExchangeTheorem.lean:28-30`.
Here `x` is the squared complex norm and `L` is the positive L-value product. -/
example {C₀ C L x : ℝ} (h : C * x = C₀ * L) (hL : 0 < L) (hC₀ : C₀ ≠ 0) :
    C ≠ 0 ∧ x ≠ 0 ∧ x = (C₀ / C) * L := by
  have hprod : C₀ * L ≠ 0 := mul_ne_zero hC₀ (ne_of_gt hL)
  have hCx : C * x ≠ 0 := h.symm ▸ hprod
  have hC : C ≠ 0 := left_ne_zero_of_mul hCx
  have hx : x ≠ 0 := right_ne_zero_of_mul hCx
  refine ⟨hC, hx, ?_⟩
  field_simp [hC]
  simpa [mul_comm] using h

/-- Signature hypothesis for the composite top/descent splitting over `B + P`
planes (`EqualRankValue.lean:114-118`). -/
example (B P qV qU qX : ℕ) (hq : qU ≤ B)
    (hs : 1 + qX = P + qV + qU) :
    (B - qU) + (1 + qX) = B + P + qV := by
  omega

/-- The equal-rank integer parameters supplied at `ExchangeTheorem.lean:22`.
The source's arithmetic side goals also supply parity of `N`; here it is explicit. -/
example (N q k μ : ℕ) (hN : N % 2 = 0) (hq : 2 * q + 2 ≤ N)
    (hμ : N ≤ 2 * μ + 2 * q) (hk : k = N / 2 - q) :
    N = 2 * k + 2 * q ∧ k ≤ μ := by
  omega
