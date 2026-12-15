import Mathlib

/- Local checks for the exposition of EqualRankValue.lean:193-209.
   These are abstract checks under Lean 4.33.1, not a replay of compact Lean 4.35.0. -/

example (k : ℕ) :
    ((2 * k : ℕ) : ℤ) - ((2 * k : ℕ) : ℤ) / 2 = (k : ℤ) := by
  omega

example (k : ℕ) :
    (0 : ℤ) - ((2 * k : ℕ) : ℤ) / 2 = -(k : ℤ) := by
  omega

/-- If the two exchange norm identities carry reciprocal positive factors `L` and `L⁻¹`,
and the vacuum norm is the product of the two exchange scalar norms, their product is `R²`. -/
example (R L B C nb nc X : ℝ) (hL : L ≠ 0)
    (hb : B * nb = L * R) (hc : C * nc = R / L) (hX : X = nb * nc) :
    R ^ 2 = B * C * X := by
  calc
    R ^ 2 = (L * R) * (R / L) := by field_simp
    _ = (B * nb) * (C * nc) := by rw [hb, hc]
    _ = B * C * X := by rw [hX]; ring

/-- Positivity of the common ratio makes equality of its squares enough. This is the abstract
shape of the last comparison, included to check that no sign ambiguity is hidden. -/
example (R S K : ℝ) (hR : 0 ≤ R) (hS : 0 ≤ S)
    (hRsquare : R ^ 2 = K) (hSsquare : S ^ 2 = K) : R = S := by
  nlinarith [sq_nonneg (R - S), sq_nonneg (R + S)]
