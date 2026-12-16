/-
Section 10 companion: lower bounds from reciprocal volume ratios.
Only elementary identities and explicit arithmetic models are checked here.
Reference commit: 72fead102f663d5c7a407964a13dc0cf9d977207. Local toolchain: Lean 4.33.1.
-/
import Mathlib

open scoped BigOperators
noncomputable section

namespace Section10

/-- Matrix form of the scalar Gram-determinant identity, without division by a determinant. -/
theorem gram_determinant_model {n : Type*} [Fintype n] [DecidableEq n]
    (U S : Matrix n n ℂ) (a : ℂ) (h : U.conjTranspose * U = a • S) :
    (U.conjTranspose * U).det = a ^ Fintype.card n * S.det := by
  rw [h, Matrix.det_smul]

/-- The product of the two height-ratio families is identically one. -/
theorem reciprocal_ratio_product {z1 zt : ℂ} (hz1 : z1 ≠ 0) (hzt : zt ≠ 0) :
    (zt / z1) ^ 2 * (z1 ^ 2 / zt ^ 2) = 1 := by
  field_simp [hz1, hzt]

/-- Reciprocal volumes cancel to one; their common height bound gives the integral-form inequality. -/
theorem reciprocal_volume_bound {d V delta b L : ℝ}
    (hscale : d * b ≤ d * L)
    (h : 0 ≤ 2 * (V + 2 * delta + d * b) + 2 * d * (2 * L - 50)) :
    d * (50 - 3 * L) ≤ V + 2 * delta := by
  nlinarith

/-- This is the same affine calculation with an arbitrary main-height variable. -/
theorem formal_volume_bound {d V delta H b L : ℝ}
    (hscale : d * b ≤ d * L)
    (h : 0 ≤ 2 * (V + 2 * delta + d * b) + 2 * d * (2 * L - H)) :
    d * (H - 3 * L) ≤ V + 2 * delta := by
  nlinarith

/-- The two pairs of confounding valuations in the node budget cancel correctly. -/
theorem comparison_nonzero_factor {A B : ℂ} (h : A * B = 1) : A ≠ 0 := by
  intro ha
  rw [ha, zero_mul] at h
  exact zero_ne_one h

/-- The crude sign bound handles signed main height and signed remainder, with L positive. -/
theorem crude_sign_control {H R m L b x : ℝ} (hm : 0 ≤ m) (hL : 0 < L)
    (hbound : |H| + m * |R| ≤ b ^ 2 * x ^ 99) :
    -(H - m * R + L) ≤ b ^ 2 * x ^ 99 := by
  have hterm : m * R ≤ m * |R| :=
    mul_le_mul_of_nonneg_left (le_abs_self R) hm
  calc
    -(H - m * R + L) = -H + m * R - L := by ring
    _ ≤ -H + m * |R| - L := by gcongr
    _ ≤ |H| + m * |R| - L := by gcongr; exact neg_le_abs H
    _ ≤ |H| + m * |R| := by exact sub_le_self _ hL.le
    _ ≤ b ^ 2 * x ^ 99 := hbound

/-- The two equalities used to combine the m one-direction bounds. -/
theorem two_scale_normalization {m k B0 main budget : ℝ}
    (hmk : m * k ≠ 0) (hB0 : B0 = budget / (m * k))
    (hm : main = m * k * B0) :
    m * k * B0 = budget ∧ main = m * k * B0 := by
  have hb : m * k * B0 = budget := by
    rw [hB0]
    exact mul_div_cancel₀ budget hmk
  exact ⟨hb, hb ▸ hm⟩

/-- Missing-dimension factor cancellation without any wrong b-squared normalization. -/
theorem crude_dimension_cancel {b d : ℝ} (hb : b ≠ 0) :
    4 / b ^ 2 * (d * b ^ 2) = 4 * d := by field_simp

private lemma val2_6 : padicValNat 2 6 = 1 := by
  rw [show 6 = 2 * 3 by norm_num, padicValNat.mul (by norm_num) (by norm_num),
    padicValNat_self, padicValNat_primes (by norm_num : 2 ≠ 3)]

private lemma val3_6 : padicValNat 3 6 = 1 := by
  rw [show 6 = 3 * 2 by norm_num, padicValNat.mul (by norm_num) (by norm_num),
    padicValNat_self, padicValNat_primes (by norm_num : 3 ≠ 2)]

private lemma val2_5 : padicValNat 2 5 = 0 :=
  padicValNat.eq_zero_of_not_dvd (by norm_num)
private lemma val3_5 : padicValNat 3 5 = 0 :=
  padicValNat.eq_zero_of_not_dvd (by norm_num)
private lemma val5_6 : padicValNat 5 6 = 0 :=
  padicValNat.eq_zero_of_not_dvd (by norm_num)
private lemma val7_6 : padicValNat 7 6 = 0 :=
  padicValNat.eq_zero_of_not_dvd (by norm_num)
private lemma val7_5 : padicValNat 7 5 = 0 :=
  padicValNat.eq_zero_of_not_dvd (by norm_num)
private lemma val11_6 : padicValNat 11 6 = 0 :=
  padicValNat.eq_zero_of_not_dvd (by norm_num)
private lemma val11_5 : padicValNat 11 5 = 0 :=
  padicValNat.eq_zero_of_not_dvd (by norm_num)

/-- The explicit negative-rational product formula and the local valuations below M=13. -/
theorem neg_six_fifth_product_formula :
    ((-6 / 5 : ℚ).num.natAbs ⊔ (-6 / 5 : ℚ).den) < 13 ∧
    padicNorm 2 (-6 / 5 : ℚ) = (1 / 2 : ℚ) ∧
    padicNorm 3 (-6 / 5 : ℚ) = (1 / 3 : ℚ) ∧
    padicNorm 5 (-6 / 5 : ℚ) = (5 : ℚ) ∧
    padicNorm 7 (-6 / 5 : ℚ) = 1 ∧
    padicNorm 11 (-6 / 5 : ℚ) = 1 ∧
    Real.log (-6 / 5 : ℝ) + Real.log (1 / 2 : ℝ) + Real.log (1 / 3 : ℝ) +
      Real.log (5 : ℝ) = 0 := by
  refine ⟨by norm_num, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · norm_num [padicNorm, padicValRat, padicValInt, val2_6, val2_5]
  · norm_num [padicNorm, padicValRat, padicValInt, val3_6, val3_5]
  · norm_num [padicNorm, padicValRat, padicValInt, val5_6, padicValNat_self]
  · norm_num [padicNorm, padicValRat, padicValInt, val7_6, val7_5]
  · norm_num [padicNorm, padicValRat, padicValInt, val11_6, val11_5]
  · have hneg : (-6 / 5 : ℝ) = -(6 / 5) := by norm_num
    rw [hneg, Real.log_neg_eq_log, Real.log_div (by norm_num) (by norm_num)]
    have h6 : (6 : ℝ) = 2 * 3 := by norm_num
    rw [h6, Real.log_mul (by norm_num) (by norm_num)]
    norm_num [Real.log_div, Real.log_mul]
    ring

#print axioms gram_determinant_model
#print axioms reciprocal_ratio_product
#print axioms reciprocal_volume_bound
#print axioms formal_volume_bound
#print axioms comparison_nonzero_factor
#print axioms crude_sign_control
#print axioms two_scale_normalization
#print axioms crude_dimension_cancel
#print axioms neg_six_fifth_product_formula

end Section10
