# Phase 4: resolve the remaining exposition blockers

Recovered from the saved Phase 1–3 artifacts on 2026-12-15. The literal earlier chat transcript is not stored in the project; the recovery source is the pinned Lean development and the saved reports, entries, call maps, accepted-proof snapshots, and generated outputs.

## Recovered state

- Compact source: `.scratch/grh-lean/grh-compact`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`.
- Latest article: `paper/rh-grh-readable-proof.pdf`, 52 pages.
- Latest blueprint: `blueprint/blueprint.pdf` and `blueprint/web/`.
- 45 entries: 28 source-checked/explained and 17 still `INFERRED`.
- Phase 3 added all eight explanation components, toy examples, failure analysis, and provenance; it did not eliminate the 17 mathematical exposition gaps.
- No compact Lean 4.35.0 replay has been performed locally. Prove2Me status and exposition status are separate.

## Phase 4 scope

Work on the exact blockers in `GAPS.md`, using `work/phase2/*-call-map.md`, `work/phase3/entries-with-explanation-status.json`, the pinned source, and the saved accepted sources. A status may be promoted only after a complete, source-mapped, human-checkable derivation replaces the relevant summary. Naming an input theorem or a terminal Lean tactic is not enough.

The first independent targets are `spine-data`, `ch1-quad-twist`, `ch2-root`, `ch3-exchange`, `ch3-ribet`, `spine-landau`, `ch3-one-square`, and `ch2-energy`; other unresolved entries may be selected if these are claimed.

All Phase 4 analysis is local. Do not modify shared artifacts from swarm members, submit proofs, create platform nodes, or change milestones. Member reports remain proposals until the coordinator checks them. Preserve every existing caveat, including the possibly zero `one_square` scalar and the incomplete literature comparisons.
