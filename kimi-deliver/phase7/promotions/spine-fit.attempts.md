# `spine-fit` attempt and verification log

## Scope and source

- Direction: `spine-fit`, assignment index 7.
- Inspected target: `src/New/Selmer/FitTwistsExist.lean:24-65` in `.scratch/grh-lean/grh-compact`.
- Verified pinned commit: `72fead102f663d5c7a407964a13dc0cf9d977207`.
- Target SHA-256 when read: `8eb6bdec7a061ab94554f1a7522349353611744b4dd1d438eb9b8cc6ea73c79f`.
- Read the required Section 3 standard, the three Phase 6 reports, and the v1.5.15 comparison. The external outline is not used as a proof dependency.
- No compact source, prior phase record, other member file, or deliverable was edited. No Prove2Me write or authentication import occurred.

## Lean check attempt 1: successful

Command:

```bash
{ lean --version; lean FitChecks.lean; } 2>&1 | tee FitChecks-attempt1.log
```

Result: exit status 0. The only output was:

```text
Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)
```

The module-independent check imports only Mathlib. It proves the arbitrary finite-prime valuation-log bound, the geometric bound at most two, the common denominator normalization, the class-log regrouping, and a decimal-free toy ratio bound. It does not import a compact module and is not a Lean 4.35 replay.

## Added expansion check: two failed repairs, then success

After the initial successful check, I added `rowBudget_sum_expansion` to check equation (E) as an abstract real-algebra identity.

1. First expansion run, logged in `FitChecks.log`: exit status 1. The `ring` tactic left two grouped finite sums unequal to five separated sums. The exact complete unsolved goal is retained in that log. Its diagnostic begins `Try this: [apply] ring_nf` and `The ring tactic failed to close the goal`, followed by the full expression with `∑ x_1 ∈ T` and `∑ x ∈ T`.
2. Second expansion run, logged in `FitChecks-repair2.log`: exit status 1. The exact diagnostic was `FitChecks.lean:43:11: error: `simp` made no progress`. A redundant second `sum_add_distrib` rewrite attempt was rejected.
3. Third expansion run, logged in `FitChecks-repair3.log`: exit status 0. I replaced simplifier ordering with induction over the finite set. In the insertion case, `Finset.sum_insert`, ring normalization, and `linear_combination ih` prove the identity. The only output was the Lean 4.33.1 version line.

The successful final file therefore includes the full expansion check as well as all initial checks. No further proof-repair attempt is permitted or needed.

## Numerical toy attempt 1: failed and retained

Command:

```bash
python3 toy_fit.py 2>&1 | tee toy_fit-run.log
```

Result: exit status 1. The exact terminal error was:

```text
  File "/workspace/nucleus/work/projects/p-1ad494e3cd4b4ad2a8f04dd7034fbd5d/repo/.ultramath/smxoxhta6/m7/toy_fit.py", line 31, in <module>
    lambda_loss = v_p(lambda_integer, p)
                  ^^^^^^^^^^^^^^^^^^^^
  File "/workspace/nucleus/work/projects/p-1ad494e3cd4b4ad2a8f04dd7034fbd5d/repo/.ultramath/smxoxhta6/m7/toy_fit.py", line 7, in v_p
    assert n > 0
           ^^^^^
AssertionError
```

Cause: the toy used integer subtraction for the lower endpoint. With $b_1=h_2=1$ it produced the interval starting at $-29$, included zero in the product, and made the valuation input zero. The source uses natural-number truncated subtraction, whose lower endpoint is zero. The full traceback is retained in `toy_fit-run.log`.

## Numerical toy attempt 2: successful

Repair: changed only the lower endpoint calculation to `max(0, b1 - 30 * h2**3)` and documented the natural truncation.

Command:

```bash
python3 toy_fit.py 2>&1 | tee toy_fit-run2.log
```

Result: exit status 0. The script wrote `toy_fit.json` and checked all assertions. The resulting exact valuation is $v_2(2!\,31!)=27$, the toy row budget is $112000002.25$, and the computed real denominator contribution is $77632485.78229503$.

Conservative repair count: two failed Lean repair attempts and one failed numerical repair attempt, exactly the cap of three. The third Lean run and the second numerical run succeeded.

## Final checks

- `FitChecks.lean` and `toy_fit.py` contain no `sorry`, `admit`, `native_decide`, or custom axiom declaration.
- No global compact build was run. The documented expected memory is 24 GB; `free -h` reports 15 GiB total memory and no swap in this VM.
- The first report draft had a nonexistent `Part 2.5` cross-reference, removed during read-back before submission. A source-range audit also corrected the odd-class declaration range to lines 69-134.
- All judgments in `spine-fit.report.md` are read self-review at its named dependency level, not independent referee approval.
