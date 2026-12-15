import json
from pathlib import Path

previous = json.loads(Path('work/phase6/coverage.json').read_text())
current = {e['label']: e['explanation_status'] for e in json.loads(Path('work/phase7/entries.json').read_text())}
v2 = {
    'ch1-behrend': 'H0 partial: residue-set construction, but no H0 conjunction or paired densities.',
    'ch1-class-group': 'H0 partial: supplies the compact groupring construction, not the v2 data package.',
    'ch1-place-thick': 'H0 partial: thick place normalization only; no T,T2 density statement.',
    'ch1-height-row': 'H1,H4 partial: compact level-weight and Stirling bound; no word-level H1,H3,H4 package. H2 is open.',
    'ch1-moments': 'Not an H0-H12 match; analytic moment step used downstream of the data supply.',
    'ch1-quad-twist': 'H12 partial only through its role: no simultaneous data-prime-window supply.',
    'spine-polar': 'Not an H0-H12 match; downstream prime-error transform.',
    'ch2-seesaw': 'H6 role only; no glued-lattice integral inclusion or slope inequalities.',
    'ch2-root': 'Not an H0-H12 match; deep denominator input behind twists.',
    'ch2-jet-size': 'H1,H4 supporting Stirling normalization; H0 scale bookkeeping only.',
    'ch2-poisson': 'H6,H7 role only; no v2 slope or common loss bound.',
    'spine-crude': 'H9 is open: compact main-height crude bound is not v2 slope range. H7 supporting role only.',
    'ch3-exchange': 'No H0-H12 match; outline 14(a) is tooling, not closure.',
    'ch3-ribet': 'No H0-H12 match; denominator background behind H1,H8,H12.',
    'ch3-low-jumps': 'No H0-H12 match; Galois background behind denominator inputs.',
    'ch3-one-determinant': 'H5,H6,H8 role only: compact determinant bound is not the v2 lattice-slope statement.',
    'spine-product-formula': 'Supporting mechanism behind compact H6/H8 analogues, but not an H0-H12 match.',
    'spine-data': 'H0 and H12 PARTIAL: different data architecture and no H0-H11 window conjunction.',
    'ch2-jet-exponent': 'H2 OPEN and H6/H7 role only: jet lower bound is not the v2 level correction or slope formula.',
    'spine-window': 'No H0-H12 match; conditional polar-window lemma.',
    'spine-landau': 'No H0-H12 match; downstream analytic zero exclusion.',
    'ch2-short-span': 'H4,H5,H11 role only; no shared word-level bounds.',
    'ch2-sieve': 'No H0-H12 match; compact second-moment route supplies a different almost-spread estimate.',
    'ch3-one-square': 'No H0-H12 match; sequential scalar may be zero, unlike the nonzero Cj in outline equation 8.28.',
    'ch3-sparse-cups': 'No H0-H12 match; local cohomology estimate.',
    'ch3-height-nonneg': 'Supporting product-formula height step, not an H0-H12 match.',
    'spine-A': 'H0 supporting role only; no H0 parameter conjunction.',
    'ch2-energy': 'H8,H10 supporting role only, with no v2 slope statement or delta parameter identification.',
    'spine-volume': 'No H0-H12 match; new outline 14 tooling does not supply v2 slopes.',
    'spine-crude-rows': 'No H0-H12 match; determinant completion costs.',
    'ch3-twist': 'No H0-H12 match; outline 14(e) does not discharge compact local twist hypotheses.',
    'spine-B': 'H0 supporting role and H8 role only; no v2 mean-slope proof.',
    'ch3-volume-rows': 'No H0-H12 match; compact completed determinant heights are not v2 slope bounds.',
    'spine-fit': 'No H0-H12 match; outline 14(e)/(f) leaves local fit construction open.',
    'spine-family': 'No H0-H12 match; compact independent target family is not v2 word ranks.',
    'ch3-lift-ratio': 'No H0-H12 match; outline 14(d) does not replace compressed Gram calculations.',
    'spine-ratio-sq': 'No H0-H12 match; compact height product algebra is not v2 slope range.',
    'spine-C': 'No H0-H12 match; compact Gram lower bound differs from H8 mean-slope inequality.',
    'spine-star': 'H1 supporting role only; H8 is open despite the related main-term cancellation.',
    'spine-one-sided': 'H12 partial only through eventual supply; $t_0=10^6\\log x$ and $maT$ are compact normalizations, not H12.',
    'spine-grh': 'Final GRH route, not a termwise H12 proof.',
    'spine-grh-line': 'Final functional-equation route, not a termwise H12 proof.',
    'spine-rh-transfer': 'Final functional-equation route, not a termwise H12 proof.',
    'spine-rh-full': 'Final RH declaration, not a termwise H12 proof.',
    'spine-rh': 'Final zero specialization, not a termwise H12 proof.',
}
assert len(previous) == 45
assert set(v2) == {e['label'] for e in previous}
for row in previous:
    row['rubinstein_zeta_v2'] = v2[row['label']]
    row.pop('our_grade_phase5', None)
    row['phase6_grade'] = row.pop('current_grade')
    row['current_grade'] = current[row['label']]
    row['rubinstein_outline_v1_5_14_and_1_5_15'] = row.pop('rubinstein_outline_v1_5_14') + ' v1.5.15 changes only Theorem C tooling; no local closure inferred.'
rows = previous
Path('work/phase7/coverage.json').write_text(json.dumps(rows, indent=2, ensure_ascii=False) + '\n')
md = '''# Phase 7 coverage: exact external comparisons

## Current status

The Phase 6 ledger remains **11 EXPLAINED / 27 CHECKED / 7 INFERRED** until the separately recorded repairs are integrated. This file itself does not promote any entry.

The thirteen attached Rubinstein v2 hypotheses yield **0 CLOSED BY COMPACT / 5 PARTIAL / 8 OPEN**. Their full quantified statements and per-hypothesis matches are in `RUBINSTEIN-V2-13.md`. The five partial verdicts are H0, H1, H4, H7, and H12.

Every verdict is self-review. Compare declarations, definitions, quantifier order, common witnesses and normalizations before treating an external statement as closure. An entry not separately matched by v2 is not thereby declared absent from the whole paper.

Source versions:

- Attached zeta v2, working draft 22 November 2026, revised 9 December 2026; official URL `https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf`.
- Attached outline v1.5.15, 11 December 2026, directly compared with local v1.5.14 PDF and TeX. Its announcement limits changes to Step 14 and corresponding Section 8 paragraphs. See `reports/OUTLINE-V1.5.15.md`.
- Existing Banks v1 and Adriazola comparisons are carried forward without silently updating either source.
- Compact commit `72fead102f663d5c7a407964a13dc0cf9d977207`; full Lean 4.35.0 compact replay is not claimed.

| Entry | Current Phase 7 grade | Rubinstein v2 | Older outline plus v1.5.15 effect | Banks v1 | Adriazola JustRH |
|---|---|---|---|---|---|
'''
for r in rows:
    md += f"| `{r['label']}` | {r['current_grade']} | {r['rubinstein_zeta_v2']} | {r['rubinstein_outline_v1_5_14_and_1_5_15']} | {r['banks_v1']} | {r['adriazola_current_justrh']} |\n"
md += r'''
## Recurring no-match cautions

- `Data.finrank_rows_ne_zero` establishes positive target dimension only; it is not v2 H11's per-word rank condition.
- `Data.abs_mainHeight_add_remainder_le` is not H9's slope range.
- `Data.heightPerRow_le` includes the level prime through one compact record, not the common word height and cross-word hypotheses H1-H4.
- The compact codimension coefficient $4/b^2$ does not identify v2 H10's $\delta_{\rm p}$.
- H12 requires constants before the scale quantifier, compatible data for every translate and primes satisfying its estimates over intervals. Eventual `exists_data` or compact RH alone does not supply that package.
- No promotion rests on a theorem name, a shared shorthand, or the outline change notice.
'''
from collections import Counter
counts = Counter(current.values())
lead = f"The Phase 7 ledger is **{counts['EXPLAINED']} EXPLAINED / {counts['CHECKED']} CHECKED / {counts.get('INFERRED', 0)} INFERRED** from the separately recorded repairs. Source comparisons alone never cause a grade change."
md = md.replace('The Phase 6 ledger remains **11 EXPLAINED / 27 CHECKED / 7 INFERRED** until the separately recorded repairs are integrated. This file itself does not promote any entry.', lead)
assert not any(c in md for c in ['—','–'])
Path('work/phase7/COVERAGE.md').write_text(md)
