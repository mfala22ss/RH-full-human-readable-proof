# spine-landau: attempts 1 to 3

## Attempt 1: select the good twist

- `OneSidedCriterion.lean:28-33`: instantiate `exists_entireL_quadTwist_ne_zero` at `|\rho.im|` and $\beta$. This yields a prime $d$ in the unit class and nonvanishing of every quadratic twist on $\Re s\ge\beta$, $|\Im s|\le|\Im\rho|$.

## Attempt 2: use the polar prime error

- `OneSidedCriterion.lean:33-38`: the hypothesis `h d e` gives both $d\equiv7\pmod8$ and $M$ coprime to $d$, plus the eventual one-sided estimate. `isPolar_primeError` supplies `IsPolar` with residues determined by orders of completed $L$-functions.
- `PolarLandau.lean:88-141`: `IsPolar.landau` proves $r(\rho)=0$ for $\Re\rho>\beta$ when real residues are nonnegative to the right of $\beta$ and the exponential one-sided estimate holds. It uses the auxiliary signed measure $\mu$, the maximal exponent conclusion of Landau's theorem, and Taylor expansion of the signed Laplace transform.

## Attempt 3: contradictions by logarithmic derivative

- `OneSidedCriterion.lean:33-38`: if $\widetilde L(\rho,\chi)=0$, `tendsto_sub_mul_logDeriv_entireL` make the corresponding order residue nonzero. Since it vanishes by Landau, the assumed zero is impossible. The two cases $\rho.re\le1$ and $1\le\rho.re$ are treated by the analytic continuation and the good quadratic twist.
- Keep INFERRED. Exact remaining input: the full `IsPolar.landau` argument in `PolarLandau.lean:88-141`, and its comparison with Montgomery-Vaughan Lemma 15.1 (source comment gives this reference but the actual proof has not been compared at W4). The good-twist selection and final logarithmic-derivative contradiction are mapped, but the Tauberian theorem itself is still a named tool.
