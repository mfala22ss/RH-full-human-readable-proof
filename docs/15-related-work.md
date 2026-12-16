---
title: "Related work: other repositories and papers on the Alpöge proof"
date: "16 December 2026"
---

This page lists the GitHub repositories and the papers that work on the same proof as this
repository, says what each one holds, and says how it differs from this one. Every repository was
opened through the GitHub API on 16 December 2026 and every paper through the arXiv API on the same
day. Star counts are as read that day. Descriptions of other people's work come from their own
README or abstract; the "how it differs" judgements are this repository's own reading and are
marked ANALYSIS.

| Part | Contents |
|---|---|
| [1](#1-the-two-sources-of-the-proof) | The two sources of the proof: Alpöge's original and the compact rewrite |
| [2](#2-what-this-repository-is-for-comparison) | What this repository is, as the yardstick for the comparisons |
| [3](#3-human-readable-reconstructions) | Repositories that write the proof out as mathematics |
| [4](#4-verification-and-audit-repositories) | Repositories that re-check the proof |
| [5](#5-maps-tools-mirrors-and-consequences) | Maps and tools, mirrors, and consequences of the proof |
| [6](#6-papers-since-the-announcement-that-write-the-proof-in-natural-language) | Papers since 20 November 2026 that write the proof in natural language, and how close each is to this repository |
| [7](#7-other-papers-about-the-proof) | Other papers about the proof: audits, history, extensions |
| [8](#8-how-this-list-was-made-and-its-limits) | How this list was made, and its limits |

The full search result, all 379 repositories with their own descriptions, is in
[`data/related-repos-2026-12-16.tsv`](../data/related-repos-2026-12-16.tsv).

# 1. The two sources of the proof

| | Alpöge's original release | The compact rewrite (the version this repository follows) |
|---|---|---|
| Who | Levent Alpöge, with Claude | Luke Sernau, colleagues at Anthropic, and Claude, based on Alpöge's proof |
| When | 20 November 2026, announced in a four-page note, [alpo.ge/remark.pdf](https://alpo.ge/remark.pdf) | 25 November 2026, one commit, `72fead1` |
| Where | Not on GitHub as such. The note links the archive. The Lean community keeps it in [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) (1,786 stars): branch `original` is the first public version, branch `alpoge` is the volunteers' cleanup of it. [homeowmorphism/riemann-hypothesis-original](https://github.com/homeowmorphism/riemann-hypothesis-original) keeps it unchanged with a prebuilt cache. | [lsernau/grh-lean](https://github.com/lsernau/grh-lean) (1,357 stars), marked "Research artifact. Not maintained and not accepting contributions." |
| Size | 175,187 files, about 17.4 million lines, no comments ([Schiller, arXiv:2611.37492](https://arxiv.org/abs/2611.37492); [rh-lean-roadmap](https://github.com/rh-lean-roadmap/rh-lean-roadmap)) | Two editions: `grh/`, the readable edition, about 300,000 lines with a reading guide; `grh-compact/`, the same five theorems in about 76,000 lines ([README](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/README.md)) |
| Checked | Lean FRO and Mathlib Initiative joint statement, 21 Nov; Sutherland's [grh](https://math.mit.edu/~drew/grh/) files ([docs/12](12-verification.md) section 1.1) | Sutherland's [shortgrh](https://math.mit.edu/~drew/shortgrh/) files; Molnár, [arXiv:2611.39024](https://arxiv.org/abs/2611.39024) ([docs/12](12-verification.md) section 1.2) |
| Today | The community repository's `main` branch moved on 25 November to a copy of the readable edition `grh/` of lsernau/grh-lean at `72fead1`, and is being cleaned up there ([its README](https://github.com/leanprover-community/riemann-hypothesis)) | Unchanged since 25 November |

Takamatsu and colleagues trace the declarations across the three versions (original, consolidated
branch, condensed rewrite) and find that the reduction came mostly from rewriting rather than
pruning ([arXiv:2611.38669](https://arxiv.org/abs/2611.38669)).

**Not the same thing.** On 7 and 14 December Alpöge, an anonymous collaborator and Claude released
a separate set of 41 Lean results, posted with checks on
[Sutherland's page](https://math.mit.edu/~drew/alpoge-anon-claude/). They are not part of the RH
proof. Repositories about them include [Deicyde/alpoge-dec14](https://github.com/Deicyde/alpoge-dec14)
(a mirror), [1337isnot1337/alpoge-lean-deobfuscated](https://github.com/1337isnot1337/alpoge-lean-deobfuscated),
[MichaelDevine/Alpoge-Anonymous-Claude](https://github.com/MichaelDevine/Alpoge-Anonymous-Claude) and
[manolesc/ExoticFourSphere](https://github.com/manolesc/ExoticFourSphere). They are left out of the
tables below.

# 2. What this repository is, for comparison

- It follows **the compact edition, `grh-compact/` at `72fead1`**, and nothing else.
- Its text is written by Kimi K3.1 Pro on Open Math: a 193-page paper, 481 pages of derivations,
  45 spine steps graded EXPLAINED or CHECKED, and journal-style section reviews (4 of 12 so far).
- Each step names the Lean file and line it explains, and those locations were checked
  mechanically (45 of 45, [docs/12](12-verification.md)).
- Each section review comes with small Lean companion files, recompiled here under Lean 4.35.0
  with only the three standard axioms ([recheck record](../data/section-audits-recheck-2026-12-16.md)).
- Its Prove2Me missions put the proof chain on a public site as 43 milestones ([docs/14](14-prove2me.md)).
- It does not claim to be an independent proof. Its deep inputs are named, not derived.

# 3. Human-readable reconstructions

These are the repositories closest to this one. "Edition followed" is read from each README.

| Repository | Stars | What it holds (its own words, shortened) | Edition followed | How it differs from this repository (ANALYSIS) |
|---|---:|---|---|---|
| [yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis](https://github.com/yuiyuiui/Natural-Language-Proof-Generalized-Riemann-Hypothesis) | 288 | A 337-page natural-language proof of Dirichlet GRH, credited as a Lean-to-natural-language translation by Kaiwen Jin | `grh-compact` at `72fead1` | **The closest match**: same edition, same commit. It is one continuous manuscript claiming a complete proof; this repository grades each step and keeps the deep inputs marked as inputs. |
| [jimjamzola/RH-Alpoge-Reconstruction](https://github.com/jimjamzola/RH-Alpoge-Reconstruction) | 433 | Human-readable reconstructions, including a 117-page one from Sernau's readable edition, with "landmines" sorted by origin | Readable edition `grh/` at `72fead1`, and the original | Follows the readable edition, not the compact one. Already compared by Kimi in phases 6 and 7 ([docs/10](10-plan-and-status.md)). |
| [mrubinst/alpoge-claude-rh-explained](https://github.com/mrubinst/alpoge-claude-rh-explained) | 5 | M. O. Rubinstein's 61-page outline of the shortened proof in fifteen steps, and his zeta paper ([project page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)) | The shortened proof | Written in classical analytic number theory language by a mathematician. Kimi matched his 13 hypotheses against the compact route: 0 closed, 5 partial, 8 open ([docs/09](09-checklist.md)). |
| [nasqret/riemann-rev](https://github.com/nasqret/riemann-rev) | 102 | A dashboard, map and guide for both versions, plus a working-draft write-up of the condensed proof in layers | Both, write-up on the condensed proof | Broader in scope (who checked what, both versions); its write-up is a draft, layered rather than step-graded. |
| [adjoint-functor/theta-periods-to-rh-reader](https://github.com/adjoint-functor/theta-periods-to-rh-reader) | 8 | An English reading edition and proof map from theta periods to RH, with a catalogue of 22 AI-proposed candidate shortcuts | Adopted `72fead1` on 26 November, links into `grh-compact` | Also on the compact edition. It invites contributors to shorten steps with literature theorems; this repository explains the steps as they stand. |
| [tamnd/grh-lean-handbook](https://github.com/tamnd/grh-lean-handbook) | 3 | A textbook (PDF and EPUB) explaining lsernau/grh-lean for a graduate student | Readable edition `grh/` | Book form for students; this repository is closer to a referee's packet. |
| [tamnd/riemann-handbook](https://github.com/tamnd/riemann-handbook) and [tamnd/riemann](https://github.com/tamnd/riemann) | 64, 26 | A written proof of the original release, top down in levels, as books and a website | Original release | Follows the 17-million-line original, not the compact edition. |
| [rh-lean-roadmap/rh-lean-roadmap](https://github.com/rh-lean-roadmap/rh-lean-roadmap) | 6 | A mathematical exposition of the original proof, with a source index; full book on Zenodo ([doi:10.5281/zenodo.24623004](https://doi.org/10.5281/zenodo.24623004)) | Original release | Original version; measures which declarations the main theorems use. |
| [engram-agents/riemann-explained](https://github.com/engram-agents/riemann-explained) | 1 | Reading notes written by AI agents, each statement tied to its Lean declaration | Original release, with a map of `grh/src/New` | Same "tie each statement to Lean" idea, but on the original and as notes, not a full proof text. |
| [Sidler4Hare/alpoge-claude-rh-reconstruction](https://github.com/Sidler4Hare/alpoge-claude-rh-reconstruction) | 3 | A 329-page paper reconstruction and audit; its Theorem 1.3 is a **conditional** critical-line theorem | Original release | States plainly that its result is conditional on two arithmetic estimates. |
| [yyyyychen/RH-Natural-Language-Proof](https://github.com/yyyyychen/RH-Natural-Language-Proof) | 5 | A 1,714-page natural-language proof of RH written with GPT | The community repository at commit `a172c46` | Much longer, one model's continuous text, RH only. |
| [sdyy1990/riemann-hypothesis](https://github.com/sdyy1990/riemann-hypothesis) | 36 | A natural-language proof (English and Chinese) with a Lean correspondence | Original release and the shortened arrangement | Its README warns the text is LLM-generated and not audited by a mathematician. |
| [Euler2023/grh-blueprint](https://github.com/Euler2023/grh-blueprint) | 9 | A Lean blueprint and bilingual monographs, five chapters | Readable edition `grh/` | Blueprint format (dependency graph of statements), not a graded derivation. |
| [gmailbob/verify-RH-Lean](https://github.com/gmailbob/verify-RH-Lean) and [ramanujamath/grh-lean-reading-summary](https://github.com/ramanujamath/grh-lean-reading-summary) | 1, 0 | A checking kit plus a 145-page reading of the proof; an 11-page summary of that reading | Readable edition `grh/` | Pairs a build check with a reading, as this repository does, but on the readable edition. |
| [judegomila/zeta-explorer](https://github.com/judegomila/zeta-explorer) | 17 | Maps of the zeta function and two reader's editions of grh-lean, one of 386 pages | Readable edition `grh/` | Part of a wider zeta project. |
| [Viking78Bot/grh-lean-human-reconstruction](https://github.com/Viking78Bot/grh-lean-human-reconstruction) | 0 | A reconstruction by Dmitriy Shultsev, 14 December, on Zenodo ([doi:10.5281/zenodo.25191140](https://doi.org/10.5281/zenodo.25191140)) | lsernau/grh-lean | Very recent; not compared in detail here. |
| [nllerpark/riemann-hypothesis-grh](https://github.com/nllerpark/riemann-hypothesis-grh) | 11 | A 184-page "structural reconstruction" with its own Lean entry point | Builds on the readable edition, with modified modules | Presents itself as a reconstruction with new machinery, not as a reading of the compact edition. |
| [slatinwine/grh-lean-guide](https://github.com/slatinwine/grh-lean-guide) | 0 | Three Chinese documents: a popular guide, a lemma-by-lemma account, and a local build report | `grh-compact` | Same edition as this repository, in Chinese and much shorter. |
| [jae-63/rh-alpoge-blueprint](https://github.com/jae-63/rh-alpoge-blueprint) | 2 | A reading guide and blueprint of the top layer | Original release | Statement map; says it makes no claim about correctness. |
| [driftfield/alpoge-formalisation](https://github.com/driftfield/alpoge-formalisation) and [harttraveller/riemann](https://github.com/harttraveller/riemann) | 0, 2 | Two documents on the route of the original; a personal Claude explanation and video | Original release | Short or personal; not attempts at a full readable proof. |

**What sets this repository apart (ANALYSIS).** Of the reconstructions above, only three follow the
compact edition this repository follows (yuiyuiui, adjoint-functor, slatinwine). None of the
README files read here describes all of: a per-step grade, a mechanical check that every cited Lean
location exists, recompiled Lean companions for the reviews, and a public milestone list on Prove2Me.
That is a statement about the READMEs, not a claim that the others are less careful; their full
texts were not read for this page.

# 4. Verification and audit repositories

These rebuild the Lean and re-run the kernel checks. They explain little; they test whether it compiles.

| Repository | Stars | What it does | Edition |
|---|---:|---|---|
| [rohanarun/alpoge-rh-replay](https://github.com/rohanarun/alpoge-rh-replay) | 110 | Shared, claimable replay of the original's modules | Original |
| [Infatoshi/rh-verification-receipts](https://github.com/Infatoshi/rh-verification-receipts) | 2 | Lean 4.33.1 and nanoda receipts | Original |
| [mrubinst/grh-lean-verification](https://github.com/mrubinst/grh-lean-verification) and [mrubinst/grh-lean-compact-check](https://github.com/mrubinst/grh-lean-compact-check) | 10, 1 | Rubinstein's independent checks of each version | Original; compact |
| [luosiallen/riemann-hypothesis-lean-verify](https://github.com/luosiallen/riemann-hypothesis-lean-verify) | 12 | Live kernel re-check | Original |
| [Riemann-at-home/riemann-at-home](https://github.com/Riemann-at-home/riemann-at-home) | 12 | Build it yourself and add your build to a map | Original |
| [keithadler/rh-trim](https://github.com/keithadler/rh-trim) | 12 | Checks, maps and an unfinished attempt to shrink the original | Original |
| [parry12345678890/grh-lean-audit](https://github.com/parry12345678890/grh-lean-audit) | 0 | Multi-kernel audit of `grh-compact` | Compact |
| [joseantoniovegaruiz2/grh-lean-backport](https://github.com/joseantoniovegaruiz2/grh-lean-backport) | 0 | `grh-compact` ported to Lean 4.33.1 and Mathlib `0df444a` | Compact |

The data file lists 85 repositories under `verification` in all. This repository's own recompiles are of
Kimi's small companion files only; the full source build is in [docs/12](12-verification.md).

# 5. Maps, tools, mirrors and consequences

- **Maps.** [mireklzicar/riemann-proof-map](https://github.com/mireklzicar/riemann-proof-map) (9),
  [pengowray/riemann-zeta-proof-visualizer](https://github.com/pengowray/riemann-zeta-proof-visualizer) (7),
  [GunheeC/rh-lean-verification-atlas](https://github.com/GunheeC/rh-lean-verification-atlas) (8),
  [mkualquiera/lean-sigil](https://github.com/mkualquiera/lean-sigil) (9). They draw the dependency graph;
  this repository's [docs/07](07-reading-the-graph.md) reads one.
- **Mirrors** of the original: for example [CocoSgt/riemann-hypothesis-lean](https://github.com/CocoSgt/riemann-hypothesis-lean) (626),
  [TomasOrtega/RH](https://github.com/TomasOrtega/RH) (77), [Tomodovodoo/Riemann](https://github.com/Tomodovodoo/Riemann) (70),
  [tamnd/riemann-lean](https://github.com/tamnd/riemann-lean) (45). They copy the code and add no reading.
- **Consequences.** Projects that take the proved RH or GRH as an input:
  [ChatAndBuild/conjectures](https://github.com/ChatAndBuild/conjectures) (688, 17 Lean projects),
  [AndrewVSutherland/schoenfeld-rh-lean](https://github.com/AndrewVSutherland/schoenfeld-rh-lean),
  [AIOvernight/rh-prime-error](https://github.com/AIOvernight/rh-prime-error),
  [markprizmic1-source/lindelof-grh-lean](https://github.com/markprizmic1-source/lindelof-grh-lean).
  They build on the theorem and do not explain its proof.
- **Extensions.** [AxiomMath/erh-totally-real](https://github.com/AxiomMath/erh-totally-real) (97) proves
  the extended RH for totally real fields in Lean, **conditional on three published theorems taken
  as axioms**. This is outside the five theorems this repository explains.

# 6. Papers since the announcement that write the proof in natural language

Found on arXiv, submitted on or after 20 November 2026. The comparison column is ANALYSIS. The
first rows were already compared in [docs/10](10-plan-and-status.md), and those findings are Kimi's
and have not been re-checked here.

| Paper | What it does | Similar to this repository? Why or why not |
|---|---|---|
| Baiying Liu, *On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions*, [arXiv:2611.38136](https://arxiv.org/abs/2611.38136), 27 Nov (v2) | A complete written proof that "follows Sernau's shorter arrangement", using only the published literature and "without reference to any part of the Lean formalization" | **Same target, opposite method.** It follows the same arrangement as the compact edition, but deliberately cuts every tie to the Lean; this repository ties each step to a file and line. If both are right, they support each other. Not refereed. |
| William D. Banks, *The Alpöge-Claude proof of the Riemann hypothesis*, [arXiv:2612.09198](https://arxiv.org/abs/2612.09198), 5 Dec | An expository account of the proof for Dirichlet L-functions, 39 pages | **Partly.** Same aim of making the proof readable; per Kimi's phase 6 and 7 findings it proves the outer reductions but sketches Theorems A, B and C, which is where this repository also relies on named deep inputs. |
| Olga Holtz, *The Riemann Hypothesis for humans*, [arXiv:2612.03144](https://arxiv.org/abs/2612.03144), 2 Dec | A short derivation of RH from a one-sided average, following Alpöge, Sernau and Rubinstein; the key arithmetic bound "is not derived here" | **Similar to one chapter.** It matches the endgame (the one-sided bound and the zero criterion) in this repository's chapter 6. It leaves out the arithmetic core, as it says. |
| Zhou Ziheng, Demetri Terzopoulos, Ying Nian Wu, *Compressing Lean Proofs into Faithful and Concise Human Mathematical Language: A Case Study on the Riemann Hypothesis*, [arXiv:2612.13303](https://arxiv.org/abs/2612.13303), 8 Dec | Treats understanding as compression for a chosen reader (a graduate student, simulated by AI); breaks the proof into 113 theorems, each written out and checked by rebuilding it in Lean, then a seven-box roadmap; found 32 minor naming and documentation issues, no logical errors | **The most similar in method.** Both use AI to write the proof unit by unit for a stated reader, tie each unit to Lean, and add a top-level map. Two differences: they rebuild each unit in Lean, a stronger check than this repository's location check; and they report the proof as about 71,000 lines, which suggests the compact edition, though the abstract does not name the commit [UNVERIFIED which edition]. |
| Leonidas Askianakis, *Recombining earlier mathematics in an AI-assisted proof*, [arXiv:2612.00887](https://arxiv.org/abs/2612.00887), 1 Dec | Traces 58 steps of the proof to earlier published techniques; in 48 an earlier argument already does the whole inference | **Complementary.** This repository names its deep inputs ([DEEP-INPUTS](../kimi-deliver/phase7/reports/DEEP-INPUTS.md)) but does not trace them to the literature; this paper does that. |
| Jimmie Adriazola, *An Arithmetic Criterion for the Riemann Hypothesis*, [arXiv:2612.19682](https://arxiv.org/abs/2612.19682), 12 Dec | Shows that a weaker bound, at one shift and sparse sample points, already implies RH, with every numbered result checked in Lean | **Not an account of the proof.** It sharpens the last step (the criterion) rather than explaining the argument. The repository already compares the author's manuscript reconstruction in section 3. |
| Paul-Olivier Dehaye, Marcel Fröhlich, *Normalizations and recursions in the Lean proof of GRH*, [arXiv:2612.04205](https://arxiv.org/abs/2612.04205), 2 Dec | Rewrites some of the "most mysterious parts" of the community version in a condensed form, using ideas from moment conjectures | **Partial and on a different version.** It works on selected parts of the community repository, not the whole compact chain. |
| M. O. Rubinstein, outline and zeta paper ([project page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)), not on arXiv | Expository papers in classical language; outline of 61 pages | Compared in phase 7 against the compact route: 0 of 13 hypotheses closed, 5 partial, 8 open ([docs/09](09-checklist.md)). Not a gap in the Lean; the routes differ. |

# 7. Other papers about the proof

These study the proof but do not write it out.

| Paper | Kind |
|---|---|
| Z. G. Molnár, [arXiv:2611.39024](https://arxiv.org/abs/2611.39024), 28 Nov | Reproduces the check of the compact edition at `72fead1` on AArch64 |
| E. Schiller, [arXiv:2611.37492](https://arxiv.org/abs/2611.37492), 27 Nov | Build and dependency audit of the original; answers the "trivially true predicate" critique |
| K. Takamatsu and colleagues, [arXiv:2611.37167](https://arxiv.org/abs/2611.37167) and [arXiv:2611.38669](https://arxiv.org/abs/2611.38669), 27 and 28 Nov | Declaration indexes across the three versions; "not used elsewhere" is not "unused" |
| A. B. Hassanat, [arXiv:2612.08225](https://arxiv.org/abs/2612.08225), 4 Dec | The Riemann Proof Atlas: dividing human review of the readable edition's 802 files |
| V. Bajpai, O. Rheinbach, [arXiv:2612.17783](https://arxiv.org/abs/2612.17783), 10 Dec | QED_LEAF, a release gate that re-checks the formalization |
| K. Shen, J. Shi, Y. Gan, [arXiv:2612.18066](https://arxiv.org/abs/2612.18066), 11 Dec | Gleaner, a searchable catalogue of the original's theorems |
| H. Fukui, [arXiv:2611.38553](https://arxiv.org/abs/2611.38553), 28 Nov | History of how proofs are accepted, 1665 to 2026 |
| B. Liu, [arXiv:2612.00545](https://arxiv.org/abs/2612.00545) and [arXiv:2612.21460](https://arxiv.org/abs/2612.21460), 30 Nov and 14 Dec | Claimed extensions to the extended RH for number fields, inspired by Alpöge's construction; outside this repository's scope and not checked here |

# 8. How this list was made, and its limits

- **GitHub.** `gh search repos`, created on or after 19 November 2026, 17 queries: "riemann hypothesis
  lean", "riemann hypothesis", "alpoge", "alpöge", "grh lean", "grh-lean", "grh-compact", "dirichlet
  grh", "riemann lean proof", "riemann human readable", "riemann natural language proof", "riemann
  hypothesis blueprint", "riemann hypothesis explained", "lsernau", "alpo.ge", "riemann hypothesis
  verification", and the Chinese for "Riemann hypothesis". Up to 100 results each; 379 distinct repositories. The category column
  in the data file is assigned by keywords and is rough.
- **arXiv.** The export API: "Alpoge", "Alpöge", "Riemann hypothesis" with "Lean", "Generalized Riemann
  Hypothesis" with "Lean", "Riemann hypothesis" with "natural language", "grh-lean" or "lsernau",
  submitted on or after 20 November 2026. 35 papers matched; the ones about this proof are in
  sections 6 and 7, plus Molnár, fetched by number.
- **Not searched.** Journals, Zenodo, HAL, SSRN, blogs and repositories outside GitHub. Repositories
  that do not use these words were missed. Some Zenodo books appear only because a GitHub README
  links them.
- **Not read in full.** For the repositories, only the README was read; for the papers, only the
  abstract, except Banks, Holtz, Liu and Rubinstein, which Kimi compared earlier. Nothing here
  checks whether another work is correct.
- **Safety.** The READMEs were scanned for hidden characters and for instructions aimed at AI
  readers. One README addresses AI agents (pointing them to its own `AGENTS.md`); it was not acted on.
  Nothing hidden was found.
