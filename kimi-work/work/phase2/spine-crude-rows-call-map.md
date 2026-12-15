# spine-crude-rows: attempts 1 to 3

## Attempt 1: initial and terminal periods

- `CrudeRows.lean:23-46`: `exists_isTidy_integral_eq_gridPeriod` produces tidy data and a surjection $r$ identifying the lifted end period with the grid period up to a scalar.
- `CrudeRows.lean:120-154`: `exists_mul_endPeriod_mem_embValRing` clears end-period denominators by one integer bounded by $\exp(x^{99}b^2)$.
- `CrudeRows.lean:156-189`: `endPeriod_le` bounds untwisted end periods by $\exp(x^{200}b^2)\sqrt{B}\sqrt{B\prime}$.

## Attempt 2: transporting paths

- `CrudeRows.lean:63-117`: `hasRoute_succ` uses square laws and seesaw periods to pass from one path to the next at cost $4j+2$.
- `CrudeRows.lean:109-117`: iterating gives `gridPeriod_climb` at cost $2j^2$, which is later specialized to $2m^2$.

## Attempt 3: exact unfinished span calculation

- `CrudeRows.lean:191-247`: `span_isShort_eq_top` gives the short spanning set. The `δ` pairing calculation converts those vectors into vectors whose scaled twisted lifts are integral, while `endPeriod_le` gives untwisted norm bounds.
- Keep INFERRED. Exact unfinished work: the $\delta$ formula and the final square-root cancellation in `CrudeRows.lean:211-247`, which use the grid-period normalization. Needed: an explicit calculation of how grid periods, end periods and the `c(ϑ)/c(1)` rescaling interact. The uses of square law and seesaw are real, but the multiplicative normalization is not yet a readable proof.
