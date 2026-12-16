# Playbook: a readable proof from a verified Lean proof

A reusable kit for any theorem that has a machine-verified Lean proof but no natural-language
proof a mathematician can referee. It packages what worked in the RH and Dirichlet GRH project
(14 to 16 December 2026) so the next project runs from **one prompt** instead of seven phase
prompts and about thirty corrections. The evidence for every rule is in
[docs/13](../docs/13-method-and-lessons.md).

| File | Use |
|---|---|
| [`MASTER-PROMPT.md`](MASTER-PROMPT.md) | The one prompt: role, inputs, read gate, write scope, budget, grade definitions, hard rules, phases P0 to P7, end-of-phase report, stop rule |
| [`SKILL-lean-to-readable-proof.md`](SKILL-lean-to-readable-proof.md) | Attach to the agent: the entry format, the eight-part explanation standard, deliverable layout |
| [`STYLE-TEMPLATE.md`](STYLE-TEMPLATE.md) | Fill in per project as `STYLE.md`: journal register, claim status, fixed notation, defined terms, step names |

## The method in twelve steps

The agent runs steps 1 to 9 under the master prompt; the supervisor runs 10; humans run 11 and 12.

| Step | Who | What | Output |
|---|---|---|---|
| 1. Pin | supervisor | Fix the commit, Lean version and Mathlib revision | the TARGET block |
| 2. Define done | supervisor | Grades INFERRED, CHECKED, EXPLAINED and the eight-part standard | fixed in the prompt |
| 3. Map | agent, P0 to P1 | Steps an expert recognises, with dependencies and locations | `entries.json`, `GRAPH.md` |
| 4. Derive | agent, P2 | Each step read against the Lean; faithfulness both ways; citation audit | all entries CHECKED |
| 5. Explain | agent, P3 | Eight parts per step; examples computed; companion Lean | entries EXPLAINED |
| 6. Review adversarially | agent, P4 | A separate reviewer tries to demote; outside expositions compared | `GRADE-REAUDIT.md` |
| 7. Repair and close | agent, P5 | Fix demotions; close INFERRED; record blockers | `GAPS.md` |
| 8. Assemble | agent, P6 | Paper, evidence, referee packet, TL;DR, all generated from `entries.json` | `deliver/phase6/` |
| 9. Review by section | agent, P7 | Correctness of each section given named premises | `deliver/section-audits/` |
| 10. Verify independently | supervisor | The checks below, on every delivery | a dated record, e.g. [`data/section-audits-recheck-2026-12-16.md`](../data/section-audits-recheck-2026-12-16.md) |
| 11. Status from primary sources | supervisor | What the formal verification does and does not establish, with citations | a verification document |
| 12. Human review | a referee | The only step that makes the exposition trusted | not automatable |

## Pre-flight checklist

Done by the person launching the run, before pasting the prompt. Each item removed at least one
round trip in the RH project.

1. **Fill every `{{...}}`** in the master prompt, including the full 40-character commit hash.
2. **Attach every file the prompt names, in the chat**, and keep the read gate. The agent cannot
   open files that are only mentioned, and a pasted prompt can lose blocks: compare the word
   count of what you pasted with the file.
3. **Fill in `STYLE.md`** from the template, with locations read at the pinned commit.
4. **Pin outside expositions** to exact versions, with working links or attached copies.
5. **Set the write scope** to objects you own, by id. Platform credentials go through the
   platform's private file flow, never into chat; revoke any key that has appeared in chat.
6. **Set the compute budget** and the page budget.
7. **Use a new chat** per run; long chats hit the size limit and lose context.

## Supervisor checks on every delivery

Run these yourself; do not accept the agent's own validation as the check. Scripts are in this
repository's [`scripts/`](../scripts/check_entries.py).

1. `shasum -a 256 -c SHA256SUMS` on the delivered folder. A zip that holds fewer files than its
   own manifest lists is incomplete: download the full folder.
2. Scan every delivered text file for hidden Unicode and instruction-like text before acting on it.
3. [`check_entries.py`](../scripts/check_entries.py): every `loc` names its declaration; every
   cited name exists.
4. Read a sample of entries line by line against the source, always including the final theorem.
5. Recompile every companion Lean file under the **pinned** toolchain, not the agent's, and record
   `#print axioms`.
6. Check each counted claim (grades, pages, findings) against the files, not the chat.
7. Validate every identifier the agent reports (ids, hashes, DOIs) by fetching it.

## What this kit cannot do

It does not make the result refereed, and it cannot judge whether an explanation is deep enough
for the field. A clean run means the exposition is consistent with the Lean and internally
checked; whether it explains the mathematics is decided in step 12.
