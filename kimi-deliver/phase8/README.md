# Phase 8: covolume bounds and critical-line statements

## Documents

paper.pdf (8 pages), derivations.pdf (48 pages), provenance.pdf (8 pages), referees.pdf (2 pages). Each PDF is independently self-contained. The main paper is an analytical-number-theory exposition; `derivations.pdf` is a coherent supplement of local calculations and named mathematical inputs; `provenance.pdf` records verification and limitations; `referees.pdf` is the two-page note for expert referees.

The account is due to Levent Alpöge, with Claude. The package does not claim an independent expert referee's approval of the historical manuscript or a complete ordinary-mathematical reconstruction of all analytic and automorphic arguments. Those arguments are identified at their formal interfaces.

## What is verified

The complete compact Lean replay described in `provenance.pdf` is an existing successful certification of the exact pinned development, not a claim that this document-kit reran that full replay. Its commit is `72fead102f663d5c7a407964a13dc0cf9d977207`. Compact and companion axioms are checked separately. Twelve module-independent companions were recompiled under Lean 4.35.0 with the pinned Mathlib environment, yielding 92 axiom reports with no unexpected axiom and no `sorryAx`.

All four documents were generated and checked in this project. The validator measures fatal errors, reference and citation resolution, duplicate destinations, missing glyphs, rerun warnings, embedded Latin Modern fonts, abstract lengths and overfull boxes. ChkTeX has both unfiltered logs and a documented, scoped lint review. Exact declaration-name and source-line correspondence was checked at the pinned revision for all 45 entries.

## Rebuilding

From the directory into which this archive is unpacked:

```sh
bash work/phase8/build.sh
```

Requirements: Python 3, LuaLaTeX with the installed TeX Live packages, `pdfinfo`, `pdffonts`, `pdftotext`, and the specified Lean 4.35 toolchain with the pinned Mathlib build. A complete compact Lake environment is not included again in this ZIP; `work/phase8/verify_companions.py` can use one supplied through `GRH_CERTIFICATION_PROJECT`. The compact source subset included here is for the 45 declaration-location checks, not a substitute for the complete project or its cached Mathlib.

The Lean environment used by this project's verification is the successful compact checkout outside the archive. The toolchain remains in its previous isolated toolchain location and is not installed by the package. ChkTeX is included as the tested executable for this VM with its resource file and version report. On another platform, rebuild ChkTeX locally from its upstream sources and set `CHKTEX` to that executable.

`SOURCE_DATE_EPOCH` is fixed to the stated document date, and per-document trailer identifiers make PDF metadata independent of the extraction directory. The packaging script rebuilds from a clean extraction, compares the four resulting PDFs byte-for-byte with the delivered ones, and reruns the companion checks. Its report is `work/phase8/archive-validation.json` in the original workspace. `SHA256SUMS` covers every ZIP member; the ZIP's sidecar digest covers the archive itself.

## Limitations

The local grade record remains 24 EXPLAINED and 21 CHECKED, with no promotions. These are self-review exposition grades, not proof status or independent referee assessment. Exact comparisons with Montgomery and Vaughan Corollary 11.19 and Lemma 15.1 remain UNVERIFIED and are not replaced by bibliographic metadata. The successful formal build does not turn numerical illustrations into proofs of the underlying mathematical inputs or establish a new standalone elementary proof of RH or GRH.

The original certification, section-audit packages and other historical products are retained at their previous locations. Only delivery files and sources for this Phase 8 edition were written by this rewrite. No Prove2Me credentials, submissions or API writes were used.
