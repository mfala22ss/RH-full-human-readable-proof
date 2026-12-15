# spine-fit: attempts 1 to 3

## Attempt 1: rows and representations

- `FitTwistsExist.lean:27-33`: `exists_row_for_all_twists` constructs the rank-one rows used by `LValueData`.
- `FitTwistsExist.lean:34-37`: `exists_hasRow_auxPair` constructs auxiliary-pair rows from each finite eigenspace.
- `FitTwistsExist.lean:38-43`: apply `exists_mFoldTwist_selmerLengthLe` to the union of these rows, with budget exponent the successor of $\lfloor r\,rowBudget\rfloor$.

## Attempt 2: budgets and fit conditions

- `FitTwistsExist.lean:44-55`: two finite-prime budget inequalities bound $\sum rowBudget\log\ell\le B_0$ and $\sum 9 crudeUnit\log\ell\le x^{999}$. Factorization converts these into logarithmic sums; the Selmer odd-class bound and class number/discriminant bounds absorb the field-degree term.
- `FitTwistsExist.lean:56-65`: `coprime_q_of_isAuxiliary` and `denominatorLe_rowBudget` package the denominator condition, followed by the ramified-value bound from `H`.

## Attempt 3: verdict

Keep INFERRED. The fit predicate and all budgets are located, but the substantive representation rows and odd-class Selmer bound remain external to the explanation. To prove the existence of the family, a human needs a proof of how these rows exhaust every good eigenspace and why their Selmer groups satisfy the common exponent and budget conditions.
