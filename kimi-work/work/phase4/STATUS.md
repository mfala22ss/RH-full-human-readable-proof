# Phase 4 coordinator status

Swarm `smxoe4jkm` (`moonshotai/kimi-k3.1-pro`, maximum reasoning) is complete: all eight reports were accepted after coordinator review. Local small checks were rerun with Lean 4.33.1; none is a compact Lean 4.35.0 replay. No Prove2Me write was made.

## Accepted reports supporting CHECKED

These resolve their specifically recorded local exposition blockers. They do not close unrelated dependencies or literature/version caveats.

| Entry | Report | Scope retained |
|---|---|---|
| `spine-data` | [m8 report](../../.ultramath/smxoe4jkm/m8/report.md) | Constructor arithmetic, both prime-window instantiations, Behrend order, scale fields, and final thick-density chain resolved. Analytic prime-window proof and literature attribution remain external inputs. |
| `ch1-quad-twist` | [m3 report](../../.ultramath/smxoe4jkm/m3/report.md) | Three-lines estimate, square/nonsquare Jacobi mean square, primitive/conductor and reciprocity preparation, and zero-density scale chain resolved. No direct Jutila theorem match or compact replay is claimed. |
| `ch3-one-square` | [m1 report](../../.ultramath/smxoe4jkm/m1/report.md) | Sequential scalar-line limit and finite partner-sum identification resolved. Keep the caveat that the sequential `κ` may be zero; `ch3-exchange` remains a separate dependency. |
| `spine-volume` | [m2 report](../../.ultramath/smxoe4jkm/m2/report.md) | Weighted-chain descent, zero-scalar branch, inner Gram induction, determinant product, cost recurrence, and normalization resolved. Replace the informal phrase “after `m²` turns” with the recurrence `n+n²≤(n+1)²`. |

The two accepted integrations above involving square laws do **not** establish nonvanishing of the `one_square` scalar.

## Accepted rigorous partial reports; keep INFERRED

| Entry | Report | Smallest recorded residual |
|---|---|---|
| `spine-landau` | [m7 report](../../.ultramath/smxoe4jkm/m7/report.md) | Source proof and prime-error application are expanded; obtain and compare the primary statement and hypotheses of Montgomery–Vaughan Lemma 15.1. |
| `ch3-exchange` | [m4 report](../../.ultramath/smxoe4jkm/m4/report.md) | Top standard-exchange period/cutoff analysis, one-plane constant-term/descent calculation, and `exists_equalRankThetaRatio_value`. Scalar, partner, opposite-measure, modulus-lift, and final nonvanishing conversions are resolved. |
| `ch2-energy` | [m6 report](../../.ultramath/smxoe4jkm/m6/report.md) | Packet hypotheses, local correlation/head-density normalization, and numerical sieve comparison at `Moments.lean:131-182`. Outer energy algebra and determinant support calculation are resolved. Remove the non-existent induction over `Sg` in the next prose revision. |
| `ch3-ribet` | [m5 report](../../.ultramath/smxoe4jkm/m5/report.md) | Explicit normaliser evaluation `K` and module equality at `RibetFirstOrder.lean:178-184`. Determinant, Fitting, coefficient, and valuation parts are expanded. Correct the budget parentheses: common losses are outside the channel sum. |

## Untouched entries

- `ch2-root`: the initial direction was abandoned after discovering a mischaracterization; no accepted derivation exists.
- Other original INFERRED entries were not covered by this eight-member run.
- No member remains active; the swarm ended solved with eight accepted component reports, not with a complete readable proof.

## Integration state

`blueprint/entries.json`, `GAPS.md`, the article, and the blueprint have **not** been changed by these verdicts. Their generated counts still show the Phase 3 state. Before regeneration, integrate only the four accepted CHECKED replacements, preserve the four residual-heavy entries as INFERRED, update exact blockers, and rerun artifact validation. If all four are integrated without a new `ch3-exchange` promotion, the expected prose count is 32 CHECKED/EXPLAINED and 13 INFERRED.
