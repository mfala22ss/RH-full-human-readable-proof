import Mathlib
open Finset BigOperators
variable {α : Type} [Fintype α]
variable (b : α → ℕ) (t A D : ℕ)
-- This succeeds only if the sum binds just `b e`, not the following common terms.
example : (∑ e, b e + t * A + D) = ((∑ e, b e) + t * A + D) := rfl
#check (∑ e, b e + t * A + D)
