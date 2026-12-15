# spine-polar: attempts 1 to 3, all mapped

## Attempt 1: polar structure definitions

- `PolarLandau.lean:22-27`: `IsPolar` requires measurability, an exponential majorant, the Laplace representation for $\Re s>2$, analyticity of $(s-1)\Phi(s)$ for $\Re s\ge1$, and the residue limit at every $\rho$ in the right half-plane.
- `PrimeError.lean:75`: measurability follows from the finite lambda sums.
- `PrimeError.lean:76-80,96-98`: the candidate transform is $\Phi(s)=(\operatorname{logDerivMean}(s)/s-\kappa)/(s-1)$, and the required analyticity follows from nonvanishing of `entireL` in the relevant half-plane.
- `PrimeError.lean:79-80`: the growth bound $|\lambdaSum|\le2e^v$ from line 45 and the triangle inequality give the required $O(e^v)$ majorant with constant $|\kappa|+5$.

## Attempt 2: exact transform and residue calculation

- `PolarLandau.lean:43-45`: `laplace_pow` supplies $\int_0^\infty t^k e^{-st}\,dt=k!/s^{k+1}$.
- `PrimeError.lean:100-109`: identity `e r` changes variables in the Laplace transform of `lambdaSum`.
- `PolarLandau.lean:51-53`: `LSeriesHasSum_mul_vonMangoldt` identifies the same $L$-series with the difference of logarithmic derivatives of `entireL`, including the principal-character pole at $s=1$. Applying it to $\xi$ and its quadratic twist produces `e 0` and `e 1`.
- `PrimeError.lean:105-111`: subtracting the two identities, expanding `primeError` and using `linear_combination ... e 1 / s - e 0 / (s - 1)` gives the advertised Laplace representation.
- `PrimeError.lean:86-94`: the residue limit is evaluated term by term using `tendsto_sub_mul_logDeriv_entireL` at line 64 of `PolarLandau.lean`; the orders occur in the same order as in the statement, while the remaining rational factors tend to $\varphi(M)s(1-s)$.

## Attempt 3: why the constant $\kappa$ is legitimate

- `PrimeError.lean:76,81-85`: the analytic continuation is real on $(2,\infty)$. Using `ext` and `im_ofReal.eqOn_zero_of_preconnected_of_eventuallyEq_zero` shows that the candidate continuation differs by the real constant $\kappa$ at $s=1$.
- All steps in the construction are now accounted for. The proof does not use or replace an explicit-formula target. It uses the exact finite prime sums and the project’s analytic continuation lemmas.

Set CHECKED.
