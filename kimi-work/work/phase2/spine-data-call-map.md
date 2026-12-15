# spine-data: attempts 1 to 3

## Attempt 1: scales and prime windows

- `AuxiliaryPrimes.lean:69-104`: `exists_prime_modEq_one_log_mem` supplies the Siegel-Walfisz window used throughout. It is the project form of Montgomery-Vaughan Cor. 11.19, whose page and normalization must still be checked.
- `DataExist.lean:49-69`: choose $n$ and the auxiliary powers $2,3$ near $x$ and $5x$. Set $s=22(o+1)$, prove $s\le32x$, and choose $2^k$ in the required range.
- `DataExist.lean:70-78`: obtain $g$ with logarithm in the prescribed small window and verify all scale comparisons using $W=e^{x/6}$ and the eventual large-$x$ inequalities.

## Attempt 2: principal level and thick set

- `DataExist.lean:80-88`: choose $h+1$ prime-window pairs $I_i,J_i$ with every $I_iJ_i$ principal. The class-group pigeonhole at lines 41-45 gives $i\ne j$ with $I_iJ_j$ principal.
- `DataExist.lean:90-99`: apply `exists_three_term_free` to `placeOfInt(M+1)`. The sphere construction gives the thick set `T`, its cardinality lower bound and the three-term relation. This is a witness, not a vacuous assertion over an empty set.

## Attempt 3: unfinished inequality obligations

- `DataExist.lean:90-108`: the constructor packages scales, ranks, `T`, the two primes, `piG`, the principal product and all `Data` fields.
- Keep INFERRED. Exact unfinished work: the numerical obligations at `DataExist.lean:90-108`, which the code discharges by `and_intros`, `simpa [pow_succ']`, `grw [← le_sqrt_of_sq_le w2]`, and the final logarithm/power manipulations. Needed: a line-by-line derivation of these comparisons rather than the assertion that `grind` proves them. The most directly named gaps are the $r$ and $m$ intervals, the prime size bounds and the final `towerDeg/log b` inequality.
