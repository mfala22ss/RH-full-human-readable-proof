/-
Section 2 companion: architecture before the machinery.

Scope: elementary algebraic consequences used in the models and scale discussion.
This is not a proof of Hadamard's inequality, CM divisibility, prime counting,
Theorem C, RH or Dirichlet GRH. It does not import the compact project.

Compact source: commit 72fead102f663d5c7a407964a13dc0cf9d977207.
Source comparison: src/New/Data/AdmissibleData.lean:23-30;
src/New/Data/DataExist.lean:20-36,49-58;
src/New/Seesaw/IndexTypes.lean:143-158;
src/New/Heights/OneDeterminant.lean:129-146.
Local checking toolchain: Lean 4.33.1, not the compact Lean 4.35.0 toolchain.
-/

import Mathlib

namespace Section02

open Complex

/-- The scalar cancellation in the paper's covolume model. The theorem does not
prove the underlying Hadamard comparison; that is the explicit input `both`.
Positivity of the dimension is needed to cancel it. -/
theorem covolume_rho_nonpos
    {d h rho : ℝ} (hd : 0 < d)
    (both : d * h ≤ d * (h - rho)) :
    rho ≤ 0 := by
  nlinarith

/-- The squared-inverse identity is valid at zero as well. It is the scalar
algebra behind reciprocal-square-height bookkeeping; it does not by itself prove
`HeightLe` for an automorphic determinant. -/
theorem inverse_square_eq_inverse_squared (a : ℝ) :
    (a ^ 2)⁻¹ = (a⁻¹) ^ 2 := by
  by_cases h : a = 0
  · simp [h]
  · field_simp [h]

/-- If a top class reduces to `1` and its partner reduces to `-1`, then the
Frobenius power itself reduces to `1`. This checks only the stated modular
algebra. It does not prove membership in `Data.tops` or the global Frobenius
mechanism. The oddness used by the analytic construction is not needed for this
cancellation. -/
theorem partner_residue_identity
    {N p e : ℕ} {tau : ZMod N}
    (htop : tau = 1)
    (hpartner : -((p : ZMod N) ^ e * tau) = -1) :
    (p : ZMod N) ^ e = 1 := by
  simpa only [htop, mul_one, neg_inj] using hpartner

/-- The exact natural-exponent identity in `Data.m_pow`:
`m = 2^(e+1)` and `s = (e+1)*22` imply `2^s = m^22`. -/
theorem tower_power_identity
    {e m s : ℕ}
    (hm : m = 2 ^ (e + 1)) (hs : s = (e + 1) * 22) :
    2 ^ s = m ^ 22 := by
  subst m
  subst s
  rw [pow_mul]

/-- A partner monomial can occur at most `min(u,v)` times. Cancelling it leaves
`u - min(u,v)`, which is exactly the positive part of `u-v`. This is the local
combinatorial cap, not the analytic integrality proof. -/
theorem partner_cap_identity (u v : ℝ) : u - min u v = max (u - v) 0 := by
  rcases le_total u v with h | h
  · simp [min_eq_left h, max_eq_right (sub_nonpos.mpr h)]
  · simp [min_eq_right h, max_eq_left (sub_nonneg.mpr h)]

/-- The stated thick-density estimate bounds the top-to-thick ratio.
This is arithmetic from a positive denominator, not an existence theorem for
thick places. The hypothesis `hT` explicitly excludes an empty thick set. -/
theorem top_thick_ratio_le_log
    (tops : ℕ) {thick : ℕ} {logb : ℝ}
    (hlog : 0 < logb) (hT : 0 < (thick : ℝ))
    (hdensity : (tops : ℝ) / logb ≤ (thick : ℝ)) :
    (tops : ℝ) / (thick : ℝ) ≤ logb := by
  apply (div_le_iff₀ hT).2
  have hmul := (div_le_iff₀ hlog).1 hdensity
  nlinarith

#print axioms covolume_rho_nonpos
#print axioms inverse_square_eq_inverse_squared
#print axioms partner_residue_identity
#print axioms partner_cap_identity
#print axioms tower_power_identity
#print axioms top_thick_ratio_le_log

end Section02
