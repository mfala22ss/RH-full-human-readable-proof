import Mathlib

open scoped BigOperators

lemma power_le_sq_of_le {x : ℝ} (hx : 0 < x) (hx1 : x ≤ 1) {n : ℕ} (hn : 2 ≤ n) :
    x ^ n ≤ x ^ 2 := by
  exact pow_le_pow_of_le_one hx.le hx1 hn

/-- The exact one-variable comparison obtained after the sieve tail is written using y. -/
lemma small_exponent_bound {x : ℝ} (hx : 0 < x) (hx1e3 : x ≤ 1 / 1000) :
    (1 + x ^ 6) ^ 2 * (1 + x ^ 9) ^ 2 + x ^ 10 * (1 + x ^ 6) * (1 + x ^ 9) ≤
      1 + x ^ 4 := by
  have hx1 : x ≤ 1 := by linarith
  have hx2 : x ^ 2 ≤ 1 / 1000000 := by nlinarith
  have h2 := power_le_sq_of_le hx hx1 (n := 2) (by decide)
  have h5 := power_le_sq_of_le hx hx1 (n := 5) (by decide)
  have h6 := power_le_sq_of_le hx hx1 (n := 6) (by decide)
  have h8 := power_le_sq_of_le hx hx1 (n := 8) (by decide)
  have h11 := power_le_sq_of_le hx hx1 (n := 11) (by decide)
  have h12 := power_le_sq_of_le hx hx1 (n := 12) (by decide)
  have h14 := power_le_sq_of_le hx hx1 (n := 14) (by decide)
  have h15 := power_le_sq_of_le hx hx1 (n := 15) (by decide)
  have h17 := power_le_sq_of_le hx hx1 (n := 17) (by decide)
  have h20 := power_le_sq_of_le hx hx1 (n := 20) (by decide)
  have h21 := power_le_sq_of_le hx hx1 (n := 21) (by decide)
  have h26 := power_le_sq_of_le hx hx1 (n := 26) (by decide)
  let B := x ^ 26 + x ^ 21 + 2 * x ^ 20 + 2 * x ^ 17 + x ^ 15 + x ^ 14 + x ^ 12 +
    4 * x ^ 11 + x ^ 8 + x ^ 6 + 2 * x ^ 5 + 2 * x ^ 2
  have hB : B ≤ 19 * x ^ 2 := by
    dsimp [B]
    nlinarith
  have hB1 : 19 * x ^ 2 ≤ 1 := by nlinarith
  calc
    (1 + x ^ 6) ^ 2 * (1 + x ^ 9) ^ 2 + x ^ 10 * (1 + x ^ 6) * (1 + x ^ 9) = 1 + x ^ 4 * B := by
      dsimp [B]
      ring
    _ ≤ 1 + x ^ 4 * (19 * x ^ 2) := by gcongr
    _ ≤ 1 + x ^ 4 * 1 := by gcongr
    _ = 1 + x ^ 4 := by ring

/-- y=b^(-6km) absorbs the non-selected places in b^(-6kf-10). -/
lemma tail_power_bound {x : ℝ} (hx : 0 < x) (hx1 : x ≤ 1) {k f m : ℕ} (hfm : m ≤ f) :
    x ^ (6 * k * f + 10) ≤ x ^ 10 * x ^ (6 * k * m) := by
  have hmul : 6 * k * m ≤ 6 * k * f := by gcongr
  rw [show 6 * k * f + 10 = 6 * k * m + (6 * k * (f - m) + 10) by
    rw [Nat.mul_sub]
    omega, pow_add]
  have htail : x ^ (6 * k * (f - m) + 10) ≤ x ^ 10 := by
    apply pow_le_pow_of_le_one hx.le hx1
    omega
  simpa [mul_comm] using mul_le_mul_of_nonneg_left htail (by positivity)

/-- Abstract form of the numerical sieve comparison after packetConst_mul_mass_le,
P <= (1+b^-9)/besselDegree, and the frame-scale cancellation. -/
lemma numerical_sieve_comparison {x y d ν r deg P pcV : ℝ}
    (hx : 0 < x) (hx1e3 : x ≤ 1 / 1000)
    (hd : 0 ≤ d) (_hν : 0 ≤ ν) (_hr : 0 ≤ r) (hdeg : 0 < deg)
    (_hP : 0 ≤ P) (hPbound : P ≤ (1 + x ^ 9) / deg)
    (hy : 0 ≤ y) (hpcV : 0 ≤ pcV)
    (hpcVbound : pcV ≤ (1 + x ^ 9) * d * deg * ν ^ 2 * r ^ 2)
    (_hkf : 0 ≤ kfTail) (hkfle : kfTail ≤ x ^ 10 * y) :
    (1 + x ^ 6) * pcV * (P * (1 + x ^ 6) * y + deg⁻¹ * kfTail) ≤
      r ^ 2 * (1 + x ^ 4) * y * d * ν ^ 2 := by
  have hx1 : x ≤ 1 := by linarith
  have hx6 : 0 ≤ x ^ 6 := by positivity
  have hx9 : 0 ≤ x ^ 9 := by positivity
  have hdy : 0 ≤ d * y := mul_nonneg hd hy
  have hfactor : 0 ≤ (1 + x ^ 9) * d * deg * ν ^ 2 * r ^ 2 := by positivity
  have hmain : P * (1 + x ^ 6) * y + deg⁻¹ * kfTail ≤
      (1 + x ^ 9) / deg * (1 + x ^ 6) * y + deg⁻¹ * (x ^ 10 * y) := by
    gcongr
  calc
    (1 + x ^ 6) * pcV * (P * (1 + x ^ 6) * y + deg⁻¹ * kfTail)
        ≤ (1 + x ^ 6) * pcV *
          ((1 + x ^ 9) / deg * (1 + x ^ 6) * y + deg⁻¹ * (x ^ 10 * y)) := by
            gcongr
    _ ≤ (1 + x ^ 6) * ((1 + x ^ 9) * d * deg * ν ^ 2 * r ^ 2) *
          ((1 + x ^ 9) / deg * (1 + x ^ 6) * y + deg⁻¹ * (x ^ 10 * y)) := by
            gcongr
    _ = r ^ 2 * ν ^ 2 * d * y *
          ((1 + x ^ 6) ^ 2 * (1 + x ^ 9) ^ 2 + x ^ 10 * (1 + x ^ 6) * (1 + x ^ 9)) := by
            field_simp
    _ ≤ r ^ 2 * ν ^ 2 * d * y * (1 + x ^ 4) := by
            exact mul_le_mul_of_nonneg_left (small_exponent_bound hx hx1e3) (by positivity)
    _ = r ^ 2 * (1 + x ^ 4) * y * d * ν ^ 2 := by ring
