# Phase 8: Claude Code's check of Kimi's delivery

Checked 17 December 2026. The archive `phase8.zip` (sha256
`3730f177bb09e69080709de41f63927b46c371dd5d23e786ac6636d73abf876c`, 136 members) came from Kimi K3.1 Pro
on Open Math. This folder holds its `deliver/phase8/` files, with `work/phase8/` under `work/`. The
section companions are not copied again: they are byte-identical to
[`../section-audits/`](../section-audits/). The scratch copy of the Lean source is left out: its 31
files are byte-identical to commit `72fead1`.

## What was delivered

| File | Pages | What it is |
|---|---:|---|
| [`paper.pdf`](paper.pdf) | 8 | Summary paper: definitions, the algebra and inequalities that join the deep theorems |
| [`derivations.pdf`](derivations.pdf) | 48 | The 45 phase 7 steps, relabelled as lemmas |
| [`provenance.pdf`](provenance.pdf) | 8 | Verification report: declarations, axioms, changelog, MSC |
| [`referees.pdf`](referees.pdf) | 2 | Note for referees |

## Checks run by Claude Code

| Check | Result |
|---|---|
| Archive integrity | 135 of 135 SHA256 entries match in the archive; 88 of 88 match in this copy |
| Lean source in the archive | 31 of 31 files byte-identical to `72fead1` |
| Section companions | unchanged, so the earlier Lean 4.35 recompile still covers them |
| Lean citations | 45 of 45 declarations found at the stated file and line |
| Fonts | Latin Modern Roman, Latin Modern Math and LM Mono only, all embedded |
| Abstract lengths (limits 150 and 100 words) | 126, 64, 45 and 48 words |
| Full zeta statement (step 6.7) | fixed: no strip hypothesis, in the paper, the derivations and the note |
| Prime-error exponent | $x^{8\varepsilon+1/2-1}$, matching `Main.lean:149-150` |
| "Not replayed" and "24 GB" claims | removed; they appear only in the changelog that explains the correction |
| Grades | 24 EXPLAINED, 21 CHECKED, 0 INFERRED, unchanged and labelled self-review |
| Hidden or white text, injected instructions | none found |

## Shortfalls against the phase 8 brief

These are Claude Code's reading (ANALYSIS).

1. **The paper sets out only the glue.** Theorems A, B and C appear on page 5 as three numbered items
   with no proofs. Proposition 4.1 has neither a proof nor a citation. The half-plane Theorem 7.1 gets
   one paragraph. Meanwhile elementary facts get lemma status (for example Lemma 3.3, a numerical
   instance of the product formula).
2. **The derivations keep Lean walkthroughs** ("At lines 61-62, apply ..."), Lean names inside the
   mathematics (`Data.thick`, `D.x`), first-person sentences, and a heading that cites a Lean file
   and line range.
3. **Private labels survive in the paper**, such as `HeightLe(c, y)`, "fit families", "tops" and
   "crude bound", although the brief asked to rename them and record each Lean name once.
4. **The referee note's five questions are about bookkeeping.** None asks whether Theorems A, B and C
   are true. Claude Code supplied those questions in
   [docs/22](../../docs/22-questions-for-referees.md).
5. **Neither Zhou et al. nor Liu is cited**, although both are written proofs of the deep middle
   ([docs/21](../../docs/21-written-proofs-compared.md)).
6. **MSC code 11G15** (complex multiplication) is a weak fit; the other four codes fit.

## Verdict

Technically clean and honest about its grades. It is an archive of where the translation stands, not
yet the refereeable exposition the brief asked for. The author line on all four PDFs is the user's
name, kept at the user's request.
