# 2. The approach: a Lean-linked blueprint

## The idea in one paragraph

Do not translate 113,000 lines into prose. Cut the proof into **steps a mathematician recognises**
(theorems, propositions, lemmas). For each step write the statement in standard notation and a proof
of at most one page, and attach the exact Lean declaration and Prove2Me node that verify it. Where a
step is textbook background, replace the Lean with a checked citation. The result reads like a paper,
and every sentence can be traced to a machine-checked line.

This is the "blueprint" format of Lean projects such as Kevin Buzzard's Fermat's Last Theorem
project and the PFR project (leanblueprint, Patrick Massot).

## Why this makes the proof human-readable

| Obstacle (from `01`) | How the blueprint removes it |
|---|---|
| Size | The reader follows about 200 to 400 named steps, not 113,000 lines; [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib) (69%) becomes citations |
| Names mislead | Each entry has a **faithfulness line**: does the Lean statement say what the prose says, in both directions? Trivial definitions are flagged in the text |
| Code not written to be read | Prose is written per step; the Lean is the evidence, not the text |
| No one has read it | Every entry is tagged CHECKED (read against the Lean) or INFERRED; the INFERRED list is the referee's worklist |
| AI prose untrustworthy | Each prose step points to a kernel-checked declaration, so an error in the prose cannot hide an error in the mathematics; it can only misdescribe it, which the faithfulness line exposes |

## Structure

| Chapter | Lean source (compact edition) | Folders | State |
|---|---|---|---|
| 0 Spine | [`New/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean), [`New/Endgame`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame), [`New/Data`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data) | Main, Endgame, Data | explained ([mission 16fb55a5](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading), 19 milestones) |
| 1 Theorem A, short forms | [`Data.short_forms`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L138) | Curve, Columns, TwistedHecke, Core, Seesaw | open |
| 2 Theorem B, enough forms | `Data.enough_forms` | Filling, RealPlace, DiscreteSeries | open |
| 3 Theorem C, integral forms are long | [`Data.integral_forms_long`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L63) | Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil, Selmer, Patching, Lift | open |
| 4 Background | [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib) | 16 folders | open: one checked citation per result |

## The argument in plain words (chapter 0, already explained)

The proof never looks at zeros until the last step. It bounds a weighted count of primes, and a
classical criterion (Landau type) turns that bound into a region with no zeros. The count is bounded
by measuring one quantity, a covolume of theta lifts, from two sides: Theorems A and B give an upper
bound that contains the prime count, Theorem C gives a lower bound. The two bounds nearly cancel, so
the prime count must be small: at most $x^{-1/2+8\varepsilon}$. That forbids zeros with real part
above $1/2 + 8\varepsilon$ for every $\varepsilon$, which is GRH; RH is the case of the trivial
character. The old idea behind it is Gelfond and Schnirelman's (1936) play of size against
divisibility; the new idea, per Alpöge's remark, is repeated theta lifts standing in for multiplicity.

## Definition of done

The readable proof is complete when chapters 1 to 4 have entries for every step on the route, no
entry is INFERRED, every background citation has a confirmed place, and [`GAPS.md`](../phase2/GAPS.md) is empty. Then it
is ready for a human referee, which is the step no agent can replace.

## How the work is run

[`kimi/PROMPT.md`](../kimi/PROMPT.md) drives openmath (Kimi K3.1 Pro) through the chapters with a ledger and a stop rule.
[`kimi/skills/SKILL-human-proof-blueprint.md`](../kimi/skills/SKILL-human-proof-blueprint.md) fixes the entry format. Inputs: the pinned repository,
its [`GUIDE.md`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/GUIDE.md), the Prove2Me graph (`GET /theorems/:id/graph`, 1,486 `GRHLean` nodes, 1,479 Proved
on 2026-12-15), [`REFERENCES.md`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md), and the existing prose.
