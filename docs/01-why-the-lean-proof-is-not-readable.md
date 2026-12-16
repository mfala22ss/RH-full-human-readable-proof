# 1. Why the Alpöge Lean proof does not give human understanding

A Lean proof answers one question: **does the statement follow from the axioms?** For RH the answer is
yes, checked by machine (status: ESTABLISHED, [Lean FRO and Mathlib statement of 21 Nov 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)). A
mathematician asks a second question: **why is it true?** The Lean proof does not answer that, for
five measurable reasons.

## 1.1 Size

| Edition | Size | Source |
|---|---|---|
| Original (Alpöge) | about 17 million lines, 175,187 modules | Alpöge, Sutherland |
| Compact (Sernau) | 112,827 lines in 794 files under [`grh-compact/src`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src) | counted in this repo from commit 72fead1 |
| Alpöge's unreleased AI exposition | more than 250,000 pages | [Zhang, preliminary note](https://hexagonmath.org/2611.00809v2), p. 2 |

Nobody reads 113,000 lines of Lean as an argument. A referee needs a few hundred pages at most.

## 1.2 Where the lines are (compact edition, measured)

| Part | Lines | Share | Role |
|---|---|---|---|
| Spine: [`New/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean), [`New/Endgame`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame), [`New/Data`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data) | 1,917 | 1.7% | the chain: main inequality, then the prime-error bound, then GRH, then RH |
| Rest of [`src/New`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New) | 33,031 | 29.3% | the proofs of Theorems A, B and C, the new mathematics |
| [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib) | 77,850 | 69.0% | background missing from Mathlib: class field theory, p-adic Hodge theory, Shimura varieties, Siegel-Weil, theta correspondence |

Two thirds of the proof is textbook-level background (ANALYSIS: in principle citable rather than
re-explained), written out because Mathlib lacks it. Human readers would cite a textbook instead.
That replacement has not been checked: the repository's own [`REFERENCES.md`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md) lists 196 citations, of
which 57 were compared with the source and the place confirmed, 30 confirmed at second hand, and 109
have no confirmed place.

## 1.3 Names are not meanings

Lean checks proofs, not names. J. L. Nielsen pointed out that on the proof route a "geometry"
predicate is defined as `True` (`anyGeometry`), some lattice identifications hold by definition, and
a height is fixed by assignment. Independent audits (arXiv 2611.37492; Zeng's GitHub rebuttal) agree
with the observation and reject the conclusion: the proof is valid, the names mislead. For a reader
this matters a lot: prose written from declaration names will describe a geometry the proof does not
use. Every explanation has to be read from the code.

## 1.4 The code was not written to be read

Alpöge's own description: "The Lean is full of garbage obviously, but compiles." Most Prove2Me nodes
for the proof carry generated text that names the source file and the imported lemmas, not a
mathematical explanation (survey in the user's reading map, 2026-12-05).

## 1.5 No human has read it end to end

The lsernau README says the proof has passed machine checks only and no mathematician has read it
through. The existing prose has limits:

| Prose | Length | Limit |
|---|---|---|
| Alpöge, [remark.pdf](https://alpo.ge/remark.pdf) | 4 pages | no proof |
| [Robin Zhang, preliminary note](https://hexagonmath.org/2611.00809v2), 22 Nov 2026 | 76 pages | most of Section 2 onward written by AI; the author does not claim it is faithful to the Lean |
| Baiying Liu, [arXiv 2611.38136](https://arxiv.org/abs/2611.38136) (v2, 1 Dec 2026) | full prose proof claimed | not refereed; follows Sernau's arrangement |
| [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/), Waterloo exposition | 265 pages, zeta case | working draft |

## What would count as "human understanding"

A proof is understood when a qualified referee can check each step in prose, each step is tied to a
verified formal step, and every background fact is a citation the referee can look up. That is the
target of `02-the-approach.md`.
