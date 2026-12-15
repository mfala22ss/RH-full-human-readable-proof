# spine-one-sided: attempts 1 to 3

## Attempt 1: instantiate the data and move the window

- `Main.lean:149-156`: `filter_upwards` uses `exists_data` and the polar window lemma at both moduli. The coefficient is `towerDeg / #thick`.
- `Main.lean:157-158`: choose `u= D'.logX₁` in the window $[10^6\log x,(10^6\log x)^2]$, obtaining $R_{N_0}(x_1)-(towerDeg/\#thick)R_1(x_1)\le e^{-10^6\log x}$. Replacing `logX₁` by $u$ preserves `scale`.

## Attempt 2: use $(\star)$ and the remainder identity

- `Main.lean:160-162`: `remainder_eq` splits $D'.mR/(D'.mD'.a\#thick)+$window error into exactly the left-hand side of $(\star)$. The algebraic sum has the error at the original $x$ and the error at $x_1$.
- `Main.lean:163-165`: `star_inequality` bounds the first term by $(\log b)^2\mathcal B/(m a\#thick)$, while the window supplies $e^{-10^6\log x}$.

## Attempt 3: unfinished data hypothesis

- `Main.lean:166-167`: `le_of_hasLogBound` turns this into $x^{8\varepsilon-1/2}$, using $\log b=x^\varepsilon$, $m\asymp\sqrt x$, and the thick-place cardinality bound.
- Keep INFERRED. The final algebra and the remainder identity are mapped, but this entry calls `exists_data` at `Main.lean:151`, and its final numerical obligations at `DataExist.lean:90-108` are unresolved. Remainder identities do not remove that dependency.
