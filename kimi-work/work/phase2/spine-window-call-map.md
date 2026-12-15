# spine-window: attempts 1 to 3, all mapped

## Attempt 1: choose the auxiliary order and the contradiction form

- `OneSidedCriterion.lean:73-79`: apply `eventually_moment_le` simultaneously to $E$ and $E'$, choose $R>3$, then put $k=\lceil t^2/9\rceil$ and prove $t+tX+1\le e^{2t}$ for $0\le X\le e^t$.
- `OneSidedCriterion.lean:80-85`: suppose no such $u$ existed. Then every $v$ has $E(v)-XE'(v)>e^{-t}$. Adding two auxiliary exponentials produces a nonnegative integrand on $(0,\infty)$, so the full integral is nonnegative.

## Attempt 2: compute and dominate the three summands

- `OneSidedCriterion.lean:86-90`: split the integral into the two auxiliary exponential terms and the signed term. The `eventually_moment_le` bounds give factorial estimates with $R>3$; their real parts can be combined into exactly $k!(t+tX)/R^k$.
- The dominant exponential in the signed term is negative under the contradiction assumption. Choosing $k\approx t^2/9$ makes its factorial-and-exponential sheet at least three times as large as either auxiliary term because $k!/R^k$ dominates the polynomial $t^k$ while the relevant logs are bounded by constants.
- `OneSidedCriterion.lean:88-95`: `add_le_add_three` and `log_three_lt_d9` formalize the three-way comparison and contradict the nonnegativity established in attempt 1.

## Attempt 3: edge cases

- `OneSidedCriterion.lean:91-96`: outside the window the extra terms $(-Rv)e^{7t}$ and $(-v)e^{2t-t^2}$ dominate, so nonnegativity is not lost by restricting the contradiction. The case $v\ge-t$ is supplied by the polar exponential growth bound. Every step of the integral contradiction is therefore mapped.
