import Mathlib

open Complex

/-! Local abstraction of the terminal scalar calculation in EqualRankValue.lean:193-209.
This is not an elaboration of the pinned compact source. -/

/-- The integer extension of a positive product, with the same toNat/neg convention as
`lValueProdInt`. -/
noncomputable def Lambda (L : ℕ → ℝ) (z : ℤ) : ℝ :=
  L z.toNat / L (-z).toNat

lemma lambda_mul_lambda_neg (L : ℕ → ℝ) (hL : ∀ n, 0 < L n) (k : ℕ) :
    Lambda L (k : ℤ) * Lambda L (-(k : ℤ)) = 1 := by
  have hneg : (-(k : ℤ)).toNat = 0 :=
    Int.toNat_of_nonpos (neg_nonpos.mpr (Int.natCast_nonneg k))
  simp only [Lambda, hneg, Int.toNat_natCast, neg_neg]
  field_simp [ne_of_gt (hL k), ne_of_gt (hL 0)]

/-- `nb`, `nc`, and `a` are respectively the squared norms of the first exchange scalar,
the second exchange scalar, and the rank-zero value. -/
lemma ratio_sq_of_exchange_norms {R B C Lp Ln nb nc a : ℝ}
    (hB : B * nb = Lp * R) (hC : C * nc = Ln * R)
    (hL : Lp * Ln = 1) (ha : a = nb * nc) :
    R ^ 2 = B * C * a := by
  calc
    R ^ 2 = (Lp * Ln) * R ^ 2 := by rw [hL, one_mul]
    _ = (Lp * R) * (Ln * R) := by ring
    _ = (B * nb) * (C * nc) := by rw [hB, hC]
    _ = B * C * a := by rw [ha]; ring

lemma ratio_sq_nonzero {R B C a : ℝ} (hR : R ≠ 0) (hF : R ^ 2 = B * C * a) :
    B * C * a ≠ 0 := hF ▸ pow_ne_zero 2 hR

lemma eq_of_sq_eq_common {R S D : ℝ} (hR : 0 ≤ R) (hS : 0 ≤ S)
    (hFR : R ^ 2 = D) (hFS : S ^ 2 = D) : R = S := by
  apply (sq_eq_sq₀ hR hS).mp
  rw [hFR, hFS]

/-- Equality before the source takes norms at lines 204-205. -/
lemma cancel_rank_zero_masses {mJ mZ : ℝ} (hmJ : mJ ≠ 0) (hmZ : mZ ≠ 0)
    (a beta eta : ℂ)
    (h : ((mJ * mZ : ℝ) : ℂ) * a = eta * ((mJ * mZ : ℝ) : ℂ) * beta) :
    a = eta * beta := by
  have hm : ((mJ * mZ : ℝ) : ℂ) ≠ 0 := by
    exact Complex.ofReal_ne_zero.mpr (mul_ne_zero hmJ hmZ)
  apply mul_left_cancel₀ hm
  calc
    ((mJ * mZ : ℝ) : ℂ) * a = eta * ((mJ * mZ : ℝ) : ℂ) * beta := h
    _ = ((mJ * mZ : ℝ) : ℂ) * (eta * beta) := by ring

lemma norm_rank_zero_value {mJ mZ : ℝ} (hmJ : mJ ≠ 0) (hmZ : mZ ≠ 0)
    (a beta eta : ℂ)
    (h : ((mJ * mZ : ℝ) : ℂ) * a = eta * ((mJ * mZ : ℝ) : ℂ) * beta) :
    ‖a‖ ^ 2 = ‖beta‖ ^ 2 * ‖eta‖ ^ 2 := by
  rw [cancel_rank_zero_masses hmJ hmZ a beta eta h, norm_mul]
  ring
