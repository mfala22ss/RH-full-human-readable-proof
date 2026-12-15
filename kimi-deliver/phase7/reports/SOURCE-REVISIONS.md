# Phase 7 source revisions and correction of earlier availability limitations

## The explanation standard is now genuinely read

Phase 6 reports said that `docs/06` was not found. The Phase 7 attachment is present at `attachments/retrieve-content-from-this-zwrd/06-what-understanding-means.md` and was read in full. Section 3 begins:

> Every step in the paper gets these eight parts, in this order. A step is **EXPLAINED** only when all eight are present; CHECKED remains the lower grade "prose matches the Lean".

The eight required parts are a plain statement, exact objects with Lean names and lines, the preceding and following proof role, a motivating idea before algebra, a full calculation justified by named earlier results, a computed real-number toy example, hypothesis-removal failure analysis, and remaining background. Phase 7 uses this standard for actual promotions, not a claim that broad source outlines constitute explanation.

The earlier Phase 6 statements were accurate when written but are no longer a current availability limitation. They remain unchanged in preserved legacy evidence.

## Attached versions now actually used

- Rubinstein original zeta v2: working draft 22 November 2026, revised 9 December 2026; attached PDF 265 pages and attached TeX 1,135,941 bytes. Read in Part III, especially Section III.11 and its exact dependency map. The official URL supplied with the source is `https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf`.
- Shortened outline v1.5.15: 11 December 2026, attached PDF 61 pages. Read alongside local v1.5.14 PDF and TeX. The new PDF's change section, Section 8 and Step 14 were inspected directly.
- The complete thirteen-hypothesis audit is `RUBINSTEIN-V2-13.md`, with an all-45 crosswalk in `COVERAGE.md`.

Source hashes are in `source-sha256.txt`. The original attachments are read-only inputs, not rewritten source files.

## Material still unavailable and therefore not claimed read

The official Montgomery and Vaughan preview is 58 pages and includes bibliographic metadata and the contents entry for Section 15.1 at page 463. It does not include the exact statement of Corollary 11.19 or Lemma 15.1. Consequently, both textbook comparisons remain PENDING, documented in `ATTRIBUTION.md`. Secondary reading reports and familiar outlines are not substituted for the book text.

## Review boundary

All Phase 7 source comparisons, exposition grades and external matches are self-review. The compact 4.35.0 project was not globally replayed. Focused small checks use Lean 4.33.1 and are not compact replay. No Prove2Me writes or authentication imports occurred.
