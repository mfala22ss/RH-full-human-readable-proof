---
title: "Checklist: from Alpöge's Lean to a human-readable proof"
date: "16 December 2026"
---

# 1. The method in one picture

Alpöge's Lean proof is finished and machine-checked. Nothing on Prove2Me needs to change.
The work is writing: reading the Lean and producing ordinary mathematics a person can follow.
Every one of the 45 main steps goes through the same five stages.

| Stage | What is done | Output | Status name |
|---|---|---|---|
| 1. Map | Find the step in the Lean (file and lines) and place it in the chain of the proof | One row in the step list, with its arrows to other steps | (listed) |
| 2. State | Write what the step claims in normal mathematical notation | A theorem statement in the paper | INFERRED (summary only) |
| 3. Derive | Turn every line of the Lean proof into a written argument; every inequality justified | A full written proof that matches the Lean line by line | CHECKED |
| 4. Explain | Add the 8 parts of [docs/06](06-what-understanding-means.md): why it is needed, the idea first, a worked example with real numbers, what breaks without each hypothesis | An explanation a reader can learn from | EXPLAINED |
| 5. Review | A human expert reads it and confirms it is right and clear | Referee notes | (reviewed) |

Small Lean or Python files that Kimi writes along the way are calculators. They check one
sum or one inequality in the written text. They are not part of the proof and are not uploaded.

Then the 45 step write-ups are assembled into one paper, typeset to the PAPER STANDARD,
and sent for review ([docs/04](04-getting-it-reviewed.md)).

# 2. What was done, phase by phase

| Phase | Who | What it did | Result |
|---|---|---|---|
| Before | Alpöge with Claude | Wrote the Lean proof of RH and Dirichlet GRH | Machine-checked (re-verified by Sutherland) |
| Before | Other Prove2Me users (dbenbenn and others) | Uploaded the proof as about 1,486 GRHLean nodes | RH and GRH Proved on Prove2Me |
| 0 | Claude Code (us) | [Mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) as an index; Theorems A and C as named nodes; reading map; this repo | Navigation, no new mathematics |
| 1 | Kimi | Stage 1 for all 45 steps; stage 2 for all; stage 3 for some; 24 bookmark milestones | 22 CHECKED / 23 INFERRED; 27-page draft |
| 2 | Kimi | More stage 3; classified the 59 arrows; citation audit; gaps list | 28 CHECKED / 17 INFERRED; 30-page paper |
| 3 | Kimi | Introduced EXPLAINED (stage 4). Its final report was not shown to us | 13 EXPLAINED claimed (see 3.2) |
| 4 | Kimi swarm | Eight deep dives on the hardest stage 3 gaps | 4 steps promoted to CHECKED; 4 narrowed to exact lines |
| 5 | Kimi | Export, rebuild PDFs, split maths from textbook credit, close the remaining gaps | 15 EXPLAINED / 21 CHECKED / 9 INFERRED |
| 6 | Kimi | Compare with other write-ups, re-audit EXPLAINED (6 demoted), close 2 gaps, readable paper | 11 EXPLAINED / 27 CHECKED / 7 INFERRED; [summary](../phase6/SUMMARY.md) |
| 7 | Kimi | Repair the 6 demotions, close the last 7 INFERRED, compare with Rubinstein v2, referee packet | 24 EXPLAINED / 21 CHECKED / 0 INFERRED; [delivery](../kimi-deliver/phase7/README.md) |
| Check | Claude Code (us) | Proof status against primary sources; all 45 locations; 9 steps line by line | 45 / 45 locations correct; 1 wrong statement (`spine-rh`); [docs/12](12-verification.md) |

# 3. Checklist

## 3.1 Done

- [x] The proof exists and is machine-checked (Alpöge; [Sutherland's re-check](https://math.mit.edu/~drew/grh/); statement certified)
- [x] Stage 1, map: 45 main steps found, ordered in chapters, 59 arrows classified
- [x] Stage 2, state: every one of the 45 steps has a written statement
- [x] A first full draft paper exists (30 pages) with a blueprint and dependency graph
- [x] Prove2Me index ([mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading)) lists the steps in order
- [x] Phase 4 closed 4 hard gaps (spine-data, spine-volume, ch1-quad-twist, ch3-one-square)
- [x] Phase 5 export: all phase 4 reports in `deliver/phase5/` with checksums (on Kimi's side)
- [x] Phase 5 rebuild: both PDFs compile; graph links checked

## 3.2 In progress or not yet confirmed

- [x] Stage 3 for all 45 steps: 45 done (24 EXPLAINED + 21 CHECKED), 0 INFERRED (phase 7)
- [x] ch3-ribet, ch2-energy, ch3-exchange (3 parts) closed in phase 5
- [x] EXPLAINED re-audit (phase 6): 6 of 15 demoted; all 6 repaired in phase 7, with [docs/06](06-what-understanding-means.md) read in full
- [x] Kimi's deliveries copied here and checked against Kimi's own SHA256SUMS: phase 5 and 6 ([`kimi-deliver/`](../kimi-deliver/)), phase 7 256 of 256 files
- [x] Proof status confirmed from primary sources; all 45 step locations checked; 9 steps read line by line ([docs/12](12-verification.md))
- [ ] Correct the `spine-rh` statement (critical strip in the prose, full statement in Lean) and re-grade it

## 3.3 Remaining

- [ ] Rubinstein v2: 8 of 13 hypotheses open and 5 partial against the compact route ([`RUBINSTEIN-V2-13.md`](../kimi-deliver/phase7/reports/RUBINSTEIN-V2-13.md)); Banks and [Adriazola](https://github.com/jimjamzola/RH-Alpoge-Reconstruction) compared in phase 6 ([`LANDMINES-AUDIT.md`](../kimi-deliver/phase7/reports/LANDMINES-AUDIT.md))
- [ ] Stage 4 for the remaining 21 CHECKED steps, each gap named in [`GAPS.md`](../kimi-deliver/phase7/reports/GAPS.md)
- [ ] Explain the deep inputs named in [`DEEP-INPUTS.md`](../kimi-deliver/phase7/reports/DEEP-INPUTS.md), or cite each as a standard result
- [ ] Textbook credit: spine-data, spine-landau (Montgomery and Vaughan Lemma 15.1), ch3-exchange, plus the 8 background citations from phase 2. Needs someone with the books
- [ ] Decide the depth: which of the many supporting lemmas (69% of the Lean lines) are explained and which are cited as standard results, as a journal paper would
- [ ] Definition checks flagged in phase 1: non-vacuity, finite supports, choice objects; keep the "kappa may be zero" caveat in one_square
- [ ] Final paper passes every PAPER STANDARD gate: 73 of 73 package gates passed, but `chktex` was not run and 29 overfull lines remain ([`VALIDATION.md`](../kimi-deliver/phase7/VALIDATION.md))
- [ ] Human review: send to at least one expert (routes in [docs/04](04-getting-it-reviewed.md)). Until then all grades are Kimi checking Kimi
- [ ] Preprint (Zenodo or arXiv): only on your explicit yes
- [ ] Optional: link the finished paper from [mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading); deprecate the empty submission 8dbd017d (your yes)

## 3.4 Stopped on purpose

- [x] No more Lean uploads toward RH or GRH. They add no certainty (already Proved) and no understanding
- [x] The UniversalVanishing contour route: a conditional schema for a result already proved another way

# 4. How you know it is finished

All 45 steps EXPLAINED, no INFERRED left, every citation verified, the paper passes its gates,
and at least one independent expert has reviewed it. Counting on 16 Dec (phase 7): stage 3 is 45 of 45,
stage 4 is 24 of 45 (one of them, `spine-rh`, needs its statement corrected), stage 5 has not started.
