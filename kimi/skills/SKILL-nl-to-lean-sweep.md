---
name: nl-to-lean-sweep
description: Turn natural-language papers that have no Lean formalisation into Prove2Me missions, in bounded batches, starting immediately.
---

# NL -> Lean sweep

"All math branches, all papers" is unbounded and cannot be finished. Treat it as a QUEUE that you work through in batches. Never treat it as a single task to plan in full before starting.

## Step 0 (first message, no questions): build the queue
Create `QUEUE.md` with one table per branch. Use the arXiv top-level math categories as the branch list (math.AC ... math.ST, 32 categories). For each branch, add at most 5 candidate papers that meet ALL of these:
- definitions already in Mathlib (check with a Mathlib search; if not, skip the paper);
- main result is at most about 2 pages of proof;
- no Prove2Me mission or theorem already covers it (search by title words AND by statement words);
- open-access PDF available.
Columns: branch | paper (DOI/arXiv) | main result | Mathlib defs present? | P2M duplicate? | status.

## Then: batches of 3 papers
For each paper, run the `proof-campaign` skill with LEDGER = the paper's numbered results. A batch ends with the final report. Then take the next 3 papers from the queue without asking.

## Rotation
Take papers from different branches in turn. Don't take two papers in a row from the same branch.

## Never
- re-ask the user for the branch list or for permission to start;
- publish a statement without the duplicate check;
- count unrelated theorems toward progress. The unit of progress is a paper's results, formalised faithfully.
