# RH / GRH status ledger (read this FIRST; never ask the user what is proven)

Last verified: 2026-12-15 (web search + local archive ~/prove2me-proofs).

## Settled: do not try to "advance" these
| Statement | Status | Evidence |
|---|---|---|
| Riemann Hypothesis (Mathlib `RiemannHypothesis`) | PROVED in Lean | Alpöge + Claude, announced 2026-11-20; kernel-rechecked by Sutherland and Rubinstein; Lean FRO + Mathlib Initiative joint statement 2026-11-21 |
| GRH for Dirichlet L-functions (no zeros Re s > 1/2; zeros on the line) | PROVED in Lean | same archive; compact rewrite lsernau/grh-lean (2026-11-25) |
| Theorems A, B, C of the compact edition | carved as Prove2Me nodes, ACCEPTED (A 3a093d8d, C 7e9d17b1; B already present) | ~/prove2me-proofs/2026-12-05_grh-theorems-A-C |

## Announced but NOT proven (statements public, proofs not released or not independently checked)
| Claim | Who / when | State on 2026-12-15 |
|---|---|---|
| ERH: RH for the Dedekind zeta of every number field | Alpöge (+ colleague, with Claude), 2026-12-07 | Lean statement only (`statement := sorry`), no proof released |
| Artin holomorphy conjecture; Dedekind conjecture | same archive | statement only |
| abc, effective Roth/Mordell, Vojta, Bombieri-Lang, Zilber-Pink (38 files) | same archive | statement only |
| ERH for all number fields, Lean-formalized | OpenAI, reported 2026-12-12 (hexagonmath preprint 2612.01637) | UNVERIFIED by us: build and replay it before trusting |
| ERH, totally real fields | Axiom Math preprint, 2026-11-29 | UNVERIFIED |
| Written (prose) proof of Dirichlet GRH | Baiying Liu, arXiv 2611.38136 (v2 2026-12-01) | preprint, not refereed |

## Nobody has claimed (as far as found on 2026-12-15)
- GRH for general automorphic L-functions (Grand RH), including Hasse-Weil L-functions of elliptic curves.

## Genuinely open (the only places new work can go)
1. A human-readable, peer-reviewable written proof. Alpöge released Lean only. Rubinstein's 265-page exposition (zeta case) is a working draft.
2. GRH beyond Dirichlet characters: Dedekind zeta functions, Hecke L-functions, automorphic / elliptic-curve L-functions. NOT covered by the archive. Most of the definitions are not in Mathlib, so formalising the statements is the first job.
3. Consequences that were stated as "conditional on GRH" in the literature: they can now be proved unconditionally by importing the GRH node. This is the highest-yield Prove2Me work.
4. Reading the 17M / 76k-line proof: milestones that still have no plain-language explanation.

## Already tried and rejected (do not repeat)
- 2026-12-14: 36 "ZeroCriteria" draft missions. All were deleted (HTTP 404 on 2026-12-15). At least 6 duplicated existing nodes (rootNumber_ne_zero_of_isPrimitive, zsym_gammaFactor_ne_zero, Deduction.LFunction_conj, HilbertPolya.zero_symmetry, Mathlib meromorphicOrderAt_logDeriv_eq_neg_one).
