# ch3-low-jumps attempt and check log

## Scope and verdict discipline

Direction 6, member m6. Source: `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`, verified locally with `git rev-parse HEAD`.

The target is an exact eight-part expansion of `FewLowJumps.lean:35-163` and its use in `ExponentTheorems.lean:69-99`, not a closure claim inferred from an external outline. Phase 2 and Phase 5 material was read only as a map. Every dependency used in the report is being checked against the pinned source.

`lean --version` reports Lean 4.33.1, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. The compact source requires Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. No global compact build was run. Its README allows 24 GB for a build; `free -h` reports 15 GiB total memory here. All new Lean files are module-independent arithmetic or name inspection files, not compact 4.35 replays.

No Prove2Me writes, authentication imports, compact-source edits, prior phase edits, or edits outside this member directory were made.

## Work attempt 1, local proof expansion

Status: complete eight-part local self-review, submitted for coordinator judgment.

1. Read the required eight-part standard, Phase 6 residual records, and Phase 7 outline comparison.
2. Traced `relLength_deepConstants_le`, `exists_relLength_deepConstants_le`, `exists_scaledCupBounds_few_low_jumps`, and `KummerChart.few_low_jumps` against their actual imports.
3. Verified the three per-letter charges, the previous-letter reindexing, the coefficient 11, the common intersection submodule, and the jump-multiset bookkeeping.
4. Derived the unramified normalization `differentExp = 0` and the exact ring-length conversion.
5. Built an explicit depth and improved-exponent model for the cut-product arithmetic. A Python grid check is diagnostic only and is not cited as a proof of the general theorem.

## Inspection commands, not mathematical repair attempts

The following are retained because they produced diagnostics. They are name-inspection failures under the older installed environment, not failed attempts to repair the compact proof.

### Inspection 1

Files: `checks/Inspect.lean`, `checks/Inspect.log`.

The command `lean checks/Inspect.lean` exited 1. Exact errors:

```text
checks/Inspect.lean:8:7: error(lean.unknownIdentifier): Unknown identifier `not_dvd_iff_lt_mul_succ`
checks/Inspect.lean:13:7: error(lean.unknownIdentifier): Unknown constant `not_dvd_iff_lt_mul_succ`
```

The theorem is in namespace `Int`. The same inspection successfully printed `existsUnique_add_zsmul_mem_Ico`, giving the exact normalization $0+qp\in[B,B+p)$, and `sub_one_mul_padicValNat_factorial`.

### Inspection 2

Files: `checks/InspectNames.lean`, `checks/InspectNames.log`.

The command `lean checks/InspectNames.lean` exited 1. Exact errors:

```text
checks/InspectNames.lean:7:7: error(lean.unknownIdentifier): Unknown constant `Module.length_restrictScalars`
checks/InspectNames.lean:8:7: error(lean.unknownIdentifier): Unknown identifier `length_restrictScalars`
checks/InspectNames.lean:9:7: error(lean.unknownIdentifier): Unknown identifier `finrank_quotient_map`
```

The qualified declarations are `IsLocalRing.length_restrictScalars` and `IsLocalRing.finrank_quotient_map`. Opening `Int` resolved the divisibility name.

### Inspection 3

Files: `checks/InspectLengths.lean`, `checks/InspectLengths.log`.

The command `lean checks/InspectLengths.lean` exited 1. Exact error:

```text
checks/InspectLengths.lean:11:7: error(lean.unknownIdentifier): Unknown identifier `PadicIntegerRing.residue_surjective`
```

The available declaration is `IsLocalRing.residue_surjective`. The log also records the full checked types of the two local-ring length declarations.

These three inspections are distinct from mathematical repair attempts. No compact source repair has been attempted.

## Diagnostic scripts

`checks/explore_cup.py` is a finite, explicit model of the improved-exponent and depth formulas. An early script version had two implementation errors: evaluating the second depth at the first jump variable, and rebinding the global name `R` during the grid driver. Both were corrected before using its output. The corrected script checked 400 small admissible parameter sets without finding a counterexample to the reduced linear inequalities. This is only a diagnostic and toy check, never a general proof or a vacuity witness.

Final numerical and Lean arithmetic checks, with exact exit statuses, will be appended below.

## Successful numerical and arithmetic checks

`python3 checks/toy.py > checks/toy.log 2>&1` exited 0 and wrote `checks/toy.json`. It checked the prime-gap windows, the $qp$ interval, every displayed low and far interval valuation sum, the three-letter reindexing, and the exact rational normalization. The computed values include $q=2$, $qp=202$, $v_{101}(202!)=2$, raw and reindexed totals 419, padded total 1012, $N_0=2035$, and the exact real comparison $750\le763.125$.

`lean checks/ArithmeticChecks.lean > checks/ArithmeticChecks.log 2>&1` exited 0 with empty diagnostics. This file proves the general coefficient comparison and the displayed natural-number and real-number toy identities. It is module-independent, uses installed Lean 4.33.1, and is not a compact 4.35 replay. It contains no `sorry`, `admit`, `native_decide`, custom axioms, or placeholders.

No mathematical repair attempt has failed. The three earlier name inspections remain tooling diagnostics, not compact proof failures and not counted as mathematical repairs.

## Cold audit before submission

The draft was reread against the proof body. Two exposition errors were corrected before any submission: the induction at `FewLowJumps.lean:49` selects the least jump index with a nonempty interval, not the least depth; and its interval nondivisibility condition excludes every multiple of $p$ in the open interval, including zero. The relation lemma's base letter was clarified, two unmatched backticks were fixed, and the complete $F,G,H$ depth table was added. No compact proof repair was made and no failed mathematical proof attempt is being concealed.

A script checked all 50 distinct referenced compact source paths and every cited line range against the pinned tree. No missing path or out-of-range citation was found.

`lean checks/InspectValuation.lean` also exited 0. It confirms that `padicValInt` returns a natural number and that `Finset.sum_nonpos` has exactly the form used by the far-interval zero-cost argument. Its log is `checks/InspectValuation.log`. This is another module-independent inspection, not a compact replay.
