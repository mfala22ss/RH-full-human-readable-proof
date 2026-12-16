# Section 4: Analytic reduction

## Artifacts

- `section-04.pdf`: the 6-page formal review, with definitions, proofs, remarks and six numbered open dependencies.
- `section-04.tex`: the PDF source.
- `section-04.lean`: the independently compiled local companion.
- `section-04.zip`: all of these files, plus `README.md`, `VALIDATION.json`, final logs, rendered sample pages and the checksum manifest and verification output.

The PDF links to the original compact declaration at commit 72fead1, to `deliver/phase7/paper.pdf` at pp. 9 to 29, and to `deliver/phase7/derivations.pdf`. Its polar and window reports occur at bundle pages 447 and 463; the one-sided construction is at bundle page 338 and the dependency register at page 471. The new supplement begins at bundle page 307.

## Review findings

1. The Laplace transform subtraction gives $D/(s-1)-D/s=D/(s(s-1))$, with both nonzero denominator hypotheses explicit.
2. The two transformed sums use distinct factors, $s-1$ and $s$. The character correction subtracts one after the character sum, not once per character.
3. At $ho=1$, the separate analyticity and identity argument gives $H(1)=0$ and a zero punctured limit. This point is not established by substitution into $arphi(M)ho(1-ho)$.
4. Quadratic twists remove the opposite-sign channel; no positivity is assigned to the untwisted function merely because a suitable twist exists.
5. In the second-scale argument, the common lower bound, both outside-window cases and every factorial moment are retained. The strict comparison uses one additional positive unit in the moment envelope, so the contradiction does not rely on two compatible non-strict inequalities.
6. The functional-equation wrapper uses $s\mapsto1-s$. The final Riemann formula excludes $s=1$ and $-2(n+1)$, with no extra hypothesis $0<\Re s<1$.

## Numbered open dependencies

- **Open dependency 6.1.** The analytic continuation, nonvanishing at real parts at least $1$, logarithmic-derivative limits, partial summation and exponential variable change are not given independent ordinary proofs in this review. Cited interfaces: `src/Lib/Analytic/Landau/PolarLandau.lean:52,58,64` and `src/New/Endgame/PrimeError.lean:69`.
- **Open dependency 6.2.** The full integrated quadratic-twist density proof supporting the twist choice is not reproduced. Target: `exists_entireL_quadTwist_ne_zero`, `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193`.
- **Open dependency 6.3.** Dominated differentiation and the removable-singularity Taylor estimate behind the moment lemma are used as named inputs. Target: `IsPolar.eventually_moment_le`, `src/New/Endgame/OneSidedCriterion.lean:41`.
- **Open dependency 6.4.** The exact primary comparison for Montgomery and Vaughan Lemma 15.1 is not complete. Target: `IsPolar.landau`, `src/Lib/Analytic/Landau/PolarLandau.lean:88`, with its signs and endpoint conventions.
- **Open dependency 6.5.** The ordinary-mathematical treatment of gamma-factor nonvanishing and primitive/imprimitive ordinary and gamma-completed functions remains to be expanded. Target wrapper declarations: `src/New/Main.lean:194,200`.
- **Open dependency 6.6.** No global compact Lean 4.35.0 replay, full `lake build`, or global axiom printout of the main theorems was performed.

These dependencies are distinct scopes of proof, not counterexamples to the compact declarations and not claims that the cited states are false.

## Companion verification

The five companion theorems cover strict one-third comparison, the scalar envelope, the transformed subtraction, the local imaginary-part limit and the logical reflection only. They do not establish the accompanying Dirichlet-series, moment-density or functional-equation inputs.

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/04-analytic/section-04.lean
(cd deliver/section-audits/04-analytic && sha256sum -c SHA256SUMS)
```

Actual Lean result: exit 0, under Lean 4.33.1 with commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Every axiom report uses only `propext`, `Classical.choice` and `Quot.sound`.

The PDF has no fatal errors, missing glyphs, unresolved references, duplicate destinations or rerun warnings. It has 4 overfull and 6 underfull hboxes. No overfull or underfull vboxes occur. All checked fonts are embedded. Its extracted text has no prohibited terminology or dashes of the disallowed forms, apart from the exemption of the literal axiom identifier `Quot.sound` required by `STYLE.md`.

The compact source is not edited, and this local review is not independent referee approval. Actual box warnings and open analytic dependencies are deliberately retained rather than hidden in an aggregate verdict.
