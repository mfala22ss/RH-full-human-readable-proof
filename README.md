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
| `docs/04-getting-it-reviewed.md` | How to get a human to review it: arXiv endorsement, Annals of Formalized Mathematics rules |
| `docs/05-who-did-what.md` (+ PDF) | **Start here.** Plain map: Alpöge's proof vs the Prove2Me copies vs this project, and a decoder for the names |
| `docs/06-what-understanding-means.md` (+ PDF) | Translation vs explanation, the star inequality shown three ways, the eight-part standard |
| `docs/07-reading-the-graph.md` (+ PDF) | How to read the proof graph: boxes, statuses, the five arrow kinds, the proof in twelve boxes, all 45 steps |
| `docs/08-lean-uploads-and-translation.md` (+ PDF) | Why our Lean uploads add almost no understanding, and why the Lean cannot simply be turned into words |
| `phase1/FINAL-REPORT.md` | Kimi's phase 1 report (22 CHECKED / 23 INFERRED, 24 milestones) |
| `phase2/` | Kimi's phase 2 records: paper (30 pp), blueprint (17 pp), gaps, review packet, citation audit, edge kinds, validation |
| `docs/10-plan-and-status.md` (+ PDF) | The plan, the seven steps, grades by phase, other write-ups, open issues, tools |
| `openmath-chats/` | Exports of the Open Math chats that ran phases 1 to 6 |
| `docs/09-checklist.md` (+ PDF) | The 5-stage method, what each phase did, and the done / open checklist |
| `phase5/SUMMARY.md` | Kimi's phase 5 result: 15 / 21 / 9, residuals closed, caveats |
| `phase4/SWARM-SUMMARY.md` | Kimi's phase 4 swarm: 8 reports, 4 steps promoted, 4 residuals, caveats |
| `kimi/PROMPT-phase2.md`, `kimi/PROMPT-phase3.md`, `kimi/PROMPT-phase5.md`, `kimi/PROMPT-phase6.md` | The prompts for the Kimi phases (phase 6 is next) |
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
