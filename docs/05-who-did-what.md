---
title: "Who did what: a plain map of the RH and GRH proof work"
date: "16 December 2026"
---

# The short answer

- **Alpöge's proof** is a computer program: Lean code that the computer has checked line by
  line. It proves the Riemann Hypothesis and GRH for Dirichlet L-functions (ESTABLISHED as a
  machine-checked result: recompiled independently by Sutherland, statement certified by the
  [Lean FRO and Mathlib, 21 Nov 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)). It is correct (machine
  checked, re-checked independently) but almost no human can read it.
- **Our work** is a **guidebook** to that program. It proves nothing new. It tells a human reader
  what each part of the code does, in which order, and why, and it lists honestly the parts the
  guidebook has not yet explained.

Think of a huge building that inspectors have certified as safe. Alpöge built it. We are writing
the visitor's guide: the floor plan, what each room is for, and a list of rooms we have not yet
been inside.

# Three layers, and who owns each

| Layer | What it is | Who made it | Where it lives |
|---|---|---|---|
| 1. The proof | Lean code, about 112,800 lines in 794 files (compact edition) | Levent Alpöge with Claude, 20 Nov 2026; compact edition by L. Sernau | [github.com/lsernau/grh-lean, commit 72fead1, folder grh-compact](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact); independent checks: [docs/12](12-verification.md) |
| 1a. Checks of the proof | Independent recompilation and audits | Andrew [Sutherland](https://math.mit.edu/~drew/grh/) (MIT), [Lean FRO and Mathlib statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) | [math.mit.edu/~drew/grh/](https://math.mit.edu/~drew/grh/) |
| 2. The proof on Prove2Me | The same Lean results uploaded as many small theorem nodes (the "GRHLean" nodes: 1,486, of which 1,479 Proved on 15 Dec) | Other Prove2Me users (marwahaha, dbenbenn, mwm and others) | prove2.me, tag grh |
| 3. Our guidebook | A mission that orders the key nodes, a readable paper, a blueprint, a review packet | You (Meshaal), with Claude Code and openmath (Kimi) | below |

## What exactly is ours (layer 3)

| Item | What it is for | Where |
|---|---|---|
| [Mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) "the spine" | The ordered checklist of the 43 main steps on Prove2Me (19 by Claude Code, 24 added by Kimi), each linked to an already Proved node | [prove2.me/missions](https://prove2.me/missions), mission id 16fb55a5 |
| The readable paper (phase 7, 193 pages) | The guidebook in prose: the whole argument, step by step | [`paper.pdf`](../kimi-deliver/phase7/paper.pdf); first version (phase 2, 30 pages): [`rh-grh-readable-proof.pdf`](../phase2/rh-grh-readable-proof.pdf) |
| The derivations (phase 7, 481 pages) | Every derivation and report behind the paper | [`derivations.pdf`](../kimi-deliver/phase7/derivations.pdf) |
| The blueprint (17 pages) | The 45 steps, one box per step, each with its Lean name and status | [`blueprint.pdf`](../phase2/blueprint.pdf) |
| The dependency graph | A picture of which step uses which | page 7 of the [phase 2 paper](../phase2/rh-grh-readable-proof.pdf) |
| Gaps list | Every place the guidebook is still incomplete | [`GAPS.md`](../kimi-deliver/phase7/reports/GAPS.md) (phase 7); first version [`GAPS.md`](../phase2/GAPS.md) (phase 2) |
| Referee packet | 15 yes/no questions for a human expert, each tied to a file and line | [`REFEREE-PACKET.pdf`](../kimi-deliver/phase7/REFEREE-PACKET.pdf) (phase 7); first version [`REVIEW-PACKET.md`](../phase2/REVIEW-PACKET.md) (phase 2, 10 questions) |
| Verification record | Proof status from primary sources; check of the prose against the Lean | [docs/12](12-verification.md) |
| 3 draft lemmas | Small Lean pieces with no node yet; checked, **not published** | kept outside this repository |
| Earlier uploads | Classical background (zero criteria, explicit formula), not part of Alpöge's route | see [`docs/03-uploads.md`](03-uploads.md) |

# Decoder: what the confusing names mean

| Name | Plain meaning |
|---|---|
| **spine** | The top-level chain of the proof: the few theorems that connect the three big estimates to RH. In the code it is about 1,900 lines (under 2% of the whole). Labels starting `spine-` are steps on this chain. |
| **Theorem A** ("short forms") | There exist special objects (theta-lifted forms) that are *small*. |
| **Theorem B** ("enough forms") | There are *enough* of these small objects to nearly fill the space. |
| **Theorem C** ("integral forms are long") | Any such nearly-filling family must be *large*. |
| **(star), the star inequality, written as a star symbol in the paper** | Putting A and B (small and enough) against C (must be large) squeezes out one inequality. That inequality says a certain prime-counting error is tiny, and tiny error means no zeros off the line. |
| **ch1-** labels | Chapter 1: the setup (choosing the data and turning L-function questions into prime-counting questions). |
| **ch2-** labels | Chapter 2: proving A and B (the upper bound). |
| **ch3-** labels | Chapter 3: proving C (the lower bound). |
| **Proved** | Status on Prove2Me or in Lean: the **computer** accepted it. About the maths. |
| **CHECKED** | Status of a **paragraph in our guidebook**: someone read the Lean and the prose matches it and explains it. |
| **INFERRED** | Paragraph in our guidebook that summarises the step correctly but does **not yet explain why** it is true. The step itself is still Proved. |

So "INFERRED" never means "unproved". It means "our explanation is unfinished".

# The proof in six plain steps

1. **Turn the question into counting.** If L(s, χ) had a zero to the right of the line
   Re s = 1/2, a certain weighted count of primes (the "prime error") would have to be large.
   (Landau's classical criterion.)
2. **Set up the machine.** Choose a quadratic field, a modulus and some sizes (Chapter 1).
3. **Upper bound.** Build many small objects (Theorem A) and show there are enough of them
   (Theorem B). (Chapter 2.)
4. **Lower bound.** Show that any such family of objects has to be large (Theorem C), using
   heights and the product formula. (Chapter 3.)
5. **Squeeze.** Small and enough versus must be large gives the star inequality: the prime error
   is at most about x to the power (-1/2 + a little).
6. **Finish.** That bound contradicts any zero right of 1/2. Reflection gives the zeros on the
   line: GRH, and RH as the case of modulus 1.

# What our work advanced, and what it did not

**Advanced (understanding, not new mathematics):**

- A human can now follow the whole route on one page (the spine) and see where each step
  lives in the code (file and line) and on Prove2Me (node id).
- All 45 steps have a written derivation checked against the code: 24 EXPLAINED and 21 CHECKED
  (Kimi's count, phase 7; it was 22 CHECKED after phase 1). Our own check found all 45 code
  locations correct and one misstated step ([docs/12](12-verification.md)).
- Concrete findings a reader would otherwise miss:
  - one step ([`one_square`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/OneSquare.lean#L59)) allows its key constant to be zero, so it gives no comparison by
    itself; the needed non-vanishing comes from a different, separate theorem;
  - the "admissible data" exist only for large x and small epsilon, not for all sizes;
  - six of the textbook results the code relies on are stated differently in the books
    (other normalisation or hypotheses), and three books could not be checked;
  - 14 arrows in the dependency picture are explanation only, not real code dependencies.
- 15 precise questions for an expert, instead of a vague "please check".

**Not advanced:**

- No new proof of RH or GRH. Alpöge's proof is the proof.
- 21 steps are not yet fully explained, and the deep automorphic and p-adic inputs behind
  Theorems B and C are named but not explained ([`DEEP-INPUTS.md`](../kimi-deliver/phase7/reports/DEEP-INPUTS.md)).
- Nothing is refereed. A human expert has not yet read it.

# Why the Lean proof alone cannot do this

Lean checks that every step follows. It does not say *why* the steps were chosen, which steps
matter, what the objects mean, or which hypotheses are doing the work. Names in the code can
mislead (some predicates are defined as always true). A human reader needs the map, the
reasons, and the warnings. That is the job of layer 3.

*Status: written by Claude Code from the phase 1 to 7 records and the repo notes; counts are as
Kimi reported them. Not refereed.*
