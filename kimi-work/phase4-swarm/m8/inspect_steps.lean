import Mathlib

open Real Filter Set

example (a N0 d c C1 : ℝ) (hK : ℕ) (ha : 0 < a) (ha1 : a < 1/600) : ∀ᶠ X : ℝ in atTop, False := by
  have ⟨n, h⟩ := exists_nat_gt (99 * N0 * d / a ⊔ 6)
  have E (k : ℕ) := tendsto_exp_mul_div_rpow_atTop k a ha
  have ev (k : ℕ) (C : ℝ) := E k (mem_atTop C)
  rw [← map_exp_atTop, eventually_map]
  filter_upwards [ev 2 1e12, ev (n + 1) C1, mem_atTop 1,
    ev 0 (2 * hK + 1e6), Ioi_mem_atTop 0, mem_atTop 2,
    ev 0 (1e12 * c).exp, ev 1 (8019 * 2 ^ n * n)] with x h3 hL lx h5 x0 hx2 hf hC
  simp_all [↓rpow_natCast, le_div_iff₀, div_lt_iff₀, ← exp_mul, mul_comm x]
  have N (x y : ℝ) (e : 1 ≤ x := by simp; bound) (h : 1 < y := by simp) := exists_nat_pow_near e h
  obtain ⟨⟨h, n0⟩, ⟨o, m1, m2⟩, e, r1, r2⟩ := h, N (x / 2).exp 2, N (5 * x).exp 3
  let s := (o + 1) * 22
  have s8 : s ≤ 32 * x := by simp [s, pow_le_iff_le_log, exp_pos] at *; nlinarith [log_two_gt_d9]
  have W0 := exp_pos (a * x)
  have ⟨k, k1, k2⟩ := N (2 ^ s / exp (a*x)) (2 ^ n) ((one_le_div W0).2 (by
    grw [pow_mul, ← le_self_pow₀, ← m2, ha1] <;> bound)) (mod_cast by grind)
  set W := exp (a*x)
  have Y (i j : ℕ) (hij : i ≤ j := by lia) : W ^ i ≤ W ^ j := by bound
  have s6 := @pow_le_of_le_log ((N0*d) ^ ((s + 6) * 2)) W n W0 (by
    grw [log_pow, log_exp, ← mul_assoc, ← h, log_le_self] <;> simp [field]; grind)
  have s5 : 2 ^ s ≤ W ^ n := s6.trans' (mod_cast by gcongr <;> nlinarith only [show 64 < d by sorry, show 0 < N0 by sorry])
  simp [pow_mul, field] at k2
  trace_state
  sorry
