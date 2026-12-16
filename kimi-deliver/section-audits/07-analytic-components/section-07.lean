/-
Section 7 companion: one-sided transforms and quadratic-twist normalization.
Only elementary reductions are checked. No compact module is imported.
Reference commit: 72fead102f663d5c7a407964a13dc0cf9d977207.
Local toolchain: Lean 4.33.1.
-/
import Mathlib

open Filter MeasureTheory Complex

namespace Section07

/-- Nonnegativity of the corrected Landau density on the initial interval. -/
theorem corrected_density_initial (E C K β v Y : ℝ)
    (hE : |E| ≤ C * Real.exp v) (hK : 1 ≤ K)
    (hKY : |C| * Real.exp Y ^ 2 ≤ K) (hβ : 0 < β)
    (hv : 0 ≤ v) (hvY : v ≤ Y) :
    E * Real.exp v ≤ K * Real.exp (β * v) := by
  have hexp : (Real.exp v) ^ 2 ≤ (Real.exp Y) ^ 2 := by
    exact (pow_le_pow_left₀ (Real.exp_pos v).le (Real.exp_le_exp.mpr hvY) 2)
  have hbase : E * Real.exp v ≤ |C| * Real.exp Y ^ 2 := by
    calc
      E * Real.exp v ≤ |E * Real.exp v| := le_abs_self _
      _ = |E| * Real.exp v := by rw [abs_mul, abs_of_pos (Real.exp_pos v)]
      _ ≤ (C * Real.exp v) * Real.exp v :=
        mul_le_mul_of_nonneg_right hE (Real.exp_pos v).le
      _ ≤ (|C| * Real.exp v) * Real.exp v := by
        gcongr
        exact le_abs_self C
      _ = |C| * (Real.exp v) ^ 2 := by ring
      _ ≤ |C| * Real.exp Y ^ 2 := by gcongr
  calc
    E * Real.exp v ≤ |C| * Real.exp Y ^ 2 := hbase
    _ ≤ K := hKY
    _ ≤ K * Real.exp (β * v) := by
      have hk : 1 ≤ Real.exp (β * v) :=
        Real.one_le_exp (mul_nonneg hβ.le hv)
      nlinarith

/-- Positivity of the corrected density on the large-input range. -/
theorem corrected_density_large (E K β v : ℝ) (hE : E ≤ Real.exp ((β - 1) * v))
    (hK : 1 ≤ K) (_hv : 0 ≤ v) :
    E * Real.exp v ≤ K * Real.exp (β * v) := by
  calc
    E * Real.exp v ≤ Real.exp ((β - 1) * v) * Real.exp v :=
      mul_le_mul_of_nonneg_right hE (Real.exp_pos v).le
    _ = Real.exp (β * v) := by rw [← Real.exp_add]; ring_nf
    _ = 1 * Real.exp (β * v) := by ring
    _ ≤ K * Real.exp (β * v) := by gcongr

/-- The denominator real-part formula used by the one-sided criterion. -/
theorem reciprocal_re_formula (z : ℂ) :
    ((z * (1 - z))⁻¹).re =
      (z.re * (1 - z.re) + z.im ^ 2) / (z * (1 - z)).normSq := by
  rw [Complex.inv_re]
  congr 1
  simp [Complex.mul_re]
  ring

/-- The two signs in the differentiated Taylor terms cancel. -/
theorem taylor_coefficient_signs (σ z v : ℝ) (k : ℕ) :
    (σ - z) ^ k * (-v) ^ k = ((z - σ) * v) ^ k := by
  rw [← mul_pow]
  congr 1
  ring

/-- The interpolated exponent is at most -2 eta throughout the stated strip. -/
theorem three_lines_exponent {T η r : ℝ} (hT : 1 ≤ T)
    (hr : 1 / 2 + 9 * η ≤ r) :
    T ^ (4 * η - (2 * r - 1) / 3) ≤ T ^ (-2 * η) := by
  apply Real.rpow_le_rpow_of_exponent_le hT
  linarith

/-- After applying Polya--Vinogradov, the larger Gaussian exponent gives -1-eta/2. -/
theorem nonsquare_pair_exponent (η : ℝ) :
    -(3 / 2 + η) + 1 / 2 + η / 2 = -1 - η / 2 := by ring

/-- The t dependence in the nonexceptional Jacobi-pair majorant. -/
theorem nonsquare_time_absorption {T t η : ℝ} (hT : 0 < T) (_hη : 0 < η)
    (ht : T⁻¹ ≤ t) :
    t ^ (-3 - 2 * η) ≤ T ^ (2 : ℝ) * t ^ (-1 - 2 * η) := by
  have ht0 : 0 < t := (inv_pos.2 hT).trans_le ht
  have hinv : t⁻¹ ≤ T := by
    have hmono := one_div_le_one_div_of_le (inv_pos.2 hT) ht
    simpa using hmono
  have hpow : (t⁻¹) ^ (2 : ℕ) ≤ T ^ (2 : ℕ) :=
    pow_le_pow_left₀ (inv_nonneg.2 ht0.le) hinv 2
  rw [show -3 - 2 * η = -1 - 2 * η + (-2 : ℝ) by ring,
    Real.rpow_add ht0, Real.rpow_neg_ofNat]
  have hmul : t ^ (-2 : ℤ) ≤ T ^ (2 : ℝ) := by
    calc
      t ^ (-2 : ℤ) = (t⁻¹) ^ (2 : ℕ) := by norm_num [zpow_neg]
      _ ≤ T ^ (2 : ℕ) := hpow
      _ = T ^ (2 : ℝ) := (Real.rpow_natCast T 2).symm
  nlinarith [Real.rpow_pos_of_pos ht0 (-1 - 2 * η)]

/-- The real-residue compatibility condition at a real endpoint. -/
theorem real_residue_zero_of_both_signs {r : ℂ}
    (hn : 0 ≤ (-r).re) (hp : 0 ≤ r.re) (hi : r.im = 0) :
    r = 0 := by
  apply Complex.ext <;> simp at hn hp hi ⊢ <;> linarith

/-- Dividing a lower-tail sum by its positive common lower bound. -/
theorem bad_prime_count_division {A C T η : ℝ} (hT : 0 < T)
    (h : T ^ (2 * η) * A ≤ 2 * C * T ^ (2 + η)) :
    A ≤ 2 * C * T ^ (2 - η) := by
  have hp : 0 < T ^ (2 * η) := Real.rpow_pos_of_pos hT _
  apply (mul_le_mul_iff_left₀ hp).mp
  calc
    A * T ^ (2 * η) = T ^ (2 * η) * A := by ring
    _ ≤ 2 * C * T ^ (2 + η) := h
    _ = (2 * C * T ^ (2 - η)) * T ^ (2 * η) := by
      rw [show (2 : ℝ) + η = (2 - η) + 2 * η by ring, Real.rpow_add hT]
      ring

#print axioms corrected_density_initial
#print axioms corrected_density_large
#print axioms reciprocal_re_formula
#print axioms taylor_coefficient_signs
#print axioms three_lines_exponent
#print axioms nonsquare_pair_exponent
#print axioms nonsquare_time_absorption
#print axioms real_residue_zero_of_both_signs
#print axioms bad_prime_count_division

end Section07
