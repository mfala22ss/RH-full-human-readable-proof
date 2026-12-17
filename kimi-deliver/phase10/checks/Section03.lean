import New.Endgame.LongForms

open Module ComplexConjugate Finset Function PolyRep IsAlgClosed LinearMap Matrix NumberField
  AuxPair Real Space LevelPlaces.LevelForm

namespace Phase09Section03
/-- R13a: the reciprocal relation converts two height bounds into one signed lower bound. -/
theorem nonneg_of_reciprocal_squares {y z : PrimePadicIso → ℂ} {A C : ℝ}
    (hy : HeightLe A y) (hz : HeightLe C z) (h : ∀ ι, (y ι) ^ 2 * z ι = 1) :
    0 ≤ 2 * A + C := by
  have heq : (y ^ 2) * z = 1 := funext h
  have hp := (hy.pow 2).mul hz
  rw [heq] at hp
  have hh := hp.nonneg
  norm_num at hh ⊢
  exact hh

/-- R13b: if z0 and z are pointwise nonzero, the two families used in Theorem C multiply to 1. -/
theorem covolume_reciprocal_squares (z0 z : PrimePadicIso → ℂ)
    (hz0 : ∀ ι, z0 ι ≠ 0) (hz : ∀ ι, z ι ≠ 0) (ι : PrimePadicIso) :
    (z ι / z0 ι) ^ 2 * (z0 ι ^ 2 / z ι ^ 2) = 1 := by
  field_simp [hz0 ι, hz ι]

/-- R13c: exact scalar remainder after reciprocal-height cancellation. -/
theorem theoremC_scalar_remainder {d h L V δ b : ℝ}
    (hh : 0 ≤ 2 * (V + 2 * δ + d * b) + 2 * d * (2 * L - h))
    (hb : d * b ≤ d * L) :
    d * (h - 3 * L) ≤ V + 2 * δ := by
  linarith
end Phase09Section03
