# Attempt log for ch3-height-nonneg

Scope: this run only. Source: pinned compact commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

## Exposition repair attempt 1: successful at the chosen dependency level

Read `Heights.lean` in full along with the direct import, field-extension dependency, cardinal dependency, rational product formula, and downstream consumer. Extracted the witness order, proved the shared normalized norm estimate on paper, selected the common cutoff, and completed the exact cancellation. The eight-part result is `ch3-height-nonneg.report.md`. Named imported deep inputs remain explicitly listed rather than being claimed as expanded.

No failed mathematical repair attempt was consumed on the residual itself.

## Preliminary witness probe: corrected tooling mismatch

A first structural probe using `PadicAlgCl` with only the installed Mathlib import lacked the compact development's surrounding prime instance context. It did not check the target theorem. I replaced only this structural probe's dependent isomorphism target with the complex field to expose the `choose` witness order. This probe is not used as a proof of `HeightLe.nonneg`, and the final report's mathematical statements come from the pinned source.

## Optional toy Lean check, draft 1: rejected

The first `HeightToyChecks.lean` draft left unsolved `padicValNat` arithmetic goals and failed to rewrite the sign in `log (-6 / 5)`. The displayed expression parses as negative six divided by five, not syntactically as the negation of six fifths. I replaced the valuation simplification with explicit `padicValNat.mul`, `padicValNat_self`, `padicValNat_primes`, and `padicValNat.eq_zero_of_not_dvd` facts, and added an explicit sign equality.

## Optional toy Lean check, draft 2: rejected

The explicit valuation rewrites closed their goals, so two following `norm_num` commands produced `No goals to be solved` at lines 10 and 15. I removed exactly those redundant commands. There was no mathematical change.

## Optional toy Lean check, draft 3: passed

`lean checks/HeightToyChecks.lean` exited zero with empty diagnostics under Lean 4.33.1. `lean checks/HeightArithmeticChecks.lean` also exited zero with empty diagnostics. The version was printed before these final compilations and is stored in `checks/lean-version.log`.

Failure count against this residual: two failed drafts of the optional numerical toy check, below the cap of three. The final checks are module-independent and are not a pinned Lean 4.35.0 replay.
