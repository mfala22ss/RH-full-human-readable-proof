---
title: "How to read the proof graph"
date: "15 December 2026"
---

# 1. What the graph is

The graph on page 7 of the phase 2 paper (`phase2/rh-grh-readable-proof.pdf`) and in
`phase2/blueprint.pdf` is a map of **45 steps** of Alpöge's proof.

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

Total: 59 arrows (counts from `phase2/edge-kinds.json`).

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
| 3.1 | Behrend-free set | `New/Data/DataExist.lean:20` | CHECKED |
| 3.2 | Class-group pigeonhole | `New/Data/DataExist.lean:41` | CHECKED |
| 3.3 | Thick places have residue class minus one | `New/Data/Magnitudes` | CHECKED |
| 3.4 | The level prime pays the lift excess | `New/Endgame/ShortAndEnough` | CHECKED |
| 3.5 | Moments of a polar error | `New/Endgame/OneSidedCriterion.lean` | CHECKED |
| 3.6 | A good quadratic twist | `Lib/Analytic/QuadraticTwist/ZeroFreeTwist` | INFERRED |
| 3.7 | The prime error is polar | `New/Endgame/PrimeError.lean:69` | CHECKED |
| 3.8 | Admissible data exist at every large scale | `New/Data/DataExist.lean` | INFERRED |
| 3.9 | A good second scale exists in every long window | `New/Endgame/` | CHECKED |
| 3.10 | One-sided prime bounds give a zero-free half-plane | `New/Endgame/` | INFERRED |

**Chapter 2. Upper bound: Theorems A and B**

| No. in paper | Step | Lean file | Status |
|---|---|---|---|
| 4.1 | Seesaw transfers period proportionality | `Lib/Weil/CompactLift/` | CHECKED |
| 4.2 | Root lemma and the Stepanov count | `New/TwistedHecke/RootLemma` | INFERRED |
| 4.3 | Stirling monotonicity with error | `New/Columns/SizeEstimates` | CHECKED |
| 4.4 | One-sided Poisson induction | `New/Filling/GlobalSieve.lean:92` | CHECKED |
| 4.5 | Crude bound for main height and remainder | `New/Endgame/ShortAndEnough` | CHECKED |
| 4.6 | Local jet-exponent lower bound | `New/Columns/JetExponentBound` | CHECKED |
| 4.7 | Short ramified columns span | `New/Columns/ChainValuation.lean` | CHECKED |
| 4.8 | Positive-kernel sieve | `New/Filling/GlobalSieve.lean:172` | CHECKED |
| 4.9 | Theorem A: short forms | `New/Endgame/ShortAndEnough.lean:138` | CHECKED |
| 4.10 | Main-term energy bound | `New/Filling/Moments.lean:105` | INFERRED |
| 4.11 | Theorem B: enough forms | `New/Endgame/ShortAndEnough.lean` | INFERRED |
| 4.12 | Family lemma: Theorems A and B together | `New/Endgame/LongForms` | CHECKED |

**Chapter 3. Lower bound: Theorem C**

| No. in paper | Step | Lean file | Status |
|---|---|---|---|
| 5.1 | Exchange of theta integrals | `New/Exchange/ExchangeTheorem` | INFERRED |
| 5.2 | Ribet's method to first order | `New/Selmer/RibetFirstOrder.lean` | INFERRED |
| 5.3 | Few low jumps | `New/Lift/ExponentTheorems.lean:69` | INFERRED |
| 5.4 | One determinant inequality | `New/Heights/OneDeterminant.lean` | CHECKED |
| 5.5 | Finite rational product formula | `New/Heights/Heights.lean:28` | CHECKED |
| 5.6 | Lift and descent square law | `New/Exchange/OneSquare.lean:59` | INFERRED |
| 5.7 | Sparse thick letters bound cup products | `New/Lift/SparseThickLetters` | INFERRED |
| 5.8 | Product formula nonnegativity | `New/Heights/Heights.lean:65` | CHECKED |
| 5.9 | Chain volume is a product of lift volumes | `New/Rows/RowVolume.lean` | INFERRED |
| 5.10 | Crude rows span | `New/Exchange/CrudeRows.lean:191` | INFERRED |
| 5.11 | One twist makes all Selmer groups short | `New/Selmer/TwistForRows` | INFERRED |
| 5.12 | Height of the twisted row determinant | `New/Endgame/LongForms` | CHECKED |
| 5.13 | Fit families of twists exist | `New/Selmer/FitTwistsExist.lean:24` | INFERRED |
| 5.14 | Cost of one lift | `New/Rows/LiftVolumeHeight.lean:103` | INFERRED |
| 5.15 | Height of the squared volume ratio | `New/Endgame/LongForms.lean` | CHECKED |
| 5.16 | Theorem C: integral forms are long | `New/Endgame/LongForms.lean` | CHECKED |

**Chapter 4. Endgame: from the star inequality to RH**

| No. in paper | Step | Lean file | Status |
|---|---|---|---|
| 6.1 | The main inequality (the star inequality) | `New/Main.lean:121` | CHECKED |
| 6.2 | One-sided bound for the prime error | `New/Main.lean:149` | INFERRED |
| 6.3 | GRH in zero-free half-plane form | `New/Main.lean:174` | CHECKED |
| 6.4 | Dirichlet zeros lie on the critical line | `New/Main.lean:194` | CHECKED |
| 6.5 | Half-plane nonvanishing implies RH | `New/Main.lean:200` | CHECKED |
| 6.6 | Mathlib's Riemann Hypothesis | `Main.lean:4` | CHECKED |
| 6.7 | Critical-strip Riemann Hypothesis | `Main.lean:6` | CHECKED |

Line numbers are at commit 72fead1 of `lsernau/grh-lean`, folder `grh-compact/src`; some file
names were cut off in the paper's text and are shown here without their line number.
Source of this table: the phase 2 paper's theorem headings and faithfulness lines.
