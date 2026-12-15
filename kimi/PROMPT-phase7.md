# Phase 7 prompt for Kimi K3.1 Pro

Start a **new chat** in the same Open Math project (the old chats hit the size limit). Attach these
four files before pasting, then paste everything below the line:

1. `docs/06-what-understanding-means.md` (this repo). Kimi reported in phases 5 and 6 that it never
   received it; attach it in the chat itself this time.
2. Rubinstein, `zeta-paper_v2.pdf` (265 pp, revised 9 Dec 2026)
3. Rubinstein, `zeta-paper_v2.tex`
4. Rubinstein, `rh-outline.pdf` (v1.5.15, 11 Dec 2026, 61 pp)

Files 2 to 4 are from https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (downloaded 16 Dec
2026; the v2 link Kimi tried returned 404, the correct one is `zeta-paper_v2.pdf` on that page).

---

This is phase 7 of the readable-proof project. Your workspace already holds everything from
phases 1 to 6. Read `deliver/phase6/README.md`, `deliver/phase6/reports/RESIDUAL-WORK.md`,
`deliver/phase6/reports/GRADE-REAUDIT.md` and `deliver/phase6/reports/GAPS.md` first.

Phase 6 is accepted as delivered: **11 EXPLAINED / 27 CHECKED / 7 INFERRED**, paper.pdf 73 pp,
derivations.pdf 306 pp. All earlier HARD RULES and the PAPER STANDARD still apply: no Prove2Me
writes, no em or en dashes, never guess a citation, theorem number or page, self-review notice
kept, source pinned at lsernau/grh-lean, grh-compact, commit 72fead102f663d5c7a407964a13dc0cf9d977207.

Before STEP 1: confirm you can read the attached docs/06 by quoting the first line of its
Section 3 (the eight-part standard). If you cannot read it, say so and stop.

## STEP 1. Rubinstein v2: the 13 hypotheses (source now attached)

For each of the 13 numbered hypotheses in `zeta-paper_v2.tex` (Section "as:sec" and wherever each
is stated): exact label and section, full statement with quantifiers, and whether v2 gives a proof,
an outline, or takes it as an assumption. Then match it against the compact source: which of our 45 entries covers
it, with exact file and lines, and whether the definitions really agree (kernels, lattices, twists,
normalizations). Verdicts: CLOSED BY COMPACT (lines), PARTIAL (what differs), OPEN. A similarly
named Lean theorem is not a match. Write `work/phase7/RUBINSTEIN-V2-13.md` and update COVERAGE.md.
Also diff outline v1.5.15 against v1.5.14 and record any change that affects our entries.

## STEP 2. Repair the six demoted entries

GRADE-REAUDIT.md already lists the exact repair for each: `spine-polar`, `spine-crude`,
`spine-window`, `ch3-height-nonneg`, `spine-ratio-sq`, `spine-grh`. Do the listed repair, write the
full eight parts, recheck against the stated lines, and promote only if all eight are substantive.
Most-used first: `spine-grh`, `spine-polar`, `spine-window`, then the rest.

## STEP 3. Close the seven INFERRED

Use the exact blockers in RESIDUAL-WORK.md. Order, smallest first:
`ch3-twist` (TwistForRows.lean:20-44), `ch3-sparse-cups` (SparseThickLetters.lean:261-271),
`ch2-root` (RootLemma.lean:121-143), `ch3-lift-ratio` (LiftVolumeHeight.lean:47-101),
`spine-crude-rows` (CrudeRows.lean:211-247), `ch3-low-jumps` (FewLowJumps.lean:35-163),
`spine-fit` (FitTwistsExist.lean:27-65).
A named deep input (for example the global anticyclotomic twisting theorem) may stay a cited
input if the local argument around it is fully derived; say exactly which statement is assumed and
which Lean declaration establishes it. Three attempts per entry, then record in GAPS.md. Small checks compiled; no
`sorry`, `admit` or `native_decide`.

## STEP 4. The two pending attributions

`spine-data` (Montgomery and Vaughan, Corollary 11.19) and `spine-landau` (Montgomery and Vaughan,
Lemma 15.1). Confirm each against the book itself if you can obtain it. If you cannot, keep it
PENDING and say so; do not quote a page or statement from memory.

## STEP 5. Update the paper and build a referee packet

1. Update `paper.pdf` with every promotion. **No page target. Do not pad.** Shorter and complete
   beats longer. Keep the "Relation to other expositions" section, now with the v2 results.
2. Keep `derivations.pdf` as the evidence record, adding the phase 7 reports.
3. New `REFEREE-PACKET.md` (and PDF), at most 10 pages, for a human expert: the theorem chain in
   one page; every step still not EXPLAINED with its exact gap; every named deep input taken from
   outside (statement, the Lean declaration that establishes it, standard reference if one exists); the Lean version
   gap (checks on 4.33.1, project pins 4.35.0, no full replay); and 10 to 15 precise yes/no
   questions, each tied to a file and line.

## Optional, only if your sandbox has the resources

Replay the compact project on its pinned Lean 4.35.0 (`lake build` in grh-compact) and run
`#print axioms` on `riemannHypothesis` and `New.grh`. Report time, memory and the exact output. If
you cannot, say so; do not report it as done.

## Report format

```
DELIVERED: deliver/phase7/ (n files, SHA256SUMS ok?)
DOCS/06: read? (quoted line)
ENTRIES: 45 / E EXPLAINED / N CHECKED / M INFERRED   (phase 6: 11 / 27 / 7)
RUBINSTEIN V2: 13 hypotheses: closed by compact (list, lines) / partial (list) / open (list)
REPAIRED: promoted (list), still CHECKED (list, why)
INFERRED: closed (list, lines), still open (list, blocker)
ATTRIBUTION: Montgomery and Vaughan confirmed / pending
PAPER: paper.pdf pages, derivations.pdf pages, referee packet pages, gates
REPLAY: done (output) / not done (why)
LIMITS: self-review; Lean version of checks; sources not obtained
```
