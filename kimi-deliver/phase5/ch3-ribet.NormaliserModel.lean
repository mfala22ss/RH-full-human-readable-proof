import Mathlib

noncomputable section
open scoped BigOperators
open IsDiscreteValuationRing

variable {O G : Type*} [CommRing O] [Group G]

noncomputable def testNormaliser (γ a : G) (y p : O) (θ : G →₀ ℕ) : G →₀ O :=
  .single (γ * a) 1 - .single a y + p • θ.linearCombination ℕ (.single · 1)

variable (z : G → G →₀ O) (Ψ : (G →₀ O) →ₗ[O] O)
variable (ξ : G →* O) (m y C p₀ w : O) (n : G →₀ ℕ) (γ a g : G)
variable (L : ∀ g, Ψ (z g) = (ξ g - 1) * m)
variable (hγ : ξ γ = 1) (W : (ξ a - 1) * w = C)

example : True := by
  let ω := Finsupp.linearCombination O z (testNormaliser γ a y (p₀ * C) n)
  have K : Ψ ω = _ := congr($(show Ψ ∘ₗ Finsupp.linearCombination O z =
      (Finsupp.linearCombination O (ξ · - 1)).smulRight m by
        ext
        simpa using L _) _)
  simp [testNormaliser, *] at K
  set r := Finsupp.linearCombination O (M := O) _ _
  trace_state
  trivial


variable [IsDomain O] [IsDiscreteValuationRing O]
variable (Hzero : Ψ ((ξ g - 1) • (Finsupp.linearCombination O z (testNormaliser γ a y (p₀ * C) n))) = 0)

example : True := by
  let ω := Finsupp.linearCombination O z (testNormaliser γ a y (p₀ * C) n)
  have K : Ψ ω = _ := congr($(show Ψ ∘ₗ Finsupp.linearCombination O z =
      (Finsupp.linearCombination O (ξ · - 1)).smulRight m by
        ext
        simpa using L _) _)
  have hzero : Ψ ((ξ g - 1) • ω) = 0 := Hzero
  simp [testNormaliser, *] at K
  set r := Finsupp.linearCombination O (M := O) _ _
  rw [← W] at K
  have result : (y - 1 - p₀ * (w * r)) * ((ξ a - 1) * (ξ g - 1) * m) = 0 := by
    calc
      (y - 1 - p₀ * (w * r)) * ((ξ a - 1) * (ξ g - 1) * m) = -((ξ g - 1) * Ψ ω) := by
        rw [K]
        ring
      _ = 0 := by
        simpa using (neg_eq_zero.mpr ((Ψ.map_smul (ξ g - 1) ω).symm.trans hzero))
  trivial

variable (hlt : 0 < addVal O p₀) (w r : O)

example : p₀ * (w * r) ∈ nonunits O := by
  simp [← addVal_eq_zero_iff, hlt.ne_zero]
