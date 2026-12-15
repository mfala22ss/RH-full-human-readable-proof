import Mathlib

open Real Filter Set

example (a N0 d c C1 : ℝ) (hK n : ℕ) (ha : 0 < a) : ∀ᶠ X : ℝ in atTop, False := by
  have E (k : ℕ) := tendsto_exp_mul_div_rpow_atTop k a ha
  have ev (k : ℕ) (C : ℝ) := E k (mem_atTop C)
  rw [← map_exp_atTop, eventually_map]
  filter_upwards [ev 2 1e12, ev (n + 1) C1, mem_atTop 1,
    ev 0 (2 * hK + 1e6), Ioi_mem_atTop 0, mem_atTop 2,
    ev 0 (1e12 * c).exp, ev 1 (8019 * 2 ^ n * n)] with x h3 hL lx h5 x0 hx2 hf hC
  simp_all [↓rpow_natCast, le_div_iff₀, div_lt_iff₀, ← exp_mul, mul_comm x]
  trace_state
  sorry

