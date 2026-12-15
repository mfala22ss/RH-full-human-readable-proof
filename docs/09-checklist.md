---
title: "Checklist: from Alpöge's Lean to a human-readable proof"
date: "15 December 2026"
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
| 4. Explain | Add the 8 parts of docs/06: why it is needed, the idea first, a worked example with real numbers, what breaks without each hypothesis | An explanation a reader can learn from | EXPLAINED |
| 5. Review | A human expert reads it and confirms it is right and clear | Referee notes | (reviewed) |

Small Lean or Python files that Kimi writes along the way are calculators. They check one
sum or one inequality in the written text. They are not part of the proof and are not uploaded.

Then the 45 step write-ups are assembled into one paper, typeset to the PAPER STANDARD,
and sent for review (docs/04).

# 2. What was done, phase by phase

| Phase | Who | What it did | Result |
|---|---|---|---|
| Before | Alpöge with Claude | Wrote the Lean proof of RH and Dirichlet GRH | Machine-checked (re-verified by Sutherland) |
| Before | Other Prove2Me users (dbenbenn and others) | Uploaded the proof as about 1,486 GRHLean nodes | RH and GRH Proved on Prove2Me |
| 0 | Claude Code (us) | Mission 16fb55a5 as an index; Theorems A and C as named nodes; reading map; this repo | Navigation, no new mathematics |
| 1 | Kimi | Stage 1 for all 45 steps; stage 2 for all; stage 3 for some; 24 bookmark milestones | 22 CHECKED / 23 INFERRED; 27-page draft |
| 2 | Kimi | More stage 3; classified the 59 arrows; citation audit; gaps list | 28 CHECKED / 17 INFERRED; 30-page paper |
| 3 | Kimi | Introduced EXPLAINED (stage 4). Its final report was not shown to us | 13 EXPLAINED claimed (see 3.2) |
| 4 | Kimi swarm | Eight deep dives on the hardest stage 3 gaps | 4 steps promoted to CHECKED; 4 narrowed to exact lines |
| 5 | Kimi (running) | Export, rebuild PDFs, split maths from textbook credit, close the remaining gaps | 13 EXPLAINED / 20 CHECKED / 12 INFERRED so far |

# 3. Checklist

## 3.1 Done

- [x] The proof exists and is machine-checked (Alpöge; Sutherland's re-check; statement certified)
- [x] Stage 1, map: 45 main steps found, ordered in chapters, 59 arrows classified
- [x] Stage 2, state: every one of the 45 steps has a written statement
- [x] A first full draft paper exists (30 pages) with a blueprint and dependency graph
- [x] Prove2Me index (mission 16fb55a5) lists the steps in order
- [x] Phase 4 closed 4 hard gaps (spine-data, spine-volume, ch1-quad-twist, ch3-one-square)
- [x] Phase 5 export: all phase 4 reports in `deliver/phase5/` with checksums (on Kimi's side)
- [x] Phase 5 rebuild: both PDFs compile; graph links checked

## 3.2 In progress or not yet confirmed

- [ ] Stage 3 for all 45 steps: 33 done (13 EXPLAINED + 20 CHECKED), **12 still INFERRED**
- [ ] ch3-ribet residual (RibetFirstOrder.lean:171-184): Kimi is working on it now
- [ ] The 13 EXPLAINED entries: graded without docs/06 in Kimi's workspace. Re-check each against the 8 parts before trusting the number
- [ ] We have not seen the phase 5 files ourselves; checksums and content to be checked when they arrive

## 3.3 Remaining

- [ ] Close ch2-energy (Moments.lean:131-182)
- [ ] Close ch3-exchange in three parts (top period exchange, one-plane descent, equal-rank nonvanishing)
- [ ] Close the other 9 INFERRED steps (not named in Kimi's latest output; ask for the list)
- [ ] Stage 4 for all 45 steps, spine first: the star inequality (Main.lean:121), spine-data, spine-volume
- [ ] Textbook credit: spine-data, spine-landau (Montgomery and Vaughan Lemma 15.1), ch3-exchange, plus the 8 background citations from phase 2. Needs someone with the books
- [ ] Decide the depth: which of the many supporting lemmas (69% of the Lean lines) are explained and which are cited as standard results, as a journal paper would
- [ ] Definition checks flagged in phase 1: non-vacuity, finite supports, choice objects; keep the "kappa may be zero" caveat in one_square
- [ ] Final paper passes every PAPER STANDARD gate (chktex was unavailable on Kimi's machine)
- [ ] Human review: send to at least one expert (routes in docs/04). Until then all grades are Kimi checking Kimi
- [ ] Preprint (Zenodo or arXiv): only on your explicit yes
- [ ] Optional: link the finished paper from mission 16fb55a5; deprecate the empty submission 8dbd017d (your yes)

## 3.4 Stopped on purpose

- [x] No more Lean uploads toward RH or GRH. They add no certainty (already Proved) and no understanding
- [x] The UniversalVanishing contour route: a conditional schema for a result already proved another way

# 4. How you know it is finished

All 45 steps EXPLAINED, no INFERRED left, every citation verified, the paper passes its gates,
and at least one independent expert has reviewed it. Counting today: stage 3 is about 73%
(33 of 45), stage 4 is unconfirmed, stage 5 has not started.
