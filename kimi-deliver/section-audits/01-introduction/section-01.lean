/-
Section 1 companion: introduction and the covolume comparison.

Scope: module-independent elementary consequences of the hypotheses stated below.
This is not a proof of RH, Dirichlet GRH, Theorems A, B or C, or the functional
 equation. It does not import the compact project.

Compact source: commit 72fead102f663d5c7a407964a13dc0cf9d977207.
Source comparison: src/New/Main.lean:121-146, 194-204;
src/New/Data/AdmissibleData.lean:23-30.
Local checking toolchain: Lean 4.33.1, not the compact Lean 4.35.0 toolchain.
-/

import Mathlib

namespace Section01

open Complex

/-- The abstract cancellation after Theorems A, B and C, residual scale bounds
and an index bound have been supplied. The variable `n` and all arithmetic data
are real numbers here; nothing is inferred about the underlying automorphic
objects. No determinant nonvanishing is hidden in this statement. Positive scales
match `D.logX.exp`, `D.logB.exp` and positive row dimension in the source. -/
theorem covolume_cancellation
    (d n H m R L b B x delta : ℝ)
    (hd : 0 < d) (hb : 0 < b) (hx : 0 < x)
    (hdn : 0 ≤ d - n)
    (hn : d - n ≤ 4 / b ^ 2 * d)
    (hback : -(H - m * R + L) ≤ b ^ 2 * x ^ 99)
    (hdelta : delta ≤ 5 * d * Real.log (1 + b ^ 2) * B)
    (hlower : d * (H - 3 * L) ≤ n * (H - m * R + L) + 2 * delta) :
    m * R ≤ 4 * L + 4 * x ^ 99 + 10 * Real.log (1 + b ^ 2) * B := by
  have hmissing :
      (d - n) * (-(H - m * R + L)) ≤ 4 * d * x ^ 99 := by
    calc
      (d - n) * (-(H - m * R + L)) ≤ (d - n) * (b ^ 2 * x ^ 99) :=
        mul_le_mul_of_nonneg_left hback hdn
      _ ≤ (4 / b ^ 2 * d) * (b ^ 2 * x ^ 99) := by
        exact mul_le_mul_of_nonneg_right hn (by positivity)
      _ = 4 * d * x ^ 99 := by
        field_simp
  have hdelta2 : 2 * delta ≤ 10 * d * Real.log (1 + b ^ 2) * B := by
    calc
      2 * delta ≤ 2 * (5 * d * Real.log (1 + b ^ 2) * B) := by
        exact mul_le_mul_of_nonneg_left hdelta (by norm_num)
      _ = 10 * d * Real.log (1 + b ^ 2) * B := by ring
  have hbetween : d * (H - 3 * L) ≤
      d * (H - m * R + L) + 4 * d * x ^ 99 +
        10 * d * Real.log (1 + b ^ 2) * B := by
    calc
      d * (H - 3 * L) ≤ n * (H - m * R + L) + 2 * delta := hlower
      _ = d * (H - m * R + L) + (d - n) * (-(H - m * R + L)) + 2 * delta := by
        ring
      _ ≤ d * (H - m * R + L) + 4 * d * x ^ 99 +
          10 * d * Real.log (1 + b ^ 2) * B := by
        nlinarith
  have hmul : d * (m * R) ≤
      d * (4 * L + 4 * x ^ 99 + 10 * Real.log (1 + b ^ 2) * B) := by
    linarith
  exact le_of_mul_le_mul_left hmul hd

/-- Pure logical reflection: if the functional equation transports a zero from
`rho` to `1-rho`, and the right half-plane is zero-free, no third real part is
possible. The analytic functional equation itself is an explicit premise,
not proved by this elementary theorem. -/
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

/-- The exact epsilon used in the paper's numerical half-plane example. -/
noncomputable def epsilonAtFourFifths : ℝ := ((4 / 5 : ℝ) ⊓ 1 - 1 / 2) / 51

theorem epsilonAtFourFifths_bounds : 0 < epsilonAtFourFifths ∧
    epsilonAtFourFifths < 1 / 100 ∧
    8 * epsilonAtFourFifths + 1 / 2 < 4 / 5 := by
  norm_num [epsilonAtFourFifths]

#print axioms covolume_cancellation
#print axioms critical_line_of_reflection
#print axioms epsilonAtFourFifths_bounds

end Section01
