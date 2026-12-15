# ch2-root: attempts 1 to 3

## Attempt 1: basic objects and filtration

- `RootLemma.lean:22-28`: `stepanov_count` proves $E\,\#\kappa(W)\le\deg\Phi$ when $\Phi$ is nonzero and every linear factor has multiplicity at least $E$.
- `RootLemma.lean:55-72`: the Gauss filtration and its substitution errors are defined. Substitution remains in filtration level $t$ and differs from the original polynomial only at level $t+1/20$.
- `RootLemma.lean:92-99`: construct the swapped transvection, root variables and exponent data, with the positivity $\omega>0$ from $q>1$ and the weight interval.
- `RootLemma.lean:113-119`: the Gauss-filtration bounds `A` and `D` are obtained using Frobenius congruences.

## Attempt 2: how the degree estimate is forced

- `RootLemma.lean:121-133`: `S` and `V` show that every required linear factor divides sufficiently many coefficients of the specialized polynomial. The `have` at line 135 makes the inequality `E\,\#\kappa(W)` explicit with $E=\operatorname{weight}(e,\alpha)$.
- `RootLemma.lean:136-143`: the degree resulting from `stepanov_count` is compared with the target weight, and the remaining coefficients vanish at the additional roots using `D`.
- The positive sign of the weight comparison is what yields nonpositive excess. This explains why the weight interval $[2/5,8/5]$ matters rather than treating it as a numerical decoration.

## Attempt 3: unfinished elementary expansion

Keep INFERRED. The unexpanded step is the chain of implications at `RootLemma.lean:121-143`, especially the hypothesis `hj` in `V` and the final use of `D` to obtain nonvanishing at the extra roots. A complete proof needs a coefficient-by-coefficient calculation in `MvPolynomial`, including `weight_single`, `mapDomain`, `hm`, and the explicit numerical comparison used in `stepanov_count`. Naming Frobenius and Stepanov is not enough to make that calculation a human proof.
