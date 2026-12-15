# Legacy preservation and checksum audit

## Phase 5 and retained Phase 6 documents

The Phase 5 manifest was checked freshly: **80 files** listed in `SHA256SUMS` pass; the manifest itself is not listed. The Phase 5 paper and Blueprint used in the Phase 7 bundle remain byte-identical to `deliver/phase5/rh-grh-readable-proof.pdf` and `deliver/phase5/blueprint.pdf`, respectively 135 and 127 pages.

The Phase 7 handoff record compared the retained Phase 6 supplement at the time with the then-current `deliver/phase6/evidence/phase6-supplement.pdf` and found it byte-identical, 42 pages. That retained snapshot is still the version used in the Phase 7 bundle. Its final measured SHA-256 is `5667d6b7c6d6ac5481cd23b893112cb8dd1e76a0844f47e78e756c4c31efe1be` and its actual page count is 42. It has not been replaced by the newer Phase 6 output.

During Phase 7 packaging, the live Phase 6 supplement changed to **246 pages**, SHA-256 `eadf1b7150dcb18a9348e8d83fb6a7fa4509cb398d981819a13a92e5e075f47b`. Therefore byte identity between the retained 42-page Phase 7 snapshot and the current live Phase 6 supplement is **false**, and no such identity is claimed. The Phase 7 files did not replace that live file, and nothing in Phase 6 was overwritten by this packaging work. The retained snapshot is checked by its recorded hash and page count rather than by pretending that the live file is unchanged.

## Handoff record: exactly eight metadata discrepancies

At the earlier Phase 7 evaluation, the checksum record for the then-current Phase 6 working tree reported exactly **8 FAILED checksums**:

- `README.md`;
- `VALIDATION.md`;
- `reports/GAPS.md`;
- `reports/coverage.json`;
- `reports/entries.json`;
- `reports/RESIDUAL-WORK.md`;
- `scripts/render_paper.py`;
- `scripts/validate_package.py`.

That was a discrepancy between then-current later prose and the older supplied checkpoint. Those eight items are historical evidence from the handoff, not the status falsely asserted for a different live manifest.

## Current live Phase 6 manifest measured separately

The final Phase 7 check reruns `(cd deliver/phase6 && sha256sum -c SHA256SUMS)` against the live files rather than preserving its earlier output. The current live manifest lists **130 files** and returns zero with all **130 OK**. The full current output is in `gates/phase6-sha256-verify.txt`.

Thus the eight discrepancies above are explicitly retained as the historical handoff report, while the current 130-file manifest is independently reported as passing. No claim is made that the old handoff tree passed its older manifest, and the two states are not conflated. No Phase 6 source, metadata or compiled document was changed by this Phase 7 packaging work.

The three preserved PDF versions in the Phase 7 bundle were not rewritten by later Phase 6 work. Verification of snapshots and checks of mathematical content remain separate tasks. All reporting is local self-review, not independent referee approval. No Prove2Me write or authentication import was performed in this Phase 7 work.
