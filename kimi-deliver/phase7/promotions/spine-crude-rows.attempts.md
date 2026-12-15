# Attempts and retained checks for `spine-crude-rows`

## Scope and source

- Target read at the required pinned source `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.
- Target proof read at `src/New/Exchange/CrudeRows.lean:191-247`; its actual earlier local dependencies and downstream use at `LongForms.lean:41-55` were also read.
- Required standard Section 3, the three Phase 6 reports, and `OUTLINE-V1.5.15.md` were read. The outline was not used as a substitute for the local argument.
- No compact Lean build was attempted. The compact `README.md:25` specifies Lean 4.35.0 and 24 GB memory. `free -h` showed about 15 GiB total here.
- `lean-version.log` records installed Lean 4.33.1. All new checks are module-independent and import only `Mathlib`; none is a compact replay.

## Independent Lean check, attempt 1

Command: `/usr/bin/time -f 'elapsed=%E maxrss=%MKB' lean CrudeRowsChecks.lean`, with output retained in `CrudeRowsChecks-attempt1.log`. Exit status was 1.

The exact failed diagnostics included:

```text
CrudeRowsChecks.lean:15:51: error: No goals to be solved
CrudeRowsChecks.lean:38:57: error: unsolved goals
...
⊢ 12 + log 64 * 2 = 12 + log 2 * 12
CrudeRowsChecks.lean:46:2: error: unsolved goals
...
⊢ (64 * rexp 6) ^ 2 ≤ 64 * rexp 6 * K
CrudeRowsChecks.lean:47:4: error: `dsimp` made no progress
```

The same log identifies a ring-normal-form failure associated with the second scalar calculation. These were check-code errors: a tactic ran after a goal had closed, `log 64` had not been expanded, and a local `let` abbreviation blocked one rewrite.

## Independent Lean check, attempt 2

After those focused repairs, the same command produced `CrudeRowsChecks-attempt2.log` and exited 1. Its exact remaining goals were:

```text
CrudeRowsChecks.lean:16:41: error: unsolved goals
...
⊢ eta * N * (beta / beta) * P = eta * (beta / beta * (N * P))
CrudeRowsChecks.lean:60:2: error: unsolved goals
...
⊢ K ^ 2 ≤ K * K
CrudeRowsChecks.lean:62:4: error: linarith failed to find a contradiction
...
a✝ : 22 < 12 * log 2 + 12
⊢ False
```

The first two were completed with the ordinary associativity and `pow_two` rewrites. The third exposed an actual overly ambitious toy claim in my check: the elementary estimate `log 2 <= 1` proves only `12 * log 2 + 12 <= 24`, not the proposed bound 22. I changed the compiled toy claim to the weaker 24. The separately computed decimal verifies the stronger value, but is not represented as a Lean proof of it.

## Successful runs

- Attempt 3: exit 0, retained in `CrudeRowsChecks-attempt3.log`. There was one unused-variable warning and no error. This checked the scalar delta algebra, zero-safe square-root cancellation, exponent identity, and the weakened numerical toy.
- Final warning cleanup: exit 0, retained in `CrudeRowsChecks-final2.log`. Its only output is the `/usr/bin/time` measurement, `elapsed=0:02.36 maxrss=6780292KB`; Lean produced no diagnostics. There were two failed repairs, within the cap of three.
- `crude_numeric.py` exited 0 and wrote `crude_numeric.json` and `crude_numeric.log`. It checks the rational delta value 308 on both sides, saturates the real inequality at `W = K^2 = 666643625.65224`, verifies the displayed logarithm, and checks `W <= exp 22` and `W <= exp 24` numerically.
- `SignatureProbe.lean` was only a local signature lookup for the installed square-root, logarithm, and division lemmas. Its output is retained in `SignatureProbe.log`; it is not evidence about compact declarations.

## Files and limitations

The main report is `spine-crude-rows.report.md`. All new files are in `.ultramath/smxoxhta6/m5/`. No compact source, earlier phase record, other member file, or deliverable was edited. No Prove2Me write or authentication import occurred.

This is self-review of a complete eight-part expansion at its named-input dependency level. It is not an independent referee verdict and not a kernel verification of `Data.crude_rows`. No previous Phase 5 evidence was promoted without checking the actual local dependency.
