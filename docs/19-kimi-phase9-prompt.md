# Kimi prompt, phase 9: close the open dependencies in the papers

Prompt for Kimi K3.1 Pro on Open Math, written 17 December 2026. Run it after phase 8 (typesetting and
style). The worklist is [`18-open-dependencies.csv`](18-open-dependencies.csv); the classes are explained in
[docs/18, section 3.4](18-after-the-proof.md).

---

PHASE 9. Close the open dependencies.

Inputs: the phase 8 paper (paper.pdf and its source), the twelve section reviews, the compact Lean source at
lsernau/grh-lean commit 72fead102f663d5c7a407964a13dc0cf9d977207 (folder grh-compact), and the attached
worklist `18-open-dependencies.csv` (59 rows: section, item, title, class, status).

The Lean proof is kernel-checked (full Lean 4.35.0 build, 9,843 jobs, standard axioms only). Nothing in this
phase changes the mathematics. The task is to make the written proof self-contained.

For every row, in this order: class R, then T, then C, then L, then V.

1. Find the Lean declaration or declarations the item depends on. Give their exact names and file paths.
2. Write one numbered lemma for the paper: a full statement in standard notation, with every hypothesis.
3. Then, by class:
   - R: one sentence citing the certification archive. No lemma needed.
   - T: quote the book statement with book, edition, theorem number and page. Give the Lean statement. Write
     the change of variables between them and check each constant. If they do not match, say exactly where.
   - C: write the standard proof, or cite a textbook theorem by number and check that its normalization
     agrees with the one used here.
   - L: write the proof as mathematics, step by step, following the Lean declaration. Do not paraphrase Lean
     syntax; translate it. Name each intermediate claim.
   - V: one remark comparing with Rubinstein's v2. No proof needed.
4. End each lemma with a footnote naming the Lean declarations.
5. Mark the row CLOSED only when the lemma is written and you have checked it on a separate pass. Otherwise
   mark it OPEN and say what is missing.

Placement: R in the verification section; T and L in the main text where the section reviews put them; C in
a new Appendix A, "Classical analytic inputs"; long L proofs in Appendix B. Keep the phase 8 style: the same
fonts, plain academic prose, no process words (no "phase", "audit", "Kimi", "gate"), no invented names for
standard objects.

Do not cite any source you have not opened. If a book is not available to you, write "not checked against
the book" next to the lemma instead of quoting it.

Deliver phase9.zip with: paper.pdf and source; the updated worklist CSV with a new column "lemma" (the lemma
number in the paper) and the final status; a CHANGES.md listing each row and what was written; and
SHA256SUMS.
