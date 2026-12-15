# Attribution standard

`VERIFIED` means a primary text was compared at a named theorem or page. It does not mean the external theorem is a drop-in replacement; differences are stated explicitly. `PENDING` means a required comparison is missing or incomplete. `NOT_NEEDED` means the displayed source derivation does not use an external theorem as a premise. These labels are independent of the mathematical exposition grade.

## PENDING

- `spine-data`: compare `exists_prime_modEq_one_log_mem` with the primary statement of Montgomery and Vaughan Corollary 11.19. Match the eventual uniformity, `k > 1`, `M^k <= W^A`, `4 | M`, and the interval `log p in [U,U+W]`.
- `spine-landau`: compare `IsPolar.landau` with Montgomery and Vaughan Lemma 15.1. The exact Lean hypotheses are recorded below because no unavailable book wording has been guessed.
- `ch3-exchange`: the compact top standard exchange, one-plane descent, and equal-rank nonvanishing declarations still need theorem-level source comparison or direct expansion. Gan-Qiu-Takeda is background, not a verified replacement.

## VERIFIED

- `ch1-behrend`: Shapira Theorem 1, author PDF pages 1-2, was compared. Its formulation differs from the fully quantified cyclic-coset Lean statement; the local sphere proof is used.
- `ch1-quad-twist`: Jutila Theorem 2, page 193, was compared. Its character family, exponent, and normalization differ from the Lean zero-density argument; no direct application is used.

## Exact hypotheses to match for Montgomery and Vaughan Lemma 15.1

From `PolarLandau.lean:34-36,88-89`:

- `beta > 0`.
- `E` is measurable and `|E(v)| <= C * exp(v)` for every `v >= 0`.
- `Phi` is meromorphic and, for `Re s > 2`, equals `integral_0^infinity E(v) * exp((1-s)v) dv`.
- `(s-1) * Phi(s)` is analytic on `Re s >= 1`.
- For every `rho` with `Re rho > 0`, the punctured limit of `(z-rho) * Phi(z)` is `r(rho)`.
- For every real `x > beta`, `Re r(x) >= 0`.
- Eventually, `E(v) <= exp((beta-1)v)`.
- The conclusion is `r(rho) = 0` whenever `Re rho > beta`.

The comparison must also track the corrected measure `K exp(beta v) - E(v) exp(v)`, the complex moment-generating function, the endpoint supremum, and the residue normalization. No primary wording for Lemma 15.1 is supplied from memory.
