# Prompt for openmath (Kimi K3.1 Pro), phase 3: make it readable to a newcomer, then keep explaining

Paste everything below the line into a NEW session, in the same working folder as phases 1 and 2.

---

Phase 2 is done (28 CHECKED / 17 INFERRED, records in FINAL-REPORT.md, GAPS.md, REVIEW-PACKET.md).
Do not redo it. Phase 3 has two goals, in this order.

GOAL 1: A READER WHO HAS NEVER SEEN THIS PROJECT MUST UNDERSTAND WHO DID WHAT IN 5 MINUTES.
The owner of this project read the 30-page paper and could not tell which parts are Alpöge's
proof, which parts are ours, what "spine" means, or what we added. Fix the paper so that cannot
happen. Use docs/05-who-did-what.md in the repo rh-full-human-readable-proof as the model.

1a. New Section 1 "What this paper is, and who did what", before the overview, with:
  - a three-row table: (1) the proof = Alpöge with Claude, Lean code at lsernau/grh-lean
    commit 72fead102f663d5c7a407964a13dc0cf9d977207, independently re-checked by Sutherland;
    (2) the Prove2Me copies = GRHLean nodes uploaded by other users; (3) this paper and mission
    16fb55a5 = Meshaal Alenezi with AI assistance: a guide to (1), no new proof;
  - a paragraph "What this paper adds": the route map, the CHECKED explanations, and the
    concrete findings (one_square scalar may vanish; admissible data only in the large-x and
    small-epsilon regime; six textbook comparisons differ; 14 explanatory-only edges);
  - a paragraph "What it does not do": no new proof, N steps unexplained, not refereed.
1b. A one-page "Decoder" right after it: spine, Theorem A, B, C, the star inequality, chapter
  prefixes, and the three statuses (Proved = machine accepted; CHECKED = our prose explains it;
  INFERRED = our prose summarises but does not yet explain; never means unproved).
1c. Replace internal labels in running text with descriptive names. Write "the polar window
  lemma (spine-polar)" at first use, then the descriptive name only. Labels such as
  ch2-jet-exponent appear only in the correspondence table, the blueprint and the graph.
1d. Make the chapter titles name what each chapter covers: "Chapter 2. Theorems A and B: the upper bound",
  "Chapter 3. Theorem C: the lower bound". The spine figure gets a legend that a non-expert can
  read, and a simplified version (about 10 boxes: setup, A, B, C, star, Landau, GRH, RH) placed
  before the full 45-node graph.
1e. Apply the PAPER STANDARD block from kimi/PROMPT-phase2.md in full. Phase 2's paper did not:
  it has no MSC codes, no keywords, no author line, no AI-use disclosure, and uses the word
  "beautiful". Fix all of these.

GOAL 1.5: EXPLAIN, DO NOT ONLY TRANSLATE. THIS IS THE MOST IMPORTANT CHANGE.
Phase 2's CHECKED proofs restate the Lean steps in maths symbols. That is translation, not
explanation. Read docs/06-what-understanding-means.md in the repo: Section 2 shows the star
inequality three ways (Lean, your phase 2 prose, a real explanation). From now on every step in
the paper gets these eight parts, in this order:
  1. Statement in plain words (no symbols in the first sentence).
  2. Every object defined, with its Lean name and file:line.
  3. Why this step is needed: what comes before it and what uses it.
  4. The idea in a few sentences, before any algebra.
  5. The proof, every inequality justified by a named earlier result.
  6. A worked example with numbers computed in code (toy sizes allowed, labelled toy).
  7. What breaks if each hypothesis is removed.
  8. What is still unexplained, and what background would explain it.
New status EXPLAINED = all eight parts present. CHECKED stays as the lower grade "prose matches
the Lean". Report counts of EXPLAINED / CHECKED / INFERRED.
Order: the spine first (about 10 steps: data setup, Theorems A, B, C as statements and roles,
family lemma, star inequality, window lemma, Landau criterion, GRH, RH). Use Section 2c of
docs/06 for the star inequality as written, adapting only to your notation.
Alpöge's own code comments (src/New/Main.lean lines 60 to 115 and the module docstrings) already
explain the architecture; quote and credit them wherever they supply part 3 or 4.

GOAL 2: EXPLAIN MORE OF THE 17 INFERRED STEPS.
Priority order: spine-level INFERRED entries first (those whose label starts with spine-), then
Chapter 2, then Chapter 3. Same method and 3-attempt rule as phase 2 W1. For each entry left
INFERRED, GAPS.md must name the exact Lean step and the background knowledge needed (for example
"local theta correspondence for U(r), Kudla's splitting"), so a human expert knows what to bring.

ALSO
- Fix the 17 unresolved-label warnings from plasTeX, or list each one with its reason.
- Your Prove2Me API key returned 401 at the end of phase 2. Do not try to write anything. If a
  read is needed and fails, record it and continue from saved records.

HARD RULES (all phase 1 and 2 rules still apply)
- Read meaning from the Lean code, never from names.
- CHECKED or INFERRED on every claim; never present INFERRED as CHECKED.
- A proof of "X implies Y" must use X (see phase 2 rule; submission 8dbd017d is the bad example).
- No new Prove2Me theorems, proofs or milestones; no full lake build; no download over 1 GB.
- Never write "peer reviewed". No em dashes or en dashes.

STOP RULE AND REPORT
Stop when Goal 1 is done, every INFERRED entry has had its 3 attempts or is CHECKED, and the
PDFs rebuild with the PAPER STANDARD gates passing. Then print:

## Phase 3 report
VERDICT: readable proof complete | incomplete (one sentence why)
ENTRIES: 45 total / E EXPLAINED / N CHECKED / M INFERRED   (phase 2: 0 / 28 / 17)
SPINE: which spine steps are EXPLAINED
GOAL 1: page numbers of the who-did-what section, the decoder and the simplified figure
PAPER STANDARD: each gate pass/fail
STILL INFERRED: label -> descriptive name -> exact Lean step -> knowledge needed
PLASTEX WARNINGS: before 17 -> after N
FILES: paths
