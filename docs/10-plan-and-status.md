---
title: "Plan and status: turning Alpöge's Lean proof into a human-readable proof"
date: "16 December 2026"
---

# 1. The plan in one paragraph

Alpöge's Lean proof of RH and Dirichlet GRH is finished and machine-checked. The goal is an
ordinary mathematics paper that a human expert can check without Lean. Kimi K3.1 Pro (Open Math)
does the writing; Claude Code (this repo) writes the prompts, checks what comes back and keeps
the record. Nothing new is uploaded to Prove2Me: that adds no certainty and no understanding.

# 2. The seven steps

| Step | What happens | Status (16 Dec 2026) |
|---|---|---|
| 1. Map | Split the proof into 45 main steps and locate each in the Lean | Done (phase 1) |
| 2. Derive | Write each step's Lean proof out as a mathematical argument (grade CHECKED) | 45 of 45 done (phase 7) |
| 3. Explain | Add the idea, a worked numerical example and what fails without each hypothesis (grade EXPLAINED) | 24 of 45 (phase 7) |
| 4. Self-check | A second Kimi agent reviews each write-up against the Lean lines; small calculations checked with tiny Lean files | Every phase; plus our own check in [docs/12](12-verification.md) |
| 5. Compare | Check our steps against Rubinstein, [Banks](https://arxiv.org/abs/2612.09198) and Adriazola; reuse, cite, and target what nobody has derived | Done for Rubinstein v2: 0 closed, 5 partial, 8 open of 13 (phase 7) |
| 6. Assemble | One readable paper plus a separate evidence document | Phase 7: [paper](../kimi-deliver/phase7/paper.pdf) 193 pp, [derivations](../kimi-deliver/phase7/derivations.pdf) 481 pp, [referee packet](../kimi-deliver/phase7/REFEREE-PACKET.pdf) 5 pp |
| 7. Human review | An outside expert reads it; the only step that makes it a trusted proof | Not started |

# 3. Grades by phase

| Phase | EXPLAINED | CHECKED | INFERRED | Note |
|---|---:|---:|---:|---|
| 1 | 0 | 22 | 23 | 45 steps mapped; 24 bookmark milestones on Prove2Me |
| 2 | 0 | 28 | 17 | 30-page draft paper |
| 3 | 13 | 15 | 17 | Stated in chat at 07:18 UTC on 15 Dec, not delivered; the chat then hit the 8 MB message limit and work continued in a new chat |
| 4 | | 32 combined | 13 | 8-agent swarm closed 4 hard gaps |
| 5 | 15 | 21 | 9 | Closed ch3-ribet, ch2-energy, ch3-exchange (3 parts); 135-page paper |
| 6 | 11 | 27 | 7 | Re-audit demoted 6 EXPLAINED (calculations cited, not shown); 2 more steps closed |
| 7 | **24** | **21** | **0** | Repaired the 6 demotions and closed the last 7 INFERRED ([`RESIDUAL-WORK.md`](../kimi-deliver/phase7/reports/RESIDUAL-WORK.md)) |

All grades are Kimi reviewing Kimi. Small checks run on Lean 4.33.1. The compact 4.35.0 proof
was not replayed for the grades; Kimi replayed it later, on 17 December 2026 ([docs/17](17-certification.md)). Treat every grade as a draft until a human has read the step.

# 4. Other people's write-ups (searched 16 Dec 2026)

No complete human-checkable proof exists yet, and none is peer-reviewed. Wikipedia: as of
December 2026 "a complete human-readable account of the proof has not been published in an
academic journal".

| Write-up | Size | Covers | Gap it states |
|---|---|---|---|
| [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/), zeta paper v2 ([math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)) | 265 pp | RH | Main inequality reduced to 13 hypotheses, none proved |
| [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/), outline v1.5.15 (same page) | 61 pp | RH | Theorems A, B, C only stated and outlined |
| Banks, [arXiv:2612.09198](https://arxiv.org/abs/2612.09198) | 39 pp | Dirichlet GRH | Expository; Theorems A, B, C sketched |
| [Adriazola](https://github.com/jimjamzola/RH-Alpoge-Reconstruction), [github.com/jimjamzola/RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction) | 79 / 117 / 293 pp | RH and GRH | "Landmines" marked; not independent of the Lean |
| Holtz, [arXiv:2612.03144](https://arxiv.org/abs/2612.03144) | 6 pp | RH | Key arithmetic bound not derived |

ANALYSIS (Kimi's phase 6 and 7 findings, not yet checked by us): [Banks](https://arxiv.org/abs/2612.09198) and Rubinstein prove the outer reductions but not Theorems A, B
and C. Adriazola's "landmines" are not closed by our work automatically: his steps match ours by
role, not by statement ([`LANDMINES-AUDIT.md`](../kimi-deliver/phase7/reports/LANDMINES-AUDIT.md)). In phase 7 Kimi obtained Rubinstein v2 and outline v1.5.15. Of the 13
v2 hypotheses, 0 are closed by the compact route, 5 are partial and 8 are open, because v2 follows the original
lattice-based development rather than the compact rewrite ([`RUBINSTEIN-V2-13.md`](../kimi-deliver/phase7/reports/RUBINSTEIN-V2-13.md)).

# 5. Open issues

1. Human review has not started. Every grade is Kimi reviewing Kimi ([docs/04](04-getting-it-reviewed.md)).
2. Step 6.7 `spine-rh` misstates its declaration; correct it and re-grade ([docs/12](12-verification.md)).
3. 21 steps are CHECKED, not EXPLAINED; each gap is in [`GAPS.md`](../kimi-deliver/phase7/reports/GAPS.md).
4. The deep inputs in [`DEEP-INPUTS.md`](../kimi-deliver/phase7/reports/DEEP-INPUTS.md) are named, not explained.
5. Montgomery and Vaughan Corollary 11.19 and Lemma 15.1 are still PENDING: someone needs the book
   ([`ATTRIBUTION.md`](../kimi-deliver/phase7/reports/ATTRIBUTION.md)).
6. Done 17 December 2026: Kimi replayed the full compact build under Lean 4.35.0 (9,843 jobs, exit 0;
   standard axioms only), adding to the independent replays in [docs/12](12-verification.md) section 1.2.
   See [docs/17](17-certification.md). The phase 7 PDFs and section reviews 1, 4, 5, 9 and 12 still say it
   was not run.
7. Layout: `chktex` was not run; 29 overfull lines in the paper ([`VALIDATION.md`](../kimi-deliver/phase7/VALIDATION.md)).
8. The empty Prove2Me submission 8dbd017d is still live (deprecate only on your yes).

Resolved since 16 Dec morning: [docs/06](06-what-understanding-means.md), Rubinstein v2 and outline
v1.5.15 reached Kimi's workspace (phase 7). The page target was dropped. Kimi's deliveries are copied
here and pass Kimi's own checksums.

# 6. Tools now available from this machine

| Tool | Key (macOS Keychain) | Does |
|---|---|---|
| `~/bin/omask` | `openmathmodel-api` (model key) | Sends a prompt to Kimi or another Open Math model; no workspace access |
| `~/bin/omos` | `openmathos-platform-key` (platform key) | Reads chats, posts to a chat, lists, downloads and uploads workspace files |

Chat exports in [`openmath-chats/`](../openmath-chats/): the original "Pathway to Human readable RH PROOF" (phases 1
to 3, crashed) and its continuation `retrieve-content-from-this-zwrd` (phases 3 to 7). The live chat was re-read on 16 Dec 2026: nothing after the phase 7 delivery at 18:26 UTC on 15 Dec.
