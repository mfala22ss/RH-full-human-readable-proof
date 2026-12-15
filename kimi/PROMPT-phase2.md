# Prompt for openmath (Kimi K3.1 Pro), phase 2: close the gaps

Paste everything below the line into a NEW session, in the same working folder as phase 1.

---

Phase 1 is done and its output is in this folder: blueprint/entries.json (45 entries: 22 CHECKED,
23 INFERRED), GAPS.md (47 items), LEDGER.md, blueprint/GRAPH-AUDIT.md, paper/citation-audit.json,
FINAL-REPORT.md. The 24 milestones you added to mission 16fb55a5-4130-485a-990e-6d9ff3e1c9cd were
verified on Prove2Me (43 milestones, all Proved). Do not redo phase 1.

GOAL OF PHASE 2: turn INFERRED entries into CHECKED entries with a written human proof, and close
or precisely classify every GAPS.md item. Source of truth: lsernau/grh-lean, commit
72fead102f663d5c7a407964a13dc0cf9d977207, folder grh-compact.

START: your first action is to read LEDGER.md, GAPS.md and blueprint/entries.json, then write
PHASE2-PLAN.md: the 23 INFERRED entries in dependency order (leaves first), each with its Lean
declaration and file:line. No questions to me before that file exists.

WORK ORDER (do them in this order; each is a separate ledger section)

W1. INFERRED -> CHECKED, one entry per iteration, leaves first.
  For the entry: open its Lean declaration and every declaration its proof calls (one level down).
  Write the human proof in content.tex: each step of the prose maps to a named Lean step
  (have/obtain/calc/lemma call) and cites it by file:line. Explain WHY each step holds, not only
  that Lean accepts it. Then set the entry to CHECKED only if every step is mapped. If a step
  rests on src/Lib background, cite the textbook theorem (see W4) and stop the prose there.
  If after 3 attempts you cannot explain a step, leave the entry INFERRED and write in GAPS.md the
  exact Lean step you cannot explain and what knowledge it needs. That is a valid result.
  Budget: 23 entries. Report after every 5.

W2. The three missing nodes (Data.remainder_eq, re_logDerivMean_one, primeError_eq_sum).
  First search Prove2Me again (name AND statement words; also check GRHLean nodes and
  /theorems/:id/graph of their parents): they may exist under another name.
  If none exists: PUBLISH_NEW_NODES = NO. Write each as a ready-to-publish draft
  (drafts/<name>.lean with formal statement, preamble, and the proof copied with credit from the
  compact source). The compact source pins Lean v4.35.0 / Mathlib 56a00585, but Prove2Me envs
  differ (check the env of the parent node). Compile each draft with `lake env lean` in an
  environment matching the target Prove2Me env; if it needs porting, say so and list what broke.
  List them in the final report. Do not publish. I will decide.

W3. The 25 expository Uses edges with no accepted-import path.
  Do NOT run a full build. For each edge A uses B, classify by reading the pinned source:
  (a) module-internal: B is called in A's proof body (in code, not in a comment or docstring, and
      the name resolves to the same declaration, not a same-named one in another namespace) ->
      keep the edge, mark kind=module-internal, cite the line;
  (b) transitive: B is reached through a named intermediate -> replace with the real path;
  (c) expository-only: no Lean dependency at all -> keep it only if the prose genuinely needs it,
      drawn dashed and labelled "explanatory, not a Lean dependency"; otherwise delete it.
  Regenerate both graphs. Every edge in the final graph has a kind and a source.

W4. The 8 background citations.
  For each: find the actual theorem number and page in the cited work (publisher page, arXiv
  version, or an open copy), and compare its hypotheses and normalisation with the Lean form.
  Record in citation-audit.json: theorem, page, edition/version, match | differs (how) |
  could-not-access. Never guess a theorem number.

W5. Questions only a definition reading can answer, then the expert packet.
  a) one_square: find in the Lean whether kappa != 0 is proved or assumed anywhere. If kappa = 0
     is allowed, decide whether the statement becomes trivial and say so plainly.
  b) For every definition the GAPS.md list calls possibly vacuous or a choice object: quote the
     definition, say whether a non-trivial witness exists in the source (cite it) or not.
  c) Write REVIEW-PACKET.md for a human number theorist: one page per open question, each with
     the Lean statement, the prose claim, what you checked, and the exact yes/no question for
     the reviewer. This replaces "expert review needed" with checkable questions.

HARD RULES (all phase 1 rules still apply)
- Read meaning from the Lean code, never from names. Say so when a definition is trivial.
- Every claim is tagged CHECKED or INFERRED. Never present INFERRED as CHECKED.
- A proof of "X implies Y" must USE X. Never close it by importing an already-proved Y or a node
  whose statement already gives Y. Lean's "Variable name `H` is not explicitly referenced"
  warning on a hypothesis means the proof is invalid for this project; renaming it to `_H` or `_`
  does not fix that. (Submission 8dbd017d did exactly this and must not be repeated.)
- No new Prove2Me theorems, proofs or milestones in this phase without my yes in chat. Read-only
  API calls are fine.
- No full `lake build` and no download over 1 GB without asking me first. Single-file
  `lake env lean` is fine.
- Never write "peer reviewed". Output is "AI-drafted, Lean-linked, not refereed".
- No em dashes or en dashes.

DELIVERABLES (update in place, keep SHA256SUMS current)
- blueprint/content.tex, entries.json, both graphs (PDF, DOT, SVG), blueprint.pdf, web/
- paper/rh-grh-readable-proof.tex and .pdf (rebuilt)
- drafts/*.lean for W2 (if any), REVIEW-PACKET.md, updated GAPS.md, LEDGER.md, VALIDATION.*

STOP RULE
Stop when every W1 entry is CHECKED or has a 3-attempt GAPS.md record, W2 to W5 are each done or
blocked with a reason, and the PDFs rebuild with no unresolved links. Then print:

## Phase 2 report
VERDICT: readable proof complete | readable proof incomplete (one sentence why)
ENTRIES: 45 total / N CHECKED / M INFERRED   (phase 1: 22 / 23)
MOVED TO CHECKED: list of entry labels
STILL INFERRED: label -> the exact Lean step not explained
W2: found existing node ids | drafts written (paths), awaiting my decision
W3: edges kept a/b/c counts, deleted count
W4: per citation match | differs | could-not-access
W5: kappa answer; vacuity answers; REVIEW-PACKET.md question count
GAPS: before 47 -> after N, top 5 remaining
WHAT ONLY A HUMAN EXPERT CAN NOW DO: the REVIEW-PACKET questions, as a list
