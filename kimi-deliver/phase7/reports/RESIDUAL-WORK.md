# Phase 7 residual and demotion repairs

## Outcome

The starting Phase 6 count was 11 EXPLAINED, 27 CHECKED, 7 INFERRED. After all required local repairs the current count is **24 EXPLAINED, 21 CHECKED, 0 INFERRED**, under self-review. The 13 promoted entries consist of six demoted entries repaired in Step 2 and seven INFERRED entries repaired in Step 3. This is a presentation grade at named prior-input boundaries, not independent referee approval, not a change to Lean theorem status, and not a global replay of the compact 4.35.0 source.

The governing source was read in full. Section 3 of `06-what-understanding-means.md` says:

> Every step in the paper gets these eight parts, in this order. A step is **EXPLAINED** only when all eight are present; CHECKED remains the lower grade "prose matches the Lean".

## Ordered promotions

| Order | Entry | Exact target | Substantive repair |
|---|---|---|---|
| 1 | `spine-grh` | `New/Main.lean:174-190` | $N_0$, self-inverse class, epsilon bounds, finite-level transport and pole case. |
| 2 | `spine-polar` | `PrimeError.lean:69-111`, `PolarLandau.lean:22-73` | Finite-prime Laplace transformations, both residue channels, denominator and exceptional removable pole. |
| 3 | `spine-window` | `OneSidedCriterion.lean:73-99` | Exact integrand, negative moment, outside signs and three factorial logarithmic comparisons. |
| 4 | `spine-crude` | `ShortAndEnough.lean:74-82` | Finite coefficient/exponent bound and exact scale application. |
| 5 | `ch3-height-nonneg` | `Heights.lean:65-77` | Algebraicity, field-degree normalization, norm embeddings, finite support and common cutoff. |
| 6 | `spine-ratio-sq` | `LongForms.lean:19-32` | Common scalar, finite products, $mkB_0$ and exact height coefficient. |
| 7 | `ch3-twist` | `TwistForRows.lean:20-44`, with the deep `TwistTheorem.lean:103-111` input | Shared coefficient ring, powers, avatar conversion, no-zero-powers and Selmer module transition. |
| 8 | `ch3-sparse-cups` | `SparseThickLetters.lean:253-270` | Nearest-cut construction, index/sign quantities, geometric bound and exponent budget. |
| 9 | `ch2-root` | `RootLemma.lean:88-154` | Substitution filtration, all three uses of `V`, nonvanishing via `D` and output normalization. |
| 10 | `ch3-lift-ratio` | `LiftVolumeHeight.lean:47-127` | Auerbach basis, tested-family p-adic determinant, archimedean eigenvalues and common height witness. |
| 11 | `spine-crude-rows` | `CrudeRows.lean:191-247` | Delta formula, row/period normalization, actual integral divisors and zero-safe square-root step. |
| 12 | `ch3-low-jumps` | `FewLowJumps.lean:35-167`, `ExponentTheorems.lean:69-99` | Per-letter depth charges, common submodule and relative-length coefficient 11. |
| 13 | `spine-fit` | `FitTwistsExist.lean:24-65` | Two row families, one common twist/modulus, two denominators and separate global budgets. |

No entry was promoted from an external outline or a theorem name. Full reports are in `promotions/` in both the work and deliverable packages.

## Review checks actually performed

Fourteen selected focused Lean files passed under **Lean 4.33.1**, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. They cover arithmetic for GRH, the polar residue, the polar window, the crude bound, height normalization, product ratios, twist constants, sparse cuts, the root lemma, lift ratios, crude rows, low jumps and fit budgets. The GRH class and epsilon checks print only the expected foundational axioms: `propext`, `Quot.sound`, with `Classical.choice` additionally for the epsilon inequalities. The other selected checker diagnostics are empty.

Numerical scripts use exact rational calculations where applicable. Decimal approximations are identified as approximations, not transcendental Lean verifications. An initial coordinator launch of two numerical scripts from the wrong working directory was corrected; the original failure and successful rerun logs are retained. All selected files are module-independent and cannot verify compact imports or satisfy the pinned 4.35.0 toolchain.

## Attempts and corrections retained

- `spine-grh`: two failed cast-handling checks, then success.
- `spine-polar`: one failed field side-condition check, then success.
- `spine-window`: no failed mathematical attempt.
- `spine-crude`: three failed check attempts, including an actual main-ask maximum error corrected before acceptance.
- `ch3-height-nonneg`: two failed optional toy checks, then success.
- `spine-ratio-sq`: no mathematical failed attempt; one report-validator period bug retained.
- `ch3-twist`: one failed addition-order check, then success.
- `ch3-sparse-cups`: one failed generic arithmetic check, then success. A separate optional finite-permutation harness failed three times and is explicitly not compiled evidence. The written index calculation was checked directly instead and dominates the acceptance argument.
- `ch2-root`: one failed factor-order check, then success.
- `ch3-lift-ratio`: no failed mathematical attempt.
- `spine-crude-rows`: two failed checks; the compiled toy claim was appropriately weakened to `12 log 2 + 12 <= 24`, while the stronger decimal is marked numerical rather than Lean-proved.
- `ch3-low-jumps`: no failed mathematical repair; name-inspection diagnostics were retained with the qualified declarations resolved.
- `spine-fit`: two failed expansion checks, then success; one failed toy included zero through integer rather than natural truncated subtraction and was corrected.

No residual has a concealed fourth repair attempt. The sparse index harness stopped after its third failure with its exact errors preserved. The gap ledger explicitly separates such failed optional checks from completed source-level review.

## Deep and verification boundaries

Earlier results used as named prior inputs are stated with exact declarations and the quantifier/normalization used. Their proofs remain outside this exposition boundary if listed in the reports. Examples include `exists_anticyclotomic_twist`, the anticyclotomic twist module input; `scaledCupBounds_of_cut_windows`; the comparison-form detection data; grid/end-period bounds; crystalline Galois-depth operators; the Ribet denominator bound; and the odd-Sha estimate. `DEEP-INPUTS.md` lists the dependency families precisely.

Only a small amount of arithmetic checking was possible locally. No global compact build, `#print axioms riemannHypothesis`, or `#print axioms New.grh` was run. The pinned source documents 24 GB for a full build; this VM reports about 15 GiB total and no swap. No installation of Lean 4.35.0 was attempted or authorized by this phase.

Two primary Montgomery and Vaughan comparisons remain PENDING, as recorded in `ATTRIBUTION.md`. Source comparisons are all self-review. No Prove2Me writes or authentication imports occurred.
