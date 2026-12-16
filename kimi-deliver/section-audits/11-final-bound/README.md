# Section 11: The star inequality and a good second scale

## Artifacts

- `section-11.pdf`: the 5-page review with four numbered open dependencies.
- `section-11.tex`: its source.
- `section-11.lean`: seven independently compiled theorems and one definition, with eight axiom reports.
- `section-11.zip`: all artifacts, all five rendered pages, logs, `README.md`, `VALIDATION.json` and checksums.

The corresponding guide text is at `deliver/phase7/paper.pdf`, pp. 155 to 164. It is documentary self-review, not additional proof authority. This review links directly to the compact declarations at commit `72fead102f663d5c7a407964a13dc0cf9d977207`.

## Review findings

1. The family is selected inside the permitted translates, retaining its shared count, index and covolume data. It is not an arbitrary basis of the target. The definition of `IndexLe` includes the finite-sum and local integral-matrix requirements.
2. The one-sided crude estimate gives $-h\le b^2x^{99}$ without assuming that $h$ is nonnegative. Its multiplication by $d-n$ uses both $0\le d-n$ and $0\le b^2x^{99}$, the latter relying on the real scales being exponentials.
3. Theorem C is applied after writing $dh+(d-n)(-h)=nh=V$. The main height cancels only after this comparison and division by the positive row dimension. The resulting expression is $m\operatorname{rem}(D)\le4L+4x^{99}+10\log(1+b^2)\mathcal B$ before the separate scale absorption.
4. The prime-error identity divides the exact remainder identity by the whole positive product $maT$. The residual term is $R_{N_0}(e^u)-\lambda R_1(e^u)$ with its sign unchanged.
5. The transported bound is $R_{N_0}(x)\le(\log b)^2\mathcal B/(maT)+e^{-10^6\log x}$. It is not normalized by $L^2\mathcal B$, and the window contribution is not converted into an absolute error.
6. The second record changes only `logX₁`. The eventual comparison uses $\log\log b=\varepsilon\log x$ from `exists_data`, with the conversion to $\log b=x^\varepsilon$ justified for positive $x$ under the real-power convention.

## Numbered open dependencies

- **Open dependency 1.3. Higher-level family data.** Supply the integral spanning set, spread selection, translated images, exact `IndexLe` witnesses and fit families behind Theorems A to C and Proposition 1.2. Their construction and orthogonality assumptions are used there and in Theorem 2.3, and are not reconstructed here.
- **Open dependency 2.4. The final scale-magnitude comparison.** Supply the `Magnitudes.lean` instances, finite sums, logarithmic estimates and factorial bounds used by `Data.le_of_hasLogBound` at `Main.lean:145`. This is the final input to Theorem 2.3; the algebraic cancellation is not a substitute for it.
- **Open dependency 3.5. Polar moments and the record change.** Supply the integrability, differentiation and moment estimates behind `IsPolar.exists_window_sub_mul_le`, polarity of the two prime-error functions, admissibility of the ratio $A/T$ as the window parameter, and preservation of the scale fields after replacing `logX₁`. These inputs are used in Definition 3.4 and Proposition 3.6.
- **Open dependency 3.7. Scale normalization and compact replay.** Supply the intermediate $\varphi(N_0)(\log b)^6/\sqrt x$ bound, the residual-window absorption and the fixed-parameter final comparison used in Theorem 3.8. A full compact Lean 4.35.0 build, a replay of the hierarchy and main-declaration axiom reports remain unperformed.

## Companion verification

```sh
lean -DautoImplicit=false deliver/section-audits/11-final-bound/section-11.lean
(cd deliver/section-audits/11-final-bound && sha256sum -c SHA256SUMS)
```

Actual result: exit 0 under Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. The companion verifies the missing-dimension inequality, the main cancellation, the square-one residue class, the numerical epsilon model, the exponential substitution, the exact prime-error identity and positivity of the whole denominator, plus the `rhoEpsilon` definition. All eight reports contain only `propext`, `Classical.choice` and `Quot.sound`. The `unit_class_squared` report uses fewer axioms. There are no placeholders, custom axioms, `native_decide` or project imports.

Two LuaLaTeX runs produced five pages. The final PDF has no overfull boxes, overfull or underfull vboxes, fatal errors, missing glyphs, unresolved references, rerun warnings or duplicate destinations. It has **3 underfull hboxes**. All font rows are embedded. All five final pages were rendered at 144 dpi and visually inspected, including the crude denominator, the residual window and the second-scale formulas. Extracted text has no informal abbreviations, prohibited wording or em or en dash, apart from the literal `Quot.sound`.

The work and delivered companions are byte-identical after packaging. No full compact Lean 4.35.0 replay or independent referee review was performed.
