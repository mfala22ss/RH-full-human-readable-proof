# ch3-exchange: attempts 1 to 3

## Attempt 1: equal-rank and partner inputs

- `EqualRankValue.lean:160-180`: `exists_equalRankThetaRatio_value` gives a rapid datum and a nonzero equal-rank constant $C_0$.
- `EqualRankValue.lean:97-145`: `exchange_of_partners` gives the partner identity, with an $L$-value product whose rank index is explicit.
- `ExchangeTheorem.lean:22-24`: these two results supply the candidate scalar $C_0/C$ and the new rapid datum.

## Attempt 2: nonvanishing and local partner reduction

- `ExchangeTheorem.lean:25-27`: package the tame character as `SplitTameChar`. `lValueProdInt_pos` from `LargeSideConstantTerm.lean:31-33` shows positivity of the product, hence $c\ne0$.
- `ExchangeTheorem.lean:28-29`: simplification identifies the squared-norm formula claimed in the theorem.
- `ExchangeTheorem.lean:30-39`: construct the reduction section $\pi$ and the local lift datum, then apply `H` to obtain the exact partner identity and its proportionality.

## Attempt 3: verdict

Keep INFERRED. Every final assembly step is located, but the central `exchange_of_partners` identity is a deep Siegel-Weil input, not an algebraic cancellation that can be asserted from its name. Needed: the exact second-term identity, hypotheses and normalization corresponding to Gan-Qiu-Takeda, and a check of the different measures used on the two unitary quotients. This is also one of the eight W4 items.
