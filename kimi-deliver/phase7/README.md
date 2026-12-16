# Phase 7: guided reading and source comparison

## Delivered files

- `paper.pdf`: **193 pages**, with source in `paper/` and chapter inputs in `chapters/`.
- `derivations.pdf`: **481 pages**. Its components are a 2-page cover, the unchanged 135-page Phase 5 paper, the unchanged 127-page Phase 5 Blueprint, the retained 42-page Phase 6 supplement, and the new 175-page Phase 7 supplement.
- `evidence/phase7-supplement.pdf`: the separately readable 175-page new supplement, with `evidence/cover.pdf` at 2 pages.
- `REFEREE-PACKET.pdf`: **5 pages**, with the theorem chain, all 21 remaining CHECKED entries, deep inputs, pending attributions and 15 factual referee questions.
- `VALIDATION.json` and `VALIDATION.md`: measured package checks and explicit limitations.
- `SHA256SUMS`: the final package manifest, excluding itself and `gates/phase7-sha256-verify.txt`. The excluded log preserves `sha256sum -c` output and its exact file count.

The page sum is $2+135+127+42+175=481$. There is no page target and no padding requirement. Counts were measured on the delivered PDFs.

## Mathematical exposition status

**24 EXPLAINED / 21 CHECKED / 0 INFERRED**, all under local self-review. The Phase 7 starting boundary was **11 / 27 / 7**. Thirteen entries were promoted after checking their reports against the compact source and all eight parts of the governing standard.

These are presentation judgments at declared dependency boundaries. They are not changes in Lean theorem status, new proofs of RH or GRH, a compact-project replay, or independent referee approval. All 45 ledger and current coverage grades agree. The thirteen promotion files match their recorded hashes in `promotion-review.json` and the original swarm reports.

The remaining 21 CHECKED entries and their specific prose gaps are in `reports/GAPS.md`. `reports/DEEP-INPUTS.md` gives outside and deeper inputs with exact declaration interfaces. Deep inputs remain dependencies; no entry was promoted merely from an external outline or a theorem name.

## Sources actually obtained

The attached `06-what-understanding-means.md`, Rubinstein zeta v2 and outline v1.5.15 were obtained and read. Section 3 of the first document states:

> Every step in the paper gets these eight parts, in this order. A step is **EXPLAINED** only when all eight are present; CHECKED remains the lower grade "prose matches the Lean".

All thirteen Rubinstein v2 hypotheses were extracted and compared: **0 CLOSED BY COMPACT / 5 PARTIAL / 8 OPEN**. Only H0, H1, H4, H7 and H12 are PARTIAL. These comparisons distinguish the original lattice architecture from the compact determinant route, including normalization, quantifier order and common witnesses. They are self-review comparisons, not assertions that any v2 statement is false or formally closed. See `reports/RUBINSTEIN-V2-13.md` and `reports/OUTLINE-V1.5.15.md`.

## Fixed source and actual verification

The compact checkout is `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`. It requests Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. It documents a 24 GB full-build allowance. The compact source was not edited, and no new toolchain was installed.

Fourteen module-independent selected files passed under **Lean 4.33.1**, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. Their source hashes match the invocation records in `gates/selected-checks.json`; each imports only installed `Mathlib`, and selected sources have no `sorry`, `admit`, `native_decide` or custom axiom declaration. Only the compact GRH toy check prints axioms: `propext`, `Quot.sound`, plus `Classical.choice` for the epsilon inequalities.

**No global replay of compact Lean 4.35.0 was run. No global `lake build`, `#print axioms riemannHypothesis`, or `#print axioms New.grh` was run.** The fourteen small checks import no compact module and do not independently establish its main theorems. This VM has about 15 GiB total memory and no swap; no installation or large replay is proposed here.

## Attribution still pending

Both exact primary textbook comparisons remain **PENDING**:

1. Montgomery and Vaughan Corollary 11.19 against `exists_prime_modEq_one_log_mem` for `spine-data`.
2. Montgomery and Vaughan Lemma 15.1 against `IsPolar.landau` for `spine-landau`.

The official 58-page preview has SHA-256 `4fdda5f0df33b0fea40d0a98a5f8b033de1f4843ce0d9296a0d97f4164f99a99`. It establishes book metadata and a contents entry for Section 15.1 at page 463, not the two required exact statements. No primary wording was inferred from secondary material or memory. Exact local hypotheses are in `reports/ATTRIBUTION.md`.

## Final build diagnostics

| Document | Pages | Overfull hbox | Underfull hbox | Overfull vbox | Underfull vbox |
|---|---:|---:|---:|---:|---:|
| Main paper | 193 | 29 | 552 | 1 | 17 |
| Phase 7 supplement | 175 | 115 | 676 | 0 | 17 |
| Cover | 2 | 0 | 0 | 0 | 0 |
| Referee packet | 5 | 0 | 14 | 0 | 2 |

The final LuaTeX logs have **0 fatal errors, unresolved references or citations, missing characters, multiply defined labels, and required rerun warnings**. All checked fonts in all five current PDFs are embedded. Overfull and underfull messages above are actual final-log counts, not zero defaults. New rendered text has no U+2013 or U+2014; raw legacy sources retain their text. The broken generic word breaker was not re-enabled. `chktex` is unavailable, not passed. No browser or UI verdict is claimed.

## Legacy preservation and live Phase 6 update

The Phase 5 manifest passes **80 / 80** listed checks. Both used Phase 5 PDFs are byte-identical to their originals.

The retained Phase 6 supplement is the handoff's 42-page snapshot, with SHA-256 `5667d6b7c6d6ac5481cd23b893112cb8dd1e76a0844f47e78e756c4c31efe1be`. The handoff record compared it as byte-identical to the then-current Phase 6 supplement. During packaging, live Phase 6 produced a different **246-page** supplement with SHA-256 `eadf1b7150dcb18a9348e8d83fb6a7fa4509cb398d981819a13a92e5e075f47b`. The 42-page snapshot remains in this bundle and is **not claimed byte-identical to that later live file**. It was not replaced.

The handoff record had exactly eight Phase 6 metadata and script discrepancies: `README.md`, `VALIDATION.md`, `reports/GAPS.md`, `reports/coverage.json`, `reports/entries.json`, `reports/RESIDUAL-WORK.md`, `scripts/render_paper.py`, and `scripts/validate_package.py`. These are retained as historical evidence, not represented as the result for the later live tree. At the final Phase 7 check, the current live Phase 6 manifest has **130 files** and passes **130 / 130**. The old and current states are reported separately in `reports/LEGACY-CHECKS.md` and `VALIDATION.md`. This packaging work did not edit or overwrite Phase 6.

## Rebuilding and verification

Run from the project root with the existing pinned sources, focused-check inputs and final build directories. The final state uses three main and supplement passes, two cover passes and two referee-packet passes. Direct LuaTeX commands are:

```sh
lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=.scratch/phase7/final-build work/phase7/paper/paper.tex
lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=.scratch/phase7/final-evidence-build work/phase7/evidence/phase7-supplement.tex
lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=.scratch/phase7/final-evidence-build work/phase7/evidence/cover.tex
lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=.scratch/phase7/final-referee-build work/phase7/REFEREE-PACKET.tex
```

After repeating main and supplement passes until references settle, and rerunning `pdftotext` and the assembly step, use:

```sh
pdfunite .scratch/phase7/final-evidence-build/cover.pdf deliver/phase7/legacy/rh-grh-readable-proof.pdf deliver/phase7/legacy/blueprint.pdf deliver/phase7/legacy/phase6-supplement.pdf .scratch/phase7/final-evidence-build/phase7-supplement.pdf deliver/phase7/derivations.pdf
python3 work/phase7/validate_package.py
(cd deliver/phase7 && sha256sum -c SHA256SUMS)
```

The validator measures final files, writes the validation records, generates the complete manifest excluding exactly those two paths, and runs its checksum check. Missing or changed prerequisites produce failed gates rather than presenting older artifacts as current.

No Prove2Me writes or authentication imports occurred in this Phase 7 packaging work. No external release assertion is used to upgrade local verification status.
