# Phase 5 delivery report

DELIVERED: `deliver/phase5/` (81 files, SHA256SUMS verification passed).

## Entries

45 total / 15 EXPLAINED / 21 CHECKED / 9 INFERRED (phase 2: 0 / 28 / 17). The three grades are counted separately, never as `checked/explained`.

## Attribution pending

- `spine-data`: primary comparison with Montgomery and Vaughan Corollary 11.19 is pending; the exact Lean prime-window hypotheses are recorded in `ATTRIBUTION.md`.
- `spine-landau`: primary comparison with Montgomery and Vaughan Lemma 15.1 is pending; the exact Lean polar hypotheses are recorded there. The proof itself is CHECKED after checking `PolarLandau.lean:34-136`, `PrimeError.lean:69-111`, `OneSidedCriterion.lean:28-36`, and `ZeroFreeTwist.lean:193-206`.

`ch1-behrend` and `ch1-quad-twist` are VERIFIED background comparisons. `ch3-exchange` is NOT_NEEDED because the custom compact proof is fully expanded rather than replaced by Gan-Qiu-Takeda.

## Residuals

- `ch3-ribet`: CLOSED, `RibetFirstOrder.lean:171-184`. The normaliser `K`, both nonunit arguments, and the module equality at lines 181-184 are derived. `ch3-ribet.NormaliserModel.lean` passes with no placeholders.
- `ch2-energy`: CLOSED, `Moments.lean:131-182`. Packet hypotheses, local correlation/head-density, frame-scale cancellation, and the numerical sieve comparison including the tail are derived. Three abstract checks pass with no diagnostics.
- `ch3-exchange` (3 parts): CLOSED. Top standard exchange (`LowRankIdentity.lean:107-205`, `RealPair.lean:19-132`), one-plane descent (`EqualRankValue.lean:44-87`), and equal-rank value (`EqualRankValue.lean:160-209`). Six component reports were reviewed and accepted; one unsupported modulus assertion was corrected before acceptance.

No residual required a three-failure stop; `GAPS.md` records the attempts and closures.

## EXPLAINED this run

- `spine-data`: eight-part explanation with constructor and numerical scale/density examples.
- `spine-volume`: eight-part explanation with recurrence, zero-scalar branch, and determinant examples.
- `spine-star`: full proof from `New/Main.lean:121-146` with the family comparison, positive rowDim division, and numerical inequality check. Its grade was already EXPLAINED; its proof was upgraded in this run.

## Declined directions: 6

1. m3, duplicate of d1 (`spine-data`).
2. m2, duplicate of d4 (`ch1-quad-twist`).
3. m7, duplicate of d2 (`ch3-one-square`).
4. m7, duplicate of d4 (`ch1-quad-twist`).
5. m4, duplicate of d5 (`ch2-root`).
6. m5, duplicate of d2 (`ch3-one-square`).

The full registration text and duplicate reasons are in `DECLINED.md`.

## PDF and gates

- Main paper: 135 pages. Blueprint: 127 pages. Both built twice successfully with the documented drivers.
- `chktex`: UNAVAILABLE on this VM, not claimed as passed.
- Fonts: all rows report embedded fonts (27 paper, 17 blueprint).
- Fatal, unresolved-reference, and missing-character diagnostics: 0 in the final logs.
- Native graph: 59/59 classified edges, no missing or unexpected edges. HTML links: 184 checked, 0 missing targets.
- Rendered pages inspected: front matter, `spine-data`, `spine-volume`, exchange, and blueprint volume. Front matter retains `Preprint. Drafted with AI assistance; not refereed.` and the self-review disclosure.

## Limits

All Phase 4 and Phase 5 verdicts are self-review, not independent referee approval. Small checks used Lean 4.33.1. The pinned compact Lean 4.35.0 project was not replayed locally. No Prove2Me write was made. No independent compact kernel verification is claimed.
