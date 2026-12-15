# `ch2-energy`: packet, correlation, and numerical residuals resolved

## Scope and attempt

**Attempt 1: successful.** Checked pinned compact `Moments.lean:131-182`, with the exact supporting statements in `GlobalToLocal.lean:175-208`, `FiniteSystem.lean:150-169,229-242`, `GlobalSieve.lean:166-179`, `Setup.lean:266-318`, and `BesselSystem.lean:47-77`. The Phase 4 report had already expanded `CrudeEnergy.lean:180-191`, `Moments.lean:105-130`, the two limits, and the finite-support reduction. This resolution covers only the three residuals that remained: packet hypotheses, local correlation/head-density normalization, and the numerical sieve comparison.

## 1. Packet hypotheses at `Moments.lean:142-154`

The block decomposition `exists_hasSum_cosetAmplitude` (`GlobalToLocal.lean:175-208`) supplies, for each nonzero support block, a unit $t$, a big-cell element $\sigma$, a lift $n$, and coefficients $L_{j,p}$. Its conclusions include:

- $\sigma\in GT_\varrho$;
- the top frame product of $\sigma$ is $t$;
- $\lvert t\rvert_v^2>N^2$ at every infinite place;
- the block amplitude is $\sum_pL_{j,p}$ as a `HasSum`;
- finite-place coset amplitudes tend to $L_{j,p}$ as the finite place set grows.

Now fix a packet with common $t$. `big_cell_unique` makes the labels
$$(c,c',\operatorname{reduction}(n),\sigma)$$
injective: two big-cell decompositions with the same listed data give the same normalized Bruhat representative. This is the injectivity premise of `sum_blocks_le_topKernel`, not an assertion made without a construction.

The other premises map as follows:

| `sum_blocks_le_topKernel` premise | Exact source supplying it |
|---|---|
| $\gamma_i\in GT_\varrho$ | First conjunct of the output of `exists_hasSum_cosetAmplitude`. |
| Common top frame product $t$ | Second conjunct of the same output, with the packet subtype restricted by equality of $t$. |
| $\lvert t\rvert_v^2>N^2$ | Third conjunct of the same output. |
| $\operatorname{toPlaces}(n_i)\in Z$ | `exists_finite_sieveSystem` at `FiniteSystem.lean:229-242`, whose intermediate group contains every lift reducing into the fixing set. |
| Integrality off $T$ | `exists_places_integralOff`, which returns the required pair of off-place integrality statements for the original and Weyl-translated representatives. |
| Integrality of the Weyl translation | The second component of that same pair, specialized to `weylElem (a p) * gamma_i`. |
| Integral basis and denominator | The namespace hypothesis `hT`: `latBasis` is integral off $T$ and `N⁻¹` is rational-integral off $T$. This is separate from packet injectivity. |

The required Gram matrix and head-density equations are addressed in Section 2 below. Once these are supplied, `sum_blocks_le_topKernel` gives, for sufficiently small compact open $L$,
$$r^2\sum_i\left\lVert\sum_p\operatorname{cosetAmp}_{i,p,T}\right\rVert^2
\le(1+b^{-6})\operatorname{packetConst}
 \Re\left(\sum_{p,q}R_{pq}\frac{K^L_{pq}}{\operatorname{vol}(L)\operatorname{massRatio}}\right).$$
The proof groups by $t$ before applying this theorem, which is why the common-frame premise is available uniformly in each packet.

## 2. Local correlation and head-density identities

### 2.1 Correlation matrix

For `sum_blocks_le_topKernel`, $R$ is defined by
$$R_{pq}=\operatorname{inner}\bigl(\rho_pJ_p,\rho_qJ_q\bigr),$$
where $J_p$ is the local Bessel correlation. Expanding the two real scalars gives
$$R_{pq}=\rho_p\rho_q\operatorname{inner}(J_p,J_q).$$
The band-limit statement `HasBandLimits` (`BesselSystem.lean:64-77`) identifies the top local kernel with the inner product of the two normalized correlations. The calculation at `Moments.lean:165-170` then uses:

- `normCorrelation` and `besselCorrelation` from `BesselSystem.lean:47-50,95-104`;
- `gram_apply`, `inner_smul_left_eq_smul`, and `inner_smul_right_eq_smul`;
- `prod_univ_sum`, `prod_mul_distrib`, and `sum_prod_type`;
- `integral_fintype_prod_volume_eq_prod` to identify the product integral with the product of local integrals;
- `ratToInf_weylElem_mul` and `ofReal_prod` to keep the archimedean normalizations unchanged.

Thus no factor $\rho$, $\rho^{-1}$, `massRatio`, or frame scale is silently dropped when $\sum R_{pq}K^L_{pq}$ is identified with the sieve integrand. The bottom factor `unitOrOne` changes nothing on the top index $n=\varrho+1>\varrho$, so the finite-place piece is exactly the `topKernel` used by `exists_finite_sieveSystem`.

### 2.2 Head density

The second normalization required by `sum_blocks_le_topKernel` is
$$\rho_p\,\operatorname{headDensity}(\omega_p)=r\sqrt G,$$
where
$$G=\prod_v(\lvert t\rvert_v^2-N^2)^{k-1}.$$
At `Moments.lean:171-181`, `Level.headDensity` expands as a finite product of modulus ratios. The source then uses `P.md_evalPlaces_rpow_half`, `frameScaleSq`, `padTuple`, `unitOrOne`, and the product power laws to identify this product with $r\sqrt G$. The normalization of $r$ is the same one used in the energy sum:
$$r=\frac{\prod_v\left(\sqrt{c_G}\prod_a\ell_{v,a}^{k+2\operatorname{rev}a}\right)}
 {\lvert\operatorname{BesselCoord}\rvert},\qquad \ell_{v,a}=\operatorname{frameScaleSq}(v,a).$$
Consequently the local correlation and head-density identities are equalities, not asymptotic comparisons. They provide the last two packets of hypotheses for `sum_blocks_le_topKernel`.

## 3. Numerical comparison at `Moments.lean:156-164`

Write $x=b^{-1}$, $q=x^4$, $m=\#Sg$, $f=\operatorname{numInfPlaces}(E)$, $k=\mathfrak s.k$, and $y=x^{6km}$. Let $\deg=\operatorname{besselDegree}$, $\nu=\operatorname{unipCovolume}$, $d=\operatorname{mainEnergy}$, and let $V$ be the archimedean volume factor in `Filling.sieve`.

The admissibility estimate `packetConst_mul_mass_le` (`Setup.lean:316-318`) is
$$\operatorname{packetConst}\le(1+x^9)d\deg c_G^f\operatorname{volÔ}(E)^{-n}
 \left(\frac{\nu\operatorname{frameScaleProd}}{\lvert I\rvert}\right)^2.$$
The factor $V$ contains $\operatorname{volÔ}(E)^n$ in its numerator, while the admissibility bound contains it in the denominator. After multiplying by $V$, only the frame-scale and degree factors remain.

Because $\operatorname{rev}(a)=\varrho-a$,
$$r^2=c_G^f\left(\frac{\operatorname{frameScaleProd}}{\lvert I\rvert}\right)^2.$$
Therefore the entire frame-scale cancellation is
$$\boxed{\frac{\operatorname{packetConst}\,V}{r^2}
 \le(1+x^9)d\deg\nu^2.}$$
This identity is the content of the `frameScaleProd`, `prod_mul_distrib`, `prod_pow`, `Fin.val_rev`, and `pow_mul` simplifications at `Moments.lean:160-163`; it is not an additional estimate.

The factor bound at the same location is
$$\left(\prod_v(1+x^{10})\right)\le1+x^9,$$
proved using $1+x\le e^x$, `Real.exp_bound'`, and $f\le b/1000$. Since $\deg=\prod_v\deg_v$, this gives the product $P$ in the sieve main term the bound
$$P\le(1+x^9)/\deg.$$

After substituting these two estimates, the main term carries the factor
$$(1+x^6)^2(1+x^9)^2dy,$$
and the tail carries
$$(1+x^6)(1+x^9)d\,x^{6kf+10}.$$
For the tail, $m\le f$ and $x\le1$ give
$$x^{6kf+10}=x^{6km}x^{6k(f-m)+10}\le x^{10}y.$$
Hence, after dividing out the common nonnegative factor $r^2d\nu^2y$, it suffices to prove
$$(1+x^6)^2(1+x^9)^2+x^{10}(1+x^6)(1+x^9)\le1+x^4.$$

Expansion gives the left-minus-right residual
$$x^{30}+x^{25}+2x^{24}+2x^{21}+x^{19}+x^{18}+x^{16}+4x^{15}
 +x^{12}+x^{10}+2x^9+2x^6-x^4.$$
Factor $x^4$. Since every remaining exponent is at least 2 and $0<x\le10^{-3}$, the bracket is at most $19x^2\le19\cdot10^{-6}<1$. This proves the displayed comparison and hence the numerical target
$$\operatorname{NC}:\qquad
(1+b^{-6})\operatorname{packetConst}V
 \left[P(1+b^{-6})y+\deg^{-1}b^{-6kf-10}\right]
 \le r^2(1+b^{-4})yd\nu^2.$$

`EnergyChecks.lean` compiles three independent components under Lean 4.33.1:

1. `small_exponent_bound`, the exact polynomial comparison above;
2. `tail_power_bound`, the absorption $x^{6kf+10}\le x^{10}y$;
3. `numerical_sieve_comparison`, an abstract form of `NC` with the packet bound and product bound as explicit hypotheses.

The log is `work/phase5/energy/checks.log`.

## 4. Limit passage and conclusion

The normalization is transported back through the same two limits used at `Moments.lean:131-154`. First, `HasSum` makes finite $p$-partial sums of $L_{j,p}$ converge in squared norm to the squared norm of the block. Second, for each fixed finite $p$-sum, `H'` replaces every $L_{j,p}$ by its coset amplitude as the finite place set grows. Multiplication by $r^2$ commutes with these finite sums and limits. `le_of_tendsto_of_frequently` transfers the uniform approximant bound to the limit. The finite-support criterion from the Phase 4 report then gives the full `tsum` bound, and `energy_le_of_linkEnergy_le` yields the stated main-term energy estimate.

## Acceptance status

The residual at `Moments.lean:131-182` is closed at the requested granularity:

- packet injectivity and all other premises are sourced explicitly;
- the correlation and head-density identities preserve every normalization;
- the numerical comparison, including the tail, is derived and compiled independently.

Together with the accepted Phase 4 expansion, `ch2-energy` now satisfies the source-exposition acceptance test. This is self-review, not a compact Lean 4.35.0 replay or independent referee approval.
