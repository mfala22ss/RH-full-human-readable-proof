import Mathlib

open scoped BigOperators
open Finset

noncomputable def lprod (Q : ℝ) (L : ℕ → ℝ) (d : ℕ) : ℝ :=
  Q ^ (d ^ 2) * ∏ j ∈ Icc 1 d, (L j) ^ 2

lemma lprod_zero (Q : ℝ) (L : ℕ → ℝ) : lprod Q L 0 = 1 := by
  simp [lprod]

lemma lprod_succ (Q : ℝ) (L : ℕ → ℝ) (d : ℕ) :
    lprod Q L (d + 1) = Q ^ (2 * d + 1) * (L (d + 1)) ^ 2 * lprod Q L d := by
  rw [lprod, lprod, Finset.prod_Icc_succ_top (a := 1) (b := d)
    (f := fun j => (L j) ^ 2) (by omega)]
  rw [show (d + 1) ^ 2 = d ^ 2 + (2 * d + 1) by ring, pow_add]
  ring

/-- A symbolic case split checks the adjacent-integer ratio used by the
constant-term normalization.  Nonvanishing is assumed only to permit division. -/
lemma adjacent_ratio_nonneg
    {Q : ℝ} {L : ℕ → ℝ} {P : ℕ → ℝ} {d : ℕ}
    (hP : lprod Q L d = P d)
    (hPs : lprod Q L (d + 1) = P (d + 1))
    (hne : P d ≠ 0) :
    P (d + 1) / P d = Q ^ (2 * d + 1) * (L (d + 1)) ^ 2 := by
  rw [← hP, ← hPs, lprod_succ]
  rw [← hP] at hne
  field_simp

/-- Integer-indexed product: for nonnegative `e`, the denominator contributes
only at `P 0 = 1`. -/
noncomputable def lprodInt (Q : ℝ) (L : ℕ → ℝ) (e : ℤ) : ℝ :=
  lprod Q L e.toNat / lprod Q L (-e).toNat

lemma adjacent_ratio_nat {Q : ℝ} {L : ℕ → ℝ} (d : ℕ) (hne : lprod Q L d ≠ 0) :
    lprodInt Q L ((d : ℤ) + 1) / lprodInt Q L (d : ℤ) =
      Q ^ (2 * d + 1) * (L (d + 1)) ^ 2 := by
  have hzero : (-1 + -(d : ℤ)).toNat = 0 := by
    apply Int.toNat_of_nonpos
    omega
  simp [lprodInt, hzero, lprod_zero, lprod_succ]
  field_simp [hne]

lemma adjacent_ratio_negSucc {Q : ℝ} {L : ℕ → ℝ} (d : ℕ)
    (hd : lprod Q L d ≠ 0) :
    lprodInt Q L (-(d : ℤ)) / lprodInt Q L (-(d : ℤ) - 1) =
      Q ^ (2 * d + 1) * (L (d + 1)) ^ 2 := by
  have hzero : (-(d : ℤ) - 1).toNat = 0 := by
    apply Int.toNat_of_nonpos
    omega
  have hsucc : (1 + (d : ℤ)).toNat = d + 1 := by omega
  simp [lprodInt, hzero, hsucc, lprod_zero, lprod_succ]
  field_simp [hd]
