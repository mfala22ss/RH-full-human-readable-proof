import Mathlib

/-!
Module-independent arithmetic checks for the spine-window exposition.
These use Lean 4.33.1 and the installed Mathlib. They do not import or replay the
pinned compact Lean 4.35 modules, and they do not construct any polar functions.
-/

open Real Nat

namespace WindowChecks

lemma first_log_ratio_neg {t k L δ : ℝ} (ht : 9 ≤ t) (hL : L < 10 / 9)
    (hδ : 0 < δ) (hk : t ^ 2 / 9 - 1 ≤ k) (htd : 99 ≤ t * δ) :
    8 * t + L - (k + 1) * δ < 0 := by
  have ht0 : 0 ≤ t := by linarith
  have hp : 0 ≤ (t - 9) * (t * δ - 99) :=
    mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr htd)
  have hkd : (t ^ 2 / 9) * δ ≤ (k + 1) * δ := by
    apply mul_le_mul_of_nonneg_right _ hδ.le
    linarith
  nlinarith

lemma second_log_ratio_neg {t k L : ℝ} (ht : 9 ≤ t) (hL0 : 0 < L)
    (hL : L < 10 / 9) (hk : k ≤ t ^ 2 / 9 + 1) :
    3 * t - t ^ 2 + (k + 2) * L < 0 := by
  have ht0 : 0 ≤ t := by linarith
  have hcoef : 0 < t ^ 2 / 9 + 3 := by positivity
  have hkL : (k + 2) * L ≤ (t ^ 2 / 9 + 3) * L := by
    apply mul_le_mul_of_nonneg_right _ hL0.le
    linarith
  have hLN : (t ^ 2 / 9 + 3) * L < (t ^ 2 / 9 + 3) * (10 / 9) :=
    mul_lt_mul_of_pos_left hL hcoef
  have hp : 0 ≤ t * (t - 9) := mul_nonneg ht0 (sub_nonneg.mpr ht)
  nlinarith

lemma third_log_ratio_neg {t k L δ : ℝ} (ht : 9 ≤ t) (hL : L < 10 / 9)
    (hδ : 0 < δ) (hδL : δ < L) (hk : t ^ 2 / 9 - 1 ≤ k)
    (htd : 99 ≤ t * δ) : 3 * t + 2 * L - k * δ < 0 := by
  have ht0 : 0 ≤ t := by linarith
  have hp : 0 ≤ (t - 9) * (t * δ - 99) :=
    mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr htd)
  have hkd : (t ^ 2 / 9 - 1) * δ ≤ k * δ :=
    mul_le_mul_of_nonneg_right hk hδ.le
  nlinarith

lemma ceil_bounds {a : ℝ} (ha : 0 ≤ a) :
    a - 1 ≤ (⌈a⌉₊ : ℝ) ∧ (⌈a⌉₊ : ℝ) ≤ a + 1 := by
  have h := abs_le.mp (abs_sub_ceil_le ha)
  constructor <;> linarith [h.1, h.2]

lemma log_three_lt_ten_div_nine : Real.log 3 < (10 / 9 : ℝ) := by
  exact log_three_lt_d9.trans_le (by norm_num)

lemma delta_lt_log_three {R : ℝ} (hthree : 3 < R) (hR : R < 4) :
    Real.log R - Real.log 3 < Real.log 3 := by
  have hR0 : 0 < R := by linarith
  have h₁ : Real.log R < Real.log 4 := Real.log_lt_log hR0 hR
  have h₂ : Real.log 4 < Real.log (3 ^ 2) := by
    apply Real.log_lt_log (by norm_num) (by norm_num)
  rw [Real.log_pow] at h₂
  norm_num at h₂ ⊢
  linarith

-- Exact real-power evaluations at the small toy index k = 2.
example : (Nat.factorial 2 : ℝ) / (4 : ℝ) ^ (2 + 1) = 1 / 32 := by
  norm_num [Nat.factorial]

example : Real.exp (-2) * (Nat.factorial 2 : ℝ) / (3 : ℝ) ^ (2 + 1) =
    (2 / 27 : ℝ) * Real.exp (-2) := by
  norm_num [Nat.factorial]
  ring

example : (Nat.factorial 2 : ℝ) * (2 + 2 * (1 : ℝ)) / (4 : ℝ) ^ 2 = 1 / 2 := by
  norm_num [Nat.factorial]

-- The scalar envelope K at the small toy values t = 2 and X = 1.
example : 2 + 2 * (1 : ℝ) + 1 ≤ Real.exp 2 * Real.exp 2 := by
  calc
    2 + 2 * (1 : ℝ) + 1 = 4 + 1 := by norm_num
    _ ≤ Real.exp 4 := Real.add_one_le_exp 4
    _ = Real.exp 2 * Real.exp 2 := by rw [← Real.exp_add]; norm_num

-- The low-v auxiliary dominates the common negative exponential envelope.
example : Real.exp (-2 * (1 : ℝ) + 2 * 9) ≤
    Real.exp (-(7 / 2 : ℝ) * 1 + 7 * 9) := by
  apply Real.exp_le_exp.mpr
  norm_num

-- The high-v auxiliary dominates the same envelope.
example : Real.exp (-2 * (100 : ℝ) + 2 * 9) ≤
    Real.exp (-100 + 2 * 9 - 9 ^ 2) := by
  apply Real.exp_le_exp.mpr
  norm_num

end WindowChecks
