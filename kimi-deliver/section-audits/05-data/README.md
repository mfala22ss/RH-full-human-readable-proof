# Section 5: Admissible data at sufficiently large scales

## Artifacts

- `section-05.pdf`: the 7-page formal review, with definitions, proofs, remarks and six numbered open dependencies.
- `section-05.tex`: the PDF source.
- `section-05.lean`: the independently compiled local companion.
- `section-05.zip`: all of these files, plus `README.md`, `VALIDATION.json`, final logs, seven rendered page images and the checksum manifest and verification output.

The PDF links to the compact declarations at commit 72fead1, to `deliver/phase7/paper.pdf` at pp. 29 to 34, and to `deliver/phase7/derivations.pdf` at bundle pages 321 to 326. The remaining-input register is at bundle page 473; the new supplement begins at bundle page 307. These earlier documents are documentary references, not additional proof authority.

## Review findings

1. The construction assigns $y=\log X$, $a=\varepsilon/6$ and $W=e^{ay}=X^a$. It then sets `D.logX = y`, `D.logB = W^6` and `D.logX_1 = W`. In particular, $W$ is neither $b$ nor $\log b$: $b=e^{W^6}$ and $\log b=W^6$.
2. The power-bracketing result supplies the rank intervals and the exact identity $2^s=m^{22}$. It does not assert uniqueness or a nearest integer power. The eventual scale inequalities establish $W>1$, which is needed for the subsequent monotonicity arguments.
3. The two prime-window applications are distinct. The first produces strictly separated primes $p_i$ with $10W^6\le\log p_i\le11W^6$. The second produces a prime $p$ with $\log p\in[U,U+\sqrt{W^6}]$ for $U\in[100W^6,2^s]$. Neither selection is identified with the parameter-record prime $P.d$; the latter enters the fixed modulus $Q=N_0P.d$.
4. The commutative-group identity for the principal cross product is checked in the companion. It does not prove multiplicativity of absolute ideal norm or the relation to the complex-multiplication conjugate, which are required to obtain $\pi_G\pi_G^*=g_0g_1$.
5. The Behrend construction supplies a finite set with the real cardinality lower bound $H^n/(nH^2)$, a separate non-three-term condition and specified cyclic-coset membership. The cardinality bound alone is not the complete returned statement.
6. The density computation gives
   $$Z_s\le q(A_sn2^nWH^2)\le(\#T)W^4\le(\#T)W^6,$$
   where $q=H^n/(nH^2)>0$. Division by the positive denominator $\log b=W^6$ gives $Z_s/\log b\le\#T$. The numerical model case checks only $q=1/2$, the displayed product $1600$ and the inequality chain $20\le1600\le10^8\le10^{12}$; it does not construct admissible data.

## Numbered open dependencies

- **Open dependency 3.1. Norm of the principal product.** One must carry the ideal-group cross product to its generator, with multiplicativity of absolute ideal norm and the appropriate relation to the complex-multiplication conjugate. These calculations are used at `src/New/Data/DataExist.lean:79-83` and by the field `norm_piG` at `src/New/Data/AdmissibleData.lean:43`. The elementary class-group identity alone does not establish the norm decomposition.
- **Open dependency 6.1. The analytic proof of the prime-window theorem.** The eventual ranges and congruences use `exists_prime_modEq_one_log_mem` at `src/Lib/Analytic/Primes/AuxiliaryPrimes.lean:69-72` through its interface. Its analytic proof is not independently reconstructed.
- **Open dependency 6.2. Primary textbook attribution of prime windows.** Montgomery and Vaughan Corollary 11.19 has not been checked in the primary book against the uniform eventual statement for $4\mid M$, $k>1$, $M^k\le W^A$, $U\in[W,W^A]$ and $\log p\in[U,U+W]$. The available contents preview does not settle that comparison.
- **Open dependency 6.3. Sphere and absolute ideal norm factorization.** The elementary construction behind `exists_large_sphere`, its quadratic-norm computation and the absolute ideal norm factorization are not reconstructed as self-contained ordinary proofs. Required source inputs include `exists_three_term_free` at `src/New/Data/DataExist.lean:20` and the norm calculation at lines 79 to 83.
- **Open dependency 6.4. Filling and nonzero row-space construction.** The admissible-data existence statement does not imply positive row dimension. The filling input used at `src/New/Endgame/ShortAndEnough.lean:173` is separate from the rank intervals and density comparison.
- **Open dependency 6.5. Independent replay and library verification.** No global compact Lean 4.35.0 replay, full `lake build` or main-theorem axiom printout was performed. Only the elementary companion was compiled with installed Lean 4.33.1.

These dependencies describe what remains external to this review. They are not counterexamples to the cited declarations, and they do not assert that any cited statement is false.

## Companion verification

The six companion declarations are `Section05.cross_principal_of_same_class`, `window_modulus_multiple_of_four`, `tower_power_identity`, `scalar_log_bound`, `density_model_first_equality` and `density_model_order`.

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/05-data/section-05.lean
(cd deliver/section-audits/05-data && sha256sum -c SHA256SUMS)
```

Actual Lean result: exit 0, under Lean 4.33.1 with commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. The first three reports use only `propext`; the other three use only `propext`, `Classical.choice` and `Quot.sound`. The companion does not import the compact project and does not establish the analytic prime window, norm factorization, general Behrend construction or nonzero row space.

The rebuilt PDF has no overfull boxes, underfull vboxes, fatal errors, missing glyphs, unresolved references, duplicate destinations or rerun warnings. It has **1 underfull hbox**. All 19 checked font rows are embedded. The extracted text has no prohibited terminology or em or en dash, apart from the required literal axiom identifier `Quot.sound`. All seven pages were rendered from the final PDF, and pages 5, 6 and 7 were visually checked.

The pinned compact source is unchanged. This review is local mathematical self-review, not independent referee approval, and its six open dependencies remain explicit.
