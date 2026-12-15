import Mathlib

open Complex

/-- Algebraic content of the descent update. Here `B = conj βₙ` and `b = conj b₀`.
The identity holds even when `B` or `b` is zero. -/
example (w0 w1 wn1 wn2 B b : ℂ) (hw0 : w0 ≠ 0) (hw1 : w1 ≠ 0) (hwn1 : wn1 ≠ 0) :
    (wn1 / w1 / w0 / B) * (b⁻¹ * wn2 / wn1) = wn2 / w1 / w0 / (B * b) := by
  simp only [div_eq_mul_inv, mul_inv_rev]
  field_simp [hw0, hw1, hwn1]

/-- Scalar cancellation in the inductive Gram calculation. The left side includes
`wn²`, the conjugated inverse descent factor, the length-`n` weight, and `1/w0`
from the first-arrow Hecke pairing. -/
example (n : ℕ) (w0 w1 wn wn1 β η κ : ℂ)
    (hw0 : w0 ≠ 0) (_hw1 : w1 ≠ 0) (hwn : wn ≠ 0) (hwn1 : wn1 ≠ 0)
    (hβ : β ≠ 0) :
    wn ^ 2 * η * (w0 * w1 * β / (wn * wn1)) *
        (κ * (w0 * w1 ^ n / wn)) * (1 / w0) =
      (η * β * κ) * (w0 * w1 ^ (n + 1) / wn1) := by
  field_simp
  ring

example (n : ℕ) : n + n * n ≤ (n + 1) * (n + 1) := by
  nlinarith
