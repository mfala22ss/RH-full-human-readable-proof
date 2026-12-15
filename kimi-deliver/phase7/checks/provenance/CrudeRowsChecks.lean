import Mathlib

open Real

/-- Module-independent scalar model of the delta-form rescaling in Data.crude_rows. -/
lemma crude_delta_scalar_model {W c0 cv t beta P N eta adot : ℂ}
    (_hW : W ≠ 0) (hc0 : c0 ≠ 0) (hcv : cv ≠ 0)
    (ht : t * beta = beta / beta)
    (hp : adot = W * beta * P / cv) :
    (cv / c0) * (t * c0 * eta * N / W) * adot =
      eta * (beta / beta * (N * P)) := by
  rw [hp]
  calc
    (cv / c0) * (t * c0 * eta * N / W) * (W * beta * P / cv) =
        eta * N * (t * beta) * P := by field_simp
    _ = eta * (beta / beta * (N * P)) := by rw [ht]; ring

/-- The exact division and square-root cancellation used at the end of Data.crude_rows. -/
lemma crude_sqrt_cancellation {W K : ℝ} (_hW : 0 ≤ W) (hK : 0 ≤ K)
    (h : W ≤ K * √W) : W ≤ K ^ 2 := by
  have e : W / √W ≤ K := div_le_of_le_mul₀ (Real.sqrt_nonneg W) hK h
  rw [Real.div_sqrt] at e
  exact (Real.sqrt_le_iff.1 e).2

/-- Logarithmic exponent normalization after squaring the final crude-row bound. -/
lemma crude_log_exponent_identity (L u v : ℝ) :
    2 * (3 * L * Real.log L + v + u + u / 2) =
      6 * L * Real.log L + 2 * v + 3 * u := by ring

/-- A nondegenerate real toy calculation for the hook, denominator and period factors. -/
lemma crude_numeric_toy :
    let K : ℝ := 64 * Real.exp 6
    (K ^ 2 ≤ K * √(K ^ 2)) ∧ Real.log (K ^ 2) ≤ 24 := by
  let K : ℝ := 64 * Real.exp 6
  have hK : 0 < K := by dsimp [K]; positivity
  have hK0 : 0 ≤ K := hK.le
  have hsqrt : √(K ^ 2) = K := Real.sqrt_sq hK0
  have h64 : Real.log (64 : ℝ) = 6 * Real.log 2 := by
    rw [show (64 : ℝ) = 2 ^ 6 by norm_num, Real.log_pow]
    norm_num
  have hlog : Real.log (K ^ 2) = 12 * Real.log 2 + 12 := by
    calc
      Real.log (K ^ 2) = Real.log ((64 : ℝ) ^ 2 * (Real.exp 6) ^ 2) := by
        congr 1
        dsimp [K]
        ring
      _ = Real.log ((64 : ℝ) ^ 2) + Real.log ((Real.exp 6) ^ 2) :=
        Real.log_mul (by positivity) (by positivity)
      _ = 12 * Real.log 2 + 12 := by
        rw [Real.log_pow, Real.log_pow, h64]
        simp only [Real.log_exp]
        norm_num
        ring
  have hlog2 : Real.log 2 ≤ 1 := by
    have h := Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 2)
    norm_num at h ⊢
    exact h
  change (K ^ 2 ≤ K * √(K ^ 2)) ∧ Real.log (K ^ 2) ≤ 24
  constructor
  · rw [hsqrt, pow_two]
  · rw [hlog]
    linarith [hlog2]
