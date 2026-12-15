# RH: toward a full human-readable proof

A private working repository. Goal: turn the Lean proof of the Riemann Hypothesis (RH) and of the
Generalized Riemann Hypothesis for Dirichlet L-functions (GRH), found by Levent Alpöge with Claude,
into a proof that a mathematician can read, follow and referee.

Status on 2026-12-15: **not complete.** The formal proof exists and has been independently checked.
A readable proof does not exist yet. This repository records what has been done toward one, what
each piece contributes, and the plan and agent prompt for the rest.

## The situation in four lines

| Question | Answer (2026-12-15) | Source |
|---|---|---|
| Is RH proved as a formal statement? | Yes: Lean proof, kernel-checked by several independent checkers; statement is Mathlib's own `RiemannHypothesis` | Lean FRO and Mathlib Initiative joint statement, 21 Nov 2026; Sutherland's files at math.mit.edu/~drew/grh/ |
| Is GRH proved? | For **Dirichlet L-functions** only. Dedekind zeta (ERH), Artin and Dedekind conjectures were announced on 7 Dec 2026 as Lean **statements without proofs** | Rubinstein et al., "Alpöge's 41 Lean files described", draft 0.5 |
| Is there a readable proof? | No. Alpöge released Lean only. Zhang's 76-page note is partly AI-written and not claimed faithful; Liu's prose proof (arXiv 2611.38136) is not refereed | see `docs/01-why-the-lean-proof-is-not-readable.md` |
| What is explained so far? | The spine of the argument: 1.7% of the 112,827-line compact edition | measured in this repo, `docs/02-the-approach.md` |

## Contents

| File | What it is |
|---|---|
| `docs/01-why-the-lean-proof-is-not-readable.md` | Why a verified Lean proof does not give human understanding, measured on the compact edition |
| `docs/02-the-approach.md` | The blueprint method, and why it makes the proof readable |
| `docs/03-uploads.md` | Every RH, GRH and L-function upload to Prove2Me, by the user's Claude Code pipeline and by openmath (Kimi), with links and what each one adds to human understanding |
| `docs/APPENDIX-node-ids.md` | All 170 node ids and 4 mission links, read from the Prove2Me API |
| `kimi/PROMPT.md` | The prompt given to Kimi K3.1 Pro (openmath) to produce the readable proof |
| `kimi/skills/` | The skills and the RH/GRH ledger Kimi reads first |
| `paper/rh-readable-proof-status.pdf` | All of the above, typeset |
| `data/prove2me-inventory-2026-12-15.json` | Raw API data behind the tables |

## Who did what

- **Alpöge, with Claude:** the proof (17 million lines of Lean, 20 Nov 2026).
- **Luke Sernau and colleagues at Anthropic:** the compact edition, lsernau/grh-lean, commit 72fead1, 25 Nov 2026.
- **Other Prove2Me accounts** (davidloeffler, marwahaha, dbenbenn, and others): the headline RH and GRH nodes on Prove2Me and most of the 1,486 `GRHLean` nodes.
- **This account (Meshaal Alenezi), through Claude Code:** the missions and nodes listed in `docs/03-uploads.md` part A.
- **This account, through openmath (Kimi K3.1 Pro):** the criteria and explicit-formula work in `docs/03-uploads.md` part B.

No claim in this repository is peer reviewed.
