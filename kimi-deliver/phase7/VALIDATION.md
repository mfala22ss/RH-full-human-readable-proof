# Phase 7 validation

## Execution verdict: PASS_WITH_RECORDED_LIMITATIONS

The validator was executed. The current gate outcomes are recorded here. All 45 grades and comparisons remain **local self-review, not independent referee approval**. This packaging verdict does not upgrade any mathematical theorem status.

## Counts and source comparisons

- Ledger: **24 EXPLAINED / 21 CHECKED / 0 INFERRED**. INFERRED defaults to zero when absent from the Counter.
- All 45 current coverage grades and duplicate status fields match the ledger; all 13 promotion hashes match original, working and delivered reports.
- Rubinstein v2: **0 CLOSED BY COMPACT / 5 PARTIAL / 8 OPEN**. PARTIAL is H0, H1, H4, H7 and H12.
- The exact eight-part quote from `06-what-understanding-means.md` is checked against the attachment and residual report.
- `spine-data`, Corollary 11.19, and `spine-landau`, Lemma 15.1: **PENDING**, because neither exact primary statement was obtained. The official preview has the recorded SHA-256 and 58 pages but only metadata and contents.

## Measured PDF and log results

| Document | Pages | Overfull hbox | Underfull hbox | Overfull vbox | Underfull vbox |
|---|---:|---:|---:|---:|---:|
| Main paper | 193 | 29 | 552 | 1 | 17 |
| Phase 7 supplement | 175 | 115 | 676 | 0 | 17 |
| Cover | 2 | 0 | 0 | 0 | 0 |
| Referee packet | 5 | 0 | 14 | 0 | 2 |
| Combined derivations | 481 | merged PDF | merged PDF | merged PDF | merged PDF |

Bundle sum: 2 + 135 + 127 + 42 + 175 = **481**. There is no page target and no padding requirement. Counts are actual `pdfinfo` measurements.

All five current PDFs have all fonts embedded. Fatal errors, unresolved references or citations, missing glyphs, multiply defined labels and required rerun warnings are **0** in the final source logs. Overfull and underfull counts above are retained actual diagnostics, not automatic zero defaults. New rendered text has no U+2013 or U+2014; legacy material is unmodified. `chktex` is unavailable, not passed.

## Lean and verification scope

- Fourteen selected files all returned 0 under `Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`. Source hashes match. Each imports only installed `Mathlib`, with no selected-source placeholder or custom axiom declaration and expected diagnostics only.
- Only the compact GRH toy check prints axioms: `propext`, `Quot.sound`, plus `Classical.choice` for epsilon inequalities.
- Compact remains commit `72fead102f663d5c7a407964a13dc0cf9d977207`, requesting Lean 4.35.0 and Mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`, with its documented 24 GB full-build allowance. Observed VM memory: 15.61 GiB, swap: 0 KiB.
- **No full compact replay, global `lake build`, `#print axioms riemannHypothesis`, or `#print axioms New.grh` was run.** The fourteen arithmetic files import no compact module and do not independently establish the main theorems.

## Legacy checks

Phase 5: **80 / 80** listed file checks pass. The retained paper and Blueprint match their supplied original files byte-for-byte, with 135 and 127 pages.

The retained 42-page Phase 6 snapshot has recorded SHA-256 `5667d6b7c6d6ac5481cd23b893112cb8dd1e76a0844f47e78e756c4c31efe1be`. The handoff report compared it as byte-identical to the then-current live file. During packaging, live Phase 6 produced a later 246-page supplement with SHA-256 `eadf1b7150dcb18a9348e8d83fb6a7fa4509cb398d981819a13a92e5e075f47b`. **The retained snapshot is not claimed byte-identical to the later live file**, and it was not replaced in the Phase 7 bundle.

The earlier handoff record disclosed exactly **8** metadata and script discrepancies against the older supplied manifest. Those historical items are:

- `README.md`
- `VALIDATION.md`
- `reports/GAPS.md`
- `reports/RESIDUAL-WORK.md`
- `reports/coverage.json`
- `reports/entries.json`
- `scripts/render_paper.py`
- `scripts/validate_package.py`

At final measurement the independently changed live Phase 6 manifest has 130 files, exit code 0, and 130 OK lines. Its current discrepancies are 0. Current and historical states are not conflated; no Phase 6 file was overwritten by this packaging work to force either state to pass.

## Manifest and review limits

`SHA256SUMS` lists **256 files**, excluding itself and `gates/phase7-sha256-verify.txt`. The recorded final manifest verification has exit code **0** and failed-check lines **0**. Full output is retained in the excluded log.

The 21 CHECKED entries retain their exact remaining explanatory gaps. Named deep inputs remain dependencies at their exact Lean interfaces. No independent expert referee or browser/UI verdict is claimed. No Prove2Me writes or authentication imports occurred in this packaging work.

## Reproduction

From the project root, with the same pinned input checkout, preserved focused-check sources and measured build directories:

```sh
python3 work/phase7/validate_package.py
(cd deliver/phase7 && sha256sum -c SHA256SUMS)
```
