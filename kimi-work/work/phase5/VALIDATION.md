# Phase 5 final validation

## Grades and attribution

Counted separately from `work/phase5/entries-with-explanation-status.json`:

- EXPLAINED: 15
- CHECKED: 21
- INFERRED: 9
- Total: 45

Attribution is PENDING only for `spine-data` and `spine-landau`. `ch1-behrend` and `ch1-quad-twist` have VERIFIED background comparisons; `ch3-exchange` is NOT_NEEDED because its custom compact argument is expanded directly.

## PDF and web gates

- Main paper: 135 pages, built twice with `latexmk -xelatex`.
- Blueprint: 127 pages, built twice with the leanblueprint driver.
- Blueprint web build completed and was postprocessed to retain all 59 classified native graph edges. Expected 59, found 59, missing 0, unexpected 0.
- Internal blueprint HTML links: 184 checked, 0 missing targets.
- Fatal log patterns and `Missing character` diagnostics: 0 in both final paper logs and both final blueprint logs.
- Unresolved reference or citation searches: none found.
- Fonts: all rows report embedded fonts; paper 27 fonts, blueprint 17 fonts.
- Missing `chktex`: unavailable on this VM and therefore not claimed as passed.
- Rendered pages inspected: front matter, `spine-data`, `spine-volume`, exchange, and blueprint volume pages. Front matter contains `Preprint. Drafted with AI assistance; not refereed.` and the self-review disclosure.

## Residual closures

- `ch3-ribet`: normaliser `K` and module equality at `RibetFirstOrder.lean:171-184`, closed. `NormaliserModel.lean` passes with no placeholders.
- `ch2-energy`: packet, correlation/head-density, and numerical sieve residual at `Moments.lean:131-182`, closed. All three abstract checks pass with no diagnostics.
- `ch3-exchange`: all three required sub-entries closed: top standard exchange, one-plane descent, and equal-rank value. Six component reports and their checks were accepted after coordinator review, including one corrected normalization assertion.

## Step 5 explanations

- `spine-data`: EXPLAINED with constructor and scale/density computations.
- `spine-volume`: EXPLAINED with recurrence, zero-scalar branch, and determinant computations.
- `spine-star`: EXPLAINED with the full `New/Main.lean:121-146` derivation and numerical comparison. Its grade was already EXPLAINED; this run upgraded its proof.

## Limits

All Phase 4 and Phase 5 verdicts are self-review, not independent referee approval. Small checks ran under Lean 4.33.1. The pinned compact Lean 4.35.0 project was not replayed locally. Prove2Me was not written to.
