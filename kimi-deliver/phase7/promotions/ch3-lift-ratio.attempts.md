# Attempt log for `ch3-lift-ratio`

## Scope and environment

- Source: `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`, confirmed with `git rev-parse HEAD`.
- Installed checker: `Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`.
- No compact source edit, prior phase edit, Prove2Me write, authentication import, or global compact build was made.
- No global compact build was attempted. The source documents an expected 24 GB requirement and this VM has about 15 GiB available for this task. `Checks.lean` is module-independent and is not a compact Lean 4.35 replay.

## Mathematical attempt 1

Status: complete eight-part reconstruction at the declared named-prior-input level, source cold audit complete, no failed repair recorded.

1. Expanded `compressedGramOp` and `det_compressedGramOp` into the adjoint determinant identity.
2. Reconstructed the p-adic argument: weak-approximation scalars, the explicit dual table, Auerbach selection, two integral tested families, and identification of the denominator matrix with the matrix of the compressed operator in the Auerbach basis.
3. Reconstructed the archimedean argument: characteristic roots, a nonzero eigenvector, two size-bound applications, the conjugate-twisted table, the tested projection estimate, positive-norm cancellation, and the determinant product.
4. Reconstructed the ratio argument: common dimension, nonvanishing, common `HeightLe` witnesses, finite-prime sum, Hecke power, exact determinant cancellation, and final scale absorption.
5. Added a computed scalar toy and a separate toy budget calculation. These are arithmetic checks only, never admissible-data or nonvacuity witnesses.

Failed mathematical repair attempts so far: 0 of the permitted 3.

## Checks

1. `python3 toy_check.py > toy-check.json` exited 0. All scalar determinant, adjoint, ratio, archimedean, p-adic, and budget assertions in the script passed. The output retains the expected floating-point approximations, including `nu_twist = 32.00000000000001`; the report uses the exact intended real values instead of presenting those binary approximations as exact decimal identities.
2. `lean Checks.lean > checks-lean.log 2>&1` exited 0 under Lean 4.33.1. The log is empty. The checked declarations use no prohibited proof shortcuts or custom assumptions, and they import no compact module.
3. `git -C ../../../.scratch/grh-lean/grh-compact rev-parse HEAD` printed the required commit exactly.

The Python output is retained in `toy-check.json`. The Lean command's output is retained in `checks-lean.log`; an empty log means no diagnostics.
