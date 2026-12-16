# Section 1 soundness review: independent recheck, 16 December 2026

Recheck by Claude Code of Kimi's [section 1 companion](../kimi-deliver/section-audits/01-introduction/section-01.lean).
Kimi compiled it under Lean 4.33.1 with an unpinned Mathlib. This recheck compiles it under the compact
edition's own pinned toolchain.

| Item | Value |
|---|---|
| Toolchain | Lean 4.35.0 (commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`), arm64 macOS |
| Mathlib | `56a005855ea17e0b0958f73ec801ae140b0a1679`, the revision pinned by [grh-compact at `72fead1`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact) |
| Command | `lake env lean -DautoImplicit=false section-01.lean`, run inside the grh-compact checkout |
| Exit code | 0; no errors, no warnings |
| Checksums | 12 of 12 files match Kimi's [`SHA256SUMS`](../kimi-deliver/section-audits/01-introduction/SHA256SUMS) |

Output, verbatim:

```
'Section01.covolume_cancellation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section01.critical_line_of_reflection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Section01.epsilonAtFourFifths_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## Does the companion match the source?

`covolume_cancellation` takes as hypotheses the four facts that
[`star_inequality`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121-L146)
uses, and proves the source's first `calc` step from them:

| Companion hypothesis | Source fact (src/New/Main.lean) |
|---|---|
| `hback : -(H - m*R + L) ≤ b^2 * x^99` | `crude`, line 128 |
| `hn : d - n ≤ 4 / b^2 * d` | the missing-dimension share, line 138 |
| `hdelta : delta ≤ 5 * d * log(1 + b^2) * B` | `index`, bound at line 122 and used at line 138 |
| `hlower : d*(H - 3L) ≤ n*(H - m*R + L) + 2*delta` | `integral_forms_long`, line 134 |
| conclusion `m*R ≤ 4L + 4x^99 + 10 log(1 + b^2) B` | line 143 |

`critical_line_of_reflection` is the logical shape of
[`New.zeros_on_line`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L194-L196)
with the functional equation taken as a premise; it does not prove the functional equation.

ANALYSIS: the companion checks the algebra of section 1 and nothing deeper. Its hypotheses are exactly
what later sections must supply, so it is a check of one step, not of the whole proof.
