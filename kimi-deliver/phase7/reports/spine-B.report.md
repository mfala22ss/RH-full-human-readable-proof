# Theorem B: enough forms

**Grade after Phase 6 review: EXPLAINED, after correcting the source-space and maximization descriptions.** This is an eight-part explanation of `Data.enough_forms`, with compact source `src/New/Endgame/ShortAndEnough.lean:173-178`. It is self-review against that source, not an independent kernel replay or a proof submission.

## 1. Plain statement

For admissible data $D$, both the column and row spaces have positive dimension. There is a finite set $t$ of level translates such that

$$
\#t\,\dim(\mathrm{Column})\le 5\,\dim(\mathrm{rows})\,\log(1+b^2)
$$

and the images of the projected Poincare maps indexed by $t$ span a space of dimension at least $(1-4/b^2)\dim(\mathrm{rows})$. The first estimate limits the index cost of these vectors. The second says that enough independent vectors survive for the volume comparison. It does not require exact spanning.

## 2. Objects, definitions and proof roles

- `Data.Column` is the source space of algebraic forms on a definite unitary group. `Data.rows` is the target space of good forms on an indefinite group. `D.columnCoords.nontrivial` supplies nonzero columns; `D.finrank_rows_ne_zero` is proved at `src/New/Filling/FillingTheorem.lean:45-47`.
- $\texttt{Data.projectedPoincare}(s)=\operatorname{goodProjTranslate}(s)\circ\operatorname{poincare}\circ\operatorname{scaledInclusion}$, at `ShortAndEnough.lean:116-121`. Its domain is the ramified-column subtype, and its range is the span contributed by translate $s$.
- `D.ramifiedColumns_fill_rows c`, at `FillingTheorem.lean:22-40`, supplies `IsSpread` at parameter $b^{-2}$ for a map whose **domain is `Data.Column`**, namely the good projection and Poincare map composed with $c\bullet\operatorname{ramifyingOp}(\mathrm{univ})$.
- For a map $B:V\to W$, `IsSpread B η`, at `src/New/Heights/OneDeterminant.lean:90-92`, says that for every $F\subseteq W$ there is an $s$ such that
  $$\dim(B_s^{-1}F)\le\left(\frac{1+\dim F/\dim W}{2}+\eta\right)\dim V.$$
- `exists_few_translates`, at `OneDeterminant.lean:97-111`, requires `[Nontrivial V]` and converts that local spread estimate into a finite almost-spanning family with a logarithmic number of translates.

The finite-dimensional norms, second-moment input behind `IsSpread`, and downstream index construction have separate roles. No statement about individual forms being short is inferred from Theorem B.

## 3. Why the step is needed

Theorem A can control the length and index of translated forms, but those controls are useful at the main inequality only if sufficiently many of the vectors are independent. Theorem B gives both sides of that requirement at once: a bounded number of translates and a loss of at most $4/b^2$ of the dimension. Theorem A then supplies the representatives used by `exists_family_covolumeSq_le`.

## 4. Idea before algebra

Use a logarithmic potential rather than simply counting dimensions. A spread translate cuts down the missing codimension enough to reduce the potential by more than a full source dimension. Choose the **span** $T(t)$ maximal under inclusion subject to the initial budget, not the scalar cost maximal. Any unfilled codimension larger than the permitted proportion would permit a strict enlargement while staying within the same budget. The actual second-moment theorem is needed to produce the local spread property; the greedy argument does not manufacture it.

## 5. Full proof

### 5.1 The abstract selection theorem

Assume `Nontrivial V`, let $C=\dim V>0$, $D=\dim W$, $0<\eta$, and suppose `IsSpread B η`. The case $D=0$ is immediate, so assume $D>0$. Put $T(t)=\sup_{s\in t}\operatorname{range}(B_s)$ and define

$$
E(t)=\#t\,C+\psi(T(t)),\qquad
\psi(F)=5D\log\left(1+\frac{\dim(W/F)}{D\eta}\right).
$$

Choose $T(t)$ maximal under inclusion among finite sets satisfying $E(t)\le E(\varnothing)$. At $t=\varnothing$, the cost is bounded by $5D\log(1+\eta^{-1})$, because $\dim(W/\bot)\le D$ and $\dim F\ge0$.

Now suppose $T(t)$ still misses more than $4\eta D$ dimensions. Write $F=T(t)$, $k=\dim(W/F)$, $a=D\eta$, and $R=\operatorname{range}(B_s)$ for the translate supplied by `IsSpread`. Put $p=\dim(B_s^{-1}F)$ and $r=\dim(F+R)-\dim F$. Rank--nullity for $\operatorname{mkQ}\circ B_s:V\to W/F$ gives $r=C-p$, so spread implies

$$r\ge C\left(\frac{k}{2D}-\eta\right).$$

Since $k>4a$, this gives $r>C\eta>0$, hence a strict enlargement of $T(t)$. Moreover, using $\log z\ge1-z^{-1}$ for $z>0$,

$$
\begin{aligned}
\psi(F)-\psi(F+R)
 &=5D\log\frac{a+k}{a+k-r}\\
 &\ge\frac{5Dr}{a+k}\\
 &\ge5C\frac{k/2-a}{k+a}>C,
\end{aligned}
$$

where the last inequality is equivalent to $k>4a$. The code's `quotientQuotientEquivQuotientSup` supplies the quotient identification, while `range_comp` and the kernel calculations give $r=C-p$.

Inserting $s$ increases the cardinality term by at most $C$ but decreases $\psi$ by more than $C$. Thus $E$ strictly decreases, the new set remains within the initial budget, and strict maximality of $T(t)$ is contradicted. Hence $k\le4\eta D$ and

$$\dim T(t)\ge(1-4\eta)D.$$

The original bound at the empty set then yields

$$
\#t\,C+\psi(T(t))\le5D\log(1+\eta^{-1}),
$$

and discarding the nonnegative $\psi(T(t))$ gives the cardinality estimate in `exists_few_translates`. A constructive alternative is to iterate this insertion while $k>4D\eta$: dimension strictly increases at every step, so at most $D$ steps occur.

### 5.2 Nonzero target and source dimensions

`D.columnCoords.nontrivial` gives `finrank_pos` for the columns. For rows, `D.finrank_rows_ne_zero` applies the spread statement to the whole target. If the target had dimension zero, then after simplifying `finrank_top` to zero, the preimage of this subspace would be the whole source. Spread at $\eta=b^{-2}$ would then bound the nonzero source dimension by $(1/2+b^{-2})$ times itself. The scale inequalities make $b^{-2}<1/2$, a contradiction (`FillingTheorem.lean:45-47`). Thus $0 < finrank rows$.

### 5.3 Instantiation at $\eta=b^{-2}$

Take $V$ to be **`Data.Column`**, $W$ the rows, and $\eta=b^{-2}>0$. `D.ramifiedColumns_fill_rows 1` supplies spread for the map

$$\operatorname{goodProjTranslate}(s)\circ\operatorname{poincare}
 \circ(1\bullet\operatorname{ramifyingOp}(\mathrm{univ})),$$

whose domain is `Data.Column`. Therefore `exists_few_translates` produces the desired budget in terms of $\dim(\mathrm{Column})$:

$$
\#t\,\dim(\mathrm{Column})\le5D\log(1+(b^{-2})^{-1})=5D\log(1+b^2).
$$

The ramifying operator maps onto the ramified columns, and `scaledInclusion` is the inclusion scaled by the nonzero seesaw scalar. Consequently the ranges used by the spread map include (after the unit-scalar simplification) the ranges of `Data.projectedPoincare`; `finrank_mono` at `ShortAndEnough.lean:176-178` turns this range inclusion into

$$
(1-4b^{-2})D\le\dim\left(\sup_{s\in t}\operatorname{range}(\operatorname{projectedPoincare}(s))\right).
$$

Running the abstract selector on the ramified-column subtype instead would give a budget in $\dim(\mathrm{ramifiedColumns})$, which does not imply the required upper bound in $\dim(\mathrm{Column})$. Keeping the two domains distinct is therefore essential. Together with the two positivity conclusions, this is exactly `Data.enough_forms`.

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
- `Nontrivial V` is already necessary for the literal abstract statement. Take $V=0$, $W=\mathbb C$, $\eta=1/8$, and $B=0$. Spread holds vacuously, every selected span is zero, but $(1-4\eta)\dim W=1/2$.
- Maximizing the scalar $E(t)$ would not prove spanning. With $V=W=\mathbb C$, $\eta=1/8$, $B_0=\mathrm{id}$ and $B_1=0$, spread holds, $E(\varnothing)=5\log9$, $E(\{0\})=1$, and $E(\{1\})=1+5\log9$. The scalar maximum is the zero-translate set $\{1\}$, whose span is zero. Even within $E(t)\le E(\varnothing)$, scalar maximization selects $\varnothing$. The required maximization is of $T(t)$ under inclusion within that budget.
- Finite-dimensionality is needed for the rank, quotient and index identities. An analogous statement cannot be inferred for arbitrary infinite-dimensional modules.
- If the ramifying operator does not supply all ramified columns, the computed ranges may be smaller. The spread hypothesis covers the full operator with domain `Data.Column`, not merely the underlying Poincare map on the ramified-column subtype.

## 8. Remaining background

The abstract linear-algebra selection and the final range instantiation are completely expanded above. The analytic basis-check behind `D.ramifiedColumns_fill_rows` remains an independent named input at `FillingTheorem.lean:22-40`, including `Fits.exists_translate_finrank_comap_le` and the mass-dimension inequality. The earlier blocker in the crude second-moment proof is no longer a summary: `CrudeEnergy.lean:180-191` and `Moments.lean:105-182` were expanded in Phase 5, with packet hypotheses, correlation/head-density normalization and the numerical sieve comparison checked in `work/phase5/energy/RESOLUTION.md`. No independent replay of compact Lean 4.35.0 is claimed.

## Attempt and validation

The corrected account adds `Nontrivial V`, replaces scalar-cost maximization by inclusion-maximality of $T(t)$, expands the rank--nullity and logarithmic estimates, and instantiates the spread map on `Data.Column`. The tiny real-number normalization check is compiled in `checks/SpineBChecks.lean`; that check does not recompile the compact module and does not upgrade this self-review to independent verification.
