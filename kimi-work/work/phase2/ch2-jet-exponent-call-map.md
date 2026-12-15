# ch2-jet-exponent: attempts 1 to 3, all mapped

## Attempt 1: normalize the target and truncation

- `JetExponentBound.lean:152-163`: `lowColumns_lowBoxes_bounds` gives $kw\le lowBoxes\le kw+x^{60}$ and $lowColumns\le w+x^{60}$.
- `JetExponentBound.lean:171-174`: unfold `gain` and `jetExponent`, set $N=boxes(D.\kappa)$ and $u=a/(pm)$. Then $N=\#tops\cdot a+\sum_\sigma lowBoxes(j,\sigma)$ and $u\ge x^{60}$.
- `JetExponentBound.lean:177-179`: the truncation has at most $\log_pN+1$ terms, with $5\log_pN+5\le\log^2b$. The discarded geometric tail is charged to $4u(\log_pN+1)$ per place, hence $4fu(\log_pN+1)$ overall.

## Attempt 2: identify each sum

- `JetExponentBound.lean:181-188`: split the exponent into `couplingCount`, two local-ask terms, the top-place term, and the term at 1. Summing nonnegative geometric tails bounds them respectively by the predicted gain, the collision sum, the top-place contribution and the truncation cost.
- `JetExponentBound.lean:189-191`: the three cases of $\chi_K(p)$ translate $(1-\chi_K(p))/2$ into either no nonsplit increment or the full increment $\#(tops\cap ev)\cdot a/x_1$.

## Attempt 3: positivity of the truncated case

- `JetExponentBound.lean:193-201`: `lowColumns/lowBoxes` and monotonicity of $p^{-e}$ bound the uncontrolled summand by $u$, and the collision term is nonnegative. Therefore deleting the tail cannot reduce the right side by more than $4fu(\log_pN+1)$, which is at most $f(\log b)^2(a/p)/m$ after using $\log b\ge2$.
- Consequently the exact lower bound $jetExponent\ge gain/m-collision+topContribution-truncationCost$ follows. No larger claim about the full infinite sum is needed.
