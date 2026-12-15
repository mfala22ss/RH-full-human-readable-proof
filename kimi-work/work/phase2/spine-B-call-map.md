# spine-B: attempts 1 to 3

## Attempt 1: row nonvanishing and filling

- `FillingTheorem.lean:22-45`: `ramifiedColumns_fill_rows` gives, for each proper subspace, a translate with the stated dimension loss.
- `FillingTheorem.lean:45-47`: specializing to the whole space proves `finrank_rows_ne_zero`, hence $D.rowDim>0$.
- `FillingTheorem.lean:13-43`: the proof uses `Fits.exists_translate_finrank_comap_le`, `finrank_rows_le_mass`, `ramifyingOp_finrank_comap_and_short` and level-prime measure positivity.

## Attempt 2: codimension bound

- `ShortAndEnough.lean:173-180`: apply `exists_few_translates` to `D.ramifiedColumns_fill_rows`. This returns $t$ and the almost-spanning dimension bound, with $\#t\cdot finrank(Column)\le5 rowDim\cdot\log(1+b^2)$.
- The one-sided Poisson, sieve and energy inputs described in W1 feed this `exists_few_translates` bound.

## Attempt 3: verdict

Keep INFERRED. The precise remaining step is the proof of `exists_few_translates` and its energy bound: `CrudeEnergy.lean:180-187` plus `Moments.lean:121-130`. The last line of `ShortAndEnough.lean` is straightforward, but the second-moment input that proves almost spanning has not been derived in prose.
