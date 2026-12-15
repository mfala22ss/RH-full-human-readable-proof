# Exchange component status

Swarm `smxoj6njm`, attempt 1 for all three required sub-entries.

| Component | Status | Evidence |
|---|---|---|
| Top standard exchange A: period `hc` (`LowRankIdentity.lean:107-122`) | **CLOSED after coordinator review** | `.ultramath/smxoj6njm/m1/report.md`; `PeriodScalarCheck.lean` rerun with exit 0. Its RealPair verification is still m2. |
| Top standard exchange B: local Witt frame and cutoff (`RealPair.lean:56-131`) | **CLOSED after coordinator review** | `.ultramath/smxoj6njm/m2/report.md`; `Checks.lean` rerun with exit 0. |
| One-plane descent A: constant-term identity (`EqualRankValue.lean:44-82`) | **CLOSED after correction and coordinator review** | `.ultramath/smxoj6njm/m3/report.md`; both Lean suites rerun with exit 0. The unsupported modulus claim was removed and ηβ positivity was sourced. |
| One-plane descent B: determinant vectors, scalars, induction (`EqualRankValue:54-87`) | **CLOSED after coordinator review** | `.ultramath/smxoj6njm/m4/report.md`; `DescentChecks.lean` rerun with exit 0. |
| Equal-rank value A: two exchange applications (`EqualRankValue.lean:160-209`) | **CLOSED after coordinator review** | `.ultramath/smxoj6njm/m5/report.md`; `normalization_check.lean` rerun with exit 0. |
| Equal-rank value B: norm comparison and nonzero constant (`EqualRankValue.lean:160-209`) | **CLOSED after coordinator review** | `.ultramath/smxoj6njm/m6/report.md`; `FinalScalarCheck.lean` rerun with exit 0. |

The accepted m4 report derives the polynomial upper datum, block-minor identity, cone scalar and positive integral, zero-orbit small-side identity, descended scalars
$c_\downarrow=c\omega a/\gamma$ and $D_\downarrow=DC/\|\omega\|^2$, and the two-stage `SurjOn` induction. It does not expand the constant-term analytic theorem itself.

No `ch3-exchange` promotion has been made. The whole entry remains `INFERRED` until the other five component reports are reviewed and the top and equal-rank analytic inputs are closed.

The accepted m5 derivation proves the two scalar normalizations at exponents `k` and `-k`, uses the first rapid output as the second input, and obtains `R_c² = BC‖ξ‖²`. The accepted m6 derivation proves the terminal norm identity and returns the baseline nonzero ratio `R_*` after an isometry and nonnegative-square comparison. The common square `D` is not confused with the returned ratio `R_*`.

The accepted m1 report expands the period hypothesis and its use in `stdExchange_of_periods`: stage unfolding, both finite-support branches, standard orbit terms, stabilizer integrals, character and vacuum cancellations, and the final rank/scalar identity. It does not construct the particular RealPair data required by `hc`.

## Run complete

All six directions are accepted. Every required sub-entry has a source-mapped derivation and compiled small checks:

- top standard exchange: m1 and m2;
- one-plane descent: m3 and m4;
- equal-rank value: m5 and m6.

The top `RealPair` report verifies the prescribed opposite slice, smooth Witt frame, compact cutoffs, support alternative, real Weil cancellation, and per-place determinant/base-change/modulus identity. `ch3-exchange` is ready for CHECKED integration. Its Gan-Qiu-Takeda citation remains background, not a theorem invoked in place of the expanded proof.
