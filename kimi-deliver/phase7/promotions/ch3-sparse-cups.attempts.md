# Attempt ledger for ch3-sparse-cups

## Scope and source

- Pinned source: `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.
- Target: `src/New/Lift/SparseThickLetters.lean:253-270`.
- Deep input allowed at this level: `SidePairing.scaledCupBounds_of_cut_windows`, same file lines 199-243, with all inputs instantiated.
- Lean available for focused checks: 4.33.1. Checks import only Mathlib and are module-independent. No compact module is imported or replayed.
- The compact build was not attempted. Its README asks for Lean 4.35.0 and 24 GB memory, while `free -h` reports 15 GiB total and no swap.

## Attempt status

No failed proof-repair attempt has occurred. The source reading phase identified the specialization, the cut propagation and index arguments, and the geometric and exponent normalizations. The first focused check is retained in `checks/` with its stdout and status log.

## Read self-review

The final report will claim at most a complete expansion from the named cut-window theorem. This is read self-review, not independent referee approval and not a change to the global ledger. Any failed check will preserve its exact diagnostics here and in a separate log, subject to the limit of three failed repair attempts.

## Failed repair attempt 1

Command: `lean checks/SparseCupsChecks.lean`, with `lean --version` recorded first. Exit status 1. Full retained log: `checks/SparseCupsChecks-attempt1.log`.

Exact failed error:

```text
checks/SparseCupsChecks.lean:11:58: error: unsolved goals
case hs
p J W b : ℕ
hp : 2 ≤ p
hW : 0 < W
hb : 11 * (p ^ J + 1) * W ≤ b
⊢ ∀ k ∈ range J, k < J
```

Repair for the next check: apply `grind` to every goal produced by the geometric rewriting step. The index condition itself is `Finset.mem_range`, not a mathematical gap.

## Successful check after one repair

Command: `lean checks/SparseCupsChecks.lean` under Lean 4.33.1. Exit status 0 with no diagnostics. Retained log: `checks/SparseCupsChecks-attempt2.log`.

This checks the generic geometric bound, the exponent comparison, the instantiated window-size comparison, the scale lower bound, and the numerical toy. It remains module-independent and does not check the compact declaration or its deep cohomological input.

## Failed repair attempt 2

Command: `lean checks/SparseCupsIndexChecks.lean` under Lean 4.33.1. Exit status 1. Full exact diagnostics: `checks/SparseCupsIndexChecks-attempt1.log`.

The exact errors were: `simp made no progress` at line 22; the direct `False` term was supplied where `¬a + J + 1 < l` was expected at line 35; `ta` did not simplify to `T ((F ^ (l - a)) (sb F i l))` at line 34; `omega` lacked two index bounds at lines 35 and 43; anonymous `·` notation was invalid at line 44; and the final source-style application left a base-index metavariable at line 45.

Repair: make the local backward operation reducible as in the source, add an explicit `F^n (sb i a) = sb i (a-n)` identity for `n ≤ a`, and split the final index equality into directly proved upper and lower inequalities. Replace implicit base placeholders with `i` and membership packages with explicit fields. No compact declaration is being changed.

## Failed repair attempt 3 and stop

Command: `lean checks/SparseCupsIndexChecks.lean` under Lean 4.33.1. Exit status 1. Full exact diagnostics: `checks/SparseCupsIndexChecks-attempt2.log`.

Exact failed errors:

```text
checks/SparseCupsIndexChecks.lean:14:43: error: unsolved goals
ι : Type u_1
F : Equiv.Perm ι
i : ι
a n : ℕ
h : n ≤ a
⊢ (F ^ n) ((Equiv.symm (F ^ (a - n))) ((Equiv.symm (F ^ n)) i)) = (Equiv.symm (F ^ (a - n))) i
```

```text
checks/SparseCupsIndexChecks.lean:27:4: error: Type mismatch: After simplification, term ... has type
  ∀ (x1 : ℕ), 1 ≤ x1 → x1 ≤ J → ¬T ((F ^ x1) ((Equiv.symm (F ^ a)) i))
but is expected to have type
  TF F T J ((Equiv.symm (F ^ a)) i)
```

```text
checks/SparseCupsIndexChecks.lean:63:8: error: Tactic `rewrite` failed: Did not find an occurrence of the pattern
  sb F i (n.succ - 1)
in the target expression
  T (sb F i (J + 1 - n))
```

The full context printed after these errors is retained in the log rather than abbreviated here. No further Lean repair will be attempted. The independent index check is unsuccessful and is not evidence of compilation. The prose proof must carry the index argument explicitly. The separate successful arithmetic log remains `checks/SparseCupsChecks-attempt2.log`.
