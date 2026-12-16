# Section 9: Seven residual local expansions

## Artifacts and scope

- `section-09.pdf`: the 7-page review with eight numbered open dependencies.
- `section-09.tex`: the PDF source.
- `section-09.lean`: twelve independently compiled proof declarations.
- `section-09.zip`: all source, metadata, logs, seven rendered page images and checksum evidence.

The PDF begins at guide pages 67, 77, 85, 94, 105, 114 and 127 of `deliver/phase7/paper.pdf` and links directly to the pinned declarations. It covers exactly the seven residual chapters, not the later lower bound or final assembly.

## Review findings

1. One twist serves all rows, powers and Hecke signs. The length concludes at $(10f\operatorname{card}(r_i)+1)c_\ell= B_i+c_\ell$, while the ratio exponent is $9c_\ell\log\ell$. These use distinct linear combinations of the same parameter.
2. The sparse theorem's output is $10000X(J+1)$, and no rank-dependent exponent is added. Its thin-block predicate excludes the next $J$ letters, not the current letter. Its geometric sum is bounded by $2p^J$ after splitting off the last term.
3. The root normalization is $E/q-M/q^2=(Eq-M)/q^2$, with no $q-1$ factor. The nondivisible coefficient is essential for excluding the zero auxiliary polynomial.
4. Lift-volume heights use $\Delta_1$ as the common witness. The twisted $p$-adic estimate and untwisted archimedean estimate have different limits and roles. The inverse-Hecke ratio is raised to the common dimension. Division at the end is performed only in the nonzero-target branch.
5. `crude_sqrt_cancellation` includes zero: Lean's `Real.div_sqrt` convention avoids assuming nonzero square-root denominators. This proves one cancellation inside `Data.crude_rows`, not the grid-period or dual-pairing calculations.
6. Low jumps use a common submodule and a separate rank-length calculation. The first orthogonal branch and the low-multiplicity length branch have distinct inputs. Final scalar conversion uses a positive finite residue-field length.
7. A fit family shares denominator exponent $\gamma(\ell)=\operatorname{rowBudget}(D,\ell)\log\ell$ and much smaller ratio exponent $e(\ell)=9\operatorname{crudeUnit}(\ell,D)\log\ell$. Their separate finite totals are bounded by $D.B_0$ and $D.x^{999}$. The denominator modulus includes a successor; good lift has rank $D.r$, but rank one has rank 1.

## Numbered open dependencies

- **1.4. The anticyclotomic selection and balanced rows.** `exists_anticyclotomic_twist` at `src/New/Selmer/TwistTheorem.lean:103`, with its balanced, pencil, tied-prime and interpolation inputs, remains outside this wrapper review.
- **2.3. Construction of cuts and the cut-window walk.** The sparse-block propagation and safe walk at `src/New/Lift/SparseThickLetters.lean:198-270` remain inputs. The retained `SparseCupsIndexChecks-attempt1.log` and `SparseCupsIndexChecks-attempt2.log` in `work/phase7/checks/provenance/sparse-cups/` are rejected helper attempts, not proof checks. Neither is used in this package.
- **3.4. Substitutions, residue field and minimality.** Gauss-substitution, finite-root and degree constructions behind `stepanov_count` and `aeval_sub_mem_of_gaussFiltration`, with their twisting-data and consumer minimality inputs, remain separate.
- **4.5. Comparison forms, projection and the preceding Hecke height.** Comparison forms, Auerbach selection, tested projection, the denominator hypothesis and `heightLe_inv_heckeValueProd_div` remain named interfaces. Determinant normalization does not establish them.
- **5.3. Grid periods, pairings and normalization.** Tidy grid identities, shared unit families, endpoint periods, dual pairings, short integral bases and size estimates behind `Data.crude_rows` remain inputs.
- **6.3. Safe pairing and depth operators.** Cokernel killers, corresponding points, Galois depth moves, jump-relations and the safe-pairing walk remain unexpanded here. The last length conversion additionally needs the positive finite residue-length multiplier.
- **7.6. Rows, odd classes and denominator arguments.** Representation rows, the common twist, the odd-class integer, occurring eigensystems, label rigidity and `denominatorLe_rowBudget` remain deep inputs. The rank-one and $D.r$ channels must not be exchanged.
- **7.7. Replay and the two final scale comparisons.** The instanced logarithmic bound construction, odd and loss halves of $D.B_0$, and a full compact Lean 4.35.0 replay remain unperformed.

## Verification and rejected material

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/09-residual/section-09.lean
(cd deliver/section-audits/09-residual && sha256sum -c SHA256SUMS)
```

Actual result: twelve reports, exit status 0, installed Lean 4.33.1 at commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. Every report has only `propext`, `Classical.choice` and `Quot.sound`; some reports use fewer. The companion imports no compact module and contains no proof placeholders or custom axioms.

An intermediate permutation helper was inspected and rejected after finding `EXIT_STATUS=1` in both retained attempts, not after accepting it. It was removed rather than reported as checked. Only the twelve results named in `lean-check.log` count as successful checks for this package.

The PDF has no overfull boxes, fatal errors, missing glyphs, unresolved references, rerun warnings or duplicate destinations. It has **10 underfull hboxes**, which are disclosed rather than edited to an assumed zero. All checked fonts are embedded and all seven pages were rendered and visually inspected. The extracted text contains no prohibited wording or em or en dash, apart from literal `Quot.sound`. The pinned compact tree was unchanged, and no external theorem service, credential operation or installation was used.
