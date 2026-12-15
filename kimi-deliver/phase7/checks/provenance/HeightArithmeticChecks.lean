-- Module-independent arithmetic checks under the installed Lean 4.33.1.
-- This is not a replay of the pinned compact Lean 4.35.0 development.
import Mathlib

-- These are the two arithmetic facts supplied by `le_self_add` and
-- `Nat.le_add_left` at Heights.lean:74,77, with M = N + (B + 1).
example (N B : ℕ) : N ≤ N + (B + 1) := le_self_add
example (N B : ℕ) : B < N + (B + 1) := Nat.le_add_left ..

-- This isolates the logarithm and positive-degree step in the local lemma at
-- Heights.lean:69-73 from a positive product bound.
example {n : ℕ} {A c : ℝ} (hn : 0 < n) (hA : 0 < A)
    (h : A ≤ (Real.exp c) ^ n) : Real.log A / (n : ℝ) ≤ c := by
  have hlog := Real.log_le_log hA h
  rw [Real.log_pow, Real.log_exp] at hlog
  apply (div_le_iff₀ (by exact_mod_cast hn)).2
  simpa [mul_comm] using hlog
