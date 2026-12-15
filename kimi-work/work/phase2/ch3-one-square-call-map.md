# ch3-one-square: attempts 1 to 3

## Attempt 1: doubled exchange

- `OneSquare.lean:71-72`: apply `exchange_theorem` to the doubled space $U_1\oplus U_2$, using `weightedNorm_polyVector_ne_top` to choose a nondegenerate polynomial direction.
- `OneSquare.lean:73-79`: `exists_integrable_kernel_bound` supplies uniform integrability for the real convolution kernels.
- `OneSquare.lean:80-86`: sequential completeness of the closed scalar range yields $\kappa$ as a limit. This step does not prove $\kappa\ne0$.

## Attempt 2: convolution identity and each nonzero scalar

- `OneSquare.lean:87-101`: `Submodule.mul_induction_on`, `petersson_realConv_realConv` and `integral_prod_symm` turn up-then-down into down-then-up, while the real convolution identities preserve the constants.
- `OneSquare.lean:102-107`: `H` from exchange gives the nonzero $c$ and $|c|^2=C\,lValueProd$.
- `OneSquare.lean:108-112`: `apply_eq_mul_of_formRep_one` applies the constant separately along each edge, accounting for the character products by `hE`.

## Attempt 3: exact final packaging and its gap

- `OneSquare.lean:113-134`: `integral_integral_sum_eq` combines the finite partner sums; `exists_integrable_kernel_bound` controls every term. The formula from `H` gives $\kappa/c$ times the desired square law.
- Keep INFERRED. Needed: a full explanation of the sequential limit at lines 80-86 and the integral-sum-identification at lines 113-134, including why no term of the exchange product is lost. The fact that $\kappa$ is a limit means it can vanish without contradiction. This limitation is also carried into W5.
