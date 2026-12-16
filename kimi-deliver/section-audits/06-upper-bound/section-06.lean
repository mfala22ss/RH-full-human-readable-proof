/-
Section 6 companion: short forms and enough translates.
Only elementary reductions and numerical models are proved here.
The compact project is not imported. Reference commit: 72fead102f663d5c7a407964a13dc0cf9d977207.
Local toolchain: Lean 4.33.1.
-/
import Mathlib

open scoped BigOperators
open Finset

namespace Section06

/-- The sign condition on the period logarithm is essential to the coefficient comparison. -/
theorem jet_size_of_log_nonpos (l r e : ℕ) (c : ℝ) (hc : Real.log c ≤ 0)
    (h : l ≤ r + e)
    (hfact : Real.log l.factorial ≤ Real.log r.factorial +
      (e : ℝ) * Real.log ((r + e : ℕ) + 1)) :
    Real.log l.factorial - l * Real.log c ≤
      Real.log r.factorial - r * Real.log c +
        (Real.log ((r + e : ℕ) + 1) - Real.log c) * e := by
  have hle : (l : ℝ) ≤ ((r + e : ℕ) : ℝ) := by exact_mod_cast h
  have hmul := mul_le_mul_of_nonpos_right hle hc
  have hc' : -(l : ℝ) * Real.log c ≤ -((r + e : ℕ) : ℝ) * Real.log c := by
    nlinarith
  calc
    Real.log l.factorial - l * Real.log c ≤
        (Real.log r.factorial + (e : ℝ) * Real.log ((r + e : ℕ) + 1)) -
          ((r + e : ℕ) : ℝ) * Real.log c := by nlinarith
    _ = Real.log r.factorial - r * Real.log c +
        (Real.log ((r + e : ℕ) + 1) - Real.log c) * e := by
      push_cast
      ring

/-- A finite product of rational prime powers is positive. -/
theorem finite_zpow_prod_pos (T : Finset ℕ) (hp : ∀ l ∈ T, l.Prime) (g : ℕ → ℤ) :
    0 < ∏ l ∈ T, (l : ℚ) ^ g l := by
  exact Finset.prod_pos fun l hl => zpow_pos (by exact_mod_cast (hp l hl).pos) _

/-- Its logarithm is the weighted sum of logarithms of primes. -/
theorem finite_zpow_prod_log (T : Finset ℕ) (hp : ∀ l ∈ T, l.Prime) (g : ℕ → ℤ) :
    Real.log (∏ l ∈ T, (l : ℚ) ^ g l) =
      ∑ l ∈ T, (g l : ℝ) * Real.log l := by
  rw [Real.log_prod]
  · apply Finset.sum_congr rfl
    intro l _
    exact Real.log_zpow (l : ℝ) (g l)
  · intro l hl
    exact (zpow_pos (by exact_mod_cast (hp l hl).pos) _).ne'

/-- The exact finite-sum identity behind the level-prime cancellation. -/
theorem heightPerRow_cancellation {ι : Type*} [Fintype ι]
    (m k u a logN jet mainAsk : ℝ) (primeSum : ι → ℝ) :
    m * ((∑ τ : ι, (jet - primeSum τ)) + k * u) - Fintype.card ι * a * logN =
      m * k * u - m * (∑ τ : ι, (primeSum τ - mainAsk)) +
        Fintype.card ι * (m * (jet - mainAsk) - a * logN) := by
  simp only [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  ring

/-- The positive-part summand admits the explicit elementary class-weight estimate. -/
theorem positivePart_class_weight_bound {y w ν Λ : ℝ}
    (hν : 0 < ν) (hw : 0 ≤ w) (hΛ : |Λ| ≤ 2 * ν) :
    |Λ * max (y / ν - w) 0| ≤ |2 * y| := by
  have hp : max (y / ν - w) 0 ≤ |y| / ν := by
    apply max_le
    · calc
        y / ν - w ≤ y / ν := sub_le_self _ hw
        _ ≤ |y / ν| := le_abs_self _
        _ = |y| / ν := by rw [abs_div, abs_of_pos hν]
    · exact div_nonneg (abs_nonneg y) hν.le
  calc
    |Λ * max (y / ν - w) 0| = |Λ| * |max (y / ν - w) 0| := abs_mul _ _
    _ = |Λ| * max (y / ν - w) 0 := by
      rw [abs_of_nonneg (a := max (y / ν - w) 0) (le_max_right _ _)]
    _ ≤ (2 * ν) * (|y| / ν) := by
      exact mul_le_mul hΛ hp (le_max_right _ _) (by positivity)
    _ = |2 * y| := by
      rw [abs_mul]
      norm_num
      field_simp

/-- The strict potential decrease used by the abstract spread selection. -/
theorem potential_strict_decrease {D C η k r : ℝ}
    (hD : 0 < D) (hC : 0 < C) (hη : 0 < η) (hk : 4 * (D * η) < k)
    (hr : C * (k / (2 * D) - η) ≤ r) :
    C < 5 * D * r / (D * η + k) := by
  have hprod : 0 < D * η := mul_pos hD hη
  have hk0 : 0 < D * η + k := add_pos hprod (by linarith)
  have hfactor : 5 * D * (k / (2 * D) - η) = 5 * (k / 2 - D * η) := by
    field_simp [hD.ne']
  have hmain : D * η + k < 5 * D * (k / (2 * D) - η) := by
    rw [hfactor]
    nlinarith
  rw [lt_div_iff₀ hk0]
  calc
    C * (D * η + k) < C * (5 * D * (k / (2 * D) - η)) :=
      mul_lt_mul_of_pos_left hmain hC
    _ = 5 * D * (C * (k / (2 * D) - η)) := by ring
    _ ≤ 5 * D * r := mul_le_mul_of_nonneg_left hr (by positivity)

/-- The model implication from spread to a full-dimensional integer rank. -/
theorem enough_forms_model {n : ℕ} (hu : n ≤ 20)
    (hn : (1 - 4 * ((10 : ℝ) ^ 2)⁻¹) * 20 ≤ n) : n = 20 := by
  have hlow : (19 : ℝ) < n :=
    lt_of_lt_of_le (by norm_num) hn
  have hnat : 20 ≤ n := by
    have hnat' : 19 < n := by exact_mod_cast hlow
    omega
  omega

/-- The numerical polynomial comparison in the second-moment normalization. -/
theorem small_sieve_polynomial {x : ℝ} (hx : 0 < x) (hx1e3 : x ≤ 1 / 1000) :
    (1 + x ^ 6) ^ 2 * (1 + x ^ 9) ^ 2 + x ^ 10 * (1 + x ^ 6) * (1 + x ^ 9) ≤
      1 + x ^ 4 := by
  have hx1 : x ≤ 1 := by linarith
  have hx2 : x ^ 2 ≤ 1 / 1000000 := by nlinarith
  have hpow (n : ℕ) (hn : 2 ≤ n) : x ^ n ≤ x ^ 2 :=
    pow_le_pow_of_le_one hx.le hx1 hn
  have h2 := hpow 2 (by decide)
  have h5 := hpow 5 (by decide)
  have h6 := hpow 6 (by decide)
  have h8 := hpow 8 (by decide)
  have h11 := hpow 11 (by decide)
  have h12 := hpow 12 (by decide)
  have h14 := hpow 14 (by decide)
  have h15 := hpow 15 (by decide)
  have h17 := hpow 17 (by decide)
  have h20 := hpow 20 (by decide)
  have h21 := hpow 21 (by decide)
  have h26 := hpow 26 (by decide)
  let B := x ^ 26 + x ^ 21 + 2 * x ^ 20 + 2 * x ^ 17 + x ^ 15 + x ^ 14 +
    x ^ 12 + 4 * x ^ 11 + x ^ 8 + x ^ 6 + 2 * x ^ 5 + 2 * x ^ 2
  have hB : B ≤ 19 * x ^ 2 := by
    dsimp [B]
    nlinarith
  have hB1 : 19 * x ^ 2 ≤ 1 := by nlinarith
  calc
    (1 + x ^ 6) ^ 2 * (1 + x ^ 9) ^ 2 + x ^ 10 * (1 + x ^ 6) * (1 + x ^ 9) =
        1 + x ^ 4 * B := by dsimp [B]; ring
    _ ≤ 1 + x ^ 4 * (19 * x ^ 2) := by gcongr
    _ ≤ 1 + x ^ 4 * 1 := by gcongr
    _ = 1 + x ^ 4 := by ring

/-- The tail exponent absorbs all terms corresponding to unselected places. -/
theorem tail_power_absorption {x : ℝ} (hx : 0 < x) (hx1 : x ≤ 1)
    {k f m : ℕ} (hfm : m ≤ f) :
    x ^ (6 * k * f + 10) ≤ x ^ 10 * x ^ (6 * k * m) := by
  have hmul : 6 * k * m ≤ 6 * k * f := by gcongr
  rw [show 6 * k * f + 10 = 6 * k * m + (6 * k * (f - m) + 10) by
    rw [Nat.mul_sub]
    omega, pow_add]
  have htail : x ^ (6 * k * (f - m) + 10) ≤ x ^ 10 := by
    apply pow_le_pow_of_le_one hx.le hx1
    omega
  simpa [mul_comm] using mul_le_mul_of_nonneg_left htail (by positivity)

#print axioms jet_size_of_log_nonpos
#print axioms finite_zpow_prod_pos
#print axioms finite_zpow_prod_log
#print axioms heightPerRow_cancellation
#print axioms positivePart_class_weight_bound
#print axioms potential_strict_decrease
#print axioms enough_forms_model
#print axioms small_sieve_polynomial
#print axioms tail_power_absorption

end Section06
