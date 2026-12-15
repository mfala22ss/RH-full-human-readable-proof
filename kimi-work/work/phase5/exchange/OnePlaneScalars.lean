import Mathlib

open Complex Matrix MeasureTheory

/-- Adding one hyperbolic plane to each side increases the exchange index by one. -/
lemma index_add_one (N R : ℕ) :
    ((R + 2 : ℕ) : ℤ) - ((N + 2 : ℕ) : ℤ) / 2 =
      (R : ℤ) - (N : ℤ) / 2 + 1 := by
  omega

/-- Rank/signature arithmetic at an intermediate one-plane layer. -/
lemma intermediate_rank {N k q : ℕ} (h : N = 2 * (k + q)) :
    N + 2 = 2 * (k + (q + 1)) := by
  omega

/-- The phase from the cone and the conjugate determinant power combine to a modulus.
This is the per-place algebraic identity used in `DeterminantVectors.lean:120-129`. -/
lemma cone_phase (lam : ℂ) (n : ℕ) :
    (lam / (‖lam‖ : ℂ)) ^ (2 * n) * star (lam ^ (2 * n)) =
      ((‖lam‖ ^ (2 * n) : ℝ) : ℂ) := by
  by_cases hlam : lam = 0
  · subst lam
    cases n <;> simp
  · have hnorm : (‖lam‖ : ℂ) ≠ 0 := by exact_mod_cast (norm_ne_zero_iff.mpr hlam)
    have base : lam / (‖lam‖ : ℂ) * star lam = (‖lam‖ : ℂ) := by
      rw [div_mul_eq_mul_div, div_eq_iff hnorm, Complex.star_def, Complex.mul_conj]
      norm_cast
      rw [mul_comm, Complex.normSq_eq_norm_sq]
      ring
    rw [star_pow, ← mul_pow, base]
    norm_cast

set_option maxHeartbeats 800000 in
/-- Abstract form of the scalar calculation at `EqualRankValue.lean:58-60`. -/
lemma descended_scalar_normalization
    (D C P Q ell : ℝ) (c gamma omega a : ℂ)
    (hgamma : gamma ≠ 0) (homega : omega ≠ 0) (ha : ‖a‖ = 1)
    (hconstant : ‖gamma‖ ^ 2 * P = C * Q)
    (htop : D * ‖c‖ ^ 2 = Q * ell) :
    (D * C / ‖omega‖ ^ 2) * ‖c * omega * a / gamma‖ ^ 2 = P * ell := by
  have hg : ‖gamma‖ ≠ 0 := norm_ne_zero_iff.mpr hgamma
  have ho : ‖omega‖ ≠ 0 := norm_ne_zero_iff.mpr homega
  simp only [norm_div, norm_mul, ha, mul_one]
  calc
    D * C / ‖omega‖ ^ 2 * (‖c‖ * ‖omega‖ / ‖gamma‖) ^ 2 =
        C * (D * ‖c‖ ^ 2) / ‖gamma‖ ^ 2 := by
      field_simp
    _ = C * (Q * ell) / ‖gamma‖ ^ 2 := by rw [htop]
    _ = (C * Q) * ell / ‖gamma‖ ^ 2 := by ring
    _ = (‖gamma‖ ^ 2 * P) * ell / ‖gamma‖ ^ 2 := by rw [← hconstant]
    _ = P * ell := by field_simp

/-- The constant packaged by the one-plane constant-term lemma is strictly positive. -/
lemma constant_pos {C P Q : ℝ} {gamma : ℂ}
    (hgamma : gamma ≠ 0) (hP : 0 < P) (hQ : 0 < Q)
    (h : ‖gamma‖ ^ 2 * P = C * Q) : 0 < C := by
  have hg : 0 < ‖gamma‖ ^ 2 := sq_pos_of_pos (norm_pos_iff.mpr hgamma)
  have hpos : 0 < C * Q := h ▸ mul_pos hg hP
  exact (mul_pos_iff_of_pos_right hQ).mp hpos

/-- Descent preserves nonvanishing if it was present; it does not create it from nothing. -/
lemma descended_coefficient_nonzero {c gamma omega a : ℂ}
    (hc : c ≠ 0) (hgamma : gamma ≠ 0) (homega : omega ≠ 0) (ha : a ≠ 0) :
    c * omega * a / gamma ≠ 0 := by
  exact div_ne_zero (mul_ne_zero (mul_ne_zero hc homega) ha) hgamma

/-- Abstract form of the final cone-integral normalization, without reproving Bochner
integrability: a nonzero positive integral cancels against its inverse. -/
lemma cone_inverse {I : ℝ} {V : Type*} [AddCommGroup V] [Module ℝ V]
    (hI : I ≠ 0) (v : V) : I • (I⁻¹ • v) = v := by
  rw [smul_smul, mul_inv_cancel₀ hI, one_smul]

example {α β γ : Type*} {f : α → β} {g : β → γ} {s : Set α} {t : Set β} {u : Set γ}
    (hf : s.SurjOn f t) (hg : t.SurjOn g u) : s.SurjOn (g ∘ f) u :=
  hg.comp hf
