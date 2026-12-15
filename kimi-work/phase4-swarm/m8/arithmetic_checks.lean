import Mathlib

open Real

/-- The two constants hidden in `DataExist.lean:87-89,105-108`. -/
lemma tower_factor_le (A s y : ℝ) (hA : A ≤ 243 * (s + 1))
    (hs : s ≤ 32 * y) (hy : 1 ≤ y) : A ≤ 8019 * y := by
  nlinarith

lemma modulus_exponent_le (s y : ℝ) (hs : s ≤ 32 * y) (hy : 2 ≤ y) :
    2 * (s + 6) ≤ 99 * y := by
  nlinarith

lemma level_factor_le (N₀ A y : ℝ) (hN₀ : 0 ≤ N₀)
    (hA : A ≤ 8019 * y) (hy : 1 ≤ y) :
    N₀ * A + 2 ≤ (8019 * N₀ + 2) * y := by
  nlinarith

lemma behrend_base_le (s y : ℝ) (hs : s ≤ 32 * y) : 324 * s ≤ 10368 * y := by
  nlinarith

/-- This is the expanded algebraic content of `DataExist.lean:105-108`.
`H = 2^k` and `Z = 2^s`; the hypotheses are precisely the power-near bounds,
the Behrend cardinality bound, and the two scale comparisons used by the source. -/
lemma density_chain {n k : ℕ} (A Z W card : ℝ)
    (hn : 0 < n) (hA : 0 ≤ A) (hW : 1 ≤ W)
    (hk : Z ≤ W * (2 : ℝ) ^ n * ((2 : ℝ) ^ k) ^ n)
    (ht : ((2 : ℝ) ^ k) ^ n / (n * ((2 : ℝ) ^ k) ^ 2) ≤ card)
    (hcount : A * n * (2 : ℝ) ^ n ≤ W)
    (hH : ((2 : ℝ) ^ k) ^ 2 ≤ W ^ 2) :
    A * Z ≤ card * W ^ 6 := by
  have hnR : (0 : ℝ) < n := by exact_mod_cast hn
  have hHpos : (0 : ℝ) < (2 : ℝ) ^ k := by positivity
  have hcard : 0 ≤ card :=
    (div_nonneg (by positivity) (by positivity)).trans ht
  have hW4 : W ^ 4 ≤ W ^ 6 := by
    have h := pow_le_pow_right₀ hW (show 4 ≤ 6 by norm_num)
    exact h
  calc
    A * Z ≤ A * (W * (2 : ℝ) ^ n * ((2 : ℝ) ^ k) ^ n) := by gcongr
    _ = (((2 : ℝ) ^ k) ^ n / (n * ((2 : ℝ) ^ k) ^ 2)) *
        (A * n * (2 : ℝ) ^ n * W * ((2 : ℝ) ^ k) ^ 2) := by
      field
    _ ≤ card * (W * W * W ^ 2) := by gcongr
    _ = card * W ^ 4 := by ring
    _ ≤ card * W ^ 6 := by gcongr

/-- The exact logarithmic normalizations of the three stored scales. -/
lemma scale_log_identities (a y : ℝ) :
    let W := exp (a * y)
    log (W ^ 6) = 6 * log W ∧ log W = a * y := by
  dsimp
  simp [log_pow]
