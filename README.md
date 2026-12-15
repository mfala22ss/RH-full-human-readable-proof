# RH: toward a full human-readable proof

A public working repository. Goal: turn the Lean proof of the Riemann Hypothesis (RH) and of the
Generalized Riemann Hypothesis for Dirichlet L-functions (GRH), found by Levent Alpöge with Claude,
into a proof that a mathematician can read, follow and referee.

Status on 2026-12-16: **not complete.** The formal proof exists and has been independently checked.
A readable proof does not exist yet. This repository records what has been done toward one, what
each piece contributes, and the plan and agent prompt for the rest.

## The situation in four lines

| Question | Answer (2026-12-15) | Source |
|---|---|---|
| Is RH proved as a formal statement? | Yes: Lean proof, kernel-checked by several independent checkers; statement is Mathlib's own [`RiemannHypothesis`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/LSeries/RiemannZeta.html#RiemannHypothesis) | [Lean FRO and Mathlib Initiative joint statement, 21 Nov 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/); [Sutherland's files](https://math.mit.edu/~drew/grh/) at [math.mit.edu/~drew/grh/](https://math.mit.edu/~drew/grh/) |
| Is GRH proved? | For **Dirichlet L-functions** only. Dedekind zeta (ERH), Artin and Dedekind conjectures were announced on 7 Dec 2026 as Lean **statements without proofs** | [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) et al., "Alpöge's 41 Lean files described", draft 0.5 |
| Is there a readable proof? | No. Alpöge released Lean only. [Zhang's 76-page note](https://hexagonmath.org/2611.00809v2) is partly AI-written and not claimed faithful; Liu's prose proof ([arXiv 2611.38136](https://arxiv.org/abs/2611.38136)) is not refereed | see [`docs/01-why-the-lean-proof-is-not-readable.md`](docs/01-why-the-lean-proof-is-not-readable.md) |
| What is explained so far? | 45 main steps mapped to the Lean. Of these, 24 are graded EXPLAINED, 21 CHECKED, 0 INFERRED (Open Math, phase 7, 15 Dec 2026; self-review by the same model, not yet independently checked). Measured by lines, the 45 steps sit on the spine, which is 1.7% of the 112,827-line compact edition | [`docs/11-the-45-steps.md`](docs/11-the-45-steps.md), [`docs/02-the-approach.md`](docs/02-the-approach.md) |

## Contents

| File | What it is |
|---|---|
| [`docs/01-why-the-lean-proof-is-not-readable.md`](docs/01-why-the-lean-proof-is-not-readable.md) | Why a verified Lean proof does not give human understanding, measured on the compact edition |
| [`docs/02-the-approach.md`](docs/02-the-approach.md) | The blueprint method, and why it makes the proof readable |
| [`docs/03-uploads.md`](docs/03-uploads.md) | Every RH, GRH and L-function upload to Prove2Me, by the user's Claude Code pipeline and by openmath (Kimi), with links and what each one adds to human understanding |
| [`docs/APPENDIX-node-ids.md`](docs/APPENDIX-node-ids.md) | All 170 node ids and 4 mission links, read from the Prove2Me API |
| [`docs/04-getting-it-reviewed.md`](docs/04-getting-it-reviewed.md) | How to get a human to review it: [arXiv endorsement](https://info.arxiv.org/help/endorsement.html), [Annals of Formalized Mathematics](https://afm.episciences.org/) rules |
| [`docs/05-who-did-what.md`](docs/05-who-did-what.md) (+ PDF) | **Start here.** Plain map: Alpöge's proof vs the Prove2Me copies vs this project, and a decoder for the names |
| [`docs/06-what-understanding-means.md`](docs/06-what-understanding-means.md) (+ PDF) | Translation vs explanation, the star inequality shown three ways, the eight-part standard |
| [`docs/07-reading-the-graph.md`](docs/07-reading-the-graph.md) (+ PDF) | How to read the proof graph: boxes, statuses, the five arrow kinds, the proof in twelve boxes, all 45 steps |
| [`docs/08-lean-uploads-and-translation.md`](docs/08-lean-uploads-and-translation.md) (+ PDF) | Why our Lean uploads add almost no understanding, and why the Lean cannot simply be turned into words |
| [`phase1/FINAL-REPORT.md`](phase1/FINAL-REPORT.md) | Kimi's phase 1 report (22 CHECKED / 23 INFERRED, 24 milestones) |
| [`phase2/`](phase2/) | Kimi's phase 2 records: paper (30 pp), blueprint (17 pp), gaps, review packet, citation audit, edge kinds, validation |
| [`docs/11-the-45-steps.md`](docs/11-the-45-steps.md) (+ PDF) | **The map, in full:** all 45 steps with their Lean declaration, file, Prove2Me node, grade and derivation size; how and why they were chosen |
| [`docs/10-plan-and-status.md`](docs/10-plan-and-status.md) (+ PDF) | The plan, the seven steps, grades by phase, other write-ups, open issues, tools |
| [`openmath-chats/`](openmath-chats/) | Exports of the Open Math chats: phases 1 to 7 (continuation chat, full to 15 Dec 16:20 UTC) and the separate review of the phase 6 paper |
| [`docs/09-checklist.md`](docs/09-checklist.md) (+ PDF) | The 5-stage method, what each phase did, and the done / open checklist |
| [`derivations/`](derivations/README.md) | **One page per step**: statement, derivation, grade, Lean and Prove2Me links, full reports |
| [`kimi-deliver/phase7/REFEREE-PACKET.pdf`](kimi-deliver/phase7/REFEREE-PACKET.pdf) | **For reviewers, start here:** 5 pages, the theorem chain, the 21 CHECKED steps, the deep inputs and 15 yes/no questions with source lines |
| [`kimi-deliver/phase7/`](kimi-deliver/phase7/) | Open Math's phase 7 delivery, unchanged: [`paper.pdf`](kimi-deliver/phase7/paper.pdf) (193 pp, 24 / 21 / 0), [`derivations.pdf`](kimi-deliver/phase7/derivations.pdf) (481 pp), reports including the Rubinstein v2 comparison (0 closed, 5 partial, 8 open of 13) |
| [`kimi-deliver/`](kimi-deliver/) | Kimi's phase 5 and 6 deliveries, unchanged (papers, reports, checks) |
| [`kimi-work/`](kimi-work/) | Kimi's working folders: the phase 4 swarm's 8 reports with their Lean checks and transcripts, and `work/phase2` to `work/phase6` (build output, compiled Lean and third-party PDFs left out) |
| [`phase6/SUMMARY.md`](phase6/SUMMARY.md) | Kimi's phase 6 result: 11 / 27 / 7, re-audit, 73-page paper, 306-page derivations |
| [`kimi/PROMPT-phase7.md`](kimi/PROMPT-phase7.md) | **Next prompt** (new chat; attach docs/06 and Rubinstein v2) |
| [`phase5/SUMMARY.md`](phase5/SUMMARY.md) | Kimi's phase 5 result: 15 / 21 / 9, residuals closed, caveats |
| [`phase4/SWARM-SUMMARY.md`](phase4/SWARM-SUMMARY.md) | Kimi's phase 4 swarm: 8 reports, 4 steps promoted, 4 residuals, caveats |
| [`kimi/PROMPT-phase2.md`](kimi/PROMPT-phase2.md), [`kimi/PROMPT-phase3.md`](kimi/PROMPT-phase3.md), [`kimi/PROMPT-phase5.md`](kimi/PROMPT-phase5.md), [`kimi/PROMPT-phase6.md`](kimi/PROMPT-phase6.md) | The prompts for the Kimi phases (phase 6 is next) |
| [`kimi/PROMPT.md`](kimi/PROMPT.md) | The prompt given to Kimi K3.1 Pro (openmath) to produce the readable proof |
| [`kimi/skills/`](kimi/skills/) | The skills and the RH/GRH ledger Kimi reads first |
| [`paper/rh-readable-proof-status.pdf`](paper/rh-readable-proof-status.pdf) | All of the above, typeset |
| [`data/prove2me-inventory-2026-12-15.json`](data/prove2me-inventory-2026-12-15.json) | Raw API data behind the tables |

## How the work is done: the seven steps in detail

Grades used below. **INFERRED**: a summary only. **CHECKED**: the prose matches the Lean line by line.
**EXPLAINED**: all eight parts of the standard in [`docs/06`](docs/06-what-understanding-means.md) are present. Counts are Kimi's phase 6
figures (15 Dec 2026, 14:48 UTC) unless marked otherwise.

| Step | Status | One line |
|---|---|---|
| 1. Map | Done | 45 steps, 59 arrows, each tied to a Lean declaration and a Prove2Me node |
| 2. Derive | 38 of 45 | Every non-INFERRED step has a written derivation |
| 3. Explain | 11 of 45 | Graded EXPLAINED after Kimi's phase 6 re-audit, which demoted 6 |
| 4. Self-check | Done for phases 4 and 5 | Agent cross-review plus small Lean checks; no outside reviewer |
| 5. Compare | In progress | Against Rubinstein, [Banks](https://arxiv.org/abs/2612.09198) and Adriazola |
| 6. Assemble | First build | Phase 5 paper 135 pp; phase 6 rebuild in progress |
| 7. Human review | Not started | Plan in [`docs/04`](docs/04-getting-it-reviewed.md) |

### 1. Map

- **What.** The proof is cut into 45 main steps. Each step is one load-bearing Lean declaration
  (a theorem or a definition that the final result actually depends on).
- **How many.** 45 steps and 59 arrows between them.
  - By label: 21 `spine-*`, 6 `ch1-*`, 8 `ch2-*`, 10 `ch3-*`.
  - By paper chapter: chapter 3 (data and analytic inputs) 10, chapter 4 (Theorems A and B) 12,
    chapter 5 (Theorem C) 16, chapter 6 (endgame) 7.
  - By Lean folder: [`src/New/Endgame`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame) 12, [`src/New/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean) 5, [`src/New/Data`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Data) 4,
    [`src/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean) 2, [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib) 2 (`Analytic`, `Weil`), and 20 spread over [`src/New/Columns`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Columns),
    `Filling`, `Exchange`, `Selmer`, `Heights` (3 each), `Lift`, `Rows` (2 each), `TwistedHecke` (1).
  - Arrows by kind: 19 platform-import, 15 platform-decomposition, 9 transitive, 2 module-internal,
    14 expository-only. The first four are real proof dependencies; the 14 expository-only arrows
    are reading aids and carry no proof.
- **Which.** Every step, with its declaration, file, node and grade, is in [`docs/11-the-45-steps.md`](docs/11-the-45-steps.md).
- **Links to the Lean.** Every Lean file and declaration named in this repo links to the file on GitHub, at the exact line, in the compact edition of Alpöge's proof ([lsernau/grh-lean](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact), commit 72fead1). The links are pinned to that commit, so line numbers stay correct if the repository changes. The compact edition is the one the map was built on; Alpöge's original 17-million-line release has different files and lines. Each of the 45 declarations was checked against a local copy of that commit on 16 Dec 2026, and every link was tested.
- **How it was mapped.** Kimi started at the final theorem in [`src/Main.lean`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean) and walked backward.
  It followed the split that the compact edition's own [`GUIDE.md`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/GUIDE.md) makes into Theorems A, B and C,
  and kept a declaration as a step when the final result needs it. It stopped at [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib), the
  general library (69% of the lines), because that part is standard mathematics rather than the
  new argument. Each step was then linked to its file and line and to its Prove2Me node, and
  every arrow was labelled with one of the five kinds above.
- **Why this way.** Backward from the goal means nothing is mapped that the proof does not use.
  Following [`GUIDE.md`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/GUIDE.md) keeps the authors' own structure instead of inventing one. Stopping at
  [`src/Lib`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Lib) keeps the map to the part a referee has not seen before. Labelling arrows separates
  what the Lean actually calls from what is only there to help a reader.
- **Where.** [`docs/11-the-45-steps.md`](docs/11-the-45-steps.md) (the table), [`docs/07-reading-the-graph.md`](docs/07-reading-the-graph.md) (how to read the
  graph), [`phase2/blueprint.pdf`](phase2/blueprint.pdf) and [`phase2/edge-kinds.json`](phase2/edge-kinds.json) (Kimi's originals), Prove2Me mission
  [`16fb55a5`](https://prove2.me/missions/The_compact_Lean_edition_of_the_Alp%C3%B6ge_and_Claude_proof_of_GRH_for_Dirichlet_L-functions%3A_a_guided_formal_reading) (the nodes).

### 2. Derive

- **What.** For each step, a written mathematical derivation that follows the Lean proof.
- **How many.** 38 of 45 are CHECKED or EXPLAINED. The 7 still INFERRED are 4.2 [`ch2-root`](derivations/4.2-ch2-root.md),
  5.3 [`ch3-low-jumps`](derivations/5.3-ch3-low-jumps.md), 5.7 [`ch3-sparse-cups`](derivations/5.7-ch3-sparse-cups.md), 5.10 [`spine-crude-rows`](derivations/5.10-spine-crude-rows.md), 5.11 [`ch3-twist`](derivations/5.11-ch3-twist.md),
  5.13 [`spine-fit`](derivations/5.13-spine-fit.md), 5.14 [`ch3-lift-ratio`](derivations/5.14-ch3-lift-ratio.md).
- **Largest derivations (words).** 5.1 [`ch3-exchange`](derivations/5.1-ch3-exchange.md) 31,741; 4.10 [`ch2-energy`](derivations/4.10-ch2-energy.md) 3,245;
  3.6 [`ch1-quad-twist`](derivations/3.6-ch1-quad-twist.md) 3,081; 5.2 [`ch3-ribet`](derivations/5.2-ch3-ribet.md) 2,888; 5.9 [`spine-volume`](derivations/5.9-spine-volume.md) 2,682;
  5.6 [`ch3-one-square`](derivations/5.6-ch3-one-square.md) 2,594; 3.10 [`spine-landau`](derivations/3.10-spine-landau.md) 2,398; 3.8 [`spine-data`](derivations/3.8-spine-data.md) 2,150.
- **Why.** A derivation is what lets a reader check a step without running Lean.
- **Where.** One page per step in [`derivations/`](derivations/README.md), generated unchanged from Kimi's
  phase 6 entries file; each page links its Lean source, its Prove2Me node and any full report. Kimi's
  complete phase 5 and phase 6 deliveries (reports, checks, `paper.pdf` 73 pp, `derivations.pdf` 306 pp)
  are in [`kimi-deliver/`](kimi-deliver/), copied 16 Dec 2026; Kimi's own SHA256SUMS verify for both.

### 3. Explain

- **What.** For each step, the eight parts in [`docs/06`](docs/06-what-understanding-means.md): plain statement, definitions with Lean names, why it is needed, the idea, the justified proof, a worked example, what breaks without each hypothesis, and what is still unexplained.
- **How many.** 11 steps are graded EXPLAINED. Kimi's phase 6 re-audit demoted 6 others back to CHECKED and
  lists the exact repair for each (`deliver/phase6/reports/GRADE-REAUDIT.md`). **Correction (16 Dec):** an
  earlier note here said 7 of the 11 looked too short. That came from counting only the proof field of
  each entry; the other parts are stored in separate fields, and two steps (`spine-B`, `spine-one-sided`)
  have full reports of their own. The short count was not evidence of over-grading. Every grade is still
  Kimi reviewing Kimi.
- **Why.** Checking that a step is true is not the same as understanding why it is true.
- **Where.** [`docs/06-what-understanding-means.md`](docs/06-what-understanding-means.md); the list in [`docs/11`](docs/11-the-45-steps.md) section 4.

### 4. Self-check

- **What.** Kimi's agents review each other's derivations, and small Lean checks test the algebra.
- **How many.** Phase 4: 8 agents, 8 reports accepted. Phase 5 exchange swarm: 6 agents, 6 accepted;
  one (m3) was first rejected for an unsourced claim, then corrected. Phase 6 re-audit demoted
  6 EXPLAINED entries.
- **Limits.** All checks are by the same model family. The Lean checks ran on Lean 4.33.1 and test
  small steps; they are not a replay of the compact edition on 4.35.0.
- **Where.** [`phase4/SWARM-SUMMARY.md`](phase4/SWARM-SUMMARY.md), [`phase5/SUMMARY.md`](phase5/SUMMARY.md).

### 5. Compare

- **What.** Line the 45 steps up against other human-written accounts, to find agreements and gaps.
- **Which.** [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) (zeta paper v2, 265 pp; outline 61 pp), [Banks](https://arxiv.org/abs/2612.09198) ([arXiv:2612.09198](https://arxiv.org/abs/2612.09198), 39 pp),
  [Adriazola](https://github.com/jimjamzola/RH-Alpoge-Reconstruction) (GitHub write-ups). Kimi could reach only [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) v1 (164 pp) and outline v1.5.14,
  so its comparison is against older versions.
- **Where.** [`docs/10-plan-and-status.md`](docs/10-plan-and-status.md) section 4.

### 6. Assemble

- **What.** One paper in standard layout, plus a separate volume of derivations.
- **How many.** Phase 2 paper 30 pp; phase 5 paper 135 pp (grew because whole derivation reports
  were pasted in); phase 6 first build 43 pp. The phase 6 prompt's 60 to 90 page target was a
  mistake on our side and led to padding; the fix (tell Kimi not to pad) waits for your OK.
- **Where.** [`phase2/rh-grh-readable-proof.pdf`](phase2/rh-grh-readable-proof.pdf); later builds in Kimi's workspace.

### 7. Human review

- **What.** A qualified mathematician reads and referees it.
- **Status.** Not started. Nothing here is peer reviewed.
- **Where.** [`docs/04-getting-it-reviewed.md`](docs/04-getting-it-reviewed.md).

## Who did what

- **Alpöge, with Claude:** the proof (17 million lines of Lean, 20 Nov 2026).
- **Luke Sernau and colleagues at Anthropic:** the compact edition, lsernau/grh-lean, commit 72fead1, 25 Nov 2026.
- **Other Prove2Me accounts** (davidloeffler, marwahaha, dbenbenn, and others): the headline RH and GRH nodes on Prove2Me and most of the 1,486 `GRHLean` nodes.
- **This account (Meshaal Alenezi), through Claude Code:** the missions and nodes listed in [`docs/03-uploads.md`](docs/03-uploads.md) part A.
- **This account, through openmath (Kimi K3.1 Pro):** the criteria and explicit-formula work in [`docs/03-uploads.md`](docs/03-uploads.md) part B.
- **Open Math (the Open Math Model, Kimi K3.1 Pro on Open Math OS):** all of the mathematical content of the readable-proof project: the map of 45 steps, every derivation, explanation, check, review and correction, and the papers, derivations and referee packet in [`kimi-deliver/`](kimi-deliver/), [`kimi-work/`](kimi-work/) and `phase1/` to `phase6/`.
- **Claude (Anthropic), through Claude Code:** the step-by-step prompts given to Open Math (`kimi/`), the documents in `docs/`, and the organisation of this repository.
- **The account holder:** directed the work and decided what was accepted at each phase.

Third-party material: `justrh-hypotheses-source.txt` (in `kimi-deliver/phase6/reports/`, `kimi-deliver/phase7/reports/` and `kimi-work/`) quotes hypothesis statements from J. Adriazola's [RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction), licensed CC-BY-4.0. `RUBINSTEIN-V2-13.md` restates, for comparison and with page references, the thirteen hypotheses of M. O. Rubinstein's zeta-paper v2 ([official page](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)); his files themselves are not included.

No claim in this repository is peer reviewed.
