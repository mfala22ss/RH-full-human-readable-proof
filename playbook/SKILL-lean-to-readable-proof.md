---
name: lean-to-readable-proof
description: Use when an existing, machine-verified Lean proof has no natural-language version a mathematician can referee, and the task is to write one that is linked step by step to the Lean.
---

# Lean to readable proof: entry format and standards

Generalised from the RH and Dirichlet GRH project (December 2026). The method is the blueprint
format of large Lean projects (leanblueprint, as used in the Fermat's Last Theorem and PFR
projects): one entry per recognisable step, each linked to the declaration that verifies it.

## 1. The entry (one per step, stored in `entries.json`)

| Field | Content |
|---|---|
| `label` | short stable id, e.g. `ch2-sieve` |
| `title` | the statement in literal mathematical words; no metaphors |
| `lean` | fully qualified declaration name |
| `loc` | `file:line` at the pinned commit |
| `statement` | standard notation; every symbol defined or linked to its definition entry |
| `uses` | labels this step depends on, each with a kind: logical, definitional, explanatory |
| `proof` | prose; each step cites a `uses` label, a Lean step by file:line, or a numbered published result |
| `faithfulness` | do the prose and Lean statements agree in both directions? name any hypothesis one has and the other lacks, and any trivial or placeholder definition |
| `attribution` | whose idea or result this is (the proof's authors, a cited source, or new exposition) |
| `grade` | INFERRED, CHECKED or EXPLAINED (definitions in the master prompt) |
| `checks` | paths of code and companion Lean files that verify numbers and local algebra |

## 2. The eight-part explanation standard (required for EXPLAINED)

1. **The statement in plain words.** What it says, and roughly what size things are.
2. **The objects.** What each quantity is, with its Lean definition and location.
3. **Why this step is needed.** What comes before it, what comes after, and what fails without it.
4. **The idea, before any algebra.** The mechanism in a few sentences.
5. **The proof, every inequality justified.** Each line cites its reason.
6. **A worked example with numbers.** Model values computed by code, labelled as model values.
7. **What breaks without each hypothesis.** One line per hypothesis.
8. **What this explanation still leaves open.** Named inputs from other steps or the literature.

Part 5 alone is translation: the Lean read aloud in different symbols. Parts 1 to 4 and 7 are
what a referee needs to judge the step.

## 3. Rules that caught real errors

- **Prose versus code.** Read the definition, not the name. Names on a proof route can mislead.
- **Statement checks.** Compare each statement with the Lean in both directions. In the RH project
  the final step's prose added a critical-strip hypothesis that the Lean statement does not have.
- **Computed examples.** Every number is produced by code and the code is kept. Rechecks in the
  RH project caught e^16 printed for e^200 and a wrong decimal expansion of 2^71.
- **Separate review.** A reviewer that did not write an entry looks for reversed inequalities,
  missing hypotheses, dropped normalisations and the wrong object. In the RH project this found
  a reversed inequality and a missing hypothesis in text graded "fully expanded".
- **Outside comparison.** Compare with every existing exposition, pinned to an exact version.
- **Citations.** A textbook citation stays an open dependency until the numbered statement has
  been read; publication data alone is not a check.

## 4. Deliverable layout

```
deliver/phaseN/  README.md  SHA256SUMS  paper.pdf  derivations.pdf  REFEREE-PACKET.pdf
                 reports/ (GAPS.md, GRADE-REAUDIT.md, ATTRIBUTION.md, DEEP-INPUTS.md, entries.json)
                 checks/  (code, companion .lean files, their logs)
deliver/section-audits/NN-name/  sectionNN.pdf  sectionNN.lean  lean-check.log  VALIDATION.json  SHA256SUMS
```

## 5. Never

These are rules, each ESTABLISHED by a failure recorded in [docs/13](../docs/13-method-and-lessons.md).

- Present INFERRED as CHECKED, or a grade as a formal proof status.
- Call the result peer reviewed or refereed.
- Re-prove the theorem, or work on targets outside the one named.
- Write to a platform object you have not confirmed you may write to.
- Report an identifier you did not copy from tool output.
