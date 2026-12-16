# Section 7: One-sided transforms and quadratic twists

## Artifacts

- `section-07.pdf`: the 8-page review, with definitions, proofs, remarks and seven numbered open dependencies.
- `section-07.tex`: the PDF source.
- `section-07.lean`: the separately compiled companion.
- `section-07.zip`: these files, README, validation metadata, final logs, eight page images and hash verification output.

The PDF links to the exact compact declarations at commit 72fead1. It refers to `deliver/phase7/paper.pdf`, pp. 39 to 44. The extended Landau report is at `deliver/phase7/derivations.pdf`, bundle pages 224 to 228; the archived twist normalization starts at bundle page 142. These older reports are documentary rather than proof authority for this package.

## Review findings

1. The corrected Landau density uses $K=\max(1,|C|e^{2Y})$. On the large interval, the eventual upper bound on $E$ makes $E(v)e^v\le e^{\beta v}$. On the initial interval, the exponential majorant is used with $v\le Y$ instead. The residue-sign hypothesis is not needed for this positivity.
2. The positive transform is $K/(s-\beta)-\Phi(s)$. Its punctured residue limit is $-r(\rho)$, not $r(\rho)$. The endpoint argument requires both $\operatorname{re}r(a)=0$ and $\operatorname{im}r(a)=0$ before concluding $r(a)=0$.
3. At a possible endpoint pole, Taylor coefficients have sign $(\sigma-z)^k(-v)^k=((z-\sigma)v)^k$. Tonelli contrasts their finite sum with the infinite integral whose nonintegrability defines the endpoint.
4. The prime-error residue has an order-difference numerator and $\varphi(M)s(1-s)$ as denominator. Nonvanishing at real part at least $1$ is treated separately; inside the target strip, a zero supplies a strictly positive untwisted order after the good twist removes the other channel.
5. Three lines uses $F(z)=\Gamma_j(z)^2-\Gamma_j(z)L(z,\chi)\mathcal Mf(z)$. Both boundary estimates are retained. If $\lambda=(2\operatorname{re}s-1)/3$, then $r\ge1/2+9\eta$ gives $\lambda\ge6\eta$ and $4\eta-\lambda\le-2\eta$.
6. The Jacobi mean-square separates square and nonsquare pairs. The exceptional parameterization is convergent because every variable carries exponent $1+2\eta$; after Pólya-Vinogradov, the nonsquare pair exponent is $1+\eta/2$.
7. Each bad prime contributes at least $T^{2\eta}$ to the tail sums once $x^\eta>K/c^2$. Summing and dividing gives the density bound $2CT^{2-\eta}$, with $T=\sqrt{Mx}$, and finally $2CM^{1-\eta/2}x^{1-\eta/2}$ up to a fixed-constant interpretation. The bad set counts primes, not zeros with multiplicity.

## Numbered open dependencies

- **Open dependency 2.5. Primary comparison with Lemma 15.1.** The precise statement and normalization of Montgomery and Vaughan's Lemma 15.1 has not been checked in the primary book. The available preview does not include it; that includes any comparison with Widder, II Theorem 5b. This is a bibliographic dependency, not an identified gap in the internal source expansion.
- **Open dependency 2.6. General analytic theorem library.** The moment-generating analyticity, integral differentiation, meromorphic identity, removable-singularity, Taylor and Tonelli theorems used at `src/Lib/Analytic/Landau/PolarLandau.lean:107-136` are applied through their source interfaces rather than independently redeveloped here. The prime error's polar construction at `src/New/Endgame/PrimeError.lean:69-111` also remains separate.
- **Open dependency 3.3. The prime-error polar construction.** `isPolar_primeError` requires the logarithmic-derivative mean at $1$, the power-integral identities and the removable normalization at $1$. Its exact output is used, but its proof is not completely reconstructed here.
- **Open dependency 4.3. Gaussian theta and interpolation inputs.** Mellin absolute convergence, the theta functional equation, the endpoint comparison, nonvanishing Gaussian Mellin factors and the three-lines implementation are still deeper inputs. The real exponent identity does not establish them. Their source starts at `src/Lib/Analytic/DirichletTheta/MellinTheta.lean:62` and `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:25`.
- **Open dependency 4.5. Pólya-Vinogradov and the summable reductions.** `norm_sum_jacobiSym_le`, `ZeroFreeTwist.lean:73-87`, includes a nonprincipal-character construction under the nonsquare conditions. Absolute convergence, square-pair parameterization and interchange of sums with integrals are not all replayed here.
- **Open dependency 5.3. Primitive reduction, primitive twists, reciprocity and progressions.** The primitive reduction, primitive/nonprincipal twist arguments, Euler-factor descent, quadratic reciprocity signs and divergence for arithmetic progressions, at `ZeroFreeTwist.lean:140-206`, remain deeper applications external to this local numerical review.
- **Open dependency 5.4. Independent replay and documentary coverage.** No global compact Lean 4.35.0 build or main-theorem axiom printout was run. The older reports are self-review, not independent proof verification.

These are dependency scopes, not counterexamples and not statements that a cited declaration has failed verification.

## Companion verification

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/07-analytic-components/section-07.lean
(cd deliver/section-audits/07-analytic-components && sha256sum -c SHA256SUMS)
```

Actual result: exit 0 under Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Nine declarations compile with no proof placeholders or `native_decide`, and every axiom report contains only `propext`, `Classical.choice` and `Quot.sound`. They cover the density on both intervals, denominator normalization, Taylor signs, interpolation, Jacobi exponents, time absorption, real-residue vanishing and density division. They do not import the compact project and do not establish its analytic constructions.

The rebuilt PDF has no overfull boxes, underfull vboxes, fatal errors, missing glyphs, unresolved references, rerun warnings or duplicate destinations. It has **6 underfull hboxes** from declaration-rich paragraphs. All 21 font rows are embedded, and all eight pages were rendered from the current PDF and visually inspected at the endpoint, prime-criterion, interpolation and bad-prime calculations. The extracted text has no prohibited wording or em or en dash, apart from the required literal axiom identifier `Quot.sound`.

The compact source is unchanged, and no Prove2Me write or credential operation was performed. This is local self-review, not independent referee approval.
