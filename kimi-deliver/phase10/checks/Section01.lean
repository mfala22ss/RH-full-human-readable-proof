import New.Endgame.LongForms

open Module ComplexConjugate Finset Function PolyRep IsAlgClosed LinearMap Matrix NumberField
  AuxPair Real Space LevelPlaces.LevelForm

namespace Phase09Section01

lemma source_sign_for_constant_one {c : ℝ} (h : HeightLe c 1) : 0 ≤ c := HeightLe.nonneg h

end Phase09Section01
