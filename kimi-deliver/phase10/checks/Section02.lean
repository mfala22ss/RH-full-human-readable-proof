import New.Endgame.LongForms

open Module ComplexConjugate Finset Function PolyRep IsAlgClosed LinearMap Matrix NumberField
  AuxPair Real Space LevelPlaces.LevelForm

namespace Phase09Section02


lemma det_bound_of_eigenvalues {L : Type*} [NormedAddCommGroup L] [InnerProductSpace ℂ L]
    [Module.Finite ℂ L] (G : Module.End ℂ L) (σ : ℂ ≃+* ℂ) (β : ℝ)
    (hG : ∀ α ∈ G.charpoly.roots, ‖σ α‖ ≤ Real.exp β) :
    ‖σ G.det‖ ≤ Real.exp (Module.finrank ℂ L * β) := by
  erw [← place_apply σ.toRingHom, End.det_eq_prod_roots_charpoly_of_splits (splits _),
    Real.exp_nat_mul, map_multiset_prod, ← LinearMap.charpoly_natDegree,
    ← card_roots_eq_natDegree]
  exact Multiset.prod_map_le_pow_card (by simp) fun α h ↦ hG α h

variable {T U V : Type*} [NormedAddCommGroup T] [InnerProductSpace ℂ T] [Module.Finite ℂ T]
  [NormedAddCommGroup U] [InnerProductSpace ℂ U] [Module.Finite ℂ U]
  [NormedAddCommGroup V] [InnerProductSpace ℂ V] [Module.Finite ℂ V]

lemma adjoint_injective_of_surjective {A : T →ₗ[ℂ] U} (hA : Function.Surjective A) :
    Function.Injective A.adjoint := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro x hx
  apply ext_inner_left ℂ
  intro y
  obtain ⟨t, rfl⟩ := hA y
  rw [← LinearMap.adjoint_inner_right A t x, hx]
  simp

lemma compressed_det_ne_zero_of_comparison {gl : T →ₗ[ℂ] V} {u : U →ₗ[ℂ] V}
    {A : T →ₗ[ℂ] U} {k γ : ℂ}
    (hA : Function.Surjective A) (hk : k ≠ 0) (hγ : γ ≠ 0)
    (h : u.adjoint ∘ₗ gl = γ • A) :
    (Data.compressedGramOp k u.range gl).det ≠ 0 := by
  have hA' := adjoint_injective_of_surjective hA
  have hc := Data.adjoint_comp_eq_conj_smul h
  have hi : Function.Injective (gl.adjoint ∘ₗ u) := by
    rw [hc]
    intro x y hxy
    apply hA'
    have hxy' : (starRingEnd ℂ γ) • (A.adjoint x - A.adjoint y) = 0 := by
      simpa only [LinearMap.smul_apply, smul_sub, sub_eq_zero] using hxy
    have hz : A.adjoint x - A.adjoint y = 0 :=
      (smul_eq_zero.mp hxy').resolve_left (by simpa using hγ)
    exact sub_eq_zero.mp hz
  have hkbot : (gl.adjoint ∘ₗ u).ker = ⊥ := LinearMap.ker_eq_bot.mpr hi
  have hn : (gl.adjoint ∘ₗ u).normDet ≠ 0 := by
    simp only [ne_eq, LinearMap.normDet_eq_zero_iff_ker_ne_bot, not_not]
    exact hkbot
  have hmul := Data.det_compressedGramOp (u := u) (gl := gl) k
  have hne : ((u.normDet : ℂ) ^ 2 * (Data.compressedGramOp k u.range gl).det) ≠ 0 := by
    rw [hmul]
    exact mul_ne_zero (pow_ne_zero _ hk) (pow_ne_zero _ (by exact_mod_cast hn))
  exact right_ne_zero_of_mul hne



