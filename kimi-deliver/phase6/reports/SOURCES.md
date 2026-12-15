# Phase 6 source register

## Scope and caution

This register records texts read for the comparison, not independent referee approval. A named external section is not evidence that our prose matches Lean, nor that a different statement follows from a Lean declaration. All comparisons below keep our compact source fixed at `lsernau/grh-lean`, `grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

## Sources obtained and read

### Banks

William D. Banks, "The Alpoge-Claude proof of the Riemann Hypothesis".

arXiv:2612.09198v1, 5 December 2026, 39 pages.

- Retrieved before this continuation: `.scratch/phase6/sources/banks-2612.09198.pdf`, 804193 bytes.
- Text extracted locally with `pdftotext -layout`.
- Sections read: contents and Sections 1 to 10, with the proof outlines in Sections 7 and 8 read at the text level.
- Its own scope statement says that Sections 3, 4 and 8 and Lemma 6.1 give complete deductions except for the sketch of Proposition 3.2. Theorem A, Theorem B and Theorem C are outlined, not proved in ordinary mathematics.
- It also says that none of its exposition is itself certified by Lean and that its author did not run the full build or Comparator.

### Rubinstein, shortened proof

Michael O. Rubinstein, "An outline of the shortened proof of the Riemann Hypothesis", version 1.5.14, 11 December 2026, 61 pages.

- URL: `https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/outline_versions/rh-outline-v1.5.14.pdf`.
- PDF: `.scratch/phase6/sources/rh-outline-v1.5.14.pdf`, 759976 bytes, SHA-256 `ce8e436734f1e83ce8b05957f4737827d98ebd0ff14b0c0679dbed3e17b41bcf`.
- TeX: `.scratch/phase6/sources/rh-outline-v1.5.14.tex`, 229162 bytes, SHA-256 `ef2129d8811e67b5bca99182086467e707866deb6b84e340180bf9fe2fe4689a`.
- Sections read: outline and status, analytic reduction, mechanism, deduction from A, B and C, outlines of A, B and C, and the list of worked examples.
- Its own status statement labels Theorem 4.1 as from Lean with an outline and Theorems A, B and C in Sections 11 to 14 as from Lean with no ordinary proof. This is not interchangeable with a complete paper proof.
- The prior attempts to obtain the linked outline v1.5.15 PDF and TeX returned 404. Those newer texts were not read.

### Rubinstein, original zeta account

Michael O. Rubinstein, "The Alpoge-Claude proof of the Riemann hypothesis explained for the Riemann zeta function", v1, 21 November 2026, 164 pages.

- URL: `https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf`.
- PDF: `.scratch/phase6/sources/zeta-paper.pdf`, 1627433 bytes, SHA-256 `667d88b3c375adf0466678094f452ca966aef0f4d368f6340d2bd5328b7fb706`.
- TeX: `.scratch/phase6/sources/zeta-paper.tex`, 668443 bytes, SHA-256 `72fdb4b3ab458670db577652547c74c9521b370d76a40f933beab2530ad1ff10`.
- Read: version and status statements, Section I.10 summary table, and the structural comparison with the shortened proof.
- This v1 text follows the original two-prime, windows and lattice-slope architecture. Its main inequality (M) is not proved outright there. It is a background comparison, not a substitute for the later shortened-proof source.
- The prior attempts to obtain the linked zeta v2 PDF and TeX returned 404. The index describes thirteen numbered hypotheses in that unavailable newer version. Their statements are not present in v1, and none of the thirteen has been read or audited here.
- A web search for the exact v2 filenames returned no alternative copy. Ceramic returned a provider error; Linkup returned no results. No claims about the content of v2 are made.

### Adriazola

Jimmie Adriazola, `RH-Alpoge-Reconstruction`, cloned revision `4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb`, origin `https://github.com/jimjamzola/RH-Alpoge-Reconstruction.git`.

- JustRH manuscript TeX and PDF: `.scratch/phase6/sources/adriazola/JustRH/`.
- The current TeX has 21 numbered `hypothesis` environments, including alternatives outside the older Theorem A dependency set. Corollary 17.19 also has an unnumbered branch condition and two alternative budget conditions. The manuscript has not been independently verified.
- Read: Introduction and landmine table, all hypothesis declarations, the mass-formula Proposition 15.3 and its case at 2, Definition 16.1 and Proposition 16.4, Corollary 17.19, the current assembly, `docs/Landmine_Triage.tex`, `docs/Lean_Pinning_Ledger_Sernau.md`, and `docs/Lean_Pinning_Second_Pass_Sernau.tex`.
- The older triage's list and current manuscript differ. Old landmine 15.3 is now a proved proposition, and the former finite-correction hypotheses are now a definition and a proved proposition. These version distinctions are recorded in `LANDMINES-AUDIT.md`.
- The triage note refers to the original release at `40e56ba` and to a 297-page reconstruction at `b50dae1`. The second-pass note concerns the readable edition of our source commit. These are different objects, and their labels are kept distinct.
- The second-pass note explicitly says that section matches are by role, not term by term. It identifies the no-windows, fixed-auxiliary-data, no-selection, no-node-gap, and one-twist-per-prime features of the shortened edition. It also states that the apparent one-shift versus every-shift quantifier issue must be settled before certification.

## Sources unavailable

- Rubinstein zeta paper v2, revised 9 December 2026: not obtained. The older v1 above is used only with its version label.
- Rubinstein shortened outline v1.5.15, revised 11 December 2026: not obtained. The older v1.5.14 above is used only with its version label.
- `docs/06`: absent from the repository and attachments after prior searches including hidden and ignored files. The inline eight-part standard supplied by the user is the working grading rule. No clause of `docs/06` is claimed to have been read.
- A full primary text of Montgomery and Vaughan containing Corollary 11.19 and Lemma 15.1 was not obtained in Phase 5. The Phase 3 Lemma 15.1 statement is now recorded as a secondary comparison only; the requested primary comparisons remain pending.
- `chktex`: unavailable, not passed.

`work/phase6/source-downloads.json` records the new download attempts and hashes. The saved Banks file has not been re-downloaded or replaced.
