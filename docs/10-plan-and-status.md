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
| 2. Derive | Write each step's Lean proof out as a mathematical argument (grade CHECKED) | 38 of 45 done |
| 3. Explain | Add the idea, a worked numerical example and what fails without each hypothesis (grade EXPLAINED) | 11 of 45 |
| 4. Self-check | A second Kimi agent reviews each write-up against the Lean lines; small calculations checked with tiny Lean files | Running every phase |
| 5. Compare | Check our steps against Rubinstein, [Banks](https://arxiv.org/abs/2612.09198) and Adriazola; reuse, cite, and target what nobody has derived | In progress (phase 6) |
| 6. Assemble | One readable paper plus a separate evidence document | In progress (phase 6) |
| 7. Human review | An outside expert reads it; the only step that makes it a trusted proof | Not started |

# 3. Grades by phase

| Phase | EXPLAINED | CHECKED | INFERRED | Note |
|---|---:|---:|---:|---|
| 1 | 0 | 22 | 23 | 45 steps mapped; 24 bookmark milestones on Prove2Me |
| 2 | 0 | 28 | 17 | 30-page draft paper |
| 3 | not reported | | | Original chat crashed at the 8 MB message limit; continued in a new chat |
| 4 | | 32 combined | 13 | 8-agent swarm closed 4 hard gaps |
| 5 | 15 | 21 | 9 | Closed ch3-ribet, ch2-energy, ch3-exchange (3 parts); 135-page paper |
| 6 (running) | **11** | **27** | **7** | Re-audit demoted 6 EXPLAINED (calculations cited, not shown); 2 more steps closed |

All grades are Kimi reviewing Kimi. Small checks run on Lean 4.33.1; the compact 4.35.0 proof
was not replayed. Treat every grade as a draft until a human has read the step.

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

ANALYSIS (Kimi's phase 6 finding, not yet checked by us): [Banks](https://arxiv.org/abs/2612.09198) and Rubinstein prove the outer reductions but not Theorems A, B
and C. Adriazola's landmines are not closed by our work automatically (his steps match ours by
role, not statement). Kimi could only obtain [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) v1 (164 pp) and outline v1.5.14; the 13
v2 hypotheses are recorded as "not obtained".

# 5. Open issues

1. [docs/06](06-what-understanding-means.md) (the 8-part explanation standard) has never reached Kimi's workspace; it grades from
   the prompt's summary. Fix: upload [docs/06](06-what-understanding-means.md) to the workspace.
2. [Rubinstein](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) v2 and outline v1.5.15 are missing from Kimi's workspace. Fix: upload them.
3. The phase 6 prompt set a 60 to 90 page target; Kimi's first build was 43 pages and it began
   adding material. The target was a guide; the paper should be as short as the argument needs.
4. Two textbook citations (Montgomery and Vaughan Cor. 11.19 and Lemma 15.1) need a person with
   the book.
5. Kimi's delivered files (`deliver/phase5/`, phase 6 output) are not yet copied here or checked
   by us.
6. The empty Prove2Me submission 8dbd017d is still live (deprecate only on your yes).

# 6. Tools now available from this machine

| Tool | Key (macOS Keychain) | Does |
|---|---|---|
| `~/bin/omask` | `openmathmodel-api` (model key) | Sends a prompt to Kimi or another Open Math model; no workspace access |
| `~/bin/omos` | `openmathos-platform-key` (platform key) | Reads chats, posts to a chat, lists, downloads and uploads workspace files |

Chat exports in [`openmath-chats/`](../openmath-chats/): the original "Pathway to Human readable RH PROOF" (phases 1
to 3, crashed) and its continuation `retrieve-content-from-this-zwrd` (phases 3 to 6).
