/-
Section 11 companion: the main inequality and the one-sided bound.
Only finite algebra and source-normalization checks are proved here.
Reference commit: 72fead102f663d5c7a407964a13dc0cf9d977207. Local toolchain: Lean 4.33.1.
-/
import Mathlib

open Filter
noncomputable section

namespace Section11

/-- The dimension-defect contribution, with the positive crude denominator explicit. -/
theorem missing_dimension_bound {d n h δ b x C : ℝ}
    (hdim : n ≤ d) (hn : d - n ≤ 4 / b ^ 2 * d) (hb : 0 < b) (hx : 0 < x)
    (hcrude : -h ≤ b ^ 2 * x ^ 99) (hidx : δ ≤ 5 * d * Real.log (1 + b ^ 2) * C) :
    d * h + (d - n) * (-h) + 2 * δ ≤
      d * h + 4 * d * x ^ 99 + 2 * (5 * d * Real.log (1 + b ^ 2) * C) := by
  have hcrude_nonneg : 0 ≤ b ^ 2 * x ^ 99 :=
    mul_nonneg (sq_nonneg b) (pow_nonneg hx.le 99)
  have hmul : (d - n) * (-h) ≤ (d - n) * (b ^ 2 * x ^ 99) :=
    mul_le_mul_of_nonneg_left hcrude (sub_nonneg.mpr hdim)
  calc
    d * h + (d - n) * (-h) + 2 * δ ≤ d * h + (d - n) * (b ^ 2 * x ^ 99) + 2 * δ := by gcongr
    _ ≤ d * h + (4 / b ^ 2 * d) * (b ^ 2 * x ^ 99) +
        2 * (5 * d * Real.log (1 + b ^ 2) * C) := by gcongr
    _ = d * h + 4 * d * x ^ 99 + 2 * (5 * d * Real.log (1 + b ^ 2) * C) := by
      field_simp [hb.ne']

/-- The combined cancellation behind the main star inequality. -/
theorem star_bound_from_family {d n h δ b x C H m rem L : ℝ}
    (hd : 0 < d) (hdim : n ≤ d) (hn : d - n ≤ 4 / b ^ 2 * d)
    (hb : 0 < b) (hx : 0 < x)
    (hC : d * (H - 3 * L) ≤ d * h + (d - n) * (-h) + 2 * δ)
    (hcrude : -h ≤ b ^ 2 * x ^ 99)
    (hidx : δ ≤ 5 * d * Real.log (1 + b ^ 2) * C)
    (hh : h = H - m * rem + L) : m * rem ≤ 4 * L + 4 * x ^ 99 + 10 * Real.log (1 + b ^ 2) * C := by
  have hupper := missing_dimension_bound hdim hn hb hx hcrude hidx
  have hall := hC.trans hupper
  have hall' := hall
  subst h
  have hscaled : d * (m * rem) ≤
      4 * d * L + 4 * d * x ^ 99 + 2 * (5 * d * Real.log (1 + b ^ 2) * C) := by
    nlinarith [hall']
  nlinarith

/-- A residual unit modulo 18480 q, used by the exact parameter construction. -/
theorem unit_class_squared (q : ℕ) : (9240 * q - 1 : ZMod (18480 * q)) ^ 2 = 1 := by
  have h : (18480 : ZMod (18480 * q)) * (q : ZMod (18480 * q)) = 0 := by
    simpa only [Nat.cast_mul, Nat.cast_ofNat] using ZMod.natCast_self (18480 * q)
  linear_combination (4620 * (q : ZMod (18480 * q)) - 1) * h

/-- Exact parameter constants for rho with real part 4/5. -/
def rhoEpsilon : ℝ := (min (4 / 5 : ℝ) 1 - 1 / 2) / 51

theorem rho_epsilon_model : rhoEpsilon = 1 / 170 ∧ 0 < rhoEpsilon ∧
    rhoEpsilon < 1 / 100 ∧ 8 * rhoEpsilon + 1 / 2 < 4 / 5 := by
  norm_num [rhoEpsilon]

/-- The exponential change of variables retains the desired exponent. -/
theorem exponential_substitution (β v : ℝ) :
    (Real.exp v) ^ (β - 1) = Real.exp ((β - 1) * v) := by
  rw [Real.rpow_def_of_pos (Real.exp_pos v), Real.log_exp]
  congr 1
  ring

/-- The remainder identity gives the exact prime-error decomposition after division by the
whole positive denominator. The residual terms keep their stated signs. -/
theorem prime_error_identity {m a T A R Rx R1 rem : ℝ}
    (hm : 0 < m) (ha : 0 < a) (hT : 0 < T)
    (hrem : rem = a * (T * (R - Rx) + A * R1)) :
    R = m * rem / m / a / T + (Rx - A / T * R1) := by
  have hm0 : m ≠ 0 := hm.ne'
  have ha0 : a ≠ 0 := ha.ne'
  have hT0 : T ≠ 0 := hT.ne'
  rw [hrem]
  field_simp
  ring

/-- The star normalization uses a positive product of denominator factors. -/
theorem star_denominator_nonzero {m a T : ℝ} (hm : 0 < m) (ha : 0 < a) (hT : 0 < T) :
    m * a * T ≠ 0 := by
  positivity

#print axioms missing_dimension_bound
#print axioms star_bound_from_family
#print axioms unit_class_squared
#print axioms rhoEpsilon
#print axioms rho_epsilon_model
#print axioms exponential_substitution
#print axioms prime_error_identity
#print axioms star_denominator_nonzero

end Section11
