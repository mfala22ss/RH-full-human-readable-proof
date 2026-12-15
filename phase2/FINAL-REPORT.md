# Final report: Phase 2

**Outcome:** Phase 2 W1 through W5 and artifact regeneration are complete. The readable proof remains **incomplete**: 28 CHECKED and 17 INFERRED entries. All output is AI-drafted, Lean-linked, not refereed.

## W1: proof prose

All 23 initially INFERRED entries received three reading passes and a call map. Six entries were upgraded to CHECKED: `spine-polar`, `ch2-seesaw`, `ch2-jet-exponent`, `spine-window`, `ch2-sieve`, and `spine-A`. The other 17 retain exact source-level blockers in `GAPS.md`; none was promoted for a short final tactic alone.

## W2: local draft verification, no publication

Three missing sublemmas were found inside the accepted Lean 4.33.1 source of `eventually_primeError_le_rpow`, even though they have no exact-name platform node. All three local drafts and all seven required definition preambles passed separate `lake env lean` checks. The logs have no error or warning, and every target's axiom report is exactly `propext`, `Classical.choice`, `Quot.sound`.

- `drafts/Data.remainder_eq.lean`
- `drafts/re_logDerivMean_one.lean`
- `drafts/primeError_eq_sum.lean`
- `drafts/manifest.json` and `drafts/logs/`

No submission or new Prove2Me theorem, proof, or milestone was made. The checks apply to the accepted Lean 4.33.1 port, not to compact Lean 4.35.0.

## W3: all graph edges classified

The original counts remain unchanged: 59 expository Uses edges, 19 selected accepted-source routes, and 34 routes through some accepted decomposition. `blueprint/edge-kinds.json` gives kind and source for every edge:

- 19 `platform-import`;
- 15 `platform-decomposition`;
- 9 `transitive`, with named source paths;
- 2 `module-internal`;
- 14 `expository-only`, dashed and labeled explanatory, not a Lean dependency.

The induced platform graph remains separate at 45 nodes and 27 direct edges. The source graph and interactive native graph each contain all 59 classified edges. No artificial graph identity is claimed.

## W4: theorem/page comparisons

`paper/citation-audit.json` now records primary URLs, editions, theorem/page locations, source statements, and hypothesis or normalization differences.

- `could-not-access`: Davenport, Montgomery--Vaughan, Gross.
- `differs`: Shapira, Jutila, Landau, Gan--Qiu--Takeda, Bost, Gaudron.

The upstream self-audit is separately labeled with its reported counts of 57 compared places confirmed, 30 second-hand confirmations, 102 works found without a place, and 7 not compared. No DOI-only metadata is presented as proof that a cited theorem matches a Lean declaration.

## W5: definitions and reviewer questions

`work/phase2/w5/definition-review.md` documents the systematic review; `REVIEW-PACKET.md` has ten focused yes/no reviewer pages.

The key findings are:

- `one_square` permits its sequential scalar to vanish. The partner identity then carries no nonzero-route comparison, although the equivariance fields remain. Later volume and determinant nonvanishing are independent and do not prove that scalar nonzero.
- Admissible-data nonvacuity is limited to the large-x and epsilon regime of `exists_data`.
- `rowDim > 0` follows from `Data.finrank_rows_ne_zero`.
- Choice-based objects need specification lemmas. `Isotypic.galRep` cannot be called a Galois representation without an `Attached` witness.
- `finsum` returning zero on infinite support does not prove intended support finiteness; particular finite-coset witnesses must be cited.

## Regenerated artifacts and checks

- `paper/rh-grh-readable-proof.pdf`: 30 pages; overview starts on page 2 and the spine on page 7.
- `blueprint/blueprint.pdf`: 17 pages, copied from the correct final `blueprint/print/print.pdf` output.
- `blueprint/dependency-graph.{dot,pdf,svg}` and `blueprint/platform-dependency.{dot,pdf,svg}`.
- `blueprint/web/dep_graph_document.html` and `blueprint/web/sect0001.html`: all 45 nodes, all 59 edges, and all 208 internal HTML links checked.
- `drafts/`, `REVIEW-PACKET.md`, `GAPS.md`, `LEDGER.md`, `VALIDATION.md`, `VALIDATION.json`, `SHA256SUMS`.

The Phase 1 generator was not run. A separate renderer reads `blueprint/entries.json`, and a post-processing step preserves every classified native edge.

`VALIDATION.json` is PASS for artifact checks, not for proof completeness. The native plasTeX log contains 17 unresolved-label warnings; the generated links and graph edges were checked independently and the warnings remain documented. A later read-only milestone refresh returned 401 because the API key was rejected or expired. Saved Phase 1 records were checked instead. No write was attempted.

## Remaining work

The 17 INFERRED proofs remain the essential mathematical exposition gap. Three background works lack full theorem-level verification here, and the other required references have explicit hypothesis or normalization differences. Three compact sublemmas still lack separate platform nodes. MIT's full-build verification remains external evidence; no full compact replay was performed locally.

These limitations are preserved in `GAPS.md`. This work does not claim a complete readable proof, a new proof of RH or GRH, a full compact build, or independent referee approval.
