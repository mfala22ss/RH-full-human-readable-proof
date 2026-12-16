# Section 6: Short forms and enough translates

## Artifacts

- `section-06.pdf`: the 8-page journal-style review, with definitions, proofs, remarks and six numbered open dependencies.
- `section-06.tex`: the PDF source.
- `section-06.lean`: the separately compiled local companion.
- `section-06.zip`: these files, `README.md`, `VALIDATION.json`, final logs, all eight rendered page images and the checksum manifest and verification output.

The PDF links to the compact declarations at commit 72fead1. It refers to `deliver/phase7/paper.pdf` at pp. 34 to 36. Supporting reports in `deliver/phase7/derivations.pdf` are the expanded Theorem B argument at bundle pages 335 to 338, the numerical energy residual at bundle page 242 and the crude scale expansion at bundle page 424. Those documents record earlier exposition; they do not replace the pinned declarations or an independent proof.

## Review findings

1. The factorial correction uses $\log(\Omega/g)\le0$. Positivity alone would not give the coefficient comparison.
2. The exact finite-sum identity separates $h_{\mathrm{main}}-m\operatorname{rem}$ from the level correction. After cancellation, the remaining term is
   $$\#\mathcal T\left(m\left(1+\frac{\log a}{2}\right)+a\left(G+\frac{15}{2}\log b\right)\right).$$
   Its comparison with $\mathcal B$ is retained as Open dependency 2.3 rather than inferred from definitions.
3. The scalar for Theorem A is one rational $q=\prod \ell^{g_\ell}$. Its logarithm and all local absolute values come from the same exponents $g_\ell$. The companion checks positivity and the logarithmic product identity, but not the local index theorem.
4. Theorem A distinguishes its particular spanning set from the collection $\mathcal D_{\mathrm{int}}$ of all integral ramified columns. The local conclusion is determinant-controlled `IndexLe`, not unqualified integrality under arbitrary translations.
5. Theorem B uses an inclusion-maximal span under a logarithmic potential constraint, not a maximum of that scalar potential. Spread is instantiated on `Data.Column`, not on the ramified-column subtype, and $\eta=b^{-2}$ gives $\log(1+\eta^{-1})=\log(1+b^2)$.
6. The numerical energy calculation reduces to
   $$(1+u^6)^2(1+u^9)^2+u^{10}(1+u^6)(1+u^9)\le1+u^4.$$
   With $y=u^{6km}$, the tail obeys $u^{6kf+10}\le u^{10}y$ when $m\le f$. These checks do not prove the packet, correlation or limit arguments that provide their hypotheses.
7. The remainder decomposition and the absolute comparison $|h_{\mathrm{main}}|+m|\operatorname{rem}(D)|\le b^2x^{99}$ do not require positivity of the main height or remainder. The companion verifies only the elementary class-weight summand estimate, not the full scale calculation.

## Numbered open dependencies

- **Open dependency 2.3. The final scale and place-count comparison.** The level-window estimate uses the bound
  $$\#\mathcal T\left(m\left(1+\frac{\log a}{2}\right)+a\left(G+\frac{15}{2}\log b\right)\right)\le fa(\log b)^3,$$
  including the place-count identity $f=\#\mathcal T\,\varphi(N_0)$ and positivity/coercion details. This final comparison at `src/New/Endgame/ShortAndEnough.lean:70` uses the logarithmic interface at `src/New/Data/Magnitudes.lean:117`.
- **Open dependency 3.5. Short spanning and archimedean norm inputs.** Spanning uses `Data.span_short_ramifiedColumns`, `src/New/Columns/ChainValuation.lean:251`. Archimedean estimates use `Data.weylNormSq_Bmu_le`, `src/New/Columns/LocalStatement.lean:201`, and `Data.normSqAt_goodProjTranslate_le`, `src/New/Rows/MonomialCoefficientVector.lean:58`. Those inputs and their seesaw normalization are not reconstructed as independent ordinary proofs here.
- **Open dependency 3.6. Local divisibility and the index comparison.** The finite-place construction uses `Data.exists_indexDvd_Bmu_divisible`, `src/New/Columns/LocalStatement.lean:285`, `Data.goodProjTranslate_mem_integralForms`, `src/New/Rows/MonomialCoefficientVector.lean:47`, and `Data.sum_allowedLoss_mul_log_le`, `src/New/Columns/SizeEstimates.lean:88`. The rational-product proof does not establish these local statements.
- **Open dependency 4.5. The analytic spread and filling construction.** `Data.ramifiedColumns_fill_rows`, `src/New/Filling/FillingTheorem.lean:22-40`, depends on Poincaré unfolding and the spread estimate `Fits.exists_translate_finrank_comap_le`, `src/New/Filling/Moments.lean:301`. That analytic proof supplies both the nonzero row dimension and the range comparison in Theorem B and is not reconstructed here.
- **Open dependency 5.4. Packet, correlation and analytic main-term inputs.** Packet injectivity, product-of-local-correlations, head-density equality, packet and face estimates and the two limit passages behind `Filling.energy_fixingSet_le`, `src/New/Filling/Moments.lean:105`, and `Filling.sieve`, `src/New/Filling/GlobalSieve.lean:172`, remain external to the local polynomial and tail checks.
- **Open dependency 6.4. Complete scale-bound derivation and global replay.** The full derivation of `Data.abs_mainHeight_add_remainder_le`, `src/New/Endgame/ShortAndEnough.lean:74-82`, is not independently reconstructed beyond its elementary summand bound. No full compact Lean 4.35.0 build, main-declaration axiom printout or independent referee check was run.

These dependencies describe the ordinary proof work not supplied here. They are not counterexamples to the cited compact declarations and do not assert that those declarations are false.

## Companion verification

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/06-upper-bound/section-06.lean
(cd deliver/section-audits/06-upper-bound && sha256sum -c SHA256SUMS)
```

Actual result: exit 0, with Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. The nine declarations cover the jet-size coefficient, rational-product positivity and logarithm, height cancellation, class-weight summand bound, strict potential comparison, integer model case, numerical polynomial and tail power. Every axiom report uses only `propext`, `Classical.choice` and `Quot.sound`. There are no proof placeholders, `native_decide`, custom axioms or imports of the compact project.

The rebuilt PDF has no overfull boxes, underfull vboxes, fatal errors, missing glyphs, unresolved references, rerun warnings or duplicate destinations. It has **12 underfull hboxes**, arising principally from long declaration names and source links. All 22 checked font rows are embedded. All eight pages were rendered from the current PDF and inspected, with the rational-scalar, index and remainder blocks checked separately. The extracted text has no prohibited wording or em or en dash, except for the required literal axiom identifier `Quot.sound`.

The pinned compact tree is unchanged. This is local self-review, not independent referee approval.
