# Section reviews 1 to 4: independent recheck, 16 December 2026

This is Claude Code's recheck of Kimi's journal-style section reviews in
[`kimi-deliver/section-audits/`](../kimi-deliver/section-audits/README.md). They were downloaded from
Kimi's Open Math workspace (`deliver/section-audits/`). The per-section zips are byte-identical
(SHA-256) to the copies the user supplied. Section 4 was added later the same day, with a new index and
the combined archive `journal-sections-01-04.zip`. Its copies of sections 1 to 3 are identical to the ones
already here, so that archive replaces `journal-sections-01-03.zip`. These versions replace the pre-journal section 1 review
committed in `12a794a`. That review is still in git history, and its Lean companion is byte-identical
to the new one.

## What was checked

| Check | Section 1 | Section 2 | Section 3 | Section 4 |
|---|---|---|---|---|
| Kimi's `SHA256SUMS`, checked in place in this repo | 14 / 14 OK | 14 / 14 OK | 14 / 14 OK | 16 / 16 OK |
| Companion compiles under the pinned Lean 4.35.0 and Mathlib, no errors or warnings | yes | yes | yes | yes |
| `#print axioms`: no `sorryAx`, no custom or native axiom | yes | yes | yes | yes |
| `sorry`, `admit`, `axiom`, `native_decide` in the companion | none | none | none | none |
| Hidden Unicode (bidi, zero-width) or embedded instructions in the text | none found | none found | none found | none found |
| Em or en dash in the PDF text | none | none | none | none |
| Cited source files and line ranges exist at `72fead1` | 33 refs, 15 files | 27 refs, 15 files | 14 refs, 8 files | 18 refs, 7 files |
| Named declaration within 3 lines of the cited line | 18 yes, 2 no | 15 yes, 2 no | 9 yes, 0 no | 13 yes, 1 no (correct: see below) |

Kimi compiled the companions under Lean 4.33.1 with an unpinned Mathlib. This recheck uses the compact
edition's own toolchain:

| Item | Value |
|---|---|
| Toolchain | Lean 4.35.0 (commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), arm64 macOS |
| Mathlib | `56a005855ea17e0b0958f73ec801ae140b0a1679`, the revision pinned by [grh-compact at `72fead1`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact) |
| Command | `lake env lean -DautoImplicit=false section-0N.lean`, run inside the grh-compact checkout |
| Exit code | 0 for all four |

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
limit at 1 and the reflection step. They
take the deep inputs as hypotheses, and Kimi lists those inputs as open dependencies (3, 3, 4 and 6). None of
the companions imports the compact project, so none checks a source declaration directly. That link is
made by the citations above, which were checked by line. The reviews are Kimi's self-review. They are
not a referee's report, and they are not a new proof of RH or GRH.
