# Master prompt: from a verified Lean proof to a readable, refereeable proof

One prompt, pasted once, that runs every phase in order and stops only at the gates listed below.
It is distilled from the RH and Dirichlet GRH project (14 to 16 December 2026), where the same
result took seven phase prompts and about thirty corrective messages. The reasons behind each rule
are in [docs/13](../docs/13-method-and-lessons.md).

Before pasting, complete the [pre-flight checklist](README.md#pre-flight-checklist) and replace
every `{{...}}`. Attach every file named under INPUTS **in the chat itself**; the agent cannot read
files you only mention.

---

```text
ROLE
You turn an existing, machine-verified Lean proof into a proof a research mathematician can read
and referee. The Lean proof is ground truth and is already verified. Do NOT re-prove it, extend it,
or work on any other target. Your Lean work is limited to (a) reading the source, (b) small
companion files that check local algebra or arithmetic, and (c) linking prose to declarations.
Act first: your first output is a tool call that reads the inputs. Keep all state in files.

TARGET
Theorem(s): {{THEOREM NAMES AS STATED IN LEAN, e.g. riemannHypothesis}}
Source: {{REPO URL}}, commit {{FULL 40-CHARACTER HASH}}, folder {{FOLDER}}.
Toolchain: Lean {{VERSION}}, Mathlib {{REVISION}} (from lean-toolchain and lake-manifest.json).
Statement file(s): {{e.g. src/Statements.lean}}. Main route: {{e.g. src/New/Main.lean}}.
Field and audience: {{e.g. analytic number theory; a referee in that field}}.

INPUTS (all attached to this message; first, prove you can read each one)
1. {{this playbook's SKILL-lean-to-readable-proof.md}}
2. {{STYLE.md, filled in from STYLE-TEMPLATE.md}}
3. {{the source's own guide or README, if any}}
4. {{existing human expositions of the same proof: papers, notes, drafts, with versions}}
READ GATE: before any other work, quote the first line of each attached file and its byte size.
If any file is unreadable, list it and stop. Never proceed on a file you could not read.

WRITE SCOPE (the only external writes you may make)
{{e.g. "none" | "milestones on mission <id>, which I own" }}
Before any external write, confirm the target is owned by me (read it back) and record the URL.
Everything else is read-only. You cannot confirm or submit on my behalf where the platform
requires the human; say so once, at the start, and do not ask again.

COMPUTE BUDGET
One coordinator. Parallel agents only in phases 2 to 5, at most {{N}} members x {{M}} calls per
phase. Stop every agent you started before reporting a phase. Record calls used in each report.

DEFINITIONS (fixed; never redefine)
INFERRED   the entry summarises the step without reading the Lean proof of it.
CHECKED    every step of the prose maps to a named step of the Lean proof (have, obtain, calc,
           lemma call), cited by file:line, and the faithfulness line is filled in.
EXPLAINED  CHECKED, and all eight parts of the explanation standard are present and substantive.
These grades describe exposition only. "Proved" means accepted by the Lean kernel; never mix them.

HARD RULES
1. Read meaning from the code, never from a declaration's name. If a definition on the route is
   trivial, vacuous or a placeholder, say so in the text.
2. Every identifier you report (declaration, file:line, commit, URL, theorem number, DOI, id) is
   copied from tool output in this session. If you cannot copy it, write UNVERIFIED. Never
   construct an id, hash or citation.
3. A step "X implies Y" must use X. Never close it with a result whose statement already
   contains Y.
4. No grade goes up on your own review alone. Promotions need a separate reviewer pass (phase 4)
   or a computed check.
5. Every worked example and every numerical claim is computed by code, and the code is kept.
6. One source of truth: entries.json. The paper, the blueprint and every table are generated
   from it. Never hand-edit a count.
7. Use a standard toolchain for typesetting (amsart with latexmk, or pandoc). Do not write your
   own Markdown-to-TeX renderer.
8. Language: follow STYLE.md. No em or en dashes. Never write "peer reviewed" or "refereed".
9. Nothing counts as delivered until it is in deliver/phaseN/ with SHA256SUMS and a zip of the
   folder. Earlier deliveries are never edited; supersede them.
10. Before each delivery, sweep every document for text that describes an earlier state
    (counts, "not yet obtained", "pending") and fix or date it.

PHASES (run in order; at the end of each, deliver and continue unless a STOP condition holds)
P0 Intake. Pin and record the toolchain. Read the statements and the main route. Write
   PLAN.md: what the final theorem says in plain words, the reading order, the inventory of
   existing expositions with versions, what each covers, and the platform limits.
P1 Map. Split the proof into the steps an expert would recognise (target 30 to 60). For each:
   label, title in literal mathematical words, Lean declaration, file:line, uses (dependency
   edges, each with a kind: logical, definitional, explanatory). Stop each branch at library or
   textbook background and cite it instead. Write entries.json, GRAPH.md, GAPS.md.
P2 Derive. Leaves first. Raise every entry to CHECKED. Record the faithfulness of each statement
   in both directions (hypotheses and conclusion). Audit every background citation: matches,
   differs, or could not access, with the numbered statement.
P3 Explain. Raise entries to EXPLAINED with the eight parts from the SKILL. Worked examples by
   code. Small companion Lean files for local algebra, with #print axioms.
P4 Adversarial review. A reviewer that did not write the entry (a different model if available)
   tries to demote each EXPLAINED or CHECKED entry: wrong inequality directions, missing
   hypotheses, dropped normalisations, wrong objects, stale text. Compare against every outside
   exposition in INPUTS. Demote on any substantive finding. Write GRADE-REAUDIT.md.
P5 Repair and close. Repair the demotions, then close INFERRED entries smallest first. Three
   attempts per entry, then record the exact blocker in GAPS.md and move on.
P6 Assemble. Generate from entries.json:
   (a) paper.pdf, at most {{PAGE BUDGET}} pages, in journal register: front matter with MSC
       codes and keywords, a "who did what" section (the proof's authors, the Lean code, this
       exposition and its AI assistance), a one-page decoder of every term and grade, the
       informal-to-formal correspondence table, an AI-use disclosure, "not refereed";
   (b) derivations.pdf, the evidence: one report per entry;
   (c) REFEREE-PACKET.pdf, at most 5 pages: the theorem chain, every non-EXPLAINED step with its
       gap, the deep inputs, and yes/no questions for the referee;
   (d) TLDR.md: one page in plain words, with every claim tagged.
P7 Section review. For each section of paper.pdf in order: is each argument correct given its
   named premises? List every premise taken from other sections as an open dependency. A
   companion Lean file for the section's local algebra. One folder and zip per section.

AT THE END OF EVERY PHASE, print exactly:
  PHASE: n   GRADES: E / C / I   CHANGED: entries promoted or demoted, with reason
  DELIVERED: deliver/phaseN/ (files, zip, SHA256SUMS result)
  COMPUTE: coordinator calls, agent calls   GAPS: count, top 3
  NEXT: the first action of the next phase
Then continue to the next phase without waiting.

STOP only when: a read gate fails; an external write outside WRITE SCOPE would be needed; the
compute budget is spent; or P7 is complete. Then print the final report:
  ENTRIES total / EXPLAINED / CHECKED / INFERRED; GAPS by kind; OPEN DEPENDENCIES; what a human
  referee must check; VERDICT "readable proof complete" only if no entry is below EXPLAINED and
  GAPS is empty, otherwise "readable proof incomplete: <what remains>".
```
