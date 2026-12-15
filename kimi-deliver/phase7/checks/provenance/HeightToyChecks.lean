-- Module-independent toy checks under the installed Lean 4.33.1.
-- This is not a replay of the pinned compact Lean 4.35.0 development.
import Mathlib

open Real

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

example : (-6 / 5 : ℚ).num.natAbs ⊔ (-6 / 5 : ℚ).den < 13 := by
  norm_num

example : padicNorm 2 (-6 / 5 : ℚ) = (1 / 2 : ℚ) := by
  norm_num [padicNorm, padicValRat, padicValInt, val2_6, val2_5]

example : padicNorm 3 (-6 / 5 : ℚ) = (1 / 3 : ℚ) := by
  norm_num [padicNorm, padicValRat, padicValInt, val3_6, val3_5]

example : padicNorm 5 (-6 / 5 : ℚ) = (5 : ℚ) := by
  norm_num [padicNorm, padicValRat, padicValInt, val5_6, padicValNat_self]

example : padicNorm 7 (-6 / 5 : ℚ) = 1 := by
  norm_num [padicNorm, padicValRat, padicValInt, val7_6, val7_5]

example : padicNorm 11 (-6 / 5 : ℚ) = 1 := by
  norm_num [padicNorm, padicValRat, padicValInt, val11_6, val11_5]

example : log (-6 / 5 : ℝ) + log (1 / 2 : ℝ) + log (1 / 3 : ℝ) +
    log (5 : ℝ) = 0 := by
  have hneg : (-6 / 5 : ℝ) = -(6 / 5) := by norm_num
  rw [hneg, log_neg_eq_log, log_div (by norm_num) (by norm_num)]
  have h6 : (6 : ℝ) = 2 * 3 := by norm_num
  rw [h6, log_mul (by norm_num) (by norm_num)]
  norm_num [log_div, log_mul]
  ring
