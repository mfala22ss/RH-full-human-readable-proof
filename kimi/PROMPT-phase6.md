# Phase 6 prompt for Kimi K3.1 Pro

Attach `docs/06-what-understanding-means.md` from this repo before pasting. Then paste everything
below the line into the same Kimi workspace.

---

Phase 5 is accepted as delivered: 15 EXPLAINED / 21 CHECKED / 9 INFERRED. Phase 6 has five steps,
in order. All earlier HARD RULES and the PAPER STANDARD still apply: no Prove2Me writes, no em or
en dashes, never guess a citation, theorem number or page.

The attached file is docs/06. Section 2c is the model explanation; Section 3 is the 8-part
standard. This is the standard EXPLAINED is graded against from now on.

## STEP 1. Compare with the other expositions (read before writing anything new)

Other people have written partial human-readable accounts of the same proof. Download and read:
- Rubinstein, "The Alpöge-Claude proof of the Riemann hypothesis explained for the Riemann zeta
  function" (265 pp, v2) and "An outline of the shortened proof" (61 pp, v1.5.15):
  https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- Banks, arXiv:2612.09198 (39 pp, Dirichlet L-functions).
- Adriazola, https://github.com/jimjamzola/RH-Alpoge-Reconstruction (JustRH 79 pp, canonical 117 pp).
Build `work/phase6/COVERAGE.md`: one row per our 45 entries, columns: our grade, Rubinstein
(section, proved / outlined / hypothesis), Banks (section), Adriazola (section, proved / landmine).
Then list:
(a) every one of Rubinstein's 13 numbered hypotheses and every Adriazola "landmine", with the
    entry of ours (if any) whose CHECKED or EXPLAINED derivation covers it, and whether ours
    really closes it (state lines checked) or not;
(b) any place where their text and ours disagree. Do not resolve a disagreement by assumption:
    go back to the Lean source and say which is right.
Cite them wherever we reuse an idea. If a source cannot be downloaded, say so; do not summarise it
from memory.

## STEP 2. Re-audit EXPLAINED against docs/06

For each of the 15 EXPLAINED entries, a table: the 8 parts, present / missing. Any entry missing
a worked example with real numbers or "what breaks without each hypothesis" goes back to CHECKED.
Report the corrected count.

## STEP 3. Close the last 9 INFERRED

List them by label and Lean file and lines first. Then same method as phase 5: smallest and local
first, 3 attempts then record in GAPS.md, small checks compiled, self-review notice kept.

## STEP 4. Turn the record into a paper

135 pages of pasted reports is a lab notebook, not a paper. Produce two documents:
1. `paper.pdf`: the readable proof, target 60 to 90 pages. Main text gives the argument chapter by
   chapter with each step's statement, idea and proof at journal density. Long bookkeeping goes to
   appendices. Every step keeps its Lean file and line reference and its grade.
2. `derivations.pdf`: the full phase 4 to 6 derivations, unchanged, as the evidence record.
Keep the PAPER STANDARD front matter, AI disclosure, "Preprint. Drafted with AI assistance; not
refereed." and a section "Relation to other expositions" built from STEP 1.

## STEP 5. Explain more of the spine

Bring further CHECKED spine entries to EXPLAINED (docs/06 Section 3), most-used steps first.
Two real ones beat ten thin ones.

## Report format

```
DELIVERED: deliver/phase6/ (n files, SHA256SUMS ok?)
ENTRIES: 45 / E EXPLAINED / N CHECKED / M INFERRED   (phase 5: 15 / 21 / 9)
EXPLAINED re-audit: k kept, j demoted (list)
COVERAGE: Rubinstein hypotheses closed by us: list (lines); landmines closed: list; disagreements: list
INFERRED closed this run: list with lines; still open: list
PAPER: paper.pdf pages, derivations.pdf pages, gates
ATTRIBUTION PENDING: list
LIMITS: self-review; Lean version of checks; sources not obtained
```
