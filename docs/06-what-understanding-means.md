---
title: "Did the work add understanding? An honest answer, one worked example, and the standard for the paper"
date: "15 December 2026"
---

# 1. The straight answer

No new Lean was written. Kimi took Alpöge's Lean and wrote **prose next to it**: English and
mathematical notation, with each step linked to its line of code. That prose does four different
things, and only three of them have happened so far.

| Kind of help | Happened? | Example |
|---|---|---|
| **Navigation**: what the steps are, in what order, where each one is | Yes | 45 steps, each with file:line and Prove2Me id; the spine picture |
| **Translation**: Lean syntax rewritten as ordinary mathematics | Yes | `D.m * D.remainder ≤ D.logB ^ 2 * D.budget` becomes "m·rem ≤ (log b)²·B" |
| **Audit**: caveats a reader would miss | Yes | [`one_square`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Exchange/OneSquare.lean#L59) allows its constant to be zero; data exist only for large x |
| **Explanation**: *why* each step is true and *why* it is needed | **Mostly not yet** | see Section 2 |

So my earlier sentence "it added understanding" was too strong. The accurate version (ANALYSIS):
the work made the proof **navigable** and **readable in normal notation**, and **flagged real
caveats**; it has **not yet explained the reasons** behind most steps. A "CHECKED" entry means
"the prose matches the Lean", not "the prose explains the Lean".

One more fact matters for credit. Much of the best overview in the paper already exists as
Alpöge's own comments in the code ([`src/New/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean), lines 60 to 115: "What cancels, and
where", the list of scales, the error budget). The paper must say so and credit them.

# 2. One step, three ways: the star inequality

This is the step where the whole upper bound meets the whole lower bound.

## 2a. What Alpöge's Lean says (abridged, [`src/New/Main.lean:121`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121))

```
lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget :=
  D.exists_family_covolumeSq_le.elim fun n ⟨y, i, big, ⟨δ, index, I⟩, short⟩ ↦ by
  set d := (D.rowDim : ℝ)
  set L := D.logB * D.budget
  set h := D.mainHeight - D.m * D.remainder + L
  have crude : -h ≤ D.b ^ 2 * D.x ^ 99 := ...
  have both : d * (D.mainHeight - 3 * L) ≤ d * (D.mainHeight - D.m * D.remainder + L
      + 4 * D.x ^ 99 + 10 * log (1 + D.b ^ 2) * D.budget) := ...
  -- divide by `d`; `h_main` cancels
  calc D.m * D.remainder ≤ 4 * L + 4 * D.x ^ 99 + 10 * log (1 + D.b ^ 2) * D.budget := ...
    _ ≤ _ := D.le_of_hasLogBound
```

## 2b. What Kimi wrote (paper, Theorem 6.1, marked CHECKED)

> Take the family from Theorems A and B and put d = r_D, L = B log b, and h = h_main − m rem + L.
> Theorem C gives d(h_main − 3L) ≤ dh + (d − n)(−h) + 2δ. Use |h_main| + m|rem| ≤ b²x⁹⁹ for −h,
> the bound d − n ≤ 4d/b², and the index bound 2δ ≤ 10 d log(1 + b²) B. Divide by d > 0. Then
> h_main cancels [...]. This is exactly [New/Main.lean:123-145](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L123-L145).

This is correct and faithful. But it is the Lean, line by line, in different symbols. A reader
still does not know what h_main is, why it cancels, why that cancellation is the heart of the
proof, or why "m·rem small" has anything to do with zeros of L-functions.

## 2c. What a real explanation looks like (the standard for every step)

**(1) The statement in plain words.** For the data chosen at scale x, the number of lifts m times
the prime error "rem" is at most (log b)² times a budget B. Since m is about √x, this says the
prime error is small, roughly 1/√x relative to its natural size.

**(2) The objects.** *rem* (`Data.remainder`, `ShortAndEnough.lean:42`) adds up, over certain
places τ, the difference between a weighted prime sum and its predicted main value: it measures
how far the primes deviate from prediction. *h_main* (`Data.mainHeight`, line 32) is a large main
term, m·k·(cost). *d* is the dimension of the space of "rows" (cusp forms on a unitary group).
*B* = f·a·(log b)³ (`AdmissibleData.lean:143`) is the unit of acceptable error, and L = (log b)·B.

**(3) Why this step is needed.** It is the meeting point. Everything before it builds two
estimates for the size of one family of forms; everything after it turns "rem is small" into
"no zeros". Without it the two halves never touch.

**(4) The idea, before any algebra.** Measure the same family of forms two ways.
From above (Theorems A and B): we can build nearly d short forms, so their family is at most
about d·(h_main − m·rem) in log-size. The prime error *helps* here: it is subtracted.
From below (Theorem C): any integral family that nearly fills the space must have log-size at
least about d·h_main. Both measurements contain the same huge term d·h_main. Put them together
and it cancels, leaving m·rem squeezed by the small error terms only. This is the same shape as
an old trick: two estimates of one quantity whose main terms cancel, so the remainder is forced
to be small.

**(5) The proof, every inequality justified.**

1. Theorem C (`integral_forms_long`) gives d(h_main − 3L) ≤ (log-size of the family) + 2δ, where
   δ is the index cost.
2. Theorem A says each of the n forms has log-size at most h, with h = h_main − m·rem + L.
   Writing the family's log-size as d·h + (d − n)(−h) accounts for the d − n missing dimensions.
3. Theorem B says the missing share is tiny: d − n ≤ (4/b²)·d.
4. A crude size bound (`abs_mainHeight_add_remainder_le`) gives −h ≤ b²x⁹⁹, so the missing
   dimensions cost at most (4/b²)·d·b²x⁹⁹ = 4d·x⁹⁹.
5. The index bound gives 2δ ≤ 10·d·log(1 + b²)·B.
6. Put 1 to 5 together and divide by d > 0:
   h_main − 3L ≤ h_main − m·rem + L + 4x⁹⁹ + 10 log(1 + b²)·B.
7. Subtract h_main from both sides (the cancellation): m·rem ≤ 4L + 4x⁹⁹ + 10 log(1 + b²)·B.
8. On the chosen scales, b is astronomically larger than x, so x⁹⁹ is negligible, L = (log b)·B,
   and log(1 + b²) is about 2 log b. The right side is about 24·(log b)·B, which is far below
   (log b)²·B because log b itself is huge (`le_of_hasLogBound`).

**(6) A worked example with numbers** (toy values, computed in Python; not the real sizes).
Take log b = 100 and B = 1, so L = 100. Step 7 gives
m·rem ≤ 4·100 + 10·log(1 + e²⁰⁰) = 400 + 2000 = 2400 (ignoring x⁹⁹), and the target is
(log b)²·B = 10,000, so the bound holds with room. For the cancellation, take d = 10,
h_main = 5000, m·rem = 300: the lower side d(h_main − 3L) is 47,000 and d·h is 48,000. Change
h_main to any other value and both sides move by the same 10·Δ: that is the cancellation.

**(7) What breaks without each hypothesis.** Without Theorem B (enough forms), d − n could be
most of d, the missing-dimension cost would be of size d·b²x⁹⁹, and the bound on m·rem would be
useless. Without the integrality in Theorem C there is no lower bound at all. Without the
scale condition "b far larger than x", the x⁹⁹ term would not be negligible.

**(8) What this explanation still leaves open.** Why Theorems A, B and C hold (Chapters 2 and 3),
and how `remainder_eq` turns "m·rem small" into "the prime error at x is at most x^(8ε−1/2)".
The second is still INFERRED in phase 2.

Parts (1), (3), (4), (6) and (7) are the understanding. Part (5) alone is what Kimi produced.

# 3. The explanation standard for the paper

Every step in the paper gets these eight parts, in this order. A step is **EXPLAINED** only when
all eight are present; CHECKED remains the lower grade "prose matches the Lean".

1. Statement in plain words (no symbols in the first sentence).
2. Every object defined, with its Lean name and line.
3. Why this step is needed: what comes before, what uses it.
4. The idea in a few sentences, before any algebra.
5. The proof with every inequality justified by a named earlier result.
6. A worked example with computed numbers (toy sizes allowed, labelled as toy).
7. What breaks if a hypothesis is removed.
8. What is still unexplained, and what background would explain it.

Credit Alpöge's own code comments wherever they supply part 3 or 4.

# 4. How to move forward

1. **Phase 3 (Kimi)**: rebuild the paper with the who-did-what section, and apply the
   eight-part standard **to the spine first** (about 10 steps: setup, A, B, C, star inequality,
   window lemma, Landau, GRH, RH). Use Section 2c above as the model.
2. **Result**: a short paper "The architecture of the Alpöge proof, explained", about 25 pages,
   where every spine step is EXPLAINED and Theorems A, B, C are explained at the level of their
   statements and roles. This is achievable and is a real contribution to understanding.
3. **Phase 4**: push the standard down into Theorems A and B, then C. The deep automorphic and
   p-adic parts will need a human expert; send them the part (8) lists, not the whole paper.
4. **Review and publication**: see `04-getting-it-reviewed.md`. A journal will need you to
   rewrite in your own words, which is easier once every step has the eight parts.

*Status: analysis by Claude Code from the Lean source at commit 72fead1 and the phase 2 paper,
15 Dec 2026. The toy numbers were computed; the real sizes are in [New/Main.lean lines 85 to 110](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L85-L110).
Not refereed.*
