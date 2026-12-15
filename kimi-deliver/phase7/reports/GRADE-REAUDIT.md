# Phase 6 re-audit of the fifteen EXPLAINED entries

## Standard and outcome

The grading applies to exposition, not to whether Lean accepts a declaration. All eight requested components must contain substantive mathematics: plain statement, precisely identified objects and Lean locations, purpose, motivating idea before algebra, complete proof at the chosen dependency level, worked numerical example, failure analysis for the hypotheses actually used, and remaining background. Generic generated prose, an eventual example with no numerical calculation, or a source citation by itself does not satisfy a component.

The audit read the entry text in `deliver/phase5/entries-with-explanation-status.json`, the corresponding proof declarations at the pinned compact commit, and the Phase 5 renderer fields for purpose, definitions, idea, examples, failures and background. The retained numerical examples are not confused with witnesses for the full theorem. They check only the finite calculation they display, with approximations such as $\exp(16)$ marked as approximations rather than exact decimal equalities in the new paper.

**Corrected starting count: 9 EXPLAINED, 27 CHECKED, 9 INFERRED.** Six entries are returned from EXPLAINED to CHECKED because their current text does not yet provide the complete proof promised by the grade. This is not a change in mathematical truth or kernel status.

## Retained EXPLAINED

| Entry | Reason the eight parts are substantive |
|---|---|
| `spine-data` | `DataExist.lean:52-108` is expanded: eventual bounds, two power-near constructions, modulus bounds, two prime-window uses, class-group choice, Behrend order, scale fields and final tower-degree density. Numerical scale and density checks are explicit, and the remaining prime-window attribution is separated. |
| `spine-volume` | `TriangleNorms.lean:20-66` and `RowVolume.lean:37-58` are expanded through both inductions, the zero-scalar branch, the Hecke pairing, normalization, determinant product, cost recurrence and nonvanishing from injectivity. No hidden nonzero sequential scalar is used. |
| `spine-star` | `New/Main.lean:121-146` is fully compared, including the exact sign of $h$, missing dimensions, index, positive-dimensional division and scale absorption. Its numerical example checks the actual first comparison and final budget. |
| `spine-A` | `ShortAndEnough.lean:138-168` explains the rational scalar, the two length requirements and the `IndexDvd` construction, with each named input attached to the clause it discharges. The failure section correctly isolates the rational nonzero scalar and the index input. |
| `spine-family` | `LongForms.lean:78-92` is a short assembly: exact-span replacement by the selected translate set, basis extraction from that span, representation through A, inheritance of the index, dimension and covariance bounds. At this declared dependency level no deeper step is hidden. |
| `spine-C` | `LongForms.lean:63-71` supplies the fit family, reciprocal squared-volume identity, both height bounds, nonnegativity of the constant family and final scale rearrangement. The numerical example tests the signed height combination and illustrates why individual heights need not be positive. |
| `spine-product-formula` | The finite prime-support argument is complete. The $-6/5$ example calculates all three prime exponents and the cancellation. Removing $q=0$ or a supporting prime is analyzed explicitly. |
| `ch2-jet-size` | `SizeEstimates.lean:55-60` is a complete factorial and logarithm calculation: factorial divisibility, ascending-factorial bound, monotonicity and the harmless nonnegative normalization term. Its toy index example and boundary analysis are real calculations. |
| `spine-rh` | The specialization is complete: in the open strip, $s=1$ is excluded by $\Re s<1$ and $-2(n+1)$ is excluded by $\Re s>0$, so `riemannHypothesis` gives `riemannZeta_eq_zero_re` exactly. This does not promote its more substantial ancestor entries by transitivity. |

## Returned to CHECKED

| Entry | What the current exposition still omits | Required repair before any later promotion |
|---|---|---|
| `spine-polar` | The prose names the five `IsPolar` fields and the source lemma calls but does not display the actual finite-prime Laplace sum or the residue-limit calculation. "Applying it" is not the promised complete proof. | Supply the change-of-variables sum, the two-channel residue numerator, each denominator factor, and the meromorphic uniqueness argument, then recheck against `PrimeError.lean:69-111`. |
| `spine-crude` | The proof compresses the entire remainder and weight algebra into "expand" and "absorb". It never exhibits the finite monomial bound nor the scale conversion used at `ShortAndEnough.lean:74-82`. | State the coefficient and exponent bounds, including sign, before applying `D.le_of_hasLogBound`. |
| `spine-window` | The text gestures at $k\asymp t^2/9$ and factorial domination but does not write the actual integrand, the negative $e^{-t}$ contribution, or the inequalities that dominate the auxiliary tails. | Reconstruct the exact integral and its three contributions from `OneSidedCriterion.lean:73-105`, including the sign away from $[t,t^2]$. |
| `ch3-height-nonneg` | The proof says "bound the norm" without recording field degree, norm valuation, finite support or the use of conjugate embeddings. | Expand `Heights.lean:65-77` into the archimedean and nonarchimedean calculations and state how algebraic finiteness makes the product finite. |
| `spine-ratio-sq` | "Heights add" suppresses the cost of the common scalar and the arithmetic that turns $m$ one-lift bounds into the stated coefficient. | Expand `LongForms.lean:19-32`, including the $mD.B_0$ identity, product of heights, constants and powers. |
| `spine-grh` | The unit-class and parameter calculations are summarized as applicable. The change-of-level zero factor and the pole exception are named, not calculated. | Expand `New/Main.lean:174-190`, including $N_0=18480q$, the class $9240q-1$, its square, the epsilon bounds, and the finite Euler-factor preservation of the zero. |

## Corrected status semantics

CHECKED remains a meaningful grade: the prose was matched to the source, but the delivered explanation does not yet meet the complete eight-part standard. No entry is raised merely because Banks, Rubinstein or Adriazola has a related outline. External material can guide a repair, but it cannot replace a source-matched proof.

The next promotions, if any, must include the full eight parts in this phase rather than retroactively changing the verdict above. They are recorded separately in `RESIDUAL-WORK.md` and the corrected final entry table.
