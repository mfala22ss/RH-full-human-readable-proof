# ch2-energy: attempts 1 to 3

## Attempt 1: link-energy decomposition

- `Moments.lean:105-107`: the goal is the energy over `fixingSet Sg D`, with the exact saving $1-b^{-4}$ and multiplier $1+9b^{-4}$.
- `CrudeEnergy.lean:180-187`: `energy_le_of_linkEnergy_le` gives $(1+b^{-4})^2w+b^{-12}C$ when cut link energy is controlled.
- `Moments.lean:108-116`: split the fixing set into pairs sharing all chosen-place values and pairs with at least one difference. The tail constants convert to $yS.mainEnergy$ with $y$ a power of $b$.

## Attempt 2: main-energy and correction terms

- `Moments.lean:111-120`: `IsAdmissible.besselEnergy_le`, `tailScale_pow_four`, and `energy_le_of_linkEnergy_le` yield the main multiplier and $b^{-6k\#Sg}$.
- `Moments.lean:121-130`: `ENNReal.tsum_prod` expands link-energy as the sum of pair energies. `exists_hasSum_cosetAmplitude` and `map_splitGram_latMiddle` reduce the computed determinant to zero for incoherent pairs; the level-prime/cardinality bound pays the remaining tail.

## Attempt 3: verdict

Keep INFERRED. The central `energy_le_of_linkEnergy_le` estimate and the following `tsum_subtype_support` calculation are only named. A full proof needs a term-by-term account of how common-frame pairs contribute main energy and why the cut bounds sum to exactly the displayed saving. This remains the precise obstacle to Theorem B's codimension bound.
