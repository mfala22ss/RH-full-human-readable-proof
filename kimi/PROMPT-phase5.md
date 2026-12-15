# Phase 5 prompt for Kimi K3.1 Pro

Paste everything below the line into the same Kimi workspace that holds `work/phase4/STATUS.md`.

---

You finished the phase 4 swarm: 8 reports accepted, 4 support CHECKED (spine-data, spine-volume,
ch1-quad-twist, ch3-one-square), 4 stay INFERRED (spine-landau, ch2-energy, ch3-ribet,
ch3-exchange). The guide was not regenerated. Phase 5 has five steps. Do them in order.
Every HARD RULE and the PAPER STANDARD from PROMPT-phase2.md and PROMPT-phase3.md still apply,
including: no writes to Prove2Me, no em or en dashes, never guess a theorem number or citation.

## STEP 1. Export (do this first, it is quick)

Make `deliver/phase5/` with:
- all 8 `report.md` files and their check files from `.ultramath/smxoe4jkm/m1..m8/`, renamed by
  label (for example `spine-data.report.md`, `spine-data.checks.lean`);
- `work/phase4/STATUS.md`;
- `DECLINED.md`: the 6 "direction registrations declined" in the swarm, each with its text and
  the reason it was declined;
- `SHA256SUMS` over the folder.
Hidden `.ultramath/` folders are invisible to the user. Nothing counts as delivered until it is
in `deliver/`.

## STEP 2. Integrate

Apply the 4 promotions to the status database, then rebuild the guide (LaTeX and PDF) and the
blueprint. Run the PAPER STANDARD gates (latexmk twice, chktex, pdffonts, look at rendered pages).
Count the three grades SEPARATELY: EXPLAINED / CHECKED / INFERRED. Never write
"checked/explained". A step is EXPLAINED only if all 8 parts of docs/06 are present, including a
worked example with real numbers and "what breaks without each hypothesis". If none are, say
EXPLAINED = 0.

## STEP 3. Split mathematics from attribution

Add a separate field `attribution` (VERIFIED / PENDING / NOT NEEDED) next to the status.
A step whose proof is fully expanded from the Lean source is CHECKED on its own merits, even if
the matching textbook citation is not yet compared; the citation then goes in `attribution:
PENDING`. Apply this to spine-landau: its report expands PolarLandau.lean:88-136 in full and its
only open item is Montgomery and Vaughan Lemma 15.1. Promote it to CHECKED with attribution
PENDING ONLY if the report really leaves no mathematical step unexpanded; state which lines you
checked. If you cannot obtain the primary text, do not paraphrase it from memory: write the exact
hypotheses a reader must match when they open the book.

## STEP 4. Close the residuals, smallest first

Work in this order and stop each one after 3 failed attempts (record why in GAPS.md):
1. ch3-ribet: the normaliser K and the module equality at RibetFirstOrder.lean:171-184. Local,
   no literature needed.
2. ch2-energy: packet hypotheses, local correlation and head-density normalisation, and the
   numerical sieve comparison at Moments.lean:131-182.
3. ch3-exchange: the top StdExchange period and cutoff analysis, the one-plane constant-term
   descent, and exists_equalRankThetaRatio_value. Split into three sub-entries and report each.
Use the same acceptance test as phase 4: every step mapped to file and line in the pinned compact
source, every inequality justified, small checks compiled.

## STEP 5. Explain the spine

Take the spine entries that are CHECKED and write them up to EXPLAINED with the 8-part standard,
in this order: spine-data, spine-volume, then the star inequality (Main.lean:121, using docs/06
Section 2c as the model). Quality over count: two real EXPLAINED entries beat ten thin ones.

## Report format (end of run)

```
DELIVERED: deliver/phase5/ (n files, SHA256SUMS ok?)
ENTRIES: 45 total / E EXPLAINED / N CHECKED / M INFERRED   (phase 2: 0 / 28 / 17)
ATTRIBUTION PENDING: list
RESIDUALS: ch3-ribet / ch2-energy / ch3-exchange (3 parts): closed or still open, with line ranges
EXPLAINED this run: list
DECLINED directions: 6, one line each
PDF: pages, gates passed or failed
LIMITS: what is self-review only, what Lean version the checks used
```
Remember: your verdicts are self-review. Say so in the PDF's front matter, and keep the
"Preprint. Drafted with AI assistance; not refereed." footnote.
