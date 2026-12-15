---
name: human-proof-blueprint
description: Use when asked to turn a Lean proof (for example the Alpöge-Claude RH/GRH archive or lsernau/grh-lean) into a proof a human mathematician can read and referee, or when the user asks "explain the whole proof in human form".
---

# Human-readable proof from a Lean proof: the blueprint method

A full prose proof of a 76k-line (compact) or 17M-line (original) Lean development is not one answer. It is a **blueprint**: one entry per Lean declaration on the main route, each with a statement in standard notation, a prose proof, and the Lean name it corresponds to. This is the format Lean projects already use (leanblueprint, used for the Fermat's Last Theorem and PFR projects).

## Output contract

Each blueprint entry has exactly these parts, in this order:

1. **Label**: `thm:<lean-name>`.
2. **Lean**: the full declaration name and file:line, at a pinned commit hash.
3. **Statement**: standard mathematical notation, with every symbol defined or linked to its definition entry.
4. **Uses**: the list of labels this proof depends on. These are the edges of the dependency graph.
5. **Proof**: prose, at most 1 page. Every step cites a label from "Uses" or a published reference with its DOI.
6. **Faithfulness check**: one line saying whether the Lean statement matches the prose statement in both directions (hypotheses and conclusion), and naming any Lean definition that is a placeholder (for example a predicate defined as `True`).
7. **Status**: `checked-against-Lean` (you read the Lean) or `inferred` (you did not).

## Order of work

1. Pin a commit. Use the compact edition (lsernau/grh-lean `grh-compact`, commit 72fead1). Its spine is `src/New/Main.lean` (204 lines) plus Theorems A, B and C in `src/New/Endgame/` (480 lines).
2. Write entries top-down: the final theorems, then `New.grh`, `eventually_primeError_le_rpow`, `star_inequality`, then Theorems A, B and C, then their inputs. Stop each branch when you reach Mathlib or a classical textbook result, and cite it there instead of re-proving it.
3. After each 10 entries, compile the dependency graph (`Uses` edges). It must match `#print axioms`-style dependency output from Lean. Any edge in Lean that is missing from the blueprint is a gap.
4. Deliver `blueprint/content.tex` built with leanblueprint (web + PDF), and update `LEDGER.md`.

## Inputs to give the agent (link all of these before starting)

| Input | Where | Why the agent needs it |
|---|---|---|
| Pinned source | github.com/lsernau/grh-lean, commit 72fead1, folder `grh-compact` | the only ground truth; prose must be read from code, never from names (Nielsen showed names like `anyGeometry` do not mean what they say) |
| The map | `grh-compact/GUIDE.md` sections 2 and 3 | reading order; which folders serve A, B, C; the meaning of every letter |
| Dependency graph | Prove2Me `GET /theorems/:id/graph` from `Riemann_hypothesis` down; 1,486 `GRHLean.*` nodes, 1,479 Proved (2026-12-15) | the "Uses" edges, without building Lean locally |
| Citations | `grh-compact/REFERENCES.md`: 196 citations, only 57 compared with a confirmed place | lets `src/Lib` (69% of lines) be replaced by textbook citations, but each must be checked: 139 lack a first-hand confirmed place (30 of those are confirmed only at second hand) |
| Existing prose | Zhang note (`openmath/GRH note.pdf` (local)), Liu arXiv 2611.38136, Rubinstein's Waterloo draft, `~/prove2me-proofs/2026-12-05_grh-*` | start from these; compare, don't rewrite |

## Chapter plan (stop each chapter at the Lib boundary)

| Chapter | Lean | Folders (from GUIDE.md) |
|---|---|---|
| 0 Spine | `New/Main.lean`, `New/Endgame` (1.7% of lines, already explained by the user's mission 16fb55a5) | Main, Endgame, Data |
| 1 Theorem A, short forms | `Data.short_forms` | Curve, Columns, TwistedHecke, Core, Seesaw |
| 2 Theorem B, enough forms | `Data.enough_forms` | Filling, RealPlace, DiscreteSeries |
| 3 Theorem C, integral forms are long | `Data.integral_forms_long` | Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil, Selmer, Patching, Lift |
| 4 Background | `src/Lib` | cite a textbook per result; write prose only where Lean's form differs from the textbook |

## Existing human-format sources: read these first, do not duplicate them

| Source | What it is | Limits |
|---|---|---|
| Alpöge, remark.pdf (alpo.ge) | 4-page author's note | no proof |
| Robin Zhang, "A preliminary note on Alpöge's proposed proof of GRH" (22 Nov 2026, 76 pp.; local copy `openmath/GRH note.pdf` (local)) | structured overview with history | author says most of Section 2 onwards was AI-written and is not claimed faithful to the Lean |
| Rubinstein, Waterloo page | 265-page exposition, zeta case | working draft |
| `~/prove2me-proofs/2026-12-05_grh-*` | the user's reading map, readers' guide and dissection | navigation only |

## Paper standard (journal layout and vocabulary)
The paper deliverable follows the PAPER STANDARD block in `kimi/PROMPT-phase2.md`: amsart, AMS front matter with MSC 11M26 / 11M06 / 68V20, theorem environments numbered by section, an informal-to-formal correspondence table, an AI-use disclosure, complete DOI-checked references, standard analytic number theory vocabulary, and clean latexmk/chktex/pdffonts gates. Never label it peer reviewed.

## Never
- present an `inferred` entry as checked;
- call the result "peer reviewed";
- (ANALYSIS: duplicates waste effort) redo a node that already has an accepted entry in the blueprint or a Prove2Me node; link it instead.
