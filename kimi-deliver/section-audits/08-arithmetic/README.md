# Section 8: Arithmetic and automorphic components

## Artifacts

- `section-08.pdf`: the 5-page journal-style review with six numbered open dependencies.
- `section-08.tex`: its source.
- `section-08.lean`: the independently compiled elementary companion.
- `section-08.zip`: these files, all five rendered pages, logs, validation metadata and checksum evidence.

The PDF links to the pinned declarations at commit 72fead1. Its documentary references are `deliver/phase7/paper.pdf`, pp. 50 to 63, and the normalized Ribet calculation at bundle pages 212 to 213 of `deliver/phase7/derivations.pdf`. The energy and exchange reports remain historical supporting evidence, not new independent verification runs.

## Review findings

1. $\Psi(\omega)=\big((\xi(a)-1)(1-y)+p_0Cr\big)m$. The first two terms on the right combine as $(1-y)(\xi(a)-1)m$, not as $-(1-y)(\xi(a)-1)m$.
2. The module relation $(\xi(g)-1)\Psi(\omega)=0$ leads to $(y-1-p_0wr)(\xi(a)-1)(\xi(g)-1)m=0$. A unit assumption on the first factor would contradict the explicit nonzero torsion condition.
3. Nonvanishing of $y-1-p_0wr$ is followed by a separate nonunit factoring argument for $p_0wr$. Their sum $y-1$ is then a nonunit, exactly as the channel contradiction requires.
4. Energy normalization retains both $\nu^2$ and $r^2$. The folded comparison reduces to the precise polynomial $(1+u^6)^2(1+u^9)^2+u^{10}(1+u^6)(1+u^9)\le1+u^4$ and the tail comparison $u^{6kf+10}\le u^{10}u^{6km}$ when $m\le f$.
5. Equal-rank exchange does not establish nonvanishing of its intermediate scalar by assumption. The source establishes it from the positive $L$-value product and the nonzero equal-rank input before dividing by the exchange denominator.
6. `SquareLaw` has determinant equivariance and a partner-sum identity. The common scalar $\kappa$ is chosen before $i$, while each $c_i\ne0$ is chosen per index. No nonvanishing of $\kappa$ is inferred from $(\kappa/c_i)c_i=\kappa$.

## Numbered open dependencies

- **Open dependency 1.4. Fitting ideals and the determinant construction.** `exists_mem_fittingIdeal_block`, `src/New/Selmer/RibetFirstOrder.lean:30`, gives an element of the appropriate Fitting ideal and a constant-coefficient valuation bound. The characteristic-polynomial, Cramer, block-triangular and coefficient arguments at lines 114 to 245 remain independent ordinary-proof inputs.
- **Open dependency 1.5. Character ties and channel-length inputs.** Row generation, fixed-character conditions, trace ideals, character-difference divisibility, cocycle-length and channelwise triangular-length bounds are assumed by the full theorem. Their module and Galois constructions are not supplied here, nor can the nonzero torsion hypothesis be dropped from the scalar contradiction.
- **Open dependency 2.5. Packet, local correlation and positive-type passage.** Big-cell packet injectivity, correlation products, head-density equalities, the positive-kernel sieve and two limit passages at `src/New/Filling/Moments.lean:131-182` and `src/New/Filling/GlobalSieve.lean:172` remain outside the local polynomial check. The spread construction at `Moments.lean:301` also retains its mass-dimension and filling inputs.
- **Open dependency 3.3. Equal-rank, top-exchange and plane-descent analysis.** The period identities, one-plane constant terms, local partner extension and nonzero ratio construction behind `exists_stdExchange_top`, `exists_stdExchange_removing_planes` and `exists_equalRankThetaRatio_value` remain analytical inputs. Exact files: `src/New/Exchange/RealPair.lean:56` and `src/New/Exchange/EqualRankValue.lean:44,160`.
- **Open dependency 4.4. Sequential limits, rapidity and simultaneous equivariance.** Weighted moments, polynomial approximation, convergence of reference periods, closed finite-dimensional scalar spans and both equivariance fields at `src/New/Exchange/OneSquare.lean:33-134` remain outside the scalar cancellation check.
- **Open dependency 4.5. Independent replay and the other components.** No Lean 4.35.0 compact replay or main-declaration axiom printout was run. This package does not establish the seven residual expansions assigned to Section 9.

These are limited ordinary-proof dependencies, not counterexamples or claims of falsity for the cited declarations.

## Companion verification

```sh
export LEAN_ABORT_ON_PANIC=0
lean -DautoImplicit=false deliver/section-audits/08-arithmetic/section-08.lean
(cd deliver/section-audits/08-arithmetic && sha256sum -c SHA256SUMS)
```

Actual result: exit 0 under Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. There are eight axiom reports. Every report uses only `propext`, `Classical.choice` and `Quot.sound`; some use fewer. The companion contains no proof placeholders, custom axioms or imports of the compact project.

The rebuilt PDF has no overfull boxes, underfull vboxes, fatal errors, missing glyphs, unresolved references, rerun warnings or duplicate destinations. It has **5 underfull hboxes**, arising principally from source-rich paragraphs. All 20 checked font rows are embedded. All five pages were rendered and inspected, including the normalizer, fitting estimate, energy normalization and exact partner identity. The extracted text has no prohibited words or em or en dash, apart from the required axiom identifier `Quot.sound`.

The review is local self-review, not independent referee approval. No compact file was edited and no Prove2Me write or credential action occurred.
