# Formal verification of the compact Alpöge-Claude RH development

## Result

**The full Lean 4.35 compilation and global axiom verification succeeded.** All **9,843 jobs** completed with exit status 0, including `Statements`, `New.Main` and `Main`.

The five exported declarations and `New.grh`, `New.zeros_on_line` and `New.zeta_zeros_on_line` each depend only on `propext`, `Classical.choice` and `Quot.sound`. No unexpected axiom appears.

This verifies the **pinned Lean development** as a formal proof. It is not a new proof written independently from scratch and it is not independent referee approval of the historical manuscript.

## Exact inputs

- Project: the compact `lsernau/grh-lean` repository.
- Commit: `72fead102f663d5c7a407964a13dc0cf9d977207`.
- Lean: 4.35.0, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`.
- Lake: 5.0.0-src+eb6cafb.
- Mathlib: `56a005855ea17e0b0958f73ec801ae140b0a1679`.
- All nine dependency checkouts match the manifest. The manifest remained SHA-256 `1390a02c1729c30da719573590ae`.
- The original compact checkout was not edited. A separate clone under `.scratch/rh-certification/` was used.
- `lake exe cache get` downloaded and decompressed 9,031 cached files. Mathlib was not separately rebuilt from source.

The successful run took **58:13.48** of wall-clock time. Its `time -v` entry reports user CPU **12,114.60 seconds**, system CPU **797.86 seconds** and maximum resident set size **9,197,728 KiB**. The last figure is a measurement reported for the timed build, not a sum of distinct memory across compiler workers.

Two earlier attempts hit the 16 GiB disk quota. Clearing `.ltar` archives after decompression recovered about 934 MB. Increasing the disk quota to **32 GiB** then allowed the build to finish. Earlier quota failures are preserved in the logs and are not evidence of a mathematical proof error.

## Formal content

| Declaration | Meaning |
|---|---|
| `riemannHypothesis` | The exact Mathlib predicate of that name. |
| `riemannZeta_eq_zero_re` | Every zeta zero other than the pole at $s=1$ and the trivial zeros $-2(n+1)$ has real part $1/2$. No extra critical-strip premise is added. |
| `LFunction_ne_zero_of_half_lt_re` | Dirichlet $L$-functions do not vanish to the right of $1/2$, with the principal pole at one excluded. |
| `LFunction_eq_zero_re` | The corresponding critical-line assertion for all moduli and characters. |
| `LFunction_eq_zero_re_of_isPrimitive` | The primitive-character formulation. |
| `New.grh`, `New.zeros_on_line`, `New.zeta_zeros_on_line` | The core half-plane and final critical-line declarations underlying the exports. |

`src/Statements.lean` fixes the predicates. `src/New/Main.lean` establishes the star inequality, eventual one-sided prime-error bound, Dirichlet nonvanishing and zeta specialization. The principal regularization is the continuation of $(s-1)L(s,\chi)$, not a gamma-completed function. These source files, the final exported wrappers and the corresponding pinned Mathlib declarations were checked directly.

`Challenge.lean` is outside the configured default targets and is not imported by Main. Its deliberate placeholder does not represent a hole in the built target.

The build log retains historical deprecation and linter warnings. Those warnings are not hidden in this report. The completed build and both global axiom logs are the operative verification outputs.

## Contents

- `logs/`: build, cache and raw axiom reports.
- `compiled/`: `Main.olean`, `Main.ilean` and `New/Main.olean` with hashes.
- `source/`: the main Lean declarations, the principal regularization source, the axiom-printing script and the two corresponding Mathlib sources.
- `scripts/`: repeatable build and verification helpers.
- `environment.json`, `dependency-verification.json`, `axiom-validation.json` and `VALIDATION.json`: measured execution evidence and precise scope limits.
- `SHA256SUMS` and `logs/checksums.txt`: manifest and its verification.

This evidence proves machine acceptance of this particular Lean development at the exact pins above. It does not independently reconstruct all deep mathematics, replay the original manuscript as a text, or constitute independent referee approval. It also does not imply that the earlier journal-style bundle had already contained this full replay; that bundle described an earlier limited review.

Reproduction from this existing project root:

```bash
BUILD_LOG=replay-build.log bash work/rh-certification/run-build.sh
bash work/rh-certification/run-axioms.sh
python3 work/rh-certification/verify_axioms.py
```

The archive is verification evidence, not a relocated complete Lean and Mathlib workspace. Rebuilding requires the inspected source clone, pinned dependencies and isolated Lean 4.35 toolchain. No Prove2Me writes or credential imports were used.
