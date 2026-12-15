import Mathlib

/-!
Module-independent checks for the finite arithmetic in `spine-fit`.
This file does not import the compact development. It uses only installed Mathlib
with Lean 4.33.1. The toy values are not admissible-data witnesses.
-/

open Finset Real
open scoped BigOperators

/-- The valuation-logarithm estimate used four times in the compact proof. -/
theorem fit_valuation_log_bound (T : Finset ℕ) (hT : ∀ l ∈ T, Nat.Prime l) {a : ℕ} :
    ∑ l ∈ T, (padicValNat l a : ℝ) * log l ≤ log⁺ a := by
  grw [log_of_nat_eq_posLog, log_nat_eq_sum_factorization,
    Finsupp.sum_of_support_subset _ subset_union_right,
    ← T.subset_union_left] <;> simp_all [Nat.factorization_def]

/-- The finite geometric contribution is bounded by the full series, whose sum is two. -/
theorem fit_geometric_log_bound (T : Finset ℕ) :
    ∑ l ∈ T, (1 / 2 : ℝ) ^ l * log l ≤ 2 := by
  calc
    ∑ l ∈ T, (1 / 2 : ℝ) ^ l * log l ≤ ∑ l ∈ T, l * (1 / 2 : ℝ) ^ l := by
      apply sum_le_sum
      intro l hl
      grw [log_le_self (by simp), mul_comm]
    _ ≤ 1 / 2 / (1 - 1 / 2 : ℝ) ^ 2 :=
      sum_le_hasSum T (by simp) (hasSum_coe_mul_geometric_of_norm_lt_one (by norm_num))
    _ = 2 := by norm_num

/-- Abstract real-algebra form of the exact row-budget expansion. The five
functions are the two valuation terms, the geometric term, the level valuation,
and the crystalline valuation. All constants are arbitrary real numbers. -/
theorem rowBudget_sum_expansion (T : Finset ℕ) (v w x g lam : ℕ → ℝ)
    (h2 f m k b1 : ℝ) :
    (∑ l ∈ T, (h2 ^ 27 * ((v l + w l) + x l) +
      4 * f * (10 ^ 6 * (m / k * (b1 * g l + lam l)))) * log l) =
    h2 ^ 27 * ((∑ l ∈ T, v l * log l) + (∑ l ∈ T, w l * log l) +
      (∑ l ∈ T, x l * log l)) +
    4 * 10 ^ 6 * f * (m / k) * (b1 * (∑ l ∈ T, g l * log l) +
      (∑ l ∈ T, lam l * log l)) := by
  classical
  induction T using Finset.induction_on with
  | empty => simp
  | @insert a T ha ih =>
    simp only [Finset.sum_insert ha]
    ring_nf at ih ⊢
    linear_combination ih

/-- The exact rank and dimension normalization for one toy value gamma = 7 log 2. -/
theorem toy_denominator_normalization :
    (2 : ℝ) * (3 * (7 * log 2)) = 42 * log 2 ∧
    (1 : ℝ) * (1 * (7 * log 2)) = 7 * log 2 := by
  constructor <;> ring

/-- The class-number logarithm regrouping, with n = 2f, is exact. -/
theorem class_log_regrouping (f L R : ℝ) :
    (2 * f + 1) * (2 * f * L + 2 * f * R) =
      2 * f * (2 * f + 1) * (L + R) := by
  ring

/-- Toy finite ratio budget. It uses crude values 9/4 and 9/8 at primes 2 and 3.
The decimal-free bound is proved from log x < x - 1, not from native evaluation. -/
theorem toy_ratio_budget :
    9 * (9 / 4 : ℝ) * log 2 + 9 * (9 / 8 : ℝ) * log 3 < 41 := by
  have h2 : log (2 : ℝ) < 1 := by
    have h := Real.log_lt_sub_one_of_pos (show (0 : ℝ) < 2 by norm_num)
      (show (2 : ℝ) ≠ 1 by norm_num)
    linarith
  have h3 : log (3 : ℝ) < 2 := by
    have h := Real.log_lt_sub_one_of_pos (show (0 : ℝ) < 3 by norm_num)
      (show (3 : ℝ) ≠ 1 by norm_num)
    linarith
  nlinarith
