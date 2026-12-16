# Section 12: Half-plane nonvanishing and critical-line wrappers

## Artifacts

- `section-12.pdf`: the 5-page review with three numbered open dependencies.
- `section-12.tex`: its source.
- `section-12.lean`: eleven independently compiled theorems and five definitions, with sixteen axiom reports.
- `section-12.zip`: all artifacts, all five rendered pages, logs, `README.md`, `VALIDATION.json` and checksums.

The corresponding guide text is at `deliver/phase7/paper.pdf`, pp. 166 to 174. This review reads the pinned compact declarations directly as well as the pinned Mathlib declarations for change of level, principal regularization, gamma factors and the zeta formalization. The older guide is documentary self-review, not independent proof authority.

## Review findings

1. The parameter is $\varepsilon=(\min(\Re\rho,1)-1/2)/51$. For $\Re\rho>1/2$, it satisfies $0<\varepsilon/6$, $\varepsilon<1/100$ and $1/2<8\varepsilon+1/2<\Re\rho$. At $\Re\rho=4/5$, the exact values are $\varepsilon=1/170$ and $8\varepsilon+1/2=93/170<4/5$.
2. The residue class $a_0=9240q-1$ modulo $N_0=18480q$ satisfies $a_0^2=1$. The unit is constructed from that self-inverse relation. Modulo eight, the two divisibility conditions and coprimality follow from the actual residue-class equality, with primality remaining a separate premise.
3. The finite change-of-level product preserves a proposed zero because its first factor is zero. No nonvanishing of its Euler factors is needed in that direction. Ordinary principal $L$-functions and their `entireL` regularizations are distinguished, especially at $\rho=1$.
4. The all-character critical-line argument reflects to $\chi^{-1}$ at $1-s$. The source handles imprimitive characters through primitive representatives and nonzero finite level factors. The primitive-character wrapper specializes the all-character result rather than generating a primitive representative for an arbitrary character.
5. The quotient form of the zeta functional equation gives $\zeta(1-s)=0$ without dividing by a gamma denominator. The full `RiemannZetaZerosOnLine` statement excludes $\zeta(s)=0$ unless $s\ne1$ and $s$ is not $-2(n+1)$, but it has **no extra condition $0<\Re s<1$**. The strip conclusion is a specialization obtained by excluding the pole and negative even integers using real parts.
6. All five exports at `src/Main.lean` are distinguished from the analytic work they quote: `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, and `LFunction_eq_zero_re_of_isPrimitive`.

## Numbered open dependencies

- **Open dependency 1.8. Analytic inputs to the half-plane conclusion.** Supply `isPolar_primeError`, the eventual one-sided prime bound, `exists_entireL_quadTwist_ne_zero`, the polar Landau criterion and the one-sided analytic criterion. Supply also the level-zero coprimality specialization used when constructing the parameter record for each prime in the chosen class. These inputs are used in Theorem 1.7; the finite companion calculations do not establish them.
- **Open dependency 2.6. Primitive representatives and reflection.** Supply the primitive-representative construction, conductor inversion, primitive functional equation and nonzero finite level-factor calculations that prove `LFunction_one_sub_eq_zero`, together with their use in Theorems 2.3 and 2.5. The full functional-equation development remains outside this local review.
- **Open dependency 3.7. Compact replay and exported axiom reports.** Supply a full compact Lean 4.35.0 build and axiom reports for `New.grh`, `New.zeros_on_line`, `New.zeta_zeros_on_line`, and the five declarations in `src/Main.lean`. These checks are required before claiming replay of Theorems 1.7 to 3.5. None was run here.

## Companion verification

```sh
lean -DautoImplicit=false deliver/section-audits/12-final-wrappers/section-12.lean
(cd deliver/section-audits/12-final-wrappers && sha256sum -c SHA256SUMS)
```

Actual result: exit 0 under Lean 4.33.1, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6. The companion reproduces the four exact predicates used by the top-level statements and the defining branch structure of `entireL`. It checks the general epsilon bounds, the numerical example, the unit and parameter congruences, the two regularization branches, the finite change-of-level product, the zeta type correspondence, the critical-strip specialization and the primitive wrapper. All sixteen axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. There are no placeholders, custom axioms, `native_decide` or compact project imports.

The pinned Mathlib statements were read from the revision in the compact manifest. Focused typechecking uses installed Mathlib under Lean 4.33.1 instead, so it is not a Lean 4.35 replay. Some initial cast and numeral-type calibration attempts are retained in `.scratch/section-audits/journal/12/`; their failed axiom reports are not counted as verification.

Two LuaLaTeX runs produced five pages. The final PDF has no overfull boxes, overfull or underfull vboxes, fatal errors, missing glyphs, unresolved references, rerun warnings or duplicate destinations. It has **10 underfull hboxes**. All font rows are embedded. All five final pages were rendered at 144 dpi and visually inspected, including the regularization branches, reflection formulas and exact zeta exclusions. Extracted text has no informal abbreviations, prohibited wording or em or en dash, apart from the literal `Quot.sound`. Lean identifiers containing the string `iff` are source names, not informal abbreviations.

No full compact replay or independent referee approval was performed. This package does not claim a new independent proof of RH or GRH.
