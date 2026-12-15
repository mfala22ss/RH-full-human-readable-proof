# Residual work after the grade correction

## Outcome

**Current count: 11 EXPLAINED, 27 CHECKED, 7 INFERRED.** Starting from the corrected 9 / 27 / 9 count, `spine-B` and `spine-one-sided` were promoted from INFERRED to EXPLAINED after full eight-part local explanations. No other residual was promoted by an external analogy.

Both promotions are self-review at their stated dependency level. The compact Lean 4.35.0 project was not replayed. The tiny new checks were compiled under Lean 4.33.1.

## `spine-B`

Source: `src/New/Endgame/ShortAndEnough.lean:173-178`, with `src/New/Heights/OneDeterminant.lean:90-111` and `src/New/Filling/FillingTheorem.lean:22-47`.

- Phase 6 Attempt 1: **successful**. Expanded the logarithmic potential in `exists_few_translates`, the nonzero-dimensional proof, the $\eta=b^{-2}$ instantiation, and the range comparison needed for `Data.enough_forms`.
- The former missing crude energy block was not assumed complete. The accepted Phase 5 report at `work/phase5/energy/RESOLUTION.md` was rechecked for packet hypotheses, correlation/head-density normalization and the numerical sieve comparison.
- Eight-part report: `spine-B.report.md`.
- A new numerical check gives $100\log101\approx461.512052$ for the toy $b=10,D=20,C=5$ normalization. This value replaces the incorrect earlier scratch estimate. Lean compiles only the weaker explicit bound $100\log101<500$, proved via $101<\exp 5$; it does not certify the decimal approximation.

## `spine-one-sided`

Source: `src/New/Main.lean:149-167`, with the accepted Phase 5 expansion `deliver/phase5/spine-data.report.md` and source files `DataExist.lean`, `ShortAndEnough.lean`, `OneSidedCriterion.lean` and `Magnitudes.lean`.

- Phase 6 Attempt 1: **successful**. Expanded the exact normalized identity by $maT$, the window modification of only `logX₁`, the star and window bounds, and the final exponent absorption.
- Explicit verified details: $t_0=10^6\log x$, $D'.x_1=e^u$, $\#D'.tops=\operatorname{towerDeg}(D.s)$, and the paired second-scale terms cancel only after division by $aT$.
- Eight-part report: `spine-one-sided.report.md`.
- The actual source shows that the earlier `exists_data` blocker has been replaced by an explicit constructor. Pending Montgomery and Vaughan attribution remains separate and does not make this exposition incomplete at that dependency level.

## Local checks and rejected checks

`python3 work/phase6/checks/numerical.py` writes `checks/numerical.json` and exits 0. It verifies the toy numerical inequalities. Two earlier scratch decimal estimates were corrected to the actual computed values.

`lean work/phase6/checks/OneSidedChecks.lean` and `lean work/phase6/checks/SpineBChecks.lean` both exited 0 with empty diagnostics on the second Lean invocation for the latter. `OneSidedChecks.lean:21` proves a strict real-rpow comparison from $1<X$ and $-0.47<-0.46$.

Rejected tooling attempts are retained rather than hidden:

1. A direct IEEE-double comparison of $\exp(-940)$ and $\exp(-920)$ failed because both underflow to zero. The numerical script now compares logarithms and explicitly proves $\log(2\cdot3840)+2000(-0.47+0.46)<0$.
2. A draft used `native_decide` on `Real.log 101`. This is not a valid transcendental numerical proof and was removed before any acceptance. The final compiled proof uses `Real.log_lt_iff_lt_exp` and an elementary exponential comparison. A first usage of `Real.exp_lt_exp` did not rewrite the hypothesis as intended; `SpineBChecks-attempt1.log` preserves its error. There are no `sorry`, `admit`, or `native_decide` commands in the final check files.

These checks do not recompile compact source modules and do not certify any deep background theorem.

## Remaining seven residuals

No new failed proof attempt was made on the following entries during this local-first stage. Their existing blockers remain in `GAPS.md`, and any future attempt is capped by the user's limit rather than replaced with vague background.

| Entry | Current exact blocker |
|---|---|
| `ch2-root` | The multivariable polynomial and filtration calculation at `RootLemma.lean:121-143`, especially `hj` in `V` and the final use of `D`. |
| `ch3-low-jumps` | Per-letter depth and cup-product bounds at `FewLowJumps.lean:35-163`, used at `ExponentTheorems.lean:76-86`. |
| `ch3-sparse-cups` | Cut packing and geometric-sum normalization at `SparseThickLetters.lean:261-271`. |
| `spine-crude-rows` | The delta formula and period/rescaling interactions in the final square-root cancellation at `CrudeRows.lean:211-247`. |
| `ch3-twist` | Hypothesis preparation for `exists_anticyclotomic_twist` at `TwistForRows.lean:20-44`; the global twisting theorem is a named input. |
| `spine-fit` | Representation-row existence, odd-class Selmer bound and the common budget at `FitTwistsExist.lean:27-65`. |
| `ch3-lift-ratio` | `norm_det_compressedGramOp_arch_le` and its p-adic analogue at `LiftVolumeHeight.lean:47-72,76-101`. |

An external exposition discussing Selmer groups, twisted determinants or Bessel estimates is not a closure proof for any of these local declarations.
