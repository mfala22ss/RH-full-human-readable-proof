/-
Section 12 companion: finite parameter arithmetic and final statement wrappers.
The predicates and the ordinary-to-regularized function check reproduce their source interfaces.
No compact module is imported. Local toolchain: Lean 4.33.1.
Reference commit: 72fead102f663d5c7a407964a13dc0cf9d977207.
-/
import Mathlib

noncomputable section

namespace Section12

/-- The full zeta-zero conclusion in `Statements.lean`; no critical-strip premise is present. -/
def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2

/-- Half-plane nonvanishing with the principal-pole disjunction retained. -/
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0

/-- Critical-strip zeros of arbitrary Dirichlet L-functions. -/
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

/-- The primitive-character formulation used by the final wrapper. -/
def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

/-- The epsilon and cutoff inequalities used by `New.grh`. -/
theorem epsilon_bounds {r : ℝ} (hr : 1 / 2 < r) :
    let ε := ((r ⊓ 1) - 2⁻¹) / 51
    0 < ε / 6 ∧ ε < 1 / 100 ∧ 1 / 2 < 8 * ε + 2⁻¹ ∧ 8 * ε + 2⁻¹ < r := by
  dsimp only
  have hlow : 1 / 2 < r ⊓ 1 := lt_min hr (by norm_num)
  have hur : r ⊓ 1 ≤ r := min_le_left _ _
  have hu1 : r ⊓ 1 ≤ 1 := min_le_right _ _
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

/-- Exact fractions at real part four fifths. -/
theorem rho_epsilon_example :
    let ε := ((4 / 5 : ℝ) ⊓ 1 - 2⁻¹) / 51
    ε = 1 / 170 ∧ 8 * ε + 2⁻¹ = 93 / 170 ∧ (93 / 170 : ℝ) < 4 / 5 := by
  norm_num [min_eq_left (by norm_num : (4 / 5 : ℝ) ≤ 1)]

/-- The self-inverse class is an actual square-one residue. -/
theorem class_self_mul (q : ℕ) :
    (9240 * q - 1 : ZMod (18480 * q)) * (9240 * q - 1) = 1 := by
  have h : (18480 : ZMod (18480 * q)) * (q : ZMod (18480 * q)) = 0 := by
    simpa only [Nat.cast_mul, Nat.cast_ofNat] using ZMod.natCast_self (18480 * q)
  linear_combination (4620 * (q : ZMod (18480 * q)) - 1) * h

/-- Square one supplies the inverse, rather than terminology supplying unit modulus. -/
theorem class_is_unit (q : ℕ) : IsUnit (9240 * q - 1 : ZMod (18480 * q)) :=
  .of_mul_eq_one _ (class_self_mul q)

/-- Congruence modulo the enlarged level yields the residue modulo eight. -/
theorem parameter_mod_eight {q d : ℕ} (hq : 0 < q)
    (h : (d : ZMod (18480 * q)) = 9240 * q - 1) : d % 8 = 7 := by
  have hq' : 1 ≤ 9240 * q := by nlinarith
  have hc : (d : ZMod (18480 * q)) = (9240 * q - 1 : ℕ) := by
    rw [h, Nat.cast_sub hq', Nat.cast_mul]
    norm_num
  have hm : d ≡ 9240 * q - 1 [MOD 18480 * q] := by
    exact (ZMod.natCast_eq_natCast_iff _ _ _).mp hc
  have hdiv : 8 ∣ 18480 * q := by exact dvd_mul_of_dvd_left (by norm_num) q
  have h8 := hm.of_dvd hdiv
  unfold Nat.ModEq at h8
  omega

/-- Every arithmetic field of the parameter record, with primality as a separate premise. -/
theorem parameter_congruences {q d : ℕ} (hq : 0 < q) (_hd : d.Prime)
    (h : (d : ZMod (18480 * q)) = 9240 * q - 1) :
    d % 8 = 7 ∧ (18480 * q) ∣ 2 * (d + 1) ∧ ¬(18480 * q) ∣ d + 1 ∧
      Nat.Coprime (18480 * q) d := by
  have hmod8 : d % 8 = 7 := parameter_mod_eight hq h
  have hadd : ((d + 1 : ℕ) : ZMod (18480 * q)) = (9240 * q : ℕ) := by
    push_cast
    linear_combination h
  have hN : (18480 : ZMod (18480 * q)) * (q : ZMod (18480 * q)) = 0 := by
    simpa only [Nat.cast_mul, Nat.cast_ofNat] using ZMod.natCast_self (18480 * q)
  have htwo : (18480 * q) ∣ 2 * (d + 1) := by
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    simp only [Nat.cast_mul, Nat.cast_ofNat, Nat.cast_add, Nat.cast_one] at hadd ⊢
    linear_combination 2 * hadd + hN
  have hnot : ¬(18480 * q) ∣ d + 1 := by
    intro hdvd
    have hz : ((d + 1 : ℕ) : ZMod (18480 * q)) = 0 :=
      (ZMod.natCast_eq_zero_iff _ _).mpr hdvd
    rw [hadd] at hz
    have hsmall : (18480 * q) ∣ 9240 * q := (ZMod.natCast_eq_zero_iff _ _).mp hz
    have hpos : 0 < 9240 * q := by nlinarith
    have hle := Nat.le_of_dvd hpos hsmall
    nlinarith
  have hcop : d.Coprime (18480 * q) := by
    apply (ZMod.isUnit_iff_coprime _ _).mp
    rw [h]
    exact class_is_unit q
  exact ⟨hmod8, htwo, hnot, hcop.symm⟩

/-- The compact `entireL` branch structure, independently written from its defining clauses. -/
noncomputable def entireLModel {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) : ℂ → ℂ :=
  if χ = 1 then DirichletCharacter.LFunctionTrivChar₁ N else DirichletCharacter.LFunction χ

/-- Ordinary zeros at permitted points survive the principal and nonprincipal branches. -/
theorem ordinary_zero_to_entire_model {N : ℕ} [NeZero N]
    (χ : DirichletCharacter ℂ N) (s : ℂ) (pole : χ ≠ 1 ∨ s ≠ 1)
    (zero : DirichletCharacter.LFunction χ s = 0) : entireLModel χ s = 0 := by
  by_cases hχ : χ = 1
  · have hs : s ≠ 1 := pole.resolve_left (not_not_intro hχ)
    subst χ
    simp [entireLModel, DirichletCharacter.LFunctionTrivChar₁,
      Function.update_of_ne hs, zero]
  · simp [entireLModel, hχ, zero]

/-- The finite change-of-level product preserves a zero in the forward direction. -/
theorem changeLevel_zero {q N : ℕ} [NeZero q] [NeZero N] (hN : q ∣ N)
    (χ : DirichletCharacter ℂ q) (s : ℂ) (pole : χ ≠ 1 ∨ s ≠ 1)
    (zero : DirichletCharacter.LFunction χ s = 0) :
    DirichletCharacter.LFunction (χ.changeLevel hN) s = 0 := by
  rw [DirichletCharacter.LFunction_changeLevel hN χ pole, zero, zero_mul]

/-- The two full zeta statements have the same quantifiers and exclusions. -/
theorem zeta_statement_of_mathlib : RiemannHypothesis → RiemannZetaZerosOnLine := by
  intro h s zero trivial_zero pole
  exact h s zero trivial_zero pole

/-- The strip consequence follows by excluding the pole and negative even zeros by real part. -/
theorem critical_strip_of_zeta (h : RiemannZetaZerosOnLine) (s : ℂ)
    (hs0 : 0 < s.re) (hs1 : s.re < 1) (zero : riemannZeta s = 0) : s.re = 1 / 2 := by
  apply h s zero
  · rintro ⟨n, rfl⟩
    have hn : (0 : ℝ) ≤ (n : ℝ) := by positivity
    norm_num [Complex.mul_re, Complex.add_re] at hs0
    linarith
  · intro hs
    subst s
    norm_num at hs1

/-- Primitive characters are specialized from the all-character conclusion, without generating a
primitive representative of an arbitrary character. -/
theorem primitive_of_general (h : DirichletLZerosOnLine) : PrimitiveDirichletLZerosOnLine :=
  fun N _ χ _ ↦ h N χ

#print axioms RiemannZetaZerosOnLine
#print axioms DirichletLNonvanishingRightOfHalf
#print axioms DirichletLZerosOnLine
#print axioms PrimitiveDirichletLZerosOnLine
#print axioms epsilon_bounds
#print axioms rho_epsilon_example
#print axioms class_self_mul
#print axioms class_is_unit
#print axioms parameter_mod_eight
#print axioms parameter_congruences
#print axioms entireLModel
#print axioms ordinary_zero_to_entire_model
#print axioms changeLevel_zero
#print axioms zeta_statement_of_mathlib
#print axioms critical_strip_of_zeta
#print axioms primitive_of_general

end Section12
