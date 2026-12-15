/-
Module-independent inspection under installed Lean 4.33.1, not a compact replay.
-/
import Mathlib
open Int Finset Submodule Module IsLocalRing Topology Filter
#check IsLocalRing.length_restrictScalars
#check IsLocalRing.finrank_quotient_map
#check Module.length_eq_of_surjective
#check Module.length_pos
#check Module.length_ne_top
#check PadicIntegerRing.residue_surjective
#check residue_surjective
