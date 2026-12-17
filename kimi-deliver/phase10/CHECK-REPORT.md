# Phase 10: Claude Code's check of Kimi's delivery

Checked 18 December 2026. The archive `phase10.zip` (sha256
`cb9c9def190221dcb5b77b04a1ec70ee42088dce46ec344b2ccf4d4cd74d901c`, 28 files) came from Kimi K3.1 Pro
on Open Math. Every file in this folder except this report is as delivered.

## What was delivered

[`paper.pdf`](paper.pdf) (9 pages): an account in ordinary mathematics of Theorem C, the covolume
lower bound `Data.integral_forms_long`. It writes out the height algebra, the determinant
nonvanishing and the final cancellation. It is **conditional**: seven inputs, OD-1 to OD-7, are
quoted from the Lean source and not derived. It does not cover Theorems A and B or the analytic
part, and it does not claim an independent proof of RH or GRH.

## Checks run by Claude Code

| Check | Result |
|---|---|
| Archive integrity | 27 of 27 SHA256 entries match |
| Lean source hashes in `reports/SHA256SUMS` | 11 of 11 match commit `72fead1` (the Lean files themselves are not in the archive) |
| Line citations (paper, claims, issues, report) | 47 of 48 distinct ranges fall inside the cited file; 1 slip, below |
| Companion theorems | 7 of 7 compile under Lean 4.35.0 with only `propext`, `Classical.choice`, `Quot.sound`, using reduced imports (see below) |
| `HeightLe.nonneg` | built from source locally; same three axioms |
| Model checks | 25 of 25 pass with SymPy 1.14.0; output identical to `checks/models.log` |
| Final argument (Propositions 5.5, 6.1, Theorem 6.2) | statements and constants agree with `LongForms.lean:13-71` |
| Exponent $-d$ in equation (1) | rederived from the determinant identity; agrees |
| Hidden text, scripts, secrets, personal paths | scripts and text files searched, PDF pages viewed; nothing found |

**Reduced imports.** The delivered companions import `New.Endgame.LongForms`, which needs several
hundred modules not built on this machine. The seven statements and proofs were compiled unchanged
against `New.Heights.Heights` and Mathlib, with `compressedGramOp` and its two lemmas copied from
`LiftVolumeHeight.lean:18-37`.

**Not rerun.** The axiom reports for the other six source declarations, including
`Data.integral_forms_long` itself, are Kimi's. The LaTeX build was not repeated.

## Slips found (left as delivered)

1. Definition 5.3 cites `FitTwists.lean:256 to 269`, but that file has 263 lines. The structure
   `Data.IsFitFamily` is at 256 to 263.
2. Definition 2.1 says the codomain is "the algebraic closure $\mathbb{Q}_\ell$". The bar is missing:
   it should be $\overline{\mathbb{Q}_\ell}$, as in the sentence before.
3. Remark 1.2 ends with a stray closing quotation mark, and line ranges print without spaces
   ("47to60").
4. `REPORT.md` and `checks/entry-models.json` contain control characters where LaTeX commands were
   damaged (`\times`, `\beta`, `\alpha`).
5. `README.md` describes `logs/` and `repro/` folders that are not in the archive. The scripts use
   paths from Kimi's workspace (`reproductions/covolume-height-paper/`), so they do not run from this
   folder as they stand.
6. The companions keep the namespace `Phase09`. No phase 9 delivery is in this repository.

## What it adds

ANALYSIS (Claude Code's reading). Phase 8 only stated Theorem C. This paper shows how it follows
from two height bounds and the product formula, and names exactly what remains. The hard content sits
in the seven open dependencies, above all fit-family existence (OD-2) and the chain factorization
(OD-1). Several model checks compare a value with itself, so they guard against slips in signs and
exponents and are not evidence for the theorem. The grades stay at 24 EXPLAINED, 21 CHECKED,
0 INFERRED, as Kimi's report also says. No human referee has read it.
