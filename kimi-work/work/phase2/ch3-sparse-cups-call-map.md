# ch3-sparse-cups: attempts 1 to 3

## Attempt 1: the non-return condition

- `SparseThickLetters.lean:253-260`: `C i` says no thick letter occurs among Frobenius steps $1,\dots,J$ after $i$.
- `SparseThickLetters.lean:257-260`: if a thick letter occurs after `stepBack(a)`, the next thick-free block of length $J+1$ is forced by the no-return condition. This converts a global three-term avoidance into bounded intervals over which the chart can be split.

## Attempt 2: applying the cut-window estimate

- `SparseThickLetters.lean:261-264`: apply `scaledCupBounds_of_cut_windows` to the two sizes and to the cut sequence described by those intervals.
- `SparseThickLetters.lean:199-251`: the cut-window lemma chooses a cut at least every $2J+1$ places and combines long-gap and kill-cokernel points with `25κ`, then $e=10^4X(J+1)$ with the numerical budget `he`.

## Attempt 3: exact remaining algebra

- `SparseThickLetters.lean:265-271`: `forall_or_exists_not` either locates the next required thick letter or supplies a thick-free interval. A geometric sum bounds the resulting local costs, while `sum_range_succ` banks the last cut.
- Keep INFERRED. The remaining explanation is the explicit packing and geometric-sum calculation at lines 261-271 and how its local `twoWindows` values reconcile to $10^4X(J+1)$. To prove this in prose requires a full table of the cuts and the local types of every point, not just the general sparsity intuition.
