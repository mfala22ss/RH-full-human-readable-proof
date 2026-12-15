import json
from pathlib import Path

entries = json.loads(Path('deliver/phase5/entries.json').read_text())
phase5_status = {e['label']: e.get('explanation_status', e['checked']) for e in json.loads(Path('deliver/phase5/entries-with-explanation-status.json').read_text())}
phase6_path = Path('work/phase6/entries.json')
if phase6_path.exists():
    current_status = {e['label']: e['explanation_status'] for e in json.loads(phase6_path.read_text())}
else:
    current_status = phase5_status
R, B, A = {}, {}, {}
def setm(keys, r='', b='', a=''):
    for k in keys.split():
        if r: R[k] = r
        if b: B[k] = b
        if a: A[k] = a

setm('spine-polar',
     'sec:box, residue proposition; proved in the source',
     '§3.1, Lemma 3.1; proved in the source, with classical transform inputs cited',
     '§2, transform and residues; proved in JustRH, but for its different window sum')
setm('ch1-quad-twist',
     'sec:density, choice of prime theorem; from Lean, outlined',
     '§3.2, choice of d inside Proposition 3.2; criterion only sketched',
     '§4, Proposition 4.2; source proof for a different two-prime window choice')
setm('spine-landau',
     'sec:box, one-sided criterion; proved using the choice theorem and goals',
     '§3.2, Proposition 3.2; sketched only',
     '§2, window criterion; proved in JustRH, not the same criterion')
setm('ch1-moments', '', '§3.2, Laplace positivity sketch; no separate moment estimate',
     '§2, Taylor moment method; proved in JustRH for its window criterion')
setm('spine-window',
     'sec:sqrt, second-scale estimate; proved from the stated main inequality and PNT, not this separate window lemma',
     '§8.1, second cutoff; proved from Theorem A to C and PNT, not this separate window lemma',
     '§2, sparse mesh sampling; proved in JustRH, with different quantifiers')
setm('spine-one-sided',
     'sec:sqrt, one-sided bound theorem; proved given (M)',
     '§8.1 and Theorem 1.2; proved from Theorems A, B and C',
     '§18, selection Hypothesis 18.3 and assembly; conditional landmine route, different windows')
setm('spine-data',
     'sec:seesaw, data at scale x; existence taken from Lean',
     '§5 and §8.1, data and scale existence; named as a source declaration, construction not proved',
     '§18, Hypothesis 18.3; landmine about simultaneous window selection, not our existence theorem')
setm('ch1-behrend',
     'sec:seesaw, Behrend-type thick residues; construction invoked, not proved',
     '§5.1, sparse set; adaptation attributed to Behrend, construction not proved',
     '§5 and §18; weight-set selection, not the same cyclic-coset theorem')
setm('ch1-place-thick',
     'sec:seesaw, places at residue -1; definition in the data',
     '§5.1, b-places; definition in the data',
     '§5, weights; different shift-indexed objects')
setm('ch1-height-row',
     'sec:thmA, normalization and equations Abudget and logN; from Lean',
     '§7.1, size less divisibility accounting; outlined',
     '§13 and §15; period and height accounting with different normalization')
setm('ch2-jet-size',
     'sec:norm and sec:thmA, Stirling matching; role covered, monotonicity not separate',
     '§6.1, equation 6.1 and Stirling expansion; role covered, monotonicity not separate',
     '§13, period-frame estimates; partly landmine, not our separate monotonicity lemma')
setm('spine-crude',
     'sec:abc, scale estimates used in cancellation; no separate crude bound',
     '§8, error-budget scale estimates; no separate crude bound',
     '§3 and §18, error budgets; different architecture')
setm('spine-product-formula',
     'sec:det and sec:thmC, product formula mechanism; separate rational identity not stated',
     '§4.1, HeightLe.nonneg_of_one proof; proved in the source',
     '§1 and §15, product formula and slopes; different slope formulation')
setm('ch3-height-nonneg',
     'sec:det and sec:thmC, product formula mechanism; no separate nonnegativity lemma',
     '§4.1, HeightLe.nonneg_of_one; proved in the source',
     '§15, height inputs; Hypotheses 15.1 and 15.5 are landmines, not this elementary lemma')
setm('ch2-seesaw',
     'sec:seesaw, identity 11.1; from Lean',
     '§7.1, equation 7.2; from Lean, outlined',
     '§14, Hypothesis 14.2; landmine, matching only by role')
setm('ch2-poisson',
     'sec:thmB, repeated Poisson summation inside second moment; from Lean',
     '§7.2 and §0 background, Poisson sieve; outlined',
     '§14, Hypothesis 14.5; landmine on Bessel estimates, not the local Poisson induction')
setm('ch2-short-span',
     'sec:thmA, short source forms; from Lean',
     '§7.1, short source forms; from Lean, outlined',
     '§13, rank and source spread; partly proved there under different hypotheses, not the same span bound')
setm('ch2-jet-exponent',
     'sec:thmA, inert-prime gain and local error; from Lean',
     '§6.2 to §7.1, predicted divisibility and gains; heuristic or outlined',
     '§8 to §12, Hypotheses 8.3, 10.1, 10.3, 10.6, 11.3, 12.3 and 12.6; landmines or alternative forms')
setm('ch2-sieve',
     'sec:thmB, Poisson summation and second moment; from Lean',
     '§7.2, Poincare unfolding; outlined',
     '§14, Bessel period input; Hypotheses 14.2 and 14.5 are landmines')
setm('ch2-energy',
     'sec:thmB, second-moment estimate; from Lean',
     '§7.2, equations 7.5 and 7.6 and analytic bounds; outlined',
     '§14, Hypothesis 14.5; landmine, plus supporting period propositions')
setm('spine-A',
     'sec:thmA, Theorem A; from Lean, not proved in the outline',
     '§7.1, Theorem 7.1; from Lean, outlined',
     '§3, §6 and §18; a different accounting assembly, conditional on landmines')
setm('spine-B',
     'sec:thmB, Theorem B; from Lean, not proved in the outline',
     '§7.2, Theorem 7.2; from Lean, outlined',
     '§13.5 and §14.5; alternative or landmine forms, not a match to our Theorem B')
setm('ch3-exchange',
     'sec:thmC, exchange identity of Siegel-Weil type; from Lean',
     '§7.3, the chain and equality of determinant ratios; outlined',
     '§14, Hypothesis 14.2 and related Bessel-period arguments; role only, not compact exchange')
setm('ch3-one-square',
     'sec:thmC, motion one square at a time; from Lean, no separate square scalar statement',
     '§7.3, chain factorization; outlined, no separate square scalar statement',
     '§7 to §11; chain and jet inputs include landmines, not the compact SquareLaw declaration')
setm('ch3-ribet',
     'sec:thmC, denominator control by Selmer groups; from Lean',
     '§7.3, Ribet method for denominators; outlined',
     '§17, Hypotheses 17.5 and 17.9 and related work; landmines')
setm('ch3-low-jumps',
     'sec:thmC, local Galois and Hodge inputs; no separate jump estimate',
     '§7.3 and §9.1, local defect bounds; outlined or commentary',
     '§17, local attachment and Selmer inputs; Hypotheses 17.5 and 17.9 landmines')
setm('ch3-sparse-cups',
     'sec:thmC, Selmer and local input discussion; no separate cup estimate',
     '§7.3, Selmer and local loss discussion; outlined',
     '§17, twisted-defect landmines, not the same cup-product estimate')
setm('ch3-twist',
     'sec:thmC, choice of m-fold twists; from Lean',
     '§7.3, regular families of anticyclotomic twists; outlined',
     '§17, Hypotheses 17.2, 17.3, 17.5, 17.9, 17.16 and 17.18; landmines')
setm('spine-fit',
     'sec:thmC, family of twists, one for each place; from Lean',
     '§7.3, regular families exist; outlined',
     '§17 and §18; twist and selection landmines, different window family')
setm('spine-volume',
     'sec:thmC, chain to one-step determinant ratios; from Lean',
     '§7.3, exists_chainDeterminant_one_div_eq; outlined',
     '§13 and §15, period map and height bounds; landmines, different slope construction')
setm('ch3-one-determinant',
     'sec:det and sec:thmC, Gram determinant comparison; supporting mechanism from Lean',
     '§4, Proposition 4.1; proved in the source for a twisted lattice, not our determinant wrapper',
     '§15, slope comparison; Hypothesis 15.1 landmine, not compact determinant algebra')
setm('spine-crude-rows',
     'sec:thmC, completing to a basis; from Lean',
     '§7.3, auxiliary forms complete a basis; outlined',
     '§13 and §15; source and height inputs include landmines, not our crude row family')
setm('ch3-volume-rows',
     'sec:thmC, covolume, index and completion; from Lean',
     '§7.3 and Proposition 4.1; determinant comparison outlined',
     '§15 and §17; height and twisted-defect landmines')
setm('ch3-lift-ratio',
     'sec:thmC, one-lift comparison and Hecke values; from Lean',
     '§7.3, one-lift determinant height; outlined',
     '§15 to §17; height and twist landmines, not the same lift-volume family')
setm('spine-ratio-sq',
     'sec:thmC, determinant ratio height estimate; from Lean',
     '§7.3, equation 7.8; outlined',
     '§15 and §17; target height and twisted term landmines')
setm('spine-C',
     'sec:thmC, Theorem C; from Lean, not proved in the outline',
     '§7.3, Theorem 7.3; from Lean, outlined',
     '§15 and §17; lower-bound inputs remain landmines, not our covolume theorem')
setm('spine-family',
     'sec:abc, family supplied by A and B; proved from those theorems',
     '§8, family and covolume estimate in Proposition 8.1; proved from A, B and C',
     '§13 and §18; source spread and selection are landmines, different mechanism')
setm('spine-star',
     'sec:abc, main inequality (M); proved from A, B and C',
     '§8, Proposition 8.1; proved from A, B and C',
     '§18, assembly proposition; conditional on landmines, different slope budget')
setm('spine-grh',
     'sec:dirichlet, half-plane theorem; from Lean, reduction sketched',
     '§3 and Theorem 1.1; proved from Theorem 1.2 and the functional equation',
     '§2, zeta window criterion only; no Dirichlet half-plane statement')
setm('spine-grh-line',
     'sec:dirichlet plus functional equation; reduction to Dirichlet GRH sketched',
     '§3, proof of Theorem 1.1; functional-equation conclusion proved',
     '§2, zeta functional-equation conclusion; no all-character theorem')
setm('spine-rh-transfer spine-rh-full spine-rh',
     'sec:sqrt, deduction of RH from (M); proved conditionally, with the final functional-equation step',
     '§3 and §10.1; RH conclusion proved from Theorem 1.2, exact Lean statements listed separately',
     '§2 and §18; window criterion proved, main RH assembly conditional on landmines')

rows = []
for e in entries:
    label = e['label']
    rows.append({
        'label': label,
        'title': e['title'],
        'lean': e['lean'],
        'loc': e['loc'],
        'our_grade_phase5': phase5_status[label],
        'current_grade': current_status[label],
        'rubinstein_outline_v1_5_14': R.get(label, 'not separately presented'),
        'banks_v1': B.get(label, 'not separately presented'),
        'adriazola_current_justrh': A.get(label, 'not separately presented'),
    })
assert len(rows) == 45
assert not any(ch in json.dumps(rows, ensure_ascii=False) for ch in ['—', '–'])
Path('work/phase6/coverage.json').write_text(json.dumps(rows, indent=2, ensure_ascii=False) + '\n')
md = '''# Coverage against external expositions

## Meaning of the table

This is a map of presentation, not a second kernel verification or a certification of the external sources. "Proved in the source" reports what that text itself presents as proved; it is not an independent judgment by us. "From Lean" and "outlined" mean that the external text does not supply an ordinary complete proof. "Role only" means that the mechanism is related, not that the exact Lean declaration has been transcribed. "Not separately presented" does not assert that a source lacks every possible argument leading to the result.

The Rubinstein column uses shortened-outline **v1.5.14**, not the unavailable v1.5.15. Banks uses **arXiv:2612.09198v1**. Adriazola uses cloned revision **4996191f**, and its labels follow the original-release architecture, not our compact architecture. The Adriazola second-pass comparison itself says that its matches are by role, not term by term.

Rubinstein's older zeta v1 is not condensed into false claim-by-claim correspondences here. It follows the original two-prime, windows and lattice-slope architecture and does not prove (M). Its documented status is in `SOURCES.md`. The thirteen hypotheses described for the unavailable zeta v2 are not in the obtained text and are not audited as though they were available.

| Entry | Current Phase 6 grade | Rubinstein v1.5.14 | Banks v1 | Adriazola JustRH |
|---|---|---|---|---|
'''
for row in rows:
    md += f"| `{row['label']}` | {row['current_grade']} | {row['rubinstein_outline_v1_5_14']} | {row['banks_v1']} | {row['adriazola_current_justrh']} |\n"
Path('work/phase6/COVERAGE.md').write_text(md)
print('wrote',len(rows),'coverage rows')
