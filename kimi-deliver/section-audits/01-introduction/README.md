# Section 1: Introduction and the covolume comparison

## Separate files

- `section-01.pdf`: the 4-page simplified soundness review, with the source and document map.
- `section-01.lean`: the independently compilable local companion.
- `section-01.tex`: the PDF source.
- `lean-check.log`: the actual Lean output and its three axiom reports.
- `lean-version.txt`: the installed Lean version and commit.
- `VALIDATION.json`: the measured PDF, Lean and scope checks.
- `sha256-verify.txt`: the output of the checksum verification.
- `gates/`: final PDF log, extracted text, embedded-font report and sample-page images.

## Mathematical result of this review

Section 1 passes as a **conditional overview**. Its central two-sided cancellation is sound when its named premises hold. The source scale has genuine positive side conditions: the Lean check makes $d>0$, $b>0$ and $x>0$ explicit instead of incorrectly deriving positivity of $b^2x^{99}$ for arbitrary real $x$.

The reflection check formalizes only the logical step $\rho\mapsto1-\rho$ plus half-plane exclusion. The analytic functional equation, ordinary/gamma-completed conversion, gamma-factor behavior and principal-pole handling remain explicit source dependencies.

The review found no internal mathematical error in the introduction. It identifies two editorial issues: stale text about unaudited Rubinstein v2 hypotheses and an outdated description of the derivations bundle. These are not mathematical counterexamples.

## References used

- Guided paper: `deliver/phase7/paper.pdf`, Section 1, pp. 4 to 5.
- Evidence archive: `deliver/phase7/derivations.pdf`; the Phase 7 supplement begins at bundle page 307 and has 175 pages.
- Pinned compact source: `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`, especially `src/Statements.lean`, `src/Main.lean`, `src/New/Main.lean:121-204`, `src/New/Data/AdmissibleData.lean:23-30`, `src/New/Endgame/PrimeError.lean`, `src/New/Endgame/OneSidedCriterion.lean`, `src/New/Exchange/OneSquare.lean:59-134` and `src/New/Rows/RowVolume.lean:37-58`.

The PDF maps detailed component reports to their supplement and bundle pages. These locations are references, not claims that the reports are independently refereed.

## Reproduce the local checks

From the project root:

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/01-introduction/section-01.lean
(cd deliver/section-audits/01-introduction && sha256sum -c SHA256SUMS)
```

Actual Lean result: exit 0 under Lean 4.33.1, commit `819816b2e0a3bf405af45ae5c7af2491d8f5bee6`. All three named proof obligations print exactly `[propext, Classical.choice, Quot.sound]`.

The companion imports installed Mathlib only. It imports no compact module and replays no compact theorem. No global compact Lean 4.35.0 replay, main-theorem axiom printout, independent expert referee or new RH/GRH theorem is claimed.

The PDF compiled twice with LuaLaTeX. Its final log reports zero fatal errors, overfull or underfull boxes, unresolved references, missing glyphs or rerun requests. All checked fonts are embedded. Extracted PDF text has no em or en dash. These are build checks, not mathematical referee approval.
