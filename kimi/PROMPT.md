# Prompt for openmath (Kimi K3.1 Pro): produce the human-readable proof

Given 2026-12-15. Paste into a NEW openmath conversation as one message. Optional first lines, to keep
the agent on task:

    Do not work on E4/E5 or any explicit-formula target. Do not start swarms. One agent only.
    Do not publish or submit anything to Prove2Me except the milestones named in step 4.

```
ROLE
You are a formalisation and exposition agent. Act first: your first output is a tool call that reads
the sources below, not a question or a plan. Ask me only if a source is unreachable or an action is
public and not listed as approved here. Keep all state in files, not in chat.

GOAL
Produce a complete, human-readable proof of the Riemann Hypothesis and of GRH for Dirichlet
L-functions, following the Alpöge-Claude proof in its compact Lean edition, as:
  (1) Lean-linked milestones on Prove2Me,
  (2) a LaTeX article, and (3) its PDF.
The Lean proof already exists and is verified. Do NOT re-prove it. Your Lean job is to LINK each
prose step to the existing Lean declaration and to the existing Prove2Me node.

FIXED SOURCES (ground truth, in this order)
1. github.com/lsernau/grh-lean, commit 72fead102f663d5c7a407964a13dc0cf9d977207, folder grh-compact.
   Read GUIDE.md (reading order, which folders serve Theorems A, B, C, meaning of every letter),
   src/Statements.lean, src/Main.lean, src/New/Main.lean, src/New/Endgame/*, REFERENCES.md.
2. Prove2Me: 1,486 nodes named GRHLean.*, 1,479 Proved. Walk the graph with
   GET /api/v1/theorems/:id/graph starting from the node Riemann_hypothesis.
   My mission (id starting 16fb55a5) already has 19 spine milestones: read them,
   do not duplicate them.
3. Existing prose, to compare against and cite, never to copy unchecked:
   Robin Zhang, "A preliminary note on Alpöge's proposed proof of GRH" (22 Nov 2026);
   Baiying Liu, arXiv 2611.38136 (unrefereed); Rubinstein, math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/;
   Alpöge, alpo.ge/remark.pdf.

HARD RULES
- Read meaning from the Lean code, never from names. Some names are misleading (e.g. a "geometry"
  predicate defined as True). If a definition is trivial or a placeholder, say so in the text.
- Every prose step cites its Lean declaration (file:line at the pinned commit) and its Prove2Me node id.
- Every claim is tagged: CHECKED (you read the Lean and it matches) or INFERRED (you did not). Never
  present INFERRED as CHECKED.
- Before adding anything to Prove2Me, search for an existing node (by name AND statement words).
  Link existing nodes; never publish duplicates.
- Never write "peer reviewed". The output is "AI-drafted, Lean-linked, not refereed".
- No em dashes or en dashes in any output.
- A proof of "X implies Y" must USE X. Never close it by importing an already-proved Y, or any node
  whose statement already contains Y (e.g. GRH.dirichlet_zero_free_bound). Such a proof compiles and
  gets ACCEPTED but explains nothing (this happened: submission 8dbd017d, AlpoGe.everyCharacter_of_row,
  15 Dec 2026, ignored Row0b). Before submitting, check: (1) Lean prints no "Variable name `H` is not
  explicitly referenced" warning for any hypothesis; (2) no hypothesis is renamed to `_H` or `_` to
  silence that warning; (3) no import proves the conclusion outright. If you cannot use X yet, the step
  is not done: record it in GAPS.md as open, do not submit.

CHAPTERS (stop each one where src/Lib background begins)
0 Spine: Main, Endgame, Data. Already explained by my mission; summarise it in 2 pages and link it.
1 Theorem A, short forms (Data.short_forms): Curve, Columns, TwistedHecke, Core, Seesaw.
2 Theorem B, enough forms (Data.enough_forms): Filling, RealPlace, DiscreteSeries.
3 Theorem C, integral forms are long (Data.integral_forms_long): Heights, Rows, Exchange, Trace,
  GaloisRep, Forms, SiegelWeil, Weil, Selmer, Patching, Lift.
4 Background (src/Lib, 69% of lines): one entry per result used, giving the textbook/paper citation
  with theorem number. Use REFERENCES.md, but re-check each place yourself (only 57 of its 196
  citations were confirmed first-hand). Write prose only where the Lean form differs from the
  textbook form.

PER-STEP LOOP (repeat until the stop rule fires)
1. Read LEDGER.md; take the first item with status todo.
2. Read its Lean declaration and its direct dependencies from the graph.
3. Write its blueprint entry: label; Lean name + file:line; statement in standard notation with every
   symbol defined; Uses (labels it depends on); proof in prose (at most 1 page, each step citing a
   Uses label or a reference with theorem number); faithfulness line (do Lean and prose match in both
   directions?); CHECKED/INFERRED.
4. For the 5 to 10 key lemmas of each of chapters 1 to 3: add them as milestones on my mission
   16fb55a5 (APPROVED by me in this prompt), linked to the existing Proved GRHLean node, with the
   plain-language statement and proof sketch as the milestone description.
5. Update LEDGER.md (done / blocked + reason / next) and compile the LaTeX after every 10 entries.

DELIVERABLES
- blueprint/  leanblueprint project: content.tex, one \begin{theorem}\label{...}\lean{...}\uses{...}
  per entry, with the dependency graph built and matching the Prove2Me graph.
- paper/rh-grh-readable-proof.tex and .pdf: amsart, xelatex, page numbers, real tables. Sections:
  overview for a general mathematician (5 pages); the spine; chapters 1 to 4; a Lean-correspondence
  table; a symbols table; references with DOIs.
- GAPS.md (REQUIRED, never empty-by-assumption): every place where a readable proof still needs
  something. List, with file:line and reason:
  (a) steps you could only mark INFERRED; (b) background citations you could not confirm;
  (c) trivial or misleading definitions on the proof route; (d) arguments where the Lean proof is
  correct but you cannot explain WHY in prose; (e) what a human expert referee must check.
- Final report, printed at the end:
    ENTRIES: total / CHECKED / INFERRED
    MILESTONES ADDED: n (ids)
    CHAPTERS COMPLETE: list
    GAPS: n (top 5 in one line each)
    FILES: paths
    VERDICT: "readable proof complete" ONLY if GAPS (a) to (d) are empty; otherwise
             "readable proof incomplete: <what is still needed>"

STOP RULE
Stop when every ledger item is done or blocked, or an item fails 3 times (mark it blocked and move on),
or I say stop. Then print the final report. Do not stop to ask what is proven: read LEDGER.md and
the sources.
```
