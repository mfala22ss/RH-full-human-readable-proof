/-
Section 9 companion: the seven local arithmetic reconstructions.
Only independent algebra, finite-set arguments and model calculations are proved.
Reference commit: 72fead102f663d5c7a407964a13dc0cf9d977207. Local toolchain: Lean 4.33.1.
-/
import Mathlib

open Set Finset Real Matrix
open scoped BigOperators
noncomputable section

namespace Section09

/-- The two different numerical losses in the twist report. -/
theorem twist_loss_model :
    (10 * 3 * 2 * (5 / 4 : ℚ) = 75) ∧
    ((10 * 3 * 2 + 1) * (5 / 4 : ℚ) = 305 / 4) ∧
    (8 * (5 / 4 : ℚ) + 5 / 4 = 45 / 4) := by norm_num

/-- The deliberately generous exponent used by the sparse cup estimate. -/
theorem sparse_exponent_bound {J X : ℕ} (hA : 1 ≤ (J + 1) * X) :
    51 * (12 * (J + 1) * X + 1) ≤ 10 ^ 4 * (X * (J + 1)) := by
  nlinarith

/-- The relevant forward geometric tail is strictly less than two copies of the final power. -/
theorem sparse_geometric_tail {p J : ℕ} (hp : 2 ≤ p) :
    p ^ J + ∑ a ∈ range J, p ^ a < 2 * p ^ J := by
  have hs : ∀ n ∈ Finset.range J, n < J := by
    intro n hn
    exact Finset.mem_range.1 hn
  have hg := Nat.geomSum_lt (s := Finset.range J) hp hs
  calc
    p ^ J + ∑ a ∈ range J, p ^ a < p ^ J + p ^ J := by omega
    _ = 2 * p ^ J := by ring

variable {ι : Type*}

/-- Exact output normalization of the Stepanov count. -/
theorem root_output_normalization (E M q : ℝ) (hq : q ≠ 0) :
    E / q - M / q ^ 2 = (E * q - M) / q ^ 2 := by field_simp

/-- The nonpositive conclusion is obtained only after dividing by q squared. -/
theorem root_output_nonpos (E M q : ℕ) (hq : 0 < q) (hEM : E * q ≤ M) :
    (E : ℝ) / q - (M : ℝ) / (q : ℝ) ^ 2 ≤ 0 := by
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  rw [root_output_normalization _ _ _ hqR.ne']
  apply div_nonpos_of_nonpos_of_nonneg
  · exact sub_nonpos.mpr (by exact_mod_cast hEM)
  · positivity

/-- The two finite-point estimates used in the cross-substitution. -/
theorem root_cross_inequalities (Delta Delta_i P q : ℝ)
    (hDelta : Delta ∈ Set.Icc 0.4 1.6) (hDelta_i : Delta_i ∈ Set.Icc 0.4 1.6)
    (hP : 5 ≤ P) (hPq : 5 * P ≤ q) (hq : 0 < q) :
    Delta + 20⁻¹ ≤ P * Delta_i ∧
      20⁻¹ ≤ Delta - P * Delta_i / q ∧
      Delta ≤ P * Delta_i ∧
      0 ≤ Delta - P * Delta_i / q := by
  have hPi : P * Delta_i ≤ (q / 5) * 1.6 := by
    have hq5 : 0 < q / 5 := by positivity
    have hP' : P ≤ q / 5 := by linarith
    exact mul_le_mul hP' hDelta_i.2 (by linarith [hDelta_i.1]) (by positivity)
  have hPi_lower : 2 ≤ P * Delta_i := by nlinarith [hDelta_i.1]
  have hquotient : P * Delta_i / q ≤ 0.32 := by
    rw [div_le_iff₀ hq]
    nlinarith
  have hquotient_nonneg : 0 ≤ P * Delta_i / q := by
    apply div_nonneg <;> nlinarith [hDelta_i.1]
  constructor
  · linarith [hDelta.2]
  constructor
  · linarith [hDelta.1]
  constructor
  · linarith [hDelta.2]
  · linarith [hDelta.1]

/-- The last letter coefficient comparison in the low-jump report. -/
theorem low_jump_coefficient_bound (a W n r : ℕ) :
    (8 * a + 1) * n + 3 * (W + 1) * r ≤ 11 * ((a + 1) * n + (W + 1) * r) := by
  have hn : 8 * a + 1 ≤ 11 * (a + 1) := by omega
  have hr : 3 * (W + 1) ≤ 11 * (W + 1) := by omega
  calc
    (8 * a + 1) * n + 3 * (W + 1) * r
        ≤ 11 * (a + 1) * n + 11 * (W + 1) * r :=
      Nat.add_le_add (Nat.mul_le_mul_right n hn) (Nat.mul_le_mul_right r hr)
    _ = 11 * ((a + 1) * n + (W + 1) * r) := by ring

/-- Division by a square root is justified even when W is zero. -/
theorem crude_sqrt_cancellation {W K : ℝ} (_hW : 0 ≤ W) (_hK : 0 ≤ K)
    (h : W ≤ K * Real.sqrt W) : W ≤ K ^ 2 := by
  have e := div_le_of_le_mul₀ (Real.sqrt_nonneg W) _hK h
  rw [Real.div_sqrt] at e
  exact (Real.sqrt_le_iff.1 e).2

/-- All support prime valuation terms of a natural number are covered by its logarithm. -/
theorem fit_valuation_log_bound (T : Finset ℕ) (hT : ∀ l ∈ T, Nat.Prime l) {a : ℕ} :
    ∑ l ∈ T, (padicValNat l a : ℝ) * Real.log l ≤ log⁺ a := by
  grw [Real.log_of_nat_eq_posLog, Real.log_nat_eq_sum_factorization,
    Finsupp.sum_of_support_subset _ Finset.subset_union_right,
    ← T.subset_union_left] <;> simp_all [Nat.factorization_def]

/-- The finite geometric contribution bounded by the full sum equal to two. -/
theorem fit_geometric_log_bound (T : Finset ℕ) :
    ∑ l ∈ T, (1 / 2 : ℝ) ^ l * Real.log l ≤ 2 := by
  calc
    ∑ l ∈ T, (1 / 2 : ℝ) ^ l * Real.log l ≤ ∑ l ∈ T, l * (1 / 2 : ℝ) ^ l := by
      apply Finset.sum_le_sum
      intro l hl
      grw [Real.log_le_self (by simp), mul_comm]
    _ ≤ 1 / 2 / (1 - 1 / 2 : ℝ) ^ 2 :=
      sum_le_hasSum T (by simp) (hasSum_coe_mul_geometric_of_norm_lt_one (by norm_num))
    _ = 2 := by norm_num

/-- Exact distribution of the two denominator and two loss contributions. -/
theorem rowBudget_sum_expansion (T : Finset ℕ) (v w x g lam : ℕ → ℝ)
    (h2 f m k b1 : ℝ) :
    (∑ l ∈ T, (h2 ^ 27 * ((v l + w l) + x l) +
      4 * f * (10 ^ 6 * (m / k * (b1 * g l + lam l)))) * Real.log l) =
    h2 ^ 27 * ((∑ l ∈ T, v l * Real.log l) + (∑ l ∈ T, w l * Real.log l) +
      (∑ l ∈ T, x l * Real.log l)) +
    4 * 10 ^ 6 * f * (m / k) * (b1 * (∑ l ∈ T, g l * Real.log l) +
      (∑ l ∈ T, lam l * Real.log l)) := by
  classical
  induction T using Finset.induction_on with
  | empty => simp
  | @insert a T ha ih =>
    simp only [Finset.sum_insert ha]
    ring_nf at ih ⊢
    linear_combination ih

/-- Numerical Gram-volume identity in the one-dimensional comparison model. -/
theorem comparison_volume_model :
    (16 * (1 / 2 : ℚ) = 2 * 2 ^ 2) ∧
    (32 * 1 = 2 * 4 ^ 2) ∧
    ((2 : ℚ) * (4⁻¹) = 16 / 32) := by norm_num

#print axioms twist_loss_model
#print axioms sparse_exponent_bound
#print axioms sparse_geometric_tail
#print axioms root_output_normalization
#print axioms root_output_nonpos
#print axioms root_cross_inequalities
#print axioms low_jump_coefficient_bound
#print axioms crude_sqrt_cancellation
#print axioms fit_valuation_log_bound
#print axioms fit_geometric_log_bound
#print axioms rowBudget_sum_expansion
#print axioms comparison_volume_model

end Section09
