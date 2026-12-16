# Section 10: Lower bound from reciprocal volume heights

## Artifacts

- `section-10.pdf`: the 4-page review with three numbered open dependencies.
- `section-10.tex`: its source.
- `section-10.lean`: nine independently compiled proof declarations.
- `section-10.zip`: all artifacts, all four rendered pages, logs, `README.md`, `VALIDATION.json` and checksums.

The guide's corresponding text is at `deliver/phase7/paper.pdf`, pp. 137 to 154. The present review links directly to the compact declarations at commit 72fead1 and uses earlier reports only as documentary evidence.

## Review findings

1. The weighted-chain covolume has the form $\mathfrak z(\vartheta)=\|c(\vartheta)\|^d\prod_j\lambda_j(\vartheta)$ and is nonzero because the chain map is injective. The sequential square-law scalar may be zero, and no proof here divides by it.
2. The one-lift estimate combines with the explicit square constant to yield the squared-ratio height $2d(2L-h_{\mathrm{main}})$. The equalities $mkB_0=\mathcal B$ and $mk\mathsf U=h_{\mathrm{main}}$ are established from the named nonzero denominator, not asserted from a bare fraction.
3. The row-height bound is $V+2\delta+db$. Its inverse direction gives $2d(2L-h_{\mathrm{main}})$. Their reciprocal product is one, and all common comparisons, fit denominators and archimedean estimates occur within the `HeightLe` witness form.
4. A common negative summand of the form $2d(2L-h_{\mathrm{main}})$ is not silently made positive. The affine comparison is performed after applying $db\le dL$, giving $d(h_{\mathrm{main}}-3L)\le V+2\delta$.
5. The product formula is checked explicitly for $q=-6/5$ and cutoff $M=13$. It identifies the valuations at $2,3,5,7,11$ and handles the sign through the absolute-logarithm convention. The norm of algebraic $H$ and the full field-degree normalization remain in the general sign argument.
6. The family from Theorems A and B is selected as a linearly independent basis in the translates, not inferred from an almost-spanning inequality alone.

## Numbered open dependencies

- **Open dependency 1.5. Triangle and Hecke-pairing inputs.** The weighted-chain induction, first-arrow and zero-scalar arguments, Rallis/Hecke identities and `iotaAtLevel_injective` proof at `TriangleNorms.lean:36-66` and the relevant chain modules remain outside this normalization review.
- **Open dependency 2.5. Comparison forms and fit-family construction.** Comparison forms, Auerbach bases, split-place denominator estimates, the odd-class integer and common twist construction behind `exists_isFitFamily` remain named inputs. The untwisted nonzero determinant is established by injectivity and surjectivity in those arguments, not by arbitrary membership in $\mathbb C^\times$.
- **Open dependency 4.2. Common family and final scale calculations.** Span topologies, basis association through the image, positivity of $\mathcal B$, every fit-family orthogonality construction and the final `Data.le_of_hasLogBound` instances used at both scale consumptions are not independently replayed. No full compact Lean 4.35.0 build or main-declaration axiom printout was run.

## Companion verification

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/10-lower-bound/section-10.lean
(cd deliver/section-audits/10-lower-bound && sha256sum -c SHA256SUMS)
```

Actual result: exit 0 under Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Every one of the nine axiom reports uses only `propext`, `Classical.choice` and `Quot.sound`. The proofs cover a matrix Gram determinant, reciprocal ratios, their affine comparison, nonzero factors, signed main height and remainder, multiplication normalization, missing dimensions and the signed rational product formula. They do not import or replay the compact project.

The current PDF has no overfull boxes, underfull vboxes, fatal errors, missing glyphs, unresolved references, rerun warnings or duplicate destinations. It has **4 underfull hboxes**, principally from declaration-rich paragraphs. All 27 font rows are embedded, and all four pages were rendered and checked. Extracted text has no prohibited wording or em or en dash, apart from literal `Quot.sound`.

The pinned source is unchanged. This is self-review, not independent referee approval, and the cited dependencies remain open.
