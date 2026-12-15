# Phase 6 corrections to earlier exposition

These are corrections noticed during Phase 6 review. The files in `deliver/phase5/` remain unchanged. This record distinguishes build acceptance of that package from independent mathematical review of every sentence in it.

## Numerical examples

1. **The admissible-data scale parameter.** The Phase 5 script used $a=0.0008$ and $y=250000$, hence $ay=200$, but printed $W=\exp(16)$ alongside the numerical value of $\exp(200)$. Phase 6 prints $W=\exp(200)$, approximately $7.225974\times10^{86}$. The error was in the exponent's printed label, not in the constructor proof.
2. **A derived density comparison.** The first draft of the Phase 6 toy paragraph incorrectly asserted an intermediate numerical equality. With $A=1,n=2,H=2,W=100,Z=20$ and $\#T=1$, elementary substitution gives
   $$An2^nWH^2=3200,\qquad qAn2^nWH^2=1600.$$
   The correct comparison for the stated (D0) to (D3) chain is therefore
   $$AZ=20\le1600\le\#T W^4=10^8\le\#T W^6=10^{12}.$$
   The corrected comparison witnesses the intended inequalities. No theorem statement is changed.
3. **Other scratch decimal values.** An intermediate scratch estimate of $100\log101$ was corrected numerically to $461.512052$ approximately, and the one-sided logarithm to $-931.746772$ approximately. Compiled checks do not claim to prove those decimal values; `checks/numerical.py` computes them and reports the approximation scope. Lean separately proves only the elementary inequalities compiled in the check files.
4. **IEEE-double underflow.** A direct finite comparison of $\exp(-940)$ and $\exp(-920)$ failed because both rounded to zero. The numerical script now compares logarithms, proving
   $$\log(2\cdot3840)+2000(-0.47+0.46)=-11.053625\ldots<0.$$
   This failed numerical call is not counted as a failed residual proof attempt.

## Projection definition

An intermediate draft of `spine-B.report.md` gave an incomplete projected Poincare map, omitting `Data.scaledInclusion`. The corrected definition is

$$\texttt{Data.projectedPoincare}(s)
 =\operatorname{goodProjTranslate}(s)\circ\operatorname{poincare}
 \circ\operatorname{scaledInclusion}$$

at `ShortAndEnough.lean:116-121`. The proof already included the ramifying operator used by this inclusion, so the error was in the displayed definition, not the selection mechanism. It was fixed before the section was built into the paper.

## Status consistency and source versions

- The first coverage matrix preserved the Phase 5 grades. It now carries both `our_grade_phase5` and `current_grade` fields. The printed column uses only the corrected current grade.
- The current JustRH TeX contains 21 numbered `hypothesis` environments. The older triage uses a different dependency set and marks a mass-formula input as a hypothesis even though current TeX makes it Proposition 15.3 with a proof. Both are reported with version labels rather than forced into one count.
- Text edited for line breaking preserves all definitions and equations. Display-label fixes and identifier escaping are typography changes, not proof changes.
