/-
Section 5 companion: admissible data and the cardinality comparison.
Only elementary deductions are proved. No compact module is imported.
Reference: commit 72fead102f663d5c7a407964a13dc0cf9d977207.
Local toolchain: Lean 4.33.1.
-/
import Mathlib

namespace Section05

/-- An algebraic abstraction of the class-group selection. The function `(I,J)`
associates each index with two group elements. Relative principal classes collide,
and the source condition is precisely that each product is the identity. -/
theorem cross_principal_of_same_class {ι C : Type*} [CommGroup C]
    (I J : ι → C) (hprincipal : ∀ k, I k * J k = 1)
    (i j : ι) (hij : I i = I j) : I i * J j = 1 := by
  rw [hij]
  exact hprincipal j

/-- The modulus used to transport the GRH statement is always divisible by four.
No primality or nonzero instance is supplied by this arithmetic test itself. -/
theorem window_modulus_multiple_of_four (q : ℕ) : 4 ∣ 18480 * q := by
  refine ⟨4620 * q, ?_⟩
  ring

/-- The rank and exponent fields give the exact natural-exponent identity. -/
theorem tower_power_identity {e m s : ℕ}
    (hm : m = 2 ^ (e + 1)) (hs : s = (e + 1) * 22) :
    2 ^ s = m ^ 22 := by
  subst m
  subst s
  rw [pow_mul]

/-- An upper exponential bound and a lower exponential bound compose with strict
exponent ordering. No additional positivity assumption on F is hidden. -/
theorem scalar_log_bound {F G l l' : ℝ}
    (hu : |F| ≤ Real.exp l) (hl : Real.exp l' ≤ G) (hll : l < l') : F ≤ G := by
  have hltg : Real.exp l < G :=
    (Real.exp_lt_exp.mpr hll).trans_le hl
  exact (le_abs_self F).trans (hu.trans hltg.le)

/-- The first equality in the paper's density model case. -/
theorem density_model_first_equality :
    ((1 / 2 : ℚ) * 1 * 2 * 2 ^ 2 * 100 * 2 ^ 2) = 1600 := by
  norm_num

/-- The displayed density model values are ordered steps, not an equality between
`AZ` and `qAn2^nWH^2` and not a proof of existence of admissible data. -/
theorem density_model_order :
    (20 : ℕ) ≤ 1600 ∧ 1600 ≤ 100 ^ 4 ∧
      (100 : ℕ) ^ 4 ≤ 100 ^ 6 := by
  norm_num

#print axioms cross_principal_of_same_class
#print axioms window_modulus_multiple_of_four
#print axioms tower_power_identity
#print axioms scalar_log_bound
#print axioms density_model_first_equality
#print axioms density_model_order

end Section05
