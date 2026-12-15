# Rubinstein v2 hypothesis list: obtained, not audited

## Status

Michael Rubinstein's zeta-paper **v2**, revised 9 December 2026, describes a reduction of its main inequality (M) to thirteen numbered hypotheses. The intended v2 PDF and TeX URLs returned 404 in the prior source-acquisition pass. On 15 December 2026, all four official v2 and outline v1.5.15 PDF/TeX URLs returned HTTP 200 and were downloaded from the official site.

The front matter of the PDF confirms “Version 2. Working draft, 22 November 2026; revised 9 December 2026” and explicitly describes thirteen numbered hypotheses. It also says that (M) itself is not proved there and that none of the hypotheses is proved outright in that document.

Accordingly:

- the source has now been **obtained**;
- the thirteen hypothesis statements have **not been audited here**;
- no list of thirteen is guessed from the older paper, from Adriazola's different landmines, or from another repository;
- no closure, partial closure or numerical audit-of-thirteen count is claimed;
- the deduplicated result is **0 of 13 audited, 13 obtained but not audited**, not 0 of 13 closed.

The obtained **v1** is a different version with a different status record. It gives partial derivations under named source inputs and does not prove (M). Its Section I.10 summary table is recorded in `SOURCES.md`. The comparison of the shortened outline remains pinned to **v1.5.14**. Version 1.5.15 was also obtained, but its changes have not been audited here.

Downloaded files and SHA-256 hashes:

- `rh-outline-v1.5.15.pdf`: `c08021f3f1b783434a44d60baae8232a83a571992ac28e9ea47b2723479fd7d6`;
- `rh-outline-v1.5.15.tex`: `64780fd263260f43a7f3851a418a41985d5b90277fed4cc0673f1ef4d9338ee9`;
- `zeta-paper_v2.pdf`: `a981fbf29146d8a936fd7065bd60118c07d324fc18ba2475b11bbb8207a6136a`;
- `zeta-paper_v2.tex`: `d59bd74e378c3c45b5ec5fa9425bf1a69c9e8dae7ee90a23a199c5b051570c34`.

## Required completion now that the source is available

For each v2 hypothesis, record its exact section and full quantifiers, identify whether the text proves it, outlines it or takes it from Lean, match the definitions at the level of kernels, lattices, twists and normalizations, and then cite exact compact lines that imply it. If those ingredients differ, retain an open match instead of choosing compact's theorem automatically. A Lean proof of a similarly named theorem is not enough.

No new proof attempt is claimed from downloading these files. Source availability is a bibliographic correction, not a mathematical verification. `source-downloads.json` retains the earlier failed-acquisition record; `SOURCES.md` records the later successful downloads separately.
