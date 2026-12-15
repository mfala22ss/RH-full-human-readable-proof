# Attempt log for spine-grh

Source: pinned compact commit `72fead102f663d5c7a407964a13dc0cf9d977207`. No compact source or prior phase file is edited.

## Attempt 1, focused local repair

Read `New.grh` at `src/New/Main.lean:174-190`, the full target definition in `src/Statements.lean:6-8`, the criterion in `src/New/Endgame/OneSidedCriterion.lean:23-36`, `entireL` in `src/Lib/General/NumberTheory/QuadField.lean:29-31`, and parameter construction in `src/New/Data/Different.lean:21-37,39-44,52-75`. The Phase 5 evidence was read from its actual local dependency record in `deliver/phase5/entries-with-explanation-status.json`; its missing calculations are not accepted as proof.

Current work: construct the residue-class square and epsilon algebra explicitly, expand level transport and both principal-character cases, and check each parameter field. `checks/GRHChecks.lean` is a module-independent finite check, not a pinned compact replay.

Failed mathematical repair attempts so far: 0.

### Focused-check failure 1

`checks/GRHChecks-attempt1.log`: `norm_num [Nat.cast_mul] at h` simplified the cast-of-modulus hypothesis to `True`, leaving the polynomial goal unsolved. The epsilon lemmas elaborated, but the failed class lemma reported `sorryAx` as expected for a failed declaration. This log is retained only as a rejected attempt. The repair keeps `ZMod.natCast_self` and uses `change` to expose its product form without simplification.

### Focused-check failure 2

`checks/GRHChecks-attempt2.log`: `change` could not identify `↑(18480*q)` with the product of casts definitionally. The arithmetic statement was unchanged. The next form uses `simpa only [Nat.cast_mul, Nat.cast_ofNat]`, explicitly supplying the cast conversion while retaining `ZMod.natCast_self` as the source of the zero relation.

### Focused-check success after the two rejected scripts

`checks/GRHChecks-attempt3.log` is the successful Lean 4.33.1 run. The class lemma uses only `propext` and `Quot.sound`; the real inequality lemma additionally uses `Classical.choice`. There is no dependency on a failed declaration in the final check. `python3 checks/numerical.py` exited 0 and wrote `checks/numerical.json`; its exact Fractions and integer computations verify the requested real-part toy and the separate toy parameter arithmetic.

The local proof reconstruction now covers all fields used at `Main.lean:181-190`, the finite level product, and both `entireL` branches. Failed repair attempts total: 2. No further proof repair attempt is needed.
