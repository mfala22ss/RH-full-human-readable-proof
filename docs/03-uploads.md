# 3. What has been uploaded to Prove2Me, and what each piece adds

All ids were read from the Prove2Me API on 2026-12-15. Full id lists: `APPENDIX-node-ids.md`.
"Adds to understanding" is this repository's assessment (ANALYSIS), not a platform field.

Scale for the verdicts: **core** (explains a step of Alpöge's argument), **framing** (states what RH
or GRH is, or reformulates it, so a reader knows the target), **background** (classical mathematics
around RH, not part of Alpöge's argument), **infrastructure** (tools other proofs can reuse).

---

## Part A: uploads by the Claude Code pipeline (prove2me_workspace)

### A1. Mission: The compact Lean edition of the Alpöge and Claude proof of GRH: a guided formal reading
- Link: [mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading)
- Content: 19 milestones, all Proved, in proof order: existence of admissible data, Theorems A, B and C, the main inequality $(\star)$, the polar property of the prime error, the one-sided criterion, the bound $R(x) \le x^{8\varepsilon - 1/2}$, GRH, zeros on the line, RH.
- Adds to understanding: **core.** It is the only place where the whole chain is laid out as an ordered list with a plain statement per step. A reader sees what is proved from what.
- Limit: it covers the spine, 1.7% of the lines. It states Theorems A, B and C but does not explain why they hold.

### A2. Theorems A and C as their own nodes
- [`GRHLean.Data.short_forms`](https://prove2.me/theorems/3a093d8d-9319-5834-814e-bc6beaf20ebb) (Theorem A, node [3a093d8d](https://prove2.me/theorems/3a093d8d-9319-5834-814e-bc6beaf20ebb), proof submission 9e7fbe04, ACCEPTED) and [`GRHLean.Data.integral_forms_long`](https://prove2.me/theorems/7e9d17b1-6b8c-5db6-8aed-cf23a29bda50) (Theorem C, node [7e9d17b1](https://prove2.me/theorems/7e9d17b1-6b8c-5db6-8aed-cf23a29bda50), submission 3af09556, ACCEPTED). Proofs reuse dbenbenn's accepted code (Apache-2.0, credited).
- Adds to understanding: **core.** Before this, A and C existed only inside other proofs. Now each has a written statement, so the three main theorems of the source's [`GUIDE.md`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/GUIDE.md) are visible as nodes.
- Limit: statements, not explanations of the proofs.

### A3. Reading map, readers' guide and dissection (comments and PDFs, 2026-12-05)
- Reading map posted on the mission "Verifying the Alpöge-Claude Proof of the Riemann Hypothesis" ([ce25d912](https://prove2.me/missions/Verifying_the_Alp%C3%B6ge%E2%80%93Claude_Proof_of_the_Riemann_Hypothesis)): the dozen nodes that carry the argument, in order, with glosses.
- Readers' guide: the proof as Gelfond-Schnirelman's size-against-divisibility run in reverse.
- Dissection of [`New/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean): the 204 lines that assemble the proof, part by part.
- Adds to understanding: **core.** These are the first plain-language accounts of the spine on the platform. Finding recorded: the hard strip $1/2 < \operatorname{Re} s \le 0.875$ of mission M16 rests on the Alpöge chain (an earlier draft said otherwise; corrected after an independent check).
- Limit: navigation and interpretation; glosses are not checked by Lean.

### A4. Mission: Riemann (1859): the xi function and nontrivial zeros
- Link: [mission 067836c4](https://prove2.me/missions/Riemann_%281859%29%3A_the_xi_function_and_nontrivial_zeros), Proved. 11 nodes `Riemann1859.*`: Euler product, the formula for $\xi$, $\xi$ entire, $\xi(s) = \xi(1-s)$, $\xi(0)$, zeros in the critical strip, zeros of $\xi$ are the nontrivial zeros of $\zeta$, reflection and conjugation of zeros, finitely many zeros in a box, and `rh_iff_xi` (RH is equivalent to all zeros of $\xi$ on the line).
- Adds to understanding: **framing.** A reader learns exactly what RH says, in Riemann's own terms, with each fact machine-checked. It does not touch Alpöge's argument, and `rh_iff_xi` is a restatement of RH, not a proof.
- Limit: some goals overlap earlier platform nodes (`Kawahira.xi_one_sub`, `LiCriterion.xi_hadamard_factorization_with_multiplicity`), recorded in the loop log of 2026-12-04.

### A5. Mission: The last-digit sieve and the zeta function
- Link: [mission 8abc38b1](https://prove2.me/missions/The_last-digit_sieve_and_the_zeta_function%3A_Euler_factors%2C_characters_mod_10_and_L-functions). 8 nodes `ZetaMap.*`, all ACCEPTED 2026-12-02: the sieve is the Euler product without the factors at 2 and 5; primes ending in 1, 3, 7, 9 are a mixture of four L-functions mod 10; $L(1,\chi) \ne 0$ mod 10; infinitely many primes in each ending.
- Plus 7 nodes `PrimeEndings.ZetaBridge.*` (2026-12-05) linking the prime-endings theorems to the characters mod 10.
- Adds to understanding: **background.** It shows a reader, on a concrete example, why Dirichlet L-functions control primes in residue classes, which is the object GRH is about. Classical (Dirichlet 1837).

### A6. GRH Polymath Zulip toy lemmas (2026-12-06)
- [`TaoToy.coefficient_bound`](https://prove2.me/theorems/d5d295c2-d3c3-5519-9288-4d43e3cb6ede), [`TaoToy.positivity_needed`](https://prove2.me/theorems/fc6c72be-56da-5835-be32-dfe496f9b640), [`SpeyerVandermonde.det_eq_superFactorial`](https://prove2.me/theorems/7b2bad42-c947-53de-883e-073ab18a72f9), [`SpeyerVandermonde.padicVal_det_ge`](https://prove2.me/theorems/0b262c08-abc4-5483-831a-f6e97583add5), [`SpeyerVandermonde.literal_N_sq_bound_fails`](https://prove2.me/theorems/bdb515a1-730b-5167-8b1f-31858f1ef696).
- Adds to understanding: **background.** Toy versions of ideas discussed for extending the proof, now formal. `literal_N_sq_bound_fails` records that one literal reading of a posted claim is false.

### A7. Two helper lemmas from the original archive
- `rh-tht-iota-smul` and `rh-geometric-expansion-of-parts` (2026-12-05).
- Adds to understanding: **minimal.** Bookkeeping steps; their own explanations say so.

---

## Part B: uploads through openmath (Kimi K3.1 Pro)

Provenance note: Prove2Me's API does not report the submitting account, so Part B is attributed from
openmath's own records (`proof-route-package-3.zip`, 2026-12-14) and Kimi's session of 2026-12-15.
Kimi's own provenance check confirms that the headline nodes `Riemann_hypothesis` (davidloeffler),
`mathlib_riemannHypothesis`, `RH.RiemannHypothesis` (marwahaha) and `GRH.dirichlet_zero_free_bound`
were accepted by other accounts.

### B1. Zero criteria for RH and Dirichlet GRH (`ZeroCriteria.*`, 19 nodes)
- Main results: `riemannHypothesis_iff_noRightRectangleZeros` and `dirichletGRH_iff_noRightRectangleZeros`: RH (and GRH) holds exactly when no zero lies in any rectangle right of the line. Supporting nodes: zeros lie in the open strip, reflection and conjugation symmetry for $\zeta$ and for primitive and imprimitive characters, Gamma factors do not vanish, change of level does not add zeros.
- Adds to understanding: **framing.** It turns "all zeros on the line" into a statement about rectangles, which is the shape a contour-integral argument needs. The auxiliary location and reflection hypotheses of the first version were removed by proving them.
- Limit: an equivalence, not a proof of RH. At least 6 of the 36 draft proposals duplicated existing nodes; all 36 drafts were found deleted (HTTP 404) on 2026-12-15, by an account action not established (3 definition bundles remain published).

### B2. Explicit formula and contour work (`UniversalVanishing.*`)
- Accepted 2026-12-15: [`UniversalVanishing.ExplicitFormula.zeroSeries_tendsto`](https://prove2.me/theorems/0d56ba54-2bbc-529e-b8b2-97b47e1bf1fa) (submission 9cb6ec44) and `normalized_explicit_formula` (submission ea3832c4, after one WA caused by a duplicated definition). A third grouped form was queued.
- Partial, not proofs: the Perron and contour reductions of the target "E5" (contour budget $K = 2.053$, Perron $R = 2.977$, sum $5.03$); Kimi labels them partial.
- Adds to understanding: **infrastructure.** The explicit formula links primes to zeros, the classical road to RH. These are reusable pieces; they are not part of Alpöge's route and do not prove RH. openmath's own `LogicalAssembly.lean` states that it "proves only a conditional logical schema to RH, retaining its admissibility, positivity and universal-vanishing hypotheses".

### B3. Prime-endings verification and papers (local openmath folder)
- 50 Lean files rechecked (1,259 axiom checks, one proof fix), a 59-page formal presentation and the readable paper `primes-by-last-digit.pdf`.
- Adds to understanding: **background**, same role as A5.

---

## Summary

| Group | Verdict | Share of Alpöge's argument it explains |
|---|---|---|
| A1, A2, A3 | core | the spine (1.7% of lines), plus the statements of A and C |
| A4, B1 | framing | none of the argument; they state the target precisely |
| A5, A6, B3 | background | none; context on L-functions and primes |
| B2, A7 | infrastructure / minimal | none |

**Conclusion (ANALYSIS):** the uploads make the *shape* of the proof readable and make the *target*
precise. They do not yet explain *why* Theorems A, B and C hold, which is 98% of the proof. That is
the work in [`kimi/PROMPT.md`](../kimi/PROMPT.md).
