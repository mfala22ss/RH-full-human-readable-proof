---
title: "How to read the proof graph"
date: "15 December 2026"
---

# 1. What the graph is

The graph on page 7 of the phase 2 paper ([`phase2/rh-grh-readable-proof.pdf`](../phase2/rh-grh-readable-proof.pdf)) and in
[`phase2/blueprint.pdf`](../phase2/blueprint.pdf) is a map of **45 steps** of Alpöge's proof.

- **A box** is one step: one theorem in Alpöge's Lean code. Its label (for example
  `spine-star`) is only an internal name; the table in Section 4 gives every step its plain title.
- **The word in the box** is the status of **our explanation**, not of the mathematics.
  Every step is already proved by Lean.
  - CHECKED (28 steps): our prose matches the Lean.
  - INFERRED (17 steps): our prose summarises the step but does not yet explain it.
  - EXPLAINED (0 steps so far): all eight parts of the standard in `06-what-understanding-means`.
- **An arrow from A to B** means "step A uses step B".

# 2. The five kinds of arrow

| Kind | How it is drawn | Count | Plain meaning |
|---|---|---|---|
| platform-import | solid green | 19 | The Prove2Me proof of A that was picked as the route imports B directly. |
| platform-decomposition | solid orange | 15 | Some accepted Prove2Me proof of A reaches B, just not the picked one. |
| transitive | dotted | 9 | A reaches B only through named steps in between. |
| module-internal | solid gray | 2 | A calls B inside the same Lean file, so Prove2Me shows no separate arrow. |
| expository-only | dashed gray | 14 | Not a Lean dependency at all. Drawn only because the explanation needs it. |

Total: 59 arrows (counts from [`phase2/edge-kinds.json`](../phase2/edge-kinds.json)).

**Why there are two graphs.** The paper's graph (45 boxes, 59 arrows) is drawn for a reader.
The Prove2Me graph of the same 45 nodes has only 27 direct arrows, because many uploaded proofs
paste whole Lean files in instead of importing them. Neither is wrong; they answer different
questions ("what does a reader need?" versus "what did this upload import?").

# 3. The whole proof in twelve boxes

The 45-step graph is hard to read. This is the same proof at the level of its architecture.
Status in brackets.

```mermaid
flowchart TD
  D["Setup: admissible data exist at every large scale (3.8) [INFERRED]"]
  A["Theorem A: short forms exist (4.9) [CHECKED]"]
  B["Theorem B: enough forms exist (4.11) [INFERRED]"]
  F["Family lemma: A and B together (4.12) [CHECKED]"]
  C["Theorem C: integral forms are long (5.16) [CHECKED]"]
  S["Star inequality: upper meets lower, the main term cancels (6.1) [CHECKED]"]
  W["Window lemma: a good second scale (3.9) [CHECKED]"]
  O["One-sided bound: prime error at most x^(8e-1/2) (6.2) [INFERRED]"]
  L["Landau: one-sided prime bound gives no zeros (3.10) [INFERRED]"]
  G["GRH, half-plane form (6.3) [CHECKED]"]
  GL["GRH: zeros on the critical line (6.4) [CHECKED]"]
  R["RH (6.5 to 6.7) [CHECKED]"]
  D --> A & B & C
  A --> F
  B --> F
  F --> S
  C --> S
  S --> O
  W --> O
  O --> L
  L --> G --> GL --> R
```

Read it top to bottom: build the data, get the upper bound (A, B) and the lower bound (C),
squeeze them together (star), turn "small prime error" into "no zeros" (Landau), finish.
Here the arrows point in the direction of the argument (B is used to get F), the reverse of the
paper's "uses" arrows.

# 4. All 45 steps

**Chapter 1. Setup: data and the analytic dictionary**

| No. in paper | Step | Lean file | Status |
|---|---|---|---|
| 3.1 | Behrend-free set | [src/New/Data/DataExist.lean:20](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L20) | CHECKED |
| 3.2 | Class-group pigeonhole | [src/New/Data/DataExist.lean:41](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L41) | CHECKED |
| 3.3 | Thick places have residue class minus one | [src/New/Data/Magnitudes.lean:34](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/Magnitudes.lean#L34) | CHECKED |
| 3.4 | The level prime pays the lift excess | [src/New/Endgame/ShortAndEnough.lean:48](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L48) | CHECKED |
| 3.5 | Moments of a polar error | [src/New/Endgame/OneSidedCriterion.lean:41](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L41) | CHECKED |
| 3.6 | A good quadratic twist | [src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean:193](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L193) | INFERRED |
| 3.7 | The prime error is polar | [src/New/Endgame/PrimeError.lean:69](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/PrimeError.lean#L69) | CHECKED |
| 3.8 | Admissible data exist at every large scale | [src/New/Data/DataExist.lean:49](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data/DataExist.lean#L49) | INFERRED |
| 3.9 | A good second scale exists in every long window | [src/New/Endgame/OneSidedCriterion.lean:73](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L73) | CHECKED |
| 3.10 | One-sided prime bounds give a zero-free half-plane | [src/New/Endgame/OneSidedCriterion.lean:28](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/OneSidedCriterion.lean#L28) | INFERRED |

**Chapter 2. Upper bound: Theorems A and B**

| No. in paper | Step | Lean file | Status |
|---|---|---|---|
| 4.1 | Seesaw transfers period proportionality | [src/Lib/Weil/CompactLift/RallisFormula.lean:148](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib/Weil/CompactLift/RallisFormula.lean#L148) | CHECKED |
| 4.2 | Root lemma and the Stepanov count | [src/New/TwistedHecke/RootLemma.lean:88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/TwistedHecke/RootLemma.lean#L88) | INFERRED |
| 4.3 | Stirling monotonicity with error | [src/New/Columns/SizeEstimates.lean:55](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/SizeEstimates.lean#L55) | CHECKED |
| 4.4 | One-sided Poisson induction | [src/New/Filling/GlobalSieve.lean:92](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L92) | CHECKED |
| 4.5 | Crude bound for main height and remainder | [src/New/Endgame/ShortAndEnough.lean:74](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L74) | CHECKED |
| 4.6 | Local jet-exponent lower bound | [src/New/Columns/JetExponentBound.lean:168](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/JetExponentBound.lean#L168) | CHECKED |
| 4.7 | Short ramified columns span | [src/New/Columns/ChainValuation.lean:251](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns/ChainValuation.lean#L251) | CHECKED |
| 4.8 | Positive-kernel sieve | [src/New/Filling/GlobalSieve.lean:172](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/GlobalSieve.lean#L172) | CHECKED |
| 4.9 | Theorem A: short forms | [src/New/Endgame/ShortAndEnough.lean:138](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L138) | CHECKED |
| 4.10 | Main-term energy bound | [src/New/Filling/Moments.lean:105](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/Moments.lean#L105) | INFERRED |
| 4.11 | Theorem B: enough forms | [src/New/Endgame/ShortAndEnough.lean:173](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L173) | INFERRED |
| 4.12 | Family lemma: Theorems A and B together | [src/New/Endgame/LongForms.lean:78](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L78) | CHECKED |

**Chapter 3. Lower bound: Theorem C**

| No. in paper | Step | Lean file | Status |
|---|---|---|---|
| 5.1 | Exchange of theta integrals | [src/New/Exchange/ExchangeTheorem.lean:16](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/ExchangeTheorem.lean#L16) | INFERRED |
| 5.2 | Ribet's method to first order | [src/New/Selmer/RibetFirstOrder.lean:91](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/RibetFirstOrder.lean#L91) | INFERRED |
| 5.3 | Few low jumps | [src/New/Lift/ExponentTheorems.lean:69](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/ExponentTheorems.lean#L69) | INFERRED |
| 5.4 | One determinant inequality | [src/New/Heights/OneDeterminant.lean:129](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/OneDeterminant.lean#L129) | CHECKED |
| 5.5 | Finite rational product formula | [src/New/Heights/Heights.lean:28](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L28) | CHECKED |
| 5.6 | Lift and descent square law | [src/New/Exchange/OneSquare.lean:59](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/OneSquare.lean#L59) | INFERRED |
| 5.7 | Sparse thick letters bound cup products | [src/New/Lift/SparseThickLetters.lean:253](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Lift/SparseThickLetters.lean#L253) | INFERRED |
| 5.8 | Product formula nonnegativity | [src/New/Heights/Heights.lean:65](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L65) | CHECKED |
| 5.9 | Chain volume is a product of lift volumes | [src/New/Rows/RowVolume.lean:37](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/RowVolume.lean#L37) | INFERRED |
| 5.10 | Crude rows span | [src/New/Exchange/CrudeRows.lean:191](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/CrudeRows.lean#L191) | INFERRED |
| 5.11 | One twist makes all Selmer groups short | [src/New/Selmer/TwistForRows.lean:14](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/TwistForRows.lean#L14) | INFERRED |
| 5.12 | Height of the twisted row determinant | [src/New/Endgame/LongForms.lean:39](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L39) | CHECKED |
| 5.13 | Fit families of twists exist | [src/New/Selmer/FitTwistsExist.lean:24](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Selmer/FitTwistsExist.lean#L24) | INFERRED |
| 5.14 | Cost of one lift | [src/New/Rows/LiftVolumeHeight.lean:103](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/LiftVolumeHeight.lean#L103) | INFERRED |
| 5.15 | Height of the squared volume ratio | [src/New/Endgame/LongForms.lean:19](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L19) | CHECKED |
| 5.16 | Theorem C: integral forms are long | [src/New/Endgame/LongForms.lean:63](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L63) | CHECKED |

**Chapter 4. Endgame: from the star inequality to RH**

| No. in paper | Step | Lean file | Status |
|---|---|---|---|
| 6.1 | The main inequality (the star inequality) | [src/New/Main.lean:121](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121) | CHECKED |
| 6.2 | One-sided bound for the prime error | [src/New/Main.lean:149](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L149) | INFERRED |
| 6.3 | GRH in zero-free half-plane form | [src/New/Main.lean:174](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L174) | CHECKED |
| 6.4 | Dirichlet zeros lie on the critical line | [src/New/Main.lean:194](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L194) | CHECKED |
| 6.5 | Half-plane nonvanishing implies RH | [src/New/Main.lean:200](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L200) | CHECKED |
| 6.6 | Mathlib's Riemann Hypothesis | [src/Main.lean:4](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L4) | CHECKED |
| 6.7 | Critical-strip Riemann Hypothesis | [src/Main.lean:6](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L6) | CHECKED |

Line numbers are at commit 72fead1 of [`lsernau/grh-lean`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact), folder [`grh-compact/src`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src); some file
names were cut off in the paper's text and are shown here without their line number.
Source of this table: the phase 2 paper's theorem headings and faithfulness lines.
