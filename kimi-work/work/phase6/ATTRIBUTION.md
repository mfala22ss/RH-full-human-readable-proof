# Current attribution ledger

`VERIFIED` means a primary text was compared at a named theorem or page, not that the external theorem is substituted for the Lean proof. `PENDING` means a required comparison is incomplete. `NOT_NEEDED` means the displayed derivation is expanded from the Lean source itself. These labels do not alter the mathematical exposition grades.

## PENDING

### `spine-data`

Compare `exists_prime_modEq_one_log_mem` with the primary statement of Montgomery and Vaughan Corollary 11.19. Match eventual uniformity, $k>1$, $M^k\le W^A$, $4\mid M$, and $\log p\in[U,U+W]$. The expanded constructor at `DataExist.lean:52-108` remains valid at this declared input level. Lack of a full primary-book comparison must not be presented as a missing local algebraic derivation.

### `spine-landau`

Compare `IsPolar.landau` with Montgomery and Vaughan Lemma 15.1, using the exact compact hypotheses from `PolarLandau.lean:34-36,88-89`:

- $\beta>0$.
- $E$ is measurable and $|E(v)|\le C e^v$ for every $v\ge0$.
- $\Phi$ is meromorphic and equals $\int_0^\infty E(v)e^{(1-s)v}\,dv$ for $\Re s>2$.
- $(s-1)\Phi(s)$ is analytic on $\Re s\ge1$.
- For every $\rho$ with $\Re\rho>0$, the punctured limit of $(z-\rho)\Phi(z)$ is $r(\rho)$.
- For every real $x>\beta$, $\Re r(x)\ge0$.
- Eventually $E(v)\le e^{(\beta-1)v}$.
- The conclusion is $r(\rho)=0$ whenever $\Re\rho>\beta$.

Track the corrected measure $K e^{\beta v}-E(v)e^v$, its complex moment-generating function, endpoint supremum and residue normalization. The secondary formulations in Banks and Rubinstein do not discharge this exact primary-source comparison. No book wording is supplied from memory.

## VERIFIED background comparisons

- `ch1-behrend`: Shapira Theorem 1, author PDF pages 1-2, was compared with `DataExist.lean:20-36`. Its integer-set formulation differs from the cyclic-coset Lean statement, so the local sphere proof is used instead.
- `ch1-quad-twist`: Jutila Theorem 2, page 193, was compared with the zero-density argument. Its character family, exponent and normalization differ from the Lean declaration, so no direct application is asserted.

## NOT_NEEDED after direct expansion

- `ch3-exchange`: the compact top standard exchange, one-plane descent and equal-rank nonvanishing argument are expanded rather than replaced by Gan, Qiu and Takeda. Their work remains background, not a direct dropped-in premise.
- Entries without a required external premise: their source declarations are cited at exact Lean locations rather than attributed to an invented theorem number. A no-citation label is not literature verification.

## Version correction

The old `deliver/phase5/ATTRIBUTION.md` still listed `ch3-exchange` under PENDING even though the accepted Phase 5 report and entry ledger later closed its local expansion and changed its attribution to NOT_NEEDED. This file records the final position: only the two Montgomery and Vaughan comparisons above remain PENDING. The old file is preserved as evidence, not edited retroactively.
