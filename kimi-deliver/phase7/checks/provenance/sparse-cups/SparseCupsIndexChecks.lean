import Mathlib

open Finset

noncomputable section

/-! Module-independent permutation and index checks for the sparse thick-letter report. -/

variable {ι : Type*} (F : Equiv.Perm ι)

@[simp] abbrev sb (i : ι) (a : ℕ) : ι := (F ^ a)⁻¹ i

@[simp] lemma pow_sb (i : ι) {a n : ℕ} (h : n ≤ a) :
    (F ^ n) (sb F i a) = sb F i (a - n) := by
  simp [sb, ← pow_mul_pow_sub F h]

def TF (T : ι → Prop) (J : ℕ) (i : ι) : Prop :=
  ∀ t ≥ 1, t ≤ J → ¬ T ((F ^ t) i)

lemma propagate_thick_free {T : ι → Prop} {J : ℕ}
    (hth : ∀ i, ∀ s ∈ Icc 1 J, ∀ t ∈ Icc 1 J,
      T i → T ((F ^ s) i) → ¬ T ((F ^ (s + t)) i))
    (i : ι) (a : ℕ) (c : ¬ TF F T J (sb F i a)) (t : T (sb F i a)) :
    TF F T J (sb F i (a + J.succ)) := by
  exact fun n _ hn tn ↦ c (by
    simp at t
    simpa [t, pow_add, add_comm (_ - _), pow_sub _ hn.step] using
      (hth _ (J.succ - n) (by simp; omega) · · tn))

lemma earlier_thick_index {T : ι → Prop} {J : ℕ}
    (hth : ∀ i, ∀ s ∈ Icc 1 J, ∀ t ∈ Icc 1 J,
      T i → T ((F ^ s) i) → ¬ T ((F ^ (s + t)) i))
    {i : ι} {l a : ℕ} (hl : TF F T J (sb F i l))
    (hmin : ∀ a ∈ Set.Ioo 0 l, ¬ TF F T J (sb F i a))
    (ha : a < l) (ta : T (sb F i a)) : a = 0 ∨ a + J + 1 = l := by
  rcases eq_zero_or_pos a with rfl | a₀
  · exact Or.inl rfl
  refine Or.inr ?_
  have hle : a + J + 1 ≤ l := by
    by_contra H
    apply hl (l - a) (by omega) (by omega)
    rw [pow_sb F i (by omega), show l - (l - a) = a by omega]
    exact ta
  have hge : l ≤ a + J + 1 := by
    by_contra H
    have hlt : a + J + 1 < l := by omega
    exact hmin (a + J + 1) ⟨by omega, hlt⟩
      (propagate_thick_free F hth i a (hmin a ⟨a₀, ha⟩) ta)
  omega

lemma exists_nearby_thick_free {T : ι → Prop} {J : ℕ}
    (hth : ∀ i, ∀ s ∈ Icc 1 J, ∀ t ∈ Icc 1 J,
      T i → T ((F ^ s) i) → ¬ T ((F ^ (s + t)) i))
    (i : ι) : ∃ l ∈ Set.Ioc 0 (2 * J + 1), TF F T J (sb F i l) := by
  by_contra h
  apply h
  refine ⟨J + 1, ⟨by omega, by omega⟩, ?_⟩
  intro n hn hnJ tn
  have hnot : ¬ TF F T J (sb F i (J + 1 - n)) := by
    intro hc
    exact h ⟨J + 1 - n, ⟨by omega, by omega⟩, hc⟩
  have ht : T (sb F i (J + 1 - n)) := by
    rw [← pow_sb F i hn.step]
    exact tn
  have hc := propagate_thick_free F hth i (J + 1 - n) hnot ht
  exact h ⟨J + 1 - n + J.succ, ⟨by omega, by omega⟩, hc⟩
