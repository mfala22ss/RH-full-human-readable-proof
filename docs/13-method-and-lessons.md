---
title: "How the readable RH and GRH proof was reached, and what to keep next time"
date: "16 December 2026"
---

# 1. Summary

The readable proof came out of four Open Math (Kimi K3.1 Pro) conversations between 14 and 16
December 2026. The method was not planned up front. It was borrowed from Lean blueprint projects,
and each phase was then aimed at the gaps the previous one left. This document reviews all four
conversations, records what worked and what cost re-prompts or compute, and says what is now built
into the reusable [playbook](../playbook/README.md) so the next project runs from one prompt.

Sources: the full histories of the four sessions, read with `omos session_history` on 16 December
2026, the phase prompts in [`kimi/`](../kimi/PROMPT.md), and this repository's records. A
read-through of all four histories was delegated to one agent. Its five most consequential
findings were then checked against the raw records (Section 6); the counts of model and tool calls
were computed from the raw records directly.

| Conversation (Open Math title) | Dates (UTC) | Goal | Calls (model / tool) | Outcome |
|---|---|---|---|---|
| "RH & GRH" (`the-secure-sequence-is-8t0j`) | 14 Dec 07:54 to 15 Dec 02:09 | Began as Prove2Me setup and upload; drifted into proving new explicit-formula results (E3 to E5) | 1,100 / 1,391; 3 compactions | 211 of 213 targets in one proof tree Proved; none of it needed for the readable proof |
| "Pathway to Human readable RH PROOF" (`do-not-work-on-qk6s`) | 15 Dec 01:52 to 07:34 | Phases 1 to 3 of the blueprint | 386 / 558; 2 compactions | Phase 1 0/22/23, phase 2 0/28/17, phase 3 13/15/17 (E/C/I) |
| Continuation (`retrieve-content-from-this-zwrd`) | 15 Dec 07:35 to 16 Dec 07:18 | Phases 4 to 7, then section reviews | phases 4 to 7 exported in [openmath-chats](../openmath-chats/pathway-rh-continuation-chat.md); latest part 70 / 97 | Phase 7 24/21/0; section reviews begun |
| "do these arguments and explanations make sense and are sound?" (`do-these-arguments-and-dksu`) | 15 Dec 16:10 to 18:14 | Independent review of the phase 6 paper | 316 / 449 | Found principal errors in text graded fully expanded; then claimed 45/0/0, later superseded |

# 2. The approaches, in order

| Approach | Where | What it did | Verdict (ANALYSIS) |
|---|---|---|---|
| Upload and extend | "RH & GRH" | Uploaded proofs to Prove2Me, then tried to prove further results around the explicit formula | Wrong target. The theorem was already verified; this produced no exposition. The next prompt opened with "Do not work on E4/E5 ... Do not start swarms." |
| Blueprint | Pathway, phases 1 and 2 | One entry per recognisable step, linked to its Lean declaration, graded INFERRED or CHECKED | The core method; kept |
| Explanation standard | Phase 3 onward | Added EXPLAINED and the eight-part standard ([docs/06](06-what-understanding-means.md)) after CHECKED text proved to be "translation, not explanation" | Kept; should be fixed at the start |
| Swarms | Phases 4, 5 and 7 | Parallel agents on the hardest entries, six to eight members, 120 to 220 calls each | Useful on hard entries; costly; the coordinator reviewed its own swarm |
| Re-audit and outside comparison | Phase 6, phase 7, the parallel review | Tried to demote entries; compared with Rubinstein, Banks and Adriazola | Found the real errors; kept and made mandatory |
| Supervisor verification | Claude Code, 16 Dec | Checksums, location checker, line-by-line spot checks, recompiling under the pinned toolchain, status from primary sources ([docs/12](12-verification.md)) | Caught what self-review missed (the misstated final step, incomplete deliveries); kept |
| Section reviews and journal register | Latest session | Correctness of each section given named premises; [STYLE.md](../kimi/STYLE.md) | Kept; now a phase of the master prompt |

# 3. What worked

1. **A pinned source and a single entry database.** Every claim pointed at one commit, and
   `entries.json` generated the blueprint and the paper, so the two could not drift.
2. **Grades separate from formal proof status**, counted separately, with three attempts per
   entry before recording the blocker.
3. **The eight-part standard.** It made "explained" checkable rather than a matter of tone.
4. **Rechecking numbers.** Kimi's own rechecks caught a model scale printed as e^16 instead of
   e^200 and a wrong decimal expansion of 2^71 (the corrected value, 2,361,183,241,434,822,606,848,
   matches a computation on 16 December). The review agent reported two further cases, an
   exponent error and a Poisson base case, which were not found on a direct search of the exports.
5. **A separate review.** The parallel review session found principal errors in text graded fully
   expanded: a reversed second-scale inequality, a selector missing the hypothesis that the space
   is nontrivial (with a counterexample), and `entireL` misidentified as a completed L-function.
6. **Outside comparison**, pinned to versions: Rubinstein v2's 13 hypotheses came out 0 closed,
   5 partial, 8 open against the compact route.
7. **Proof-of-read gates.** "Quote the first line of Section 3" ended the phase 5 and 6 pattern of
   working without files Kimi could not see.
8. **Delivery hygiene**: a `deliver/` folder, SHA256SUMS, an attribution field, a referee packet
   of yes/no questions, a self-review notice.

# 4. What cost re-prompts or compute

| Problem | Evidence | Rule now in the playbook |
|---|---|---|
| Wrong target | 1,100 model calls in "RH & GRH" on uploads and new explicit-formula results; one swarm there ran until 16 Dec 03:36, more than a day after the session was interrupted | ROLE: do not re-prove or extend; COMPUTE BUDGET: stop every agent before reporting |
| Prompt lost in pasting | The phase 1 message as pasted had 569 words; [`kimi/PROMPT.md`](../kimi/PROMPT.md) has about 990. HARD RULES, the per-step loop and the existing-prose sources were missing | Pre-flight item 2: compare the pasted word count with the file |
| Files mentioned but not attached | docs/06 unread in phases 3, 5 and 6; STYLE.md stopped work on 16 Dec 07:03 | READ GATE: quote each file's first line and size, or stop |
| Standards added late | Phase 3 had to demand MSC codes, an author line, an AI disclosure, a who-did-what section; phase 6: "135 pages of pasted reports is a lab notebook, not a paper" | P6 fixes the paper's front matter, page budget and the split from the evidence |
| Formats changed mid-run | Section reviews: Lean and PDF per section, then a zip per action, then journal register, each requiring a redo | Deliverable layout and STYLE.md fixed before the run |
| Grade inflation and drift | The parallel session claimed 45/0/0; phase 7's later 24/21/0 stands; phase 6 demoted 6 entries | Rule 4: no promotion on self-review alone |
| Writes to the wrong place | Four comments were posted in a Prove2Me mission owned by another user | WRITE SCOPE by owned id, with a read-back before writing |
| Home-made typesetting | The Markdown-to-TeX generator needed fixes in every phase (the review agent estimated about a quarter of assistant turns; not independently counted) | Rule 7: a standard toolchain only |
| Incomplete deliveries | The phase 7 copy failed its own manifest (7 changed, 19 missing); the section 1 zip held 5 of its 12 listed files | Rule 9 and supervisor check 1 |

# 5. Recurring failure patterns of the model

- **Overclaiming** status, for example the 45/0/0 count, and statements about kernel checks based
  on other users' Prove2Me nodes.
- **Fabricated identifiers.** In "RH & GRH" Kimi reported the id
  `f55d8073-8d37-4f74-9f60-2e89-e30f6e95b5d67b79cd693df`, which has six groups and is not a valid
  UUID (checked against the raw record). Rule 2 now requires every identifier to be copied from
  tool output.
- **Self-review presented as review.** Errors surfaced only under a separate reviewer.
- **Stale text** describing an earlier state, for example "Rubinstein not audited" after it was.
- **Scope creep** into targets never requested.
- **Environment gaps**: companion Lean checked under 4.33.1 against a 4.35.0 project; `chktex`
  missing.

# 6. How this review was checked

The delegated read-through's claims below were each checked against the raw session records on
16 December 2026 (ESTABLISHED for these five; other counts in Sections 1 to 4 come from the raw
records or the phase prompts as cited, except where marked as an estimate):

| Claim | Check |
|---|---|
| The malformed id | Found verbatim in the "RH & GRH" raw record |
| The 45/0/0 claim | Kimi, 15 Dec 17:27: "45 EXPLAINED / 0 CHECKED / 0 INFERRED" |
| The lost prompt blocks | The pasted phase 1 message lacks "HARD RULES", "PER-STEP LOOP" and "Robin Zhang", all present in [`kimi/PROMPT.md`](../kimi/PROMPT.md) |
| The orphaned swarm | `ultramath_ended` for swarm `smxnz9qs4` at 16 Dec 03:36:49 UTC |
| The wrong mission | Kimi, 15 Dec: mission ce25d912 "is not your mission", creator `pitimespi` |

This review also corrected two documents: the phase 3 grades (13/15/17, stated in chat at 07:18
UTC on 15 December) had been recorded as "not reported" in the README and
[docs/10](10-plan-and-status.md).

# 7. What the next project gets

The [playbook](../playbook/README.md) holds a [master prompt](../playbook/MASTER-PROMPT.md) that
runs phases P0 to P7 in one go with fixed grades, gates and an end-of-phase report; a generic
[skill](../playbook/SKILL-lean-to-readable-proof.md) with the entry format and eight-part
standard; and a [style template](../playbook/STYLE-TEMPLATE.md). Its pre-flight checklist and
supervisor checks cover the human side. Expected savings (ANALYSIS, not measured): the corrective
messages and redone phases listed in Section 4, and the compute spent off target.
