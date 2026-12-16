# Journal-style soundness reviews

**Completed: Sections 1 to 4 of 12, reproduced under `STYLE.md`.**

Each section has a separately built formal-review PDF and a separately compilable Lean companion, source links to the original compact declaration, and references to the guided paper and derivations. Every section has its own verified ZIP bundle.

| Section | PDF | Lean | ZIP | Open dependencies |
|---|---|---|---|---|
| 1. The introduction and the covolume comparison | [section-01.pdf](01-introduction/section-01.pdf) | [section-01.lean](01-introduction/section-01.lean) | [section-01.zip](01-introduction/section-01.zip) | 3 |
| 2. Architecture before the machinery | [section-02.pdf](02-architecture/section-02.pdf) | [section-02.lean](02-architecture/section-02.lean) | [section-02.zip](02-architecture/section-02.zip) | 3 |
| 3. Relation to other expositions | [section-03.pdf](03-relations/section-03.pdf) | [section-03.lean](03-relations/section-03.lean) | [section-03.zip](03-relations/section-03.zip) | 4 |
| 4. Analytic reduction: prime errors, polar transforms and critical-line reflection | [section-04.pdf](04-analytic/section-04.pdf) | [section-04.lean](04-analytic/section-04.lean) | [section-04.zip](04-analytic/section-04.zip) | 6 |

[Combined archive: journal-sections-01-04.zip](journal-sections-01-04.zip), containing this index and every per-section artifact, including the nested per-section ZIPs.

## Source authority and review boundary

The compact reference is `.scratch/grh-lean/grh-compact` at `72fead102f683d5c7a407964a13dc0cf9d977207`. The older Phase 7 evidence is `deliver/phase7/derivations.pdf`; the new supplement begins at bundle page 307. The reviews also reference the exact declarations rather than relying on the older reports as proof status.

Each local companion compiles under Lean 4.33.1 and uses no additional project axioms in its reports. No companion imports the compact Lean 4.35.0 project or globally replays it. Every numbered open dependency is listed in its section README. These reviews are local mathematical self-review, not independent referee approval.

The new journal PDFs use `theorem`, `lemma`, `proof`, `definition`, `remark` and `opendep` environments. Text checks found no prohibited wording or em or en dash. The literal Lean axiom identifier `Quot.sound` is exempt as mandated by `STYLE.md`. Remaining box warnings are measured per section. A pre-journal snapshot is kept at `work/section-audits/pre-journal-style/`.
