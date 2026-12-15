import Mathlib

open Finset
open scoped BigOperators

/-! Module-independent arithmetic checks for the sparse thick-letter report.
These declarations use only Mathlib and do not import a compact module. -/

lemma sparse_geometric_bound {p J W b : ℕ} (hp : 2 ≤ p) (hW : 0 < W)
    (hb : 11 * (p ^ J + 1) * W ≤ b) :
    3 * b / 5 + 2 * W * ∑ a ∈ range (J + 1), p ^ a < b := by
  grw [sum_range_succ, @Nat.geomSum_lt _ J _ hp] <;> grind

lemma sparse_exponent_bound {J X : ℕ} (hA : 1 ≤ (J + 1) * X) :
    51 * (12 * (J + 1) * X + 1) ≤ 10 ^ 4 * (X * (J + 1)) := by
  nlinarith

lemma sparse_cut_window_size_bound {J d L W X : ℕ}
    (he : 4 * (J + 1 + d + L) * W ≤ X) :
    (J + 1 + d + L) * (2 * W) + d * (2 * W) ≤ X := by
  nlinarith

lemma sparse_scale_gives_exponent_room {J d L W X : ℕ} (hW : 4 ≤ W)
    (he : 4 * (J + 1 + d + L) * W ≤ X) : 1 ≤ (J + 1) * X := by
  nlinarith

section Toy

abbrev toyP : ℕ := 7
abbrev toyJ : ℕ := 2
abbrev toyW : ℕ := 80
abbrev toyB : ℕ := 50000

example : 11 * (toyP ^ toyJ + 1) * toyW ≤ toyB := by norm_num [toyP, toyJ, toyW, toyB]
example : 3 * toyB / 5 + 2 * toyW * ∑ a ∈ range (toyJ + 1), toyP ^ a < toyB := by
  norm_num [toyP, toyJ, toyW, toyB, sum_range_succ]

example : (3 * toyB / 5 : ℕ) = 30000 := by norm_num [toyB]
example : (∑ a ∈ range (toyJ + 1), toyP ^ a) = 57 := by
  norm_num [toyP, toyJ, sum_range_succ]
example : 2 * toyW * (∑ a ∈ range (toyJ + 1), toyP ^ a) = 9120 := by
  norm_num [toyP, toyJ, toyW, sum_range_succ]

example : (3 / 5 : ℝ) * 50000 + (4 / 11 : ℝ) * 50000 = 530000 / 11 := by
  norm_num
example : (530000 / 11 : ℝ) < 50000 := by norm_num

end Toy
