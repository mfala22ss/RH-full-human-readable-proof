# ch3-low-jumps: attempts 1 to 3

## Attempt 1: cup orthogonality and depth constants

- `ExponentTheorems.lean:56-63`: `mem_cupOrthogonal_of_scaledCupBounds` turns a scaled cup bound into the required orthogonality statement for `crysCocycles`.
- `FewLowJumps.lean:35-95`: `relLength_deepConstants_le` tracks how raising depth changes the deep constants and charges $A r+B n$ for $r$ total and $n$ low jumps.
- `FewLowJumps.lean:101-145`: `exists_relLength_deepConstants_le` evaluates the depth choices, giving $(2a+1)n_i+3(W+1)r_{i-1}+6a n_{i-1}$. The costs count low jumps twice and ordinary jumps once, not arbitrary cohomology.

## Attempt 2: the total bound and use in the theorem

- `FewLowJumps.lean:148-163`: `exists_scaledCupBounds_few_low_jumps` sums the per-letter bounds to $11\sum_i(n_i(a+1)+r_i(W+1))$. The inner pairing proof uses only points at cuts and the no-multiple-near condition.
- `ExponentTheorems.lean:76-86`: `KummerChart.few_low_jumps` transports the relative length bound from $\mathbb Z_p$ to $O$, using `length_restrictScalars`, `length_eq_of_surjective residue_surjective` and `length_eq_finrank`.

## Attempt 3: verdict

Keep INFERRED. The exact unresolved input is `universalSide.exists_scaledCupBounds_few_low_jumps` and its proof in `FewLowJumps.lean:148-163`, which packages deep-constants and cup-product facts into one module $V$. To make the explanation complete one must derive the per-letter depth choices and the conversion of their lengths into cup bounds, not just quote `ScaledCupBounds`.
