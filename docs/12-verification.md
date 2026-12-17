---
title: "Verification: is the proof checked, and does the readable form follow it?"
date: "16 December 2026"
---

This document answers two questions. Each claim names its source; every source was opened on
16 December 2026. "ANALYSIS" marks this repository's own reasoning.

| Question | Short answer | Section |
|---|---|---|
| Is Alpöge's proof proved and independently verified? | Yes, as a formal proof: several independent parties and checkers accept it. No mathematician has refereed it. | 1 |
| Which version does Kimi's readable form follow? | The compact edition, commit `72fead1`, which has itself been independently checked | 1.2 |
| Does Kimi's prose translate that Lean? | At the level checked here, yes, with one wrong statement (`spine-rh`) and one narrowed statement | 2 |

# 1. Is the proof proved and independently verified?

## 1.1 The original release (Alpöge, with Claude, 20 Nov 2026)

| Source | What it reports |
|---|---|
| [Lean FRO and Mathlib Initiative, joint statement, 21 Nov 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) | The 17-million-line library compiles. The proved theorem matches Mathlib's [`RiemannHypothesis`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/RiemannZeta.html#RiemannHypothesis), confirmed by "comparator" and "con-leche --compare". The export was checked by Lean's kernel and by independent checkers, "out of reach of hypothetical malicious code in the Lean proof sources". The statement covers RH only. |
| [A. Sutherland (MIT), verification files, updated 27 Nov 2026](https://math.mit.edu/~drew/grh/) | Five theorems checked. "GRH" means Dirichlet L-functions, all moduli and all characters. Axioms: `propext`, `Classical.choice`, `Quot.sound` only. Two independently written kernels, nanoda and con-leche, accept the full export, and the comparator reports "Your solution is okay!". |

## 1.2 The compact edition (the version Kimi follows)

[lsernau/grh-lean](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) is a shorter rewrite by Luke Sernau, colleagues at Anthropic and Claude, posted on 25 Nov 2026. Its
[`grh-compact`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/README.md) folder is about 76,000 lines of code, needs Lean 4.35.0 and Mathlib `56a00585`, and proves the same five theorems.

| Source | What it reports for commit `72fead1` |
|---|---|
| [A. Sutherland, short-proof verification files, updated 27 Nov 2026](https://math.mit.edu/~drew/shortgrh/) | `lake comparator --paranoid` passed on two machines. Its checker stages (nanoda, Lean paranoid kernel, lean4lean, con-leche, con-ron, Lean default kernel) all accepted. The kernel replay accepted all 794 of 794 modules. Exports are byte-identical across the two machines, and the axiom audit shows the three standard axioms only. |
| [Z. G. Molnár, arXiv:2611.39024, 28 Nov 2026](https://arxiv.org/abs/2611.39024) | Reproduced "the compact lsernau/grh-lean revision 72fead10, Lean 4.35.0, and Mathlib revision 56a00585" on AArch64. The five targets passed the comparator, and seven checker invocations accepted the export. |
| [Kimi K3.1 Pro, certification run, 17 Dec 2026](17-certification.md) | Full `lake build` under Lean 4.35.0 (x86_64): 9,843 jobs, exit 0. `#print axioms` for the five exports and three core theorems gives the three standard axioms only. Mathlib from the official cache; no second checker. |
| [Repository README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/README.md) | "The proof has passed machine checks only." "No mathematician has read it through, and no paper comes with it." |

## 1.3 What these checks establish, and what they do not

- **Established.** Independent kernels accept proofs of the five stated theorems from Lean's
  three standard axioms. The statements match Mathlib's definitions and the challenge file
  ([Sutherland](https://math.mit.edu/~drew/shortgrh/)).
- **Not established.** That anyone has read or understood the argument; it has had machine
  checks only ([README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/README.md)). The result rests on Mathlib's definitions meaning what they are meant to mean.
- **Scope.** GRH here means Dirichlet L-functions only. Dedekind, Hecke and general automorphic
  L-functions were not checked ([Sutherland](https://math.mit.edu/~drew/grh/)).
- **Open technical point.** The compact edition uses a later Mathlib than the original. Its
  equivalence to the original's Mathlib was not formally verified ([Sutherland](https://math.mit.edu/~drew/shortgrh/)).
- **Peer review.** None found on 16 Dec 2026.

# 2. Does Kimi's readable form translate that proof?

Kimi's 45 steps are mapped onto the compact edition at commit `72fead1`, the version checked in
section 1.2. They are not mapped onto the 17-million-line original. Two checks were made on
16 Dec 2026 against a local checkout of that commit (Mathlib `56a00585`).

## 2.1 Mechanical check of all 45 steps

[`scripts/check_entries.py`](../scripts/check_entries.py) checked every step in Kimi's phase 7
[`entries.json`](../kimi-deliver/phase7/reports/entries.json). Full output:
[`data/entry-check-2026-12-16.md`](../data/entry-check-2026-12-16.md).

- **Locations: 45 of 45 correct.** Each named declaration is declared at the stated file and line.
- **Names: none invented.** Nine entries cite backticked names that the scan did not find as
  declarations. On inspection these are:
  - local variables and hypothesis names inside proofs (for example `dvd_g_sub_one`, `k_le_b`);
  - the names of Kimi's own arithmetic check files (`small_exponent_bound`, `tail_power_bound`,
    `numerical_sieve_comparison`, `normalization_check`), which the text labels as its own checks;
  - Prove2Me identifiers (`Riemann_hypothesis`, `MasulloRH.zero_free_right`);
  - Lean core names, which the scan does not cover.

  No cited name is a compact-source declaration that does not exist.

## 2.2 Line-by-line check of nine steps

The seven endgame steps (chapter 6) and two middle steps were read against the source.

| Step | Lean | Result |
|---|---|---|
| 6.1 `spine-star` | [`New/Main.lean:121`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121) | Matches. Kimi's chain d(main - 3L) <= dH + (d - n)(-H) + 2 delta, the crude bound -H <= b^2 x^99, the bound d - n <= 4d/b^2, and the division by d are the Lean `calc` steps. |
| 6.2 `spine-one-sided` | [`New/Main.lean:149`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L149) | Matches: exponent 8 epsilon + 1/2 - 1, window t = 10^6 log x, `remainder_eq` split. The prose gives lines 151 to 168; the lemma spans 149 to 167. |
| 6.3 `spine-grh` | [`New/Main.lean:174`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L174) | Matches. epsilon = (min(Re rho, 1) - 1/2)/51, level N0 = 18480q, class 9240q - 1. Python confirms (9240q - 1)^2 - 1 = 18480q(4620q - 1), so the class squares to 1 mod 18480q. The bounds 0 < epsilon < 1/100 and 8 epsilon + 1/2 < Re rho were sampled on 20,000 rational values of Re rho. |
| 6.4 `spine-grh-line` | [`New/Main.lean:194`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L194) | Matches: reflection by the functional equation, with the gamma factor nonzero for Re s > 0. |
| 6.5 `spine-rh-transfer` | [`New/Main.lean:200`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L200) | Proof matches. The statement is narrowed to the critical strip, whereas the Lean type is the full statement; Kimi's own check note says so. |
| 6.6 `spine-rh-full` | [`Main.lean:4`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L4) | Matches. Kimi flags the final `grind` call for a referee. |
| 6.7 `spine-rh` | [`Main.lean:6`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L6) | **Wrong statement.** Kimi states the critical-strip claim (0 < Re s < 1). The type [`RiemannZetaZerosOnLine`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Statements.lean#L3-L4) is the full statement, the same shape as Mathlib's `RiemannHypothesis`, and the proof is `:= riemannHypothesis`. The Lean is stronger, so nothing is lost mathematically, but this step's EXPLAINED grade rests on a misstated declaration. |
| 4.11 `spine-B` | [`ShortAndEnough.lean:173`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/ShortAndEnough.lean#L173) | Statement matches exactly. The proof is an outline that cites the deeper lemma [`sum_le_of_positive_type`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Filling/Moments.lean#L226); the lemma's own body calls `exists_few_translates` and `ramifiedColumns_fill_rows`. |
| 5.8 `ch3-height-nonneg` | [`Heights.lean:65`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Heights/Heights.lean#L65) | Matches: norm as a product over embeddings, p-adic norms, then the product formula. |

## 2.3 Verdict and limits

ANALYSIS. Where it was checked, Kimi's prose follows the compact Lean: all 45 locations, and the
whole endgame from the main inequality to RH and GRH. One statement is wrong (`spine-rh`) and
one is narrowed with a note (`spine-rh-transfer`). It is a faithful guide, not a complete
translation:

- 36 steps were not read line by line here;
- 21 steps are only CHECKED;
- the deep inputs in [`DEEP-INPUTS.md`](../kimi-deliver/phase7/reports/DEEP-INPUTS.md) are named, not explained;
- the 45 steps cover the spine, which is 1.7% of the source lines ([docs/11](11-the-45-steps.md));
- the eight-part grades were not re-audited here.

The 45 per-step pages carry a location-check line, and `spine-rh` carries a reviewer note
([`derivations/6.7-spine-rh.md`](../derivations/6.7-spine-rh.md)).
