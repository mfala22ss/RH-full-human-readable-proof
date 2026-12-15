# ch2-root attempt log

Source: `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

Environment: `lean --version` reports Lean 4.33.1. The compact Lean 4.35.0 project is not being replayed or globally built. The previously documented build requirement is 24 GB RAM, while this VM has about 15 GiB available to the project.

## Attempt 1: local source reconstruction and focused checks

Status: completed after one focused-check repair; details below.

Read the required eight-part standard and current residual records. Reconstructed the exact compact definitions through `RootLemma.lean:154`, including the six variable cases used by the substitution goals, all three instantiations of `V`, the nonvanishing argument, and the output normalization. The same-commit expanded source under `grh/` was used only as a navigation aid; its interval and defect normalization differ, so the report verifies the compact source directly.

No failed repair attempt had occurred at that initial checkpoint. No `sorry`, `admit`, `native_decide`, custom axiom, authentication import, or Prove2Me write is being used.

### Focused check failure 1

`RootLemmaChecks-attempt1.log` retains the complete diagnostics. The exact errors were:

```text
RootLemmaChecks.lean:33:21: error: Application type mismatch: The argument
  hP'
has type
  P ≤ q / 5
but is expected to have type
  P ≤ 1.6
in the application
  mul_le_mul hP'
RootLemmaChecks.lean:54:21: error: Application type mismatch: The argument
  hP'
has type
  P ≤ q / 5
but is expected to have type
  P ≤ 1.6
in the application
  mul_le_mul hP'
```

The declaration-dependent mathematics was unchanged. I corrected the factor order in both `mul_le_mul` applications and removed an already-closed `ring` tactic that produced linter warnings.

### Attempt 1 result

The local source expansion is complete in `ch2-root.report.md`. It includes every substitution case, all three exact `hj` calculations, the quotient-polynomial nonvanishing argument using `D`, and the output normalization. The complete argument was checked against the pinned compact source lines 88-154.

The repaired focused check succeeded with exit status 0 and empty diagnostics after the Lean version line; see `RootLemmaChecks.log`. `python3 RootToy.py` also exited 0 and its exact computed values are retained in `RootToy.log`. There was one failed focused-check repair attempt and no failed mathematical repair attempt. No compact module was compiled.

Final validation reran `lean RootLemmaChecks.lean`: exit status 0, empty stdout and empty stderr. It reran `python3 RootToy.py`: exit status 0 and byte-identical output to `RootToy.log`. The check source passed a forbidden-placeholder audit. The report contains all eight numbered sections, balanced display-math delimiters, and no em or en dash characters.
