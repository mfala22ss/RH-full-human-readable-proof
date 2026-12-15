# ch2-seesaw: attempts 1 to 3, all mapped

## Attempt 1: integrability before any interchange

- `RallisFormula.lean:157-158`: rapidity of $f$ and $y$ supplies the product integrability needed for the lift and descent periods.
- `RallisFormula.lean:159-163`: `L` is defined as a continuous linear map. `strongIntegral` packages the product-quotient integral in the same form used by `periodPairing`.

## Attempt 2: density and evaluation on matched kernels

- `RallisFormula.lean:159-161`: `denseRange_polyVector.induction_on` reduces the desired identity to polynomial vectors, with the one-dimensional scalar line closed because it is finite dimensional.
- `RallisFormula.lean:164`: choose $\alpha$ and $\beta$ with the real convolution given by `h.exists_lift_eq_realConv Q`.
- `RallisFormula.lean:165-167`: `H` rewrites the integral as $\int\alpha(r)\beta(r)\,dr$. Expanding `L`, pulling finite sums out of integrals and using `realConv` prepares both orders of integration.

## Attempt 3: the two integral swaps and the constant

- `RallisFormula.lean:170`: `integral_integral_swap` is applied in both directions, with the integrability established in attempt 1.
- `RallisFormula.lean:171-172`: the matched-kernel identity `hM` is applied to the inner integral and identifies the same scalar family $c_o$. Thus the whole period is the claimed multiple of $c_o$, with $\beta=\int\alpha\beta$.
- `RallisFormula.lean:148-156` supplies exactly the hypotheses consumed by these steps. No nonvanishing claim is made about the seesaw chain or about $\beta$.

Set CHECKED.
