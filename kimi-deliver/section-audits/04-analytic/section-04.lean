/-
Section 4 companion: analytic reduction.

Only the explicit algebraic and analytic consequences stated here are proved.
There is no import of the compact project and no proof of RH or GRH.
Compact reference: commit 72fead102f663d5c7a407964a13dc0cf9d977207.
Local toolchain: Lean 4.33.1.
-/
import Mathlib

namespace Section04

open Complex Topology Filter Real

/-- The strict arithmetic step in the polar-window argument. It does not
establish any Laplace or moment estimate. Those estimates are hypotheses of the
full existence theorem. -/
theorem window_contradiction_of_three_thirds
    {A B C D : ℝ} (hstrict : D < A + B + C)
    (hA : A ≤ D / 3) (hB : B ≤ D / 3) (hC : C ≤ D / 3) :
    False := by
  linarith

/-- The scalar envelope used for the moment error. It uses the elementary
estimate `t + 1 ≤ Real.exp t`; it is not a numerical approximation. -/
theorem moment_scalar_envelope {t X : ℝ}
    (ht : 0 ≤ t) (_hX_nonneg : 0 ≤ X) (hX_le : X ≤ Real.exp t) :
    t + t * X + 1 ≤ Real.exp (2 * t) := by
  calc
    t + t * X + 1 = (t + 1) + t * X := by ring
    _ ≤ Real.exp t + t * Real.exp t := by
      have ht_exp : t + 1 ≤ Real.exp t := Real.add_one_le_exp t
      have hmul : t * X ≤ t * Real.exp t := by
        exact mul_le_mul_of_nonneg_left hX_le ht
      nlinarith
    _ = (t + 1) * Real.exp t := by ring
    _ ≤ Real.exp t * Real.exp t := by
      exact mul_le_mul_of_nonneg_right (Real.add_one_le_exp t) (Real.exp_pos t).le
    _ = Real.exp (2 * t) := by rw [← Real.exp_add]; ring_nf

/-- The subtraction of the two transformed sums with identical D.
The convergence and character identities used to obtain D are outside its scope. -/
theorem polar_difference_identity
    (D s : ℂ) (hs : s ≠ 0) (hs1 : s - 1 ≠ 0) :
    D / (s - 1) - D / s = D / (s * (s - 1)) := by
  field_simp [hs, hs1]
  ring

/-- A local reality fact used as a component of the exceptional-point argument.
Merely checking the real part of G would not suffice for the source's complex
analytic extension argument, which lies outside this theorem. -/
theorem imag_at_one_of_continuity
    (G : ℂ → ℂ) (hG : ContinuousAt G 1)
    (hreal : ∀ x : ℝ, (G (x : ℂ)).im = 0) :
    (G 1).im = 0 := by
  have hc : Tendsto (fun x : ℝ => (G (x : ℂ)).im) (𝓝 1) (𝓝 (G 1).im) := by
    have hx : Tendsto (fun x : ℝ => (x : ℂ)) (𝓝 1) (𝓝 (1 : ℂ)) :=
      Complex.continuous_ofReal.tendsto (1 : ℝ)
    simpa only [Function.comp_def] using
      (Complex.continuous_im.tendsto (G 1)).comp (hG.tendsto.comp hx)
  rw [funext hreal] at hc
  exact tendsto_nhds_unique hc tendsto_const_nhds

/-- The logical reflection implication, stated separately from the analytic
functional equation and its gamma-factor hypotheses. -/
theorem critical_line_of_reflection
    (ZeroAt : ℂ → Prop) (rho : ℂ)
    (zero : ZeroAt rho) (reflected : ZeroAt (1 - rho))
    (right_free : ∀ w : ℂ, 1 / 2 < w.re → ¬ZeroAt w) :
    rho.re = 1 / 2 := by
  rcases lt_trichotomy rho.re (1 / 2) with h | h | h
  · have right : 1 / 2 < (1 - rho).re := by
      simp only [sub_re, one_re]
      linarith
    exact (right_free (1 - rho) right reflected).elim
  · exact h
  · exact (right_free rho h zero).elim

#print axioms window_contradiction_of_three_thirds
#print axioms moment_scalar_envelope
#print axioms polar_difference_identity
#print axioms imag_at_one_of_continuity
#print axioms critical_line_of_reflection

end Section04
