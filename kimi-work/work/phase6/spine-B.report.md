# Theorem B: enough forms

**Grade after Phase 6 review: EXPLAINED.** This is an eight-part explanation of `Data.enough_forms`, with compact source `src/New/Endgame/ShortAndEnough.lean:173-178`. It is self-review against that source, not an independent kernel replay. No Prove2Me write was made.

## 1. Plain statement

For admissible data $D$, both the column and row spaces have positive dimension. There is a finite set $t$ of level translates such that

$$
#t\,\dim(\mathrm{Column})\le 5\,\dim(\mathrm{rows})\,\log(1+b^2)
$$

and the images of the projected Poincare maps indexed by $t$ span a space of dimension at least $(1-4/b^2)\dim(\mathrm{rows})$. The first estimate limits the index cost of these vectors. The second says that enough independent vectors survive for the volume comparison. It does not require exact spanning.

## 2. Objects, definitions and proof roles

- `Data.Column` is the source space of algebraic forms on a definite unitary group. `Data.rows` is the target space of good forms on an indefinite group. `D.columnCoords.nontrivial` supplies nonzero columns; `D.finrank_rows_ne_zero` is proved at `src/New/Filling/FillingTheorem.lean:45-47`.
- $\texttt{Data.projectedPoincare}(s)=\operatorname{goodProjTranslate}(s)\circ\operatorname{poincare}\circ\operatorname{scaledInclusion}$, at `ShortAndEnough.lean:116-121`. Its range is the span contributed by translate $s$.
- `D.ramifiedColumns_fill_rows c`, at `FillingTheorem.lean:22-40`, supplies `IsSpread` at parameter $b^{-2}$ for the projected Poincare map after the ramifying operator.
- For a map $B:V\to W$, `IsSpread B η`, at `src/New/Heights/OneDeterminant.lean:90-92`, says that for every $F\subseteq W$ there is an $s$ such that
  $$\dim(B_s^{-1}F)\le\left(\frac{1+\dim F/\dim W}{2}+\eta\right)\dim V.$$
- `exists_few_translates`, at `OneDeterminant.lean:97-111`, converts that local spread estimate into a finite almost-spanning family with a logarithmic number of translates.

The finite-dimensional norms, second-moment input behind `IsSpread`, and downstream index construction have separate roles. No statement about individual forms being short is inferred from Theorem B.

## 3. Why the step is needed

Theorem A can control the length and index of translated forms, but those controls are useful at the main inequality only if sufficiently many of the vectors are independent. Theorem B gives both sides of that requirement at once: a bounded number of translates and a loss of at most $4/b^2$ of the dimension. Theorem A then supplies the representatives used by `exists_family_covolumeSq_le`.

## 4. Idea before algebra

Use a logarithmic potential rather than simply counting dimensions. A spread translate cuts down the missing codimension enough to reduce the potential by a full source dimension. A maximal chosen set therefore has bounded cardinality, while any unfilled codimension larger than the permitted proportion would permit another strict reduction. The actual second-moment theorem is needed to produce the local spread property; the greedy argument does not manufacture it.

## 5. Full proof

### 5.1 The abstract selection theorem

Let $C=\dim V$, $D=\dim W$, $0<\eta$, and suppose `IsSpread B η`. Put $T(t)=\sup_{s\in t}\operatorname{range}(B_s)$ and define

$$
\psi(F)=5D\log\left(1+\frac{\dim(W/F)}{D\eta}\right).
$$

The code selects a finite set for which $\#t\,C+\psi(T(t))$ is maximal (`OneDeterminant.lean:100-104`). The left-to-right convention in this paragraph is the code's refinement order, not an assertion of mathematical maximality among arbitrarily enlarged targets. At $t=\varnothing$, the cost is bounded by $5D\log(1+\eta^{-1})$, because $\dim(W/\bot)\le D$ and $\dim F\ge0$.

Now suppose $T(t)$ still misses more than $4\eta D$ dimensions. Use `IsSpread` on $F=T(t)$. It supplies a translate with a nontrivial new contribution. The finite-rank identities for the quotient by $T(t)$, the kernel of $\operatorname{mkQ}\circ B_s$, and `range_comp` convert the spread estimate into the potential decrease

$$
\psi\bigl(T(t)\sqcup\operatorname{range}(B_s)\bigr)-\psi(T(t))\le -C,
$$

which is exactly the assertion at lines 108-110. The argument `quotientQuotientEquivQuotientSup` is the quotient-space identification, and $\log u\le u-1$ is the logarithmic input. The potential is nonnegative, so this step is valid without assuming that the new translate is independent of all previous ones.

Inserting $s$ increases the cardinality term by at most $C$ but decreases $\psi$ by at least $C$. This contradicts maximality (`OneDeterminant.lean:104-111`). Hence $\dim T(t)\ge(1-4\eta)D$. The original bound at the empty set then yields

$$
\#t\,C+\psi(T(t))\le5D\log(1+\eta^{-1}),
$$

and discarding the nonnegative $\psi(T(t))$ gives the cardinality estimate in `exists_few_translates`.

### 5.2 Nonzero target and source dimensions

`D.columnCoords.nontrivial` gives `finrank_pos` for the columns. For rows, `D.finrank_rows_ne_zero` applies the spread statement to the whole target. If the target had dimension zero, then after simplifying `finrank_top` to zero, the preimage of this subspace would be the whole source. Spread at $\eta=b^{-2}$ would then bound the nonzero source dimension by $(1/2+b^{-2})$ times itself. The scale inequalities make $b^{-2}<1/2$, a contradiction (`FillingTheorem.lean:45-47`). Thus `0 < finrank rows`.

### 5.3 Instantiation at $\eta=b^{-2}$

Take $V$ to be the ramified columns and $W$ the rows, with $\eta=b^{-2}>0$. `D.ramifiedColumns_fill_rows 1` supplies the required spread property. At the unit scalar, composing the good projection, translation and Poincare map with the ramified-inclusion operator produces exactly the ranges used by `Data.projectedPoincare`, up to the inclusion needed for `finrank_mono` at `ShortAndEnough.lean:176-178`. Therefore `exists_few_translates` gives $t$ with

$$
\#t\,C\le5D\log(1+(b^{-2})^{-1})=5D\log(1+b^2)
$$

and

$$
(1-4b^{-2})D\le\dim\left(\sup_{s\in t}\operatorname{range}(\operatorname{projectedPoincare}(s))\right).
$$

Together with the two positivity conclusions, this is exactly `Data.enough_forms`.

## 6. Worked real-number example

Set $b=10$, $D=20$ and $C=5$. Then $\eta=1/100$, so

$$
(1-4/b^2)D=(1-4/100)20=19.2.
$$

A spanning subspace of integer dimension at least $19.2$ must have dimension $20$. The translate budget is

$$
\#t\,C\le5\cdot20\log(101)=100\log101\approx461.512052.
$$

This does not claim that these dimensions arise from an actual admissible data record. It checks the normalization $4/b^2$ and the logarithm in $\log(1+\eta^{-1})$, which is not $\log\eta$ or $\log b$.

## 7. What breaks without each hypothesis

- If $\eta=0$, then $\log(1+\eta^{-1})$ is undefined and a bound with $|4\eta|$ would demand exact spanning. The abstract proof cannot be used at that parameter.
- Without `IsSpread`, there may be no translate with the required codimension decrease, so the potential argument stops immediately.
- Without a nontrivial source space, the abstract selector does not start. Without the actual nontrivial columns check, the nonzero target conclusion is not justified.
- Finite-dimensionality is needed for the rank, quotient and index identities. An analogous statement cannot be inferred for arbitrary infinite-dimensional modules.
- If the ramifying operator does not supply all ramified columns, the computed ranges may be smaller. The spread hypothesis covers the full operator appearing in the statement, not merely the underlying Poincare map.

## 8. Remaining background

The abstract linear-algebra selection and the final two-display instantiation are completely expanded above. The analytic basis-check behind `D.ramifiedColumns_fill_rows` remains an independent named input at `FillingTheorem.lean:22-40`, including `Fits.exists_translate_finrank_comap_le` and the mass-dimension inequality. The earlier blocker in the crude second-moment proof is no longer a summary: `CrudeEnergy.lean:180-191` and `Moments.lean:105-182` were expanded in Phase 5, with packet hypotheses, correlation/head-density normalization and the numerical sieve comparison checked in `work/phase5/energy/RESOLUTION.md`. No independent replay of compact Lean 4.35.0 is claimed.

## Attempt and validation

Phase 6 Attempt 1: successful at the requested assembly granularity. The missing `exists_few_translates` potential was expanded, and the previously missing energy block was reused from its accepted source-level report rather than assumed complete. The tiny real-number normalization check is compiled in `checks/SpineBChecks.lean`; that check does not recompile the compact module and does not upgrade this self-review to independent verification.
