---
title: "Do our Lean uploads advance understanding? And why not just translate Alpöge's Lean into words?"
date: "15 December 2026"
---

# 1. Do our Prove2Me uploads advance understanding?

**Short answer (ANALYSIS): almost not at all.** Lean is checked by a computer. A computer check
tells you a step is true; it does not tell a person why. Uploading more Lean about results that are
already proved adds certainty that was not missing, and no explanation.

| What we put on Prove2Me | What it actually does | Understanding added |
|---|---|---|
| [Mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading), 43 milestones | An ordered checklist: each milestone points to a node someone else already proved | **A little**: it is a table of contents. Useful for finding your way, not for knowing why |
| Proofs for the Theorem A and C nodes (submissions 9e7fbe04, 3af09556) | Re-check in Lean statements that Alpöge's code already establishes | **None**: a second machine check of the same fact |
| Kimi's submission 8dbd017d (Row0b implies GRH) | Ignored its hypothesis and imported GRH | **None** |
| Classical background (zero criteria, explicit formula), by openmath | Formalised textbook facts near RH | **Some, for learners**, but these are not steps of Alpöge's proof |
| Three phase 2 drafts (`drafts/`) | Checked locally, not published | **None yet**; they only tidy the node list |

What *does* add understanding is the prose: the paper, the blueprint, the gap list and the
review packet. Even there, most of it so far is translation, not explanation
(`06-what-understanding-means`).

**Recommendation:** for this goal, stop uploading Lean. Put the effort into writing explanations
with the eight-part standard. Lean uploads stay useful only for new mathematics, or where no
node exists for a step the explanation must point to.

# 2. We have Alpöge's Lean. Why can't we just turn it into natural language?

We can, and that is exactly what this project does. The difficulty is that "turning Lean into
words" can mean three very different things, and only the third gives understanding.

| Level | What you get | Can an AI do it now? | Readable? |
|---|---|---|---|
| 1. Literal translation | Every Lean line becomes an English sentence | Yes, mechanically | **No**: about 112,800 lines of English, as long as the code and no clearer |
| 2. Condensed proof | The proof as a mathematician would write it: the important steps, the routine ones skipped | Partly; this is what phase 2 produced | Readable by an expert, but still "what", not "why" |
| 3. Explanation | Why each step is needed, the idea behind it, examples, what breaks without it | Only with effort, step by step, and it needs checking by an expert | **Yes**: this is the goal |

## Why level 3 does not fall out of the code

1. **Size.** The compact edition is 112,827 lines in 794 files; 69% of it is background
   library (measured in `01-why-the-lean-proof-is-not-readable`).
2. **The code hides the reasoning a person needs.** One Lean line can stand for a whole idea.
   In the star inequality ([`src/New/Main.lean:144`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L144)) the line
   `linarith [le_of_mul_le_mul_left both d0]` is the moment the proof works: divide by the
   dimension and watch the huge main term cancel. Lean records it as one call to an automatic
   tool. Tactics such as `linarith`, `simp`, `field` and `grw` find the steps themselves and do
   not write them down.
3. **The code also spells out what a person would skip.** Hundreds of lines establish that a number
   is positive or that a cast is harmless (ANALYSIS, from reading the source). A literal translation drowns the ideas in these.
4. **There is no "why" in the code.** Lean never says why the proof uses about √x theta lifts,
   or why unitary groups. That reasoning lived in the author's head. Alpöge's code comments and
   his four-page remark give some of it; the rest has to be reconstructed.
5. **Definitions are in machine form.** They often differ from the textbook form; the phase 2
   citation audit found six background results stated differently in the books.
6. **Names can mislead.** Some predicates are defined as "always true" (the `anyGeometry` case).
   A translation that trusts names says false things.
7. **Checking the words is the hard part.** An AI translation can be fluent and wrong. Someone
   has to compare it with the code and with the mathematics, which needs an expert.

## So what is the right pipeline?

1. An AI produces levels 1 and 2 mechanically, as a scaffold. (Done for the spine; phase 2.)
2. For each step, write level 3 with the eight-part standard, starting with the twelve
   architecture boxes in `07-reading-the-graph`. (Phase 3.)
3. A human expert checks level 3 against the code, using the review packet.
4. Only then is it a human-readable proof.

*Status: analysis by Claude Code, 15 Dec 2026, from the Lean at commit 72fead1 and the phase 2
records. Not refereed.*
