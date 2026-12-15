# ch3-twist: attempts 1 to 3

## Attempt 1: auxiliary places and universal equations

- `TwistForRows.lean:20-23`: choose auxiliary places away from `badPlaces`, a suitable family for the representations, balanced objects, traces and local compatibility.
- `TwistForRows.lean:24-27`: invoke `exists_anticyclotomic_twist`, with first-order Selmer and ramification bounds and auxiliary $\ell$-data.

## Attempt 2: powers, avatars and Selmer certificates

- `TwistForRows.lean:28-31`: turn the constructed character into $\tau$ and identify $(\tau.pow n).invAvatar=\tau.invAvatar^n$.
- `TwistForRows.lean:32-38`: the auxiliary cyclic condition ensures $(\tau.pow n).Q$ has no vanishing first $m$ powers, giving membership in `MFoldTwist`.
- `TwistForRows.lean:39-44`: the twisting theorem returns an anticyclotomic inverse avatar and Selmer-length witnesses for each row, with the ramified ratio bound $9\,crudeUnit\,\log\ell$.

## Attempt 3: verdict

Keep INFERRED. The exact substantive input is `exists_anticyclotomic_twist` and its hypotheses preparation at `TwistForRows.lean:20-44`. Needed: a proof of the twisting theorem, not just a package of its outputs. This includes Selmer dualities, the universal system of equations, and why its local existence conditions are met by the chosen rows and places.
