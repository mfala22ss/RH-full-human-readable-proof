# Section reviews 1 to 12: independent recheck, 16 and 17 December 2026

This is Claude Code's recheck of Kimi's journal-style section reviews in
[`kimi-deliver/section-audits/`](../kimi-deliver/section-audits/README.md). They were downloaded from
Kimi's Open Math workspace (`deliver/section-audits/`). The per-section zips are byte-identical
(SHA-256) to the copies the user supplied. Section 4 was added later the same day, with a new index and
the combined archive `journal-sections-01-04.zip`. Its copies of sections 1 to 3 are identical to the ones
already here, so that archive replaces `journal-sections-01-03.zip`. Sections 11 and 12 came later
still, as `section-11.zip` and `section-12.zip`. Each zip's contents are identical to the unpacked folder
supplied with it, and it is committed unchanged inside its section folder. Sections 5 to 10 followed on
17 December, as six zips, together with Kimi's 12-section index. They were checked and committed the same
way. These versions replace the pre-journal section 1 review
committed in `12a794a`. That review is still in git history, and its Lean companion is byte-identical
to the new one.

## What was checked

| Check | Section 1 | Section 2 | Section 3 | Section 4 | Section 11 | Section 12 |
|---|---|---|---|---|---|---|
| Kimi's `SHA256SUMS`, checked in place in this repo | 14 / 14 OK | 14 / 14 OK | 14 / 14 OK | 16 / 16 OK | 15 / 15 OK | 15 / 15 OK |
| Companion compiles under the pinned Lean 4.35.0 and Mathlib, no errors or warnings | yes | yes | yes | yes | yes | yes |
| `#print axioms`: no `sorryAx`, no custom or native axiom | yes | yes | yes | yes | yes (8 reports) | yes (16 reports) |
| `sorry`, `admit`, `axiom`, `native_decide` in the companion | none | none | none | none | none | none |
| Hidden Unicode (bidi, zero-width) or embedded instructions in the text | none found | none found | none found | none found | none found | none found |
| Em or en dash in the PDF text | none | none | none | none | none | none |
| Cited source files and line ranges exist at `72fead1` | 33 refs, 15 files | 27 refs, 15 files | 14 refs, 8 files | 18 refs, 7 files | 30 refs, 8 files | 30 refs, 7 files |
| Named declaration within 3 lines of the cited line | 18 yes, 2 no | 15 yes, 2 no | 9 yes, 0 no | 13 yes, 1 no (correct: see below) | all checked by hand: correct | all checked by hand: correct |

| Check | Section 5 | Section 6 | Section 7 | Section 8 | Section 9 | Section 10 |
|---|---|---|---|---|---|---|
| Kimi's `SHA256SUMS`, checked in place in this repo | 17 / 17 OK | 18 / 18 OK | 18 / 18 OK | 15 / 15 OK | 17 / 17 OK | 14 / 14 OK |
| Companion compiles under the pinned Lean 4.35.0 and Mathlib, no errors or warnings | yes | yes | yes | yes | yes | yes |
| `#print axioms`: only the standard three | yes (6 reports) | yes (9) | yes (9) | yes (8) | yes (12) | yes (9) |
| `sorry`, `admit`, `axiom`, `native_decide` in the companion | none | none | none | none | none | none |
| Hidden Unicode (bidi, zero-width) or embedded instructions in the text | none found | none found | none found* | none found | none found | none found* |
| Em or en dash in the PDF text | none | none | none | none | none | none |
| Cited source files and line ranges exist at `72fead1` | 27 refs, 8 files | 36 refs, 15 files | 23 refs, 6 files | 22 refs, 10 files | 38 refs, 14 files | 26 refs, 6 files |
| Cited line says what the sentence claims | correct | 1 slip (below) | 1 slip (below) | correct | correct | correct |

\* The text extracts for sections 7 and 10 contain the private-use characters U+F8EB, U+F8ED, U+F8F6 and
U+F8F8. They sit around displayed formulas such as `|θj,cv(t)|`, and they are the top and bottom pieces of
tall parentheses as the PDF text extractor renders them. They are not hidden text.

The reviews in sections 5 to 10 describe each declaration in mathematical words rather than by its Lean
name. So the citation check read each sentence beside its cited line, by hand where a name match could
not decide. Sections 5 and 7 also cite single lines inside proofs, such as the choice of `n` in
`exists_data` at `DataExist.lean:52`; those were read the same way.

Kimi compiled the companions under Lean 4.33.1 with an unpinned Mathlib. This recheck uses the compact
edition's own toolchain:

| Item | Value |
|---|---|
| Toolchain | Lean 4.35.0 (commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), arm64 macOS |
| Mathlib | `56a005855ea17e0b0958f73ec801ae140b0a1679`, the revision pinned by [grh-compact at `72fead1`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact) |
| Command | `lake env lean -DautoImplicit=false section-0N.lean`, run inside the grh-compact checkout |
| Exit code | 0 for all twelve |

The output, copied exactly:

```
'Section01.covolume_cancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section01.critical_line_of_reflection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section01.epsilonAtFourFifths_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section02.covolume_rho_nonpos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section02.inverse_square_eq_inverse_squared' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section02.partner_residue_identity' depends on axioms: [propext, Quot.sound]
'Section02.partner_cap_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section02.tower_power_identity' depends on axioms: [propext]
'Section02.top_thick_ratio_le_log' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section03.nonzero_complex_modulus_can_differ' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section04.window_contradiction_of_three_thirds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section04.moment_scalar_envelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section04.polar_difference_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section04.imag_at_one_of_continuity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section04.critical_line_of_reflection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section05.cross_principal_of_same_class' depends on axioms: [propext]
'Section05.window_modulus_multiple_of_four' depends on axioms: [propext]
'Section05.tower_power_identity' depends on axioms: [propext]
'Section05.scalar_log_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section05.density_model_first_equality' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section05.density_model_order' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.jet_size_of_log_nonpos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.finite_zpow_prod_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.finite_zpow_prod_log' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.heightPerRow_cancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.positivePart_class_weight_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.potential_strict_decrease' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.enough_forms_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.small_sieve_polynomial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section06.tail_power_absorption' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.corrected_density_initial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.corrected_density_large' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.reciprocal_re_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.taylor_coefficient_signs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.three_lines_exponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.nonsquare_pair_exponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.nonsquare_time_absorption' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.real_residue_zero_of_both_signs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section07.bad_prime_count_division' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section08.exchange_index' depends on axioms: [propext, Quot.sound]
'Section08.exchange_nonzero_before_division' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section08.ribet_normalizer_evaluation' depends on axioms: [propext, Quot.sound]
'Section08.zero_smul_of_unit_eq_zero' depends on axioms: [propext, Classical.choice]
'Section08.unit_factor_of_mul' depends on axioms: [propext]
'Section08.square_law_cancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section08.exchange_unit_phases' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section08.exchange_weight_identity' depends on axioms: [propext, Quot.sound]
'Section09.twist_loss_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.sparse_exponent_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.sparse_geometric_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.root_output_normalization' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.root_output_nonpos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.root_cross_inequalities' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.low_jump_coefficient_bound' depends on axioms: [propext, Quot.sound]
'Section09.crude_sqrt_cancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.fit_valuation_log_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.fit_geometric_log_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.rowBudget_sum_expansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section09.comparison_volume_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.gram_determinant_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.reciprocal_ratio_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.reciprocal_volume_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.formal_volume_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.comparison_nonzero_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.crude_sign_control' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.two_scale_normalization' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.crude_dimension_cancel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section10.neg_six_fifth_product_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section11.missing_dimension_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section11.star_bound_from_family' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section11.unit_class_squared' depends on axioms: [propext, Quot.sound]
'Section11.rhoEpsilon' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section11.rho_epsilon_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section11.exponential_substitution' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section11.prime_error_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section11.star_denominator_nonzero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.RiemannZetaZerosOnLine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.DirichletLNonvanishingRightOfHalf' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.DirichletLZerosOnLine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.PrimitiveDirichletLZerosOnLine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.epsilon_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.rho_epsilon_example' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.class_self_mul' depends on axioms: [propext, Quot.sound]
'Section12.class_is_unit' depends on axioms: [propext, Quot.sound]
'Section12.parameter_mod_eight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.parameter_congruences' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.entireLModel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.ordinary_zero_to_entire_model' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.changeLevel_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.zeta_statement_of_mathlib' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.critical_strip_of_zeta' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section12.primitive_of_general' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Errors found in Kimi's files (recorded, not edited)

| # | Where | What it says | What is true at `72fead1` | Effect |
|---|---|---|---|---|
| 1 | [index README](../kimi-deliver/section-audits/README.md), "Source authority" | commit `72fead102f683d5c…` | the commit is `72fead102f663d5c7a407964a13dc0cf9d977207` (`f663`, not `f683`) | A typo in the index only. Every link inside the section files uses the correct hash. |
| 2 | [Section 1 PDF](../kimi-deliver/section-audits/01-introduction/section-01.pdf), the admissible-data paragraph | `m_mem`, `r_mem` and `g_mem` are "at" `src/New/Data/AdmissibleData.lean:27` | [`m_mem` line 31, `r_mem` line 32, `g_mem` line 42](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/AdmissibleData.lean#L31-L42); line 27 is the field `g` | Imprecise location. The fields exist and say what the section claims. |
| 3 | [Section 2 PDF](../kimi-deliver/section-audits/02-architecture/section-02.pdf) and its README, open dependency 5.1 | `norm_schurJet_le` at `src/New/Curve/JetDivisibility.lean:57` | [line 57 opens the lemma's docstring; the lemma is declared at line 65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Curve/JetDivisibility.lean#L57-L65) | Minor: the link lands on the same lemma's documentation. |

The other two "not found within 3 lines" hits (one in section 1, two in section 2, counted with the above)
are false positives: one citation names a companion theorem, not a source declaration, and one is a
docstring range like item 3.

Section 4: the one "no" is `LFunction_changeLevel`, cited at `src/New/Main.lean:174`. Line 174 begins the
proof of [`New.grh`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L174-L190),
and the lemma is used at line 180 inside that proof, which is what the text says ("as recorded in the proof
at"). The constants in the same remark, $N_0 = 18480q$ and the class $9240q - 1$, match lines 177 to 182.
Slip 1 (the `f683` hash) is still present in the section 4 version of the index.

Sections 11 and 12: every one of the 60 citations names a file and line that exist at `72fead1`. The
automatic name match missed some, and each miss was read by hand. In every case either the line opens the
named declaration's documentation, or the text names a range ("line 32 and lines 36 to 42") that contains
it. No slips were found.

## Slips in sections 5 to 10

| # | Where | What it says | What is true at `72fead1` | Effect |
|---|---|---|---|---|
| 4 | [Section 6 PDF](../kimi-deliver/section-audits/06-upper-bound/section-06.pdf), the height-per-row definition | "as at `src/New/Columns/SizeEstimates.lean:16`" | [line 16 is a `variable` declaration; `heightPerRow` has its docstring at line 18 and is defined at line 20](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/SizeEstimates.lean#L16-L21) | The link lands two lines early. The definition says what the section claims. |
| 5 | [Section 7 PDF](../kimi-deliver/section-audits/07-analytic-components/section-07.pdf), the open dependency on deeper twist applications | "`ZeroFreeTwist.lean:140` and lines 165 to 206" | [line 140 is `intros; positivity`, the end of the preceding proof; `zero_density_quadTwist` begins at line 142](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L140-L149) | The link lands two lines early. |

## Kimi's 12-section index

The index committed now is Kimi's 12-section version, unchanged. It corrects slip 1 (it gives
`72fead102f663d5c…`). Its section titles, folder names and open-dependency counts (3, 3, 4, 6, 6, 6, 7,
6, 8, 3, 4 and 3) match the section folders and the `opendep` environments in each review. 36 of its 37
links resolve. The 37th is the combined archive `journal-sections-01-12.zip`, which was not delivered.
The combined archive for sections 1 to 4 is kept.

## Duplicates

The copies of sections 1 to 4, 11 and 12 in the 17 December delivery folder, and its
`journal-sections-01-04.zip` and `README-2.md`, are byte-identical to the files already committed, so
they were not added again. The delivery's `journal-sections-01-04/` folder holds the same four sections,
each with its zip. Across all twelve sections, the only identical content between files is
`lean-version.txt` (the same 106-byte Lean version line in each).

A hash scan of the whole repository finds 121 groups of identical files elsewhere. All are in Kimi's
phase 5 to 7 deliveries and working folders (for example a legacy copy of a phase 5 report kept under
phase 6 and phase 7, and 38 empty files, 36 of them logs). They were left in place, because the phase deliveries are kept
as delivered and phase 7's `SHA256SUMS` lists its copies.

## Does the section 12 companion match the source?

The four statement definitions in `section-12.lean` (`RiemannZetaZerosOnLine`,
`DirichletLNonvanishingRightOfHalf`, `DirichletLZerosOnLine`, `PrimitiveDirichletLZerosOnLine`) are
character for character the bodies of
[`src/Statements.lean` lines 3 to 16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Statements.lean#L3-L16).
`entireLModel` has the same branches as
[`entireL`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/General/NumberTheory/QuadField.lean#L31).
`zeta_statement_of_mathlib` proves only that Mathlib's `RiemannHypothesis` implies the compact
statement. It does not prove either one. The companion's theorem counts (eleven theorems and five
definitions) agree with its README. Section 11's count (seven theorems and one definition) agrees with its README too.

Kimi's open dependency 3.7 (both sections) asks for a full compact Lean 4.35.0 build and axiom reports
for the main declarations. That was not done here either: the local checkout has 125 of its 794 source
modules built, and `Main` is not among them. Sutherland and Molnár report having done that replay
independently (see the repository README).

## Does the section 1 companion match the source?

`covolume_cancellation` takes as hypotheses the four facts that
[`star_inequality`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121-L146)
uses. ESTABLISHED by the recompile above: from them it derives the first `calc` step in the source:

| Companion hypothesis | Source fact (src/New/Main.lean) |
|---|---|
| `hback : -(H - m*R + L) ≤ b^2 * x^99` | `crude`, line 128 |
| `hn : d - n ≤ 4 / b^2 * d` | the missing-dimension share, line 138 |
| `hdelta : delta ≤ 5 * d * log(1 + b^2) * B` | `index`, bound at line 122 and used at line 138 |
| `hlower : d*(H - 3L) ≤ n*(H - m*R + L) + 2*delta` | `integral_forms_long`, line 134 |
| conclusion `m*R ≤ 4L + 4x^99 + 10 log(1 + b^2) B` | line 143 |

`critical_line_of_reflection` has the logical shape of
[`New.zeros_on_line`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L194-L196),
with the functional equation taken as a premise. It does not prove the functional equation.

## What the companions do and do not show

ANALYSIS: each companion checks one section's elementary algebra or logic: the covolume cancellation,
the partner and tower identities, the thickness ratio, in section 3 a single counterexample, and in
section 4 the one-third window comparison, the moment envelope, the polar subtraction, the imaginary-part
limit at 1 and the reflection step, in section 11 the star-inequality cancellation and the
prime-error division, and in section 12 the parameter congruences and the statement wrappers. They
take the deep inputs as hypotheses, and Kimi lists those inputs as open dependencies (3, 3, 4, 6, 4 and 3). None of
the companions imports the compact project, so none checks a source declaration directly. That link is
made by the citations above, which were checked by line. The reviews are Kimi's self-review. They are
not a referee's report, and they are not a new proof of RH or GRH.
