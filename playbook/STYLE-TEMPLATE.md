# STYLE.md template: house style for a readable proof

Copy this file to the project as `STYLE.md`, fill in every `{{...}}`, and attach it to the master
prompt. A filled-in example is [kimi/STYLE.md](../kimi/STYLE.md) (RH and Dirichlet GRH). Sections 3
to 5 must be filled from the source, with every location read at the pinned commit; never from
names or memory.

Base standard: *AMS Style Guide: Journals* (Letourneau and Sharp, American Mathematical Society,
2017; [ams.org/arc/styleguide](https://www.ams.org/arc/styleguide/index.html)). Where this file
and that guide differ, this file governs.

## 1. Register

1. Write as for a refereed journal in {{FIELD}}. The reader is a research mathematician who does
   not read Lean.
2. Use `theorem`, `proposition`, `lemma`, `corollary` and `proof` environments, `definition` for
   definitions and `remark` for commentary, numbered by section. Do not use "Claim", "Fact" or
   "Observation" as environments.
3. No metaphors in statements, titles or step names.
4. No informal abbreviations (WLOG, iff, s.t., w.r.t., RHS, LHS); write them out.
5. No em dashes or en dashes.
6. "We" in proofs. Heuristic explanation goes in a `remark` headed "Heuristic", never in a proof.

## 2. Status of every claim

| Form | How it appears |
|---|---|
| Proved here | A complete `proof` environment, relative to earlier numbered results. |
| Cited | Author, title, year and the exact numbered statement. Until the numbered statement has been read in the source, use *Open dependency* instead. |
| Verified in Lean | Declaration, `file:line` at commit `{{SHORT HASH}}`, the Lean statement in mathematical notation, and a "Faithfulness" remark comparing it with the prose in both directions. |
| Open dependency | An `opendep` environment, numbered like a lemma, stating exactly what is used and where. |

A companion Lean file proves only what it states. A companion theorem whose hypotheses abstract a
source fact does not establish that fact.

## 3. Notation fixed by the source

| Symbol | Meaning | Source (`file:line`) |
|---|---|---|
| {{symbol}} | {{meaning}} | {{location}} |

## 4. Defined terms

Each term from the Lean development may be used in prose only after a `definition` environment
that states it and cites its Lean definition.

| Term | Lean definition | Location |
|---|---|---|
| {{term}} | {{declaration}} | {{file:line}} |

## 5. Step names

| Label | Name to use (literal) | Lean declaration | Declared at |
|---|---|---|---|
| {{label}} | {{name}} | {{declaration}} | {{file:line}} |

Check the final theorem's name against its Lean statement word by word; add no hypothesis the
Lean lacks.

## 6. Replace these phrases

| Do not write | Write instead |
|---|---|
| "sound", "passes", "holds up" (of a section) | "is correct, conditional on Open dependencies n.1 to n.k" |
| "honest", "genuine", "crucially", "it is worth noting", "interestingly", "beautiful" | Delete; state the fact |
| figurative "pays", "costs", "budget" | The inequality itself |
| project jargon ("spine", "gate", "toy", "landmine") | "main line of the proof", "check", "model case", "point requiring care" |
| "the Lean shows", "Lean proves" | "is verified in Lean (declaration, file:line)" |
| "clearly", "obviously", "trivially" | A one-line reason, or nothing |
| grade words inside mathematics | Keep grades in status tables only |

## 7. Check before delivery

1. Every numbered result has a proof, a numbered citation, a Lean location, or is an `opendep`.
2. Every Lean location opens at the stated line at the pinned commit.
3. The extracted PDF text contains no phrase from Section 6 and no em or en dash.
4. Every term from Section 4 is defined before first use.
5. Companion Lean files compile under the pinned toolchain; `#print axioms` reports only
   `propext`, `Classical.choice` and `Quot.sound`.
6. The README lists every open dependency by number.
