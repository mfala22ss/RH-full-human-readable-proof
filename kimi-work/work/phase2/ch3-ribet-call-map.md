# ch3-ribet: attempts 1 to 3

## Attempt 1: the normaliser and trace ideal

- `RibetCramer.lean:79-87`: `ribetNormaliser` is the determinant combination used for $\beta$.
- `RibetFirstOrder.lean:109-133`: build scalar/diagonal characters $\eta$, a common zero using $y_x-1$ a unit, nodal polynomials for the distinct character channels, and the span of all deviations $u_x(g)-1$.
- `RibetFirstOrder.lean:134-166`: the trace-ideal submodule $N$ is built with the character relation at $\tau(k)$, divisibility by $p$, and every deviation divisible by $U(g)-1$. Each named membership proof (`le`, `hg`, `hx`, `hK`, `hτ`, `hω`, `hW`) is used subsequently.

## Attempt 2: block determinant and fitting ideals

- `RibetFirstOrder.lean:167-191`: `exists_rows_addVal_det_le` produces the basis $B_0$ of prescribed determinant valuation and compatibility with $N$.
- `RibetFirstOrder.lean:192-217`: the block form $R$ makes the determinant of $M$ computed in two ways: block-diagonal on every $x\in\mathcal X$, while the fitting-ideal construction kills off irrelevant coordinates.
- `RibetFirstOrder.lean:200-230`: character-channel bounds `B` and `hb` are applied to give scalars on the character diagonal, and `exists_mem_fittingIdeal_block` supplies the fitting ideal certificates $\Gamma$ and their cost.

## Attempt 3: exact unfinished valuation expansion

- `RibetFirstOrder.lean:220-245`: `exists_ribet_element_cramer` supplies the Ribet element; the coefficient extraction `H` identifies the chosen coefficient with the determinant of the normaliser. The last equalities turn `addVal` of a product into the stated sum of lengths.
- Keep INFERRED. The unproved prose step is exactly the coefficient and valuation expansion `RibetFirstOrder.lean:167-245`, especially the fittings `B`, `Γ`, `M`, and the final use of `H`. Needed: a deterministic expansion of block-determinant, Fitting-ideal and Cramer-normaliser formulas with all character-channel losses, not merely a statement that Ribet's method applies.
