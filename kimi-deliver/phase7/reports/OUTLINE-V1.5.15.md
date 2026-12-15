# Rubinstein outline v1.5.15 compared with v1.5.14

## Sources and method

The attached 61-page PDF identifies itself as **Version 1.5.15, 11 December 2026**. The older local sources are `rh-outline-v1.5.14.pdf` and `.tex`, both read in this comparison. The new PDF's change notice says that only Step 14 and the corresponding Section 8 tooling descriptions changed, that the argument was not shortened, and that the formal proof itself is unchanged. That is a report of scope by the author, not a fresh byte-for-byte TeX comparison; no v1.5.15 TeX file was supplied. I inspected the PDF text and its Step 14 and Section 8 passages themselves, and retained the old TeX/PDF for the former wording.

All conclusions below are self-review. They do not count an external outline as a proof of a local compact declaration.

## Announced changes, with their effect here

| Step | New tooling stated in v1.5.15 | Effect on my compact ledger |
|---|---|---|
| 14(a), exchange | Rallis's tower argument: constant term as a Tate integral times a smaller theta integral, plus strong approximation in equal rank. | `ch3-exchange`, `ch3-one-square`, `spine-volume`: gives a source-informed proof outline, not a new compact theorem statement or proof. No grade change by itself. |
| 14(b), Siegel-Weil | The formula is used only in the absolutely convergent Weil range $m>2n$, proved in Lean by reduction theory and Hecke's maximum principle. A classical Siegel theorem is presented separately. | `ch2-seesaw`, `ch3-exchange`, `ch3-one-square`: the range qualification is now explicit; convergence is not silently generalized to off-range grids. |
| 14(c), Rallis inner product | Weil range only, via the doubling method. | `ch2-seesaw`, `ch3-exchange`, `ch3-lift-ratio`: does not establish the compact compressed Gram norm inequalities. |
| 14(d), one-lift identity | For $z>1$, the constant-one lift and an unramified Euler product. For $z=1$, an equal-rank-two exchange using strong approximation. | `ch3-lift-ratio`, `spine-ratio-sq`, `spine-volume`: relevant deeper background, not an exact replacement for the norm and height calculations. |
| 14(e), twists | $\ell$-power twists at Chebotarev primes; a Stickelberger norm relation and Gauss-norm lemma give a relative bound, with no charge to the conductor. A separate conditional Fourier-inversion observation addresses one value at a time. | `ch3-twist`, `spine-fit`: the conditional observation is explicitly insufficient for the needed family bound. The displayed outline does not instantiate local compact `exists_anticyclotomic_twist` or prove representation-row existence and the common budget. |
| 14(f), denominators | Unchanged mathematical input, now located: the one non-classical tool is construction of the Galois representations. | `ch3-low-jumps`, `ch3-twist`, `spine-fit`, `ch3-sparse-cups`, `ch3-ribet`: the location of the input is useful; its existence is not re-proved by the change notice. |

The entry repetition in the table is deliberate: one external mechanism can support several entries without closing any of them.

## Expanded Section 8 pairing formula

The new Section 8 does make several items more precise than the older outline:

1. For exchange, the ranks in the grid can lie **outside absolute convergence**. No regularized Siegel-Weil formula is asserted there; the tower argument supplies the needed identity instead. This separation prevents an unsound blanket application of the general formula from Section 8 outside its range.
2. Every Siegel-Weil invocation in the proof is said to use a positive-definite rank $m$ space paired with degree $n$, with **$m>2n$**. This includes the one-step Rallis formula, where $m=r+t=6r>2r$, and the rank $2z\ge4$ auxiliary lift with $n=1$.
3. The auxiliary lifts of the constant function on $U(1)$ to $U(2z)$, $z>1$, carry an unramified Euler factor $(1-\chi(\mathfrak p)N\mathfrak p^{-z})^{-1}$. In the stated simplest unramified case, the extra Euler product occurring in $C$ is identified with $\zeta_{E^+}(2z)$; singular hermitian Gram parameters $T$ are excluded from equation (8.27).
4. At $z=1$, the formula comes instead from the definite rank-two space and an equal-rank exchange identity, not from the same convergent product.
5. The eventual displayed comparison is equation (8.28):
   $$
   Z_j(\eta)\Delta_j(\eta)=C_j\left(\frac{\Gamma_j(\eta)}{\Gamma_j(1)}\right)^D,
   \qquad \Delta_j(\eta)=\det(P_{j,\eta}U_{j,\eta}\mid_{\operatorname{im}u_{j,\eta}}),
   $$
   with $C_j\ne0$ independent of $\eta$. This nonzero constant is not identified with the unrestricted sequential scalar in compact `one_square`.
6. In the twist discussion, Fourier inversion is named **conditional** and restricted to one value at a time. It cannot be promoted to the relative bound simultaneously required for all values and the family. The $\ell$-power, Chebotarev, Stickelberger, Gauss-norm route performs that stronger relative task according to the outline.

These qualifications explain why several heavier theorem names disappear from the proof outline. They do not erase any local obligation. In particular, the assertions above have not been replayed in Lean 4.35.0, and their normalization has not been verified against all compact constants.

## Relation to v2 and the thirteen-hypothesis audit

This outline describes the shortened compact-style Gram-determinant architecture. The attached zeta v2 paper's H0-H12, by contrast, exposes the original lattice-based dependency map. It would be an error to claim that the new outline's classical routes close v2 H5, H6, H8, H9, H10, or H11 merely because both documents discuss unitary lifts.

The files `work/phase7/RUBINSTEIN-V2-13.md` and `work/phase7/COVERAGE.md` keep those comparisons separate. No local entry is promoted solely on the basis of the new outline.
