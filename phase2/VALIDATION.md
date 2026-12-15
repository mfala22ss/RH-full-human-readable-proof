# Validation

**PASS** — artifact checks only. The readable-proof verdict remains **incomplete**.

This does not replay compact Lean 4.35.0. The three W2 drafts were checked in the Lean 4.33.1 port only.

A later read-only milestone refresh failed with a 401 API-key response. Saved Phase 1 milestone records were checked instead. No write was attempted or made.

The native build reports 17 unresolved-label warnings. All 208 internal HTML links and all 59 classified native graph edges were checked independently.

- PASS — entry_count: 45 entries
- PASS — prose_statuses: {'CHECKED': 28, 'INFERRED': 17}
- PASS — entry_required_fields: all required fields present
- PASS — lean_file_line_links: all 45 declaration locations match the pinned source
- PASS — proved_nodes_saved_record: 45 saved selected proof records report an accepted proof
- PASS — milestone_saved_record: 24 additions complete in the saved Phase 1 record; no new Phase 2 write
- PASS — tex_entry_counts: 45 theorem blocks in article and blueprint
- PASS — blueprint_macros: every entry has consecutive label, Lean and Uses macros
- PASS — control_characters: {'paper/rh-grh-readable-proof.tex': [], 'blueprint/content.tex': [], 'blueprint/src/content.tex': []}
- PASS — overview_pages: overview starts page 2 and spine starts page 7
- PASS — pdf_outputs: article 30 pages; blueprint 17 pages
- PASS — clean_linking_paper/build-45/rh-grh-readable-proof.log: no unresolved links/citations or missing characters
- PASS — clean_linking_blueprint/print/print.log: no unresolved links/citations or missing characters
- PASS — uses_dag: 45 nodes / 59 edges, acyclic
- PASS — uses_totals: 59 edges: 19 selected and 34 any-route counts retained
- PASS — edge_kind_counts: {'platform-decomposition': 15, 'expository-only': 14, 'platform-import': 19, 'transitive': 9, 'module-internal': 2}
- PASS — edge_sources: all 59 edges carry kind and source
- PASS — unmatched_classification: all 25 originally unmatched edges classified
- PASS — graph_files: source 45/59 and induced platform 45/27
- PASS — web_graph_nodes: all 45 labels present in native graph
- PASS — web_all_classified_edges: 0 edge strings; missing []
- PASS — web_explanatory_labels: 14 explanatory-only labels
- PASS — web_internal_links: 208 internal links resolve
- PASS — plastex_warnings_recorded: 17 unresolved-label warnings retained; generated links independently checked
- PASS — w2_no_publication: draft-only status and no full build
- PASS — w2_hash_Data.remainder_eq: draft source matches manifest
- PASS — w2_compile_Data.remainder_eq: single-file lake env lean check passed with no diagnostics
- PASS — w2_axioms_Data.remainder_eq: only the three standard foundational axioms
- PASS — w2_no_placeholders_Data.remainder_eq: no sorry, admit or axiom token in draft
- PASS — w2_hash_re_logDerivMean_one: draft source matches manifest
- PASS — w2_compile_re_logDerivMean_one: single-file lake env lean check passed with no diagnostics
- PASS — w2_axioms_re_logDerivMean_one: only the three standard foundational axioms
- PASS — w2_no_placeholders_re_logDerivMean_one: no sorry, admit or axiom token in draft
- PASS — w2_hash_primeError_eq_sum: draft source matches manifest
- PASS — w2_compile_primeError_eq_sum: single-file lake env lean check passed with no diagnostics
- PASS — w2_axioms_primeError_eq_sum: only the three standard foundational axioms
- PASS — w2_no_placeholders_primeError_eq_sum: no sorry, admit or axiom token in draft
- PASS — w2_preamble-GRHLeanT000: compiled definition preamble
- PASS — w2_preamble-GRHLeanT006: compiled definition preamble
- PASS — w2_preamble-GRHLeanT007: compiled definition preamble
- PASS — w2_preamble-GRHLeanT003: compiled definition preamble
- PASS — w2_preamble-GRHLeanT004: compiled definition preamble
- PASS — w2_preamble-GRHLeanT001: compiled definition preamble
- PASS — w2_preamble-GRHLeanT005: compiled definition preamble
- PASS — w2_exact_compact_nonreplay: compact environment explicitly not replayed
- PASS — w4_could_not_access: three could-not-access records
- PASS — w4_eight_comparison_records: all eight W4 comparisons have a final allowed status
- PASS — w4_no_empty_comparison: all accessible comparisons record source and statement location
- PASS — w5_review_pages: 10 one-page yes/no reviewer questions
- PASS — w5_kappa_answer: sequential scalar remains unproved nonzero
- PASS — gaps_preserve_17: GAPS has the current 17 exact blockers: ['ch1-quad-twist', 'ch2-energy', 'ch2-root', 'ch3-exchange', 'ch3-lift-ratio', 'ch3-low-jumps', 'ch3-one-square', 'ch3-ribet', 'ch3-sparse-cups', 'ch3-twist', 'spine-B', 'spine-crude-rows', 'spine-data', 'spine-fit', 'spine-landau', 'spine-one-sided', 'spine-volume']
- PASS — gaps_w2_w5: W2 through W5 limitations retained
- PASS — required_files: ['LEDGER.md', 'GAPS.md', 'REVIEW-PACKET.md', 'drafts/manifest.json', 'blueprint/content.tex', 'blueprint/entries.json', 'blueprint/edge-kinds.json', 'blueprint/dependency-graph.pdf', 'blueprint/platform-dependency.pdf', 'blueprint/milestones-added.json', 'blueprint/blueprint.pdf', 'paper/rh-grh-readable-proof.tex', 'paper/rh-grh-readable-proof.pdf', 'paper/citation-audit.json']
