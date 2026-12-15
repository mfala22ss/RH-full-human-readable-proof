---
name: proof-campaign
description: Advance a formalisation target one verified step at a time, keep a ledger, stop at a defined end point, and deliver Lean + LaTeX + PDF.
---

# Proof campaign: incremental, ledgered, with an end point

## Hard rules
1. **Never ask the user what is proven.** Read `LEDGER.md` (and `rh-grh-ledger.md` for RH/GRH). If a fact is missing, find it yourself (Prove2Me search, Mathlib, web), then write it into the ledger.
2. **Start working in your first message.** Your first action is a tool call (read the ledger, search), not a plan or a question.
3. **Only ask the user when an action is public and not pre-approved, or the goal itself is unclear.** Otherwise decide, write one line saying what you assumed, and carry on.
4. **Every target has an END POINT written before work starts.** If the target is already proved (check the ledger), say so in one line and pick the next open item from the ledger's "Genuinely open" list instead.
5. **A proof of "X implies Y" must use X.** Never close it by importing an already-proved Y or a node whose statement already gives Y; it compiles and is ACCEPTED but proves nothing new (submission 8dbd017d on `AlpoGe.everyCharacter_of_row`, 15 Dec 2026, ignored the Row0b hypothesis and imported GRH). Before submitting: no `Variable name ... is not explicitly referenced` warning on any hypothesis, no hypothesis renamed to `_H`/`_` to hide it, no import that proves the conclusion outright. If X cannot be used yet, log the step as open in the ledger and do not submit.

## The loop: one step per iteration
1. Read `LEDGER.md`. Pick the first item whose status is `todo`.
2. **Duplicate check before you write anything:** search Prove2Me (`GET /theorems?q=...`, both name and content words) and Mathlib. If it exists, record it as `exists: <name>` and move on. Never publish a near-copy.
3. Formalise the statement. Prove it. Compile with `lake env lean <file>`: zero errors, zero warnings, `#print axioms` shows only propext / Classical.choice / Quot.sound.
4. Submit (pre-approved checks only). Record the theorem id and submission id in the ledger.
5. Write the deliverables for this step (see below).
6. Update the ledger: item -> `done (id, date)`, then a "next" line. Go back to step 1.

## Stop when
- every ledger item is `done` or `exists`, OR
- the same item has failed 3 times (mark it `blocked: <reason>` and move on), OR
- the user says stop.
Then print the final report.

## Deliverables (per step, and as one bundle at the end)
| File | Content |
|---|---|
| `lean/<Name>.lean` | compiled source, theorem named `solution` for submissions |
| `paper/<name>.tex` | amsart article: theorem statement, proof in prose matching the Lean steps, references with DOIs, a Lean-correspondence table |
| `paper/<name>.pdf` | built with `latexmk -xelatex`; page numbers, real tables, no Markdown dump |
| `REVIEW.md` | a self-review written as a referee: is the statement faithful (match hypotheses and conclusions in both directions)? which steps are not covered by Lean? notation and vocabulary consistent with the field's standard texts? |

"Peer reviewed" means only that a human referee has reviewed it. Never put "peer reviewed" on your own output. Label it "self-reviewed, not refereed".

## Final report format (end of campaign)
```
TARGET: ...        END POINT: ...        REACHED: yes/no
DONE:    n items (ids)
EXISTED: n items (names)
BLOCKED: n items (reasons)
FILES:   lean/ paper/ REVIEW.md
NEXT:    the single best next target
```
