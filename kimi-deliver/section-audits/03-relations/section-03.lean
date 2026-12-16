/-
Section 3 companion: comparison records and a modulus counterexample.

Scope: the finite list of indices carries the Phase 7 comparison report's
classification. It is not a proof of the external hypotheses, and the derived
cardinalities are arithmetic consequences of that explicit list. No compact
module is imported. Commit 72fead102f663d5c7a407964a13dc0cf9d977207.
Local toolchain: Lean 4.33.1.
-/
import Mathlib

namespace Section03

/-- Explicit list of the local Phase 7 comparison report: no entry in this
Lean file is certified as an exact compact-to-v2 declaration match. -/
def closed_indices : Finset (Fin 13) := ∅

/-- The five reported partial comparisons, numbered H0 through H12. -/
def partial_indices : Finset (Fin 13) := {0, 1, 4, 7, 12}

/-- The eight remaining comparisons reported OPEN in that record. -/
def open_indices : Finset (Fin 13) := {2, 3, 5, 6, 8, 9, 10, 11}

example : closed_indices.card = 0 := by decide
example : partial_indices.card = 5 := by decide
example : open_indices.card = 8 := by decide

/-- A unit complex number need not have modulus one. This statement verifies
only a necessary warning about misidentifying constants, not membership in a
particular fit family. -/
theorem nonzero_complex_modulus_can_differ : ∃ z : ℂ, z ≠ 0 ∧ ‖z‖ ≠ 1 := by
  refine ⟨2, by norm_num, ?_⟩
  norm_num

#print axioms nonzero_complex_modulus_can_differ

end Section03
