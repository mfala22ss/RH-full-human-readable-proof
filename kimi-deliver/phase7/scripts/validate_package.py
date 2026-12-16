import hashlib, json, os, re, shutil, subprocess, sys
from collections import Counter
from pathlib import Path

OUT = Path(os.environ.get('PHASE7_DELIVER', 'deliver/phase7'))
WORK = Path(os.environ.get('PHASE7_WORK', 'work/phase7'))
BUILD = Path(os.environ.get('PHASE7_BUILD_DIR', '.scratch/phase7/final-build'))
EVIDENCE = Path(os.environ.get('PHASE7_EVIDENCE_BUILD_DIR', '.scratch/phase7/final-evidence-build'))
REFEREE = Path(os.environ.get('PHASE7_REFEREE_BUILD_DIR', '.scratch/phase7/final-referee-build'))
COMPACT = Path('.scratch/grh-lean/grh-compact')
COMMIT = '72fead102f663d5c7a407964a13dc0cf9d977207'
MATHLIB = '56a005855ea17e0b0958f73ec801ae140b0a1679'
ORDER = ['spine-grh','spine-polar','spine-window','spine-crude','ch3-height-nonneg','spine-ratio-sq','ch3-twist','ch3-sparse-cups','ch2-root','ch3-lift-ratio','spine-crude-rows','ch3-low-jumps','spine-fit']
PHASE6_CHANGED = ['README.md','VALIDATION.md','reports/GAPS.md','reports/RESIDUAL-WORK.md','reports/coverage.json','reports/entries.json','scripts/render_paper.py','scripts/validate_package.py']
checks = {}


def check(name, value):
    checks[name] = bool(value)


def run(args, cwd=None, timeout=300):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def text(path):
    return path.read_text(errors='replace')


def pages(path):
    p = run(['pdfinfo', str(path)]) if path.exists() else None
    m = re.search(r'^Pages:\s*(\d+)', p.stdout, re.M) if p else None
    return int(m.group(1)) if p and p.returncode == 0 and m else None


def log_metrics(path):
    t = text(path) if path.exists() else ''
    patterns = {
        'overfull_hbox':r'Overfull \\hbox', 'underfull_hbox':r'Underfull \\hbox',
        'overfull_vbox':r'Overfull \\vbox', 'underfull_vbox':r'Underfull \\vbox',
        'fatal_errors':r'Fatal error|^!',
        'unresolved_references_and_citations':r'Citation [^\n]*undefined|Reference [^\n]*undefined|undefined references|Latex failed to resolve',
        'missing_characters':r'Missing character', 'multiply_defined_labels':r'multiply defined',
        'rerun_required':r'Rerun to get|Label\(s\) may have changed|Rerun LaTeX',
        'infinite_glue_shrinkage_notices':r'Infinite glue shrinkage',
    }
    return {k:len(re.findall(v, t, re.M)) for k,v in patterns.items()} | {'log_path':str(path),'log_sha256':sha(path) if path.exists() else None}


def embedded(path):
    p = run(['pdffonts', str(path)])
    rows = p.stdout.splitlines()[2:] if p.returncode == 0 else []
    flags = []
    for row in rows:
        m = re.search(r'(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+(?:\d+|R)\s*$', row)
        if m:
            flags.append(m.group(1) == 'yes')
    (OUT / 'gates' / (path.stem + '-pdffonts.txt')).write_text(p.stdout)
    return {'font_rows':len(flags),'all_embedded':bool(flags) and all(flags),'returncode':p.returncode}


def normalized(t):
    return ' '.join(t.split())


entries = json.loads(text(WORK / 'entries.json'))
coverage = json.loads(text(WORK / 'coverage.json'))
counts = Counter(e['explanation_status'] for e in entries)
grades = {'EXPLAINED':counts['EXPLAINED'],'CHECKED':counts['CHECKED'],'INFERRED':counts.get('INFERRED',0)}
check('ledger_45_and_24_21_0', len(entries) == 45 and grades == {'EXPLAINED':24,'CHECKED':21,'INFERRED':0} and set(counts).issubset(set(grades)))
labels = {e['label'] for e in entries}
check('ledger_45_unique_labels', len(labels) == 45)
check('coverage_exact_45_labels', len(coverage) == 45 and {r['label'] for r in coverage} == labels)
by_label = {e['label']:e['explanation_status'] for e in entries}
agreement = {r['label']:{'ledger':by_label[r['label']],'current_grade':r.get('current_grade'),'explanation_status':r.get('explanation_status')} for r in coverage}
check('all_45_current_coverage_grades_match', all(v['current_grade'] == v['ledger'] for v in agreement.values()))
check('all_45_coverage_statuses_match', all(v['explanation_status'] == v['ledger'] for v in agreement.values()))
check('delivered_ledgers_synchronized', sha(WORK / 'entries.json') == sha(OUT / 'reports/entries.json') and sha(WORK / 'coverage.json') == sha(OUT / 'reports/coverage.json'))

review = json.loads(text(WORK / 'promotion-review.json'))
check('promotion_order_and_entries_exact_13', review['completed_order'] == ORDER and list(review['entries']) == ORDER)
promotions = []
for label in ORDER:
    r = review['entries'][label]
    p = Path(r['report'])
    copies = [p, WORK / 'promotions' / (label+'.report.md'), OUT / 'promotions' / (label+'.report.md')]
    match = all(x.is_file() and sha(x) == r['sha256'] for x in copies)
    promotions.append({'label':label,'sha256':r['sha256'],'accepted':r.get('review') == 'accepted','original_and_copies_match':match,'entry_explained':by_label.get(label) == 'EXPLAINED','report':str(p)})
check('all_13_promotion_hashes_match_all_copies', all(x['accepted'] and x['original_and_copies_match'] and x['entry_explained'] for x in promotions))
gaps = text(WORK / 'reports/GAPS.md')
remaining = re.findall(r'^\| `([^`]+)` \|', gaps, re.M)
check('gaps_exactly_21_checked_entries', len(remaining) == 21 and set(remaining) == {x for x in labels if by_label[x] == 'CHECKED'})

v2 = text(WORK / 'RUBINSTEIN-V2-13.md')
heads = list(re.finditer(r'^## H(\d+),', v2, re.M))
verdicts = {}
for i,h in enumerate(heads):
    block = v2[h.start():heads[i+1].start() if i+1 < len(heads) else len(v2)]
    found = re.findall(r'\*\*Verdict: (CLOSED BY COMPACT|PARTIAL|OPEN)\.\*\*', block)
    if len(found) == 1:
        verdicts['H'+h.group(1)] = found[0]
v2counts = Counter(verdicts.values())
check('all_13_v2_hypotheses_present', list(verdicts) == ['H'+str(i) for i in range(13)])
check('v2_counts_exact_0_5_8', v2counts.get('CLOSED BY COMPACT',0) == 0 and v2counts['PARTIAL'] == 5 and v2counts['OPEN'] == 8)
check('v2_partial_exact_H0_H1_H4_H7_H12', [h for h,v in verdicts.items() if v == 'PARTIAL'] == ['H0','H1','H4','H7','H12'])
check('v2_report_delivered', sha(WORK / 'RUBINSTEIN-V2-13.md') == sha(OUT / 'reports/RUBINSTEIN-V2-13.md'))
source_paths = [Path('attachments/retrieve-content-from-this-zwrd') / n for n in ['06-what-understanding-means.md','rh-outline.pdf','zeta-paper_v2.pdf','zeta-paper_v2.tex']]
check('four_attached_source_documents_present', all(p.is_file() for p in source_paths))
quote = 'Every step in the paper gets these eight parts, in this order. A step is **EXPLAINED** only when all eight are present; CHECKED remains the lower grade "prose matches the Lean".'
check('docs06_exact_gate_quote_matches_residual_report', normalized(quote) in normalized(text(source_paths[0])) and normalized(quote) in normalized(text(WORK / 'reports/RESIDUAL-WORK.md')))

attribution = text(WORK / 'reports/ATTRIBUTION.md')
preview = Path('.scratch/phase7/mv2007-official-preview.pdf')
preview_sha = '4fdda5f0df33b0fea40d0a98a5f8b033de1f4843ce0d9296a0d97f4164f99a99'
check('two_textbook_comparisons_pending', 'Both required comparisons remain **PENDING**' in attribution and all(x in attribution for x in ['Corollary 11.19','Lemma 15.1','exists_prime_modEq_one_log_mem','PolarLandau.lean:34-36,88-89']))
check('official_preview_sha_and_58_pages', preview.exists() and sha(preview) == preview_sha and pages(preview) == 58)
check('attribution_and_gaps_delivered', sha(WORK / 'reports/ATTRIBUTION.md') == sha(OUT / 'reports/ATTRIBUTION.md') and sha(WORK / 'reports/GAPS.md') == sha(OUT / 'reports/GAPS.md'))

phase5 = run(['sha256sum','-c','SHA256SUMS'], cwd='deliver/phase5')
phase5_output = phase5.stdout + phase5.stderr
(OUT / 'gates/phase5-sha256-verify.txt').write_text(phase5_output)
phase5_ok = re.findall(r'^(.+): OK$', phase5_output, re.M)
phase5_list = [x for x in text(Path('deliver/phase5/SHA256SUMS')).splitlines() if x.strip()]
check('phase5_all_80_manifest_entries_pass', phase5.returncode == 0 and len(phase5_ok) == len(phase5_list) == 80)
phase6 = run(['sha256sum','-c','SHA256SUMS'], cwd='deliver/phase6')
phase6_output = phase6.stdout + phase6.stderr
(OUT / 'gates/phase6-sha256-verify.txt').write_text(phase6_output)
phase6_bad = re.findall(r'^(.+): FAILED$', phase6_output, re.M)
phase6_ok = re.findall(r'^(.+): OK$', phase6_output, re.M)
phase6_list = [x for x in text(Path('deliver/phase6/SHA256SUMS')).splitlines() if x.strip()]
legacy_record = text(WORK/'reports/LEGACY-CHECKS.md')
phase6_recorded_handoff = re.findall(r'^- `([^`]+)`[;.]?$',legacy_record,re.M)
check('phase6_handoff_exact_eight_discrepancies_explicitly_recorded', sorted(phase6_recorded_handoff) == PHASE6_CHANGED and '8 FAILED checksums' in legacy_record)
check('phase6_current_manifest_every_listed_file_passes', phase6.returncode == 0 and not phase6_bad and len(phase6_ok) == len(phase6_list) and 'No such file' not in phase6_output)
check('phase6_handoff_and_current_states_both_disclosed', '130 files' in legacy_record and '246 pages' in legacy_record and 'false' in legacy_record)

legacy = {}
for name, retained, original, expected in [
    ('phase5_paper',OUT/'legacy/rh-grh-readable-proof.pdf',Path('deliver/phase5/rh-grh-readable-proof.pdf'),135),
    ('phase5_blueprint',OUT/'legacy/blueprint.pdf',Path('deliver/phase5/blueprint.pdf'),127),
]:
    legacy[name] = {'pages':pages(retained),'byte_identical':retained.exists() and original.exists() and sha(retained) == sha(original),'sha256':sha(retained) if retained.exists() else None}
    check(name+'_preserved_and_page_count', legacy[name]['pages'] == expected and legacy[name]['byte_identical'])
phase6_snapshot = OUT/'legacy/phase6-supplement.pdf'
phase6_live = Path('deliver/phase6/evidence/phase6-supplement.pdf')
snapshot_sha = '5667d6b7c6d6ac5481cd23b893112cb8dd1e76a0844f47e78e756c4c31efe1be'
legacy['phase6_supplement_snapshot'] = {
    'pages':pages(phase6_snapshot),'sha256':sha(phase6_snapshot) if phase6_snapshot.exists() else None,
    'current_live_phase6_pages':pages(phase6_live),'current_live_phase6_sha256':sha(phase6_live) if phase6_live.exists() else None,
    'byte_identical_to_current_live_phase6':phase6_snapshot.exists() and phase6_live.exists() and sha(phase6_snapshot) == sha(phase6_live),
    'handoff_report':'The handoff report compared this then-current 42-page file as byte-identical. Later Phase 6 output is not substituted for the snapshot.',
}
check('phase6_retained_42page_snapshot_hash_and_pages', legacy['phase6_supplement_snapshot']['pages'] == 42 and legacy['phase6_supplement_snapshot']['sha256'] == snapshot_sha)
check('phase6_newer_live_file_is_separate_not_claimed_identical', legacy['phase6_supplement_snapshot']['current_live_phase6_pages'] == 246 and not legacy['phase6_supplement_snapshot']['byte_identical_to_current_live_phase6'])
check('legacy_verification_report_delivered', sha(WORK/'reports/LEGACY-CHECKS.md') == sha(OUT/'reports/LEGACY-CHECKS.md'))

pdfs = {'paper':OUT/'paper.pdf','derivations':OUT/'derivations.pdf','supplement':OUT/'evidence/phase7-supplement.pdf','cover':OUT/'evidence/cover.pdf','referee_packet':OUT/'REFEREE-PACKET.pdf'}
page_counts = {n:pages(p) for n,p in pdfs.items()}
bundle_sum = 2+135+127+42+(page_counts['supplement'] or 0)
check('five_current_pdfs_have_pages', all(isinstance(p,int) and p > 0 for p in page_counts.values()))
check('bundle_components_exact_page_sum', page_counts['cover'] == 2 and page_counts['referee_packet'] == 5 and page_counts['derivations'] == bundle_sum)
check('final_main_pdf_copied_from_clean_build', (BUILD/'paper.pdf').exists() and pdfs['paper'].exists() and sha(BUILD/'paper.pdf') == sha(pdfs['paper']))
check('final_evidence_pdfs_copied_from_clean_build', all(p.exists() for p in [EVIDENCE/'phase7-supplement.pdf',EVIDENCE/'cover.pdf',pdfs['supplement'],pdfs['cover']]) and sha(EVIDENCE/'phase7-supplement.pdf') == sha(pdfs['supplement']) and sha(EVIDENCE/'cover.pdf') == sha(pdfs['cover']))
check('final_referee_copied_from_clean_build', (REFEREE/'REFEREE-PACKET.pdf').exists() and pdfs['referee_packet'].exists() and sha(REFEREE/'REFEREE-PACKET.pdf') == sha(pdfs['referee_packet']))
metrics = {n:log_metrics(p) for n,p in [('paper',BUILD/'paper.log'),('supplement',EVIDENCE/'phase7-supplement.log'),('cover',EVIDENCE/'cover.log'),('referee_packet',REFEREE/'REFEREE-PACKET.log')]}
for n,m in metrics.items():
    for field in ['fatal_errors','unresolved_references_and_citations','missing_characters','multiply_defined_labels','rerun_required']:
        check(n+'_'+field+'_zero', m[field] == 0)
rendered = {}
for name,file in [('paper','paper.txt'),('supplement','phase7-supplement.txt'),('cover','cover.txt'),('referee_packet','referee-packet.txt')]:
    target = OUT/'gates'/file
    p = run(['pdftotext','-layout',str(pdfs[name]),str(target)])
    rendered[name] = text(target) if target.exists() else ''
    check(name+'_text_extraction_exit_zero',p.returncode == 0)
check('no_em_or_en_dash_in_new_rendered_text', all(not any(c in t for c in ['—','–']) for t in rendered.values()))
auxlines = text(BUILD/'paper.aux').splitlines() if (BUILD/'paper.aux').exists() else []
bibline = next((x for x in auxlines if x.startswith('\\bibcite{RubinsteinOutline}')), '')
check('clean_aux_has_repaired_bibliography_key', bibline.startswith('\\bibcite{RubinsteinOutline}{3}') and 'allowbreak' not in bibline)
fonts = {n:embedded(p) for n,p in pdfs.items()}
for n,f in fonts.items():
    check(n+'_fonts_embedded',f['all_embedded'] and f['returncode'] == 0)

selected = json.loads(text(OUT/'gates/selected-checks.json'))
selected_report = json.loads(text(OUT/'gates/selected-check-report.json'))
lean_version = run(['lean','--version']).stdout.strip()
check('selected_lean_exact_version',lean_version == selected['lean_version'] == selected_report['lean_version'] and 'version 4.33.1' in lean_version and '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' in lean_version)
check('selected_14_checks_passed',len(selected['checks']) == selected_report['count'] == 14 and selected_report['compiled'] and selected_report['all_no_placeholders'] and all(x['returncode'] == 0 for x in selected['checks']))
focus = []
for x in selected['checks']:
    p = Path(x['path']); t = text(p) if p.exists() else ''
    focus.append({'name':x['name'],'source_sha_matches':p.exists() and sha(p) == x['sha256'],'mathlib_only':re.findall(r'^import\s+(.+)$',t,re.M) == ['Mathlib'],'no_placeholders':re.search(r'\b(?:sorry|admit|native_decide)\b',t) is None,'no_custom_axioms':re.search(r'^\s*axiom\b',t,re.M) is None,'diagnostics_expected':x['name'] == 'grh' or not (x['stdout']+x['stderr']).strip()})
check('all_selected_sources_hash_safe_and_module_independent',all(all(v for k,v in r.items() if k != 'name') for r in focus))
grh = next(x for x in selected['checks'] if x['name'] == 'grh')
check('grh_toy_expected_foundational_axioms_only',grh['stdout'] == "'grh_class_mul_self' depends on axioms: [propext, Quot.sound]\n'grh_epsilon_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]\n")
check('compact_source_pin_unchanged',run(['git','-C',str(COMPACT),'rev-parse','HEAD']).stdout.strip() == COMMIT and text(COMPACT/'lean-toolchain').strip() == 'leanprover/lean4:v4.35.0')
source_mathlib = next((x['rev'] for x in json.loads(text(COMPACT/'lake-manifest.json'))['packages'] if x['name'] == 'mathlib'),None)
check('source_mathlib_and_build_allowance_recorded',source_mathlib == MATHLIB and 'allow 24 GB of memory' in text(COMPACT/'README.md'))

synchronized = []
for directory in ['paper','evidence','chapters','checks','promotions','reports']:
    for p in sorted((WORK/directory).rglob('*')):
        if p.is_file():
            dest = OUT/p.relative_to(WORK)
            synchronized.append({'source':str(p),'delivered':str(dest),'matches':dest.exists() and sha(p) == sha(dest)})
for name in ['render_paper.py','render_evidence.py','prepare_renderer.py','make_referee.py','make_coverage.py','apply_verified_promotions.py','run_selected_checks.py','validate_package.py']:
    p=WORK/name; dest=OUT/'scripts'/name
    synchronized.append({'source':str(p),'delivered':str(dest),'matches':dest.exists() and sha(p) == sha(dest)})
check('required_work_sources_scripts_synchronized',all(x['matches'] for x in synchronized))
check('generated_tex_has_no_em_or_en_dash',all(not any(c in text(p) for c in ['—','–']) for p in [OUT/'paper/paper.tex',OUT/'evidence/cover.tex',OUT/'evidence/phase7-supplement.tex',OUT/'REFEREE-PACKET.tex']))
if (OUT/'README.md').exists():
    readme = text(OUT/'README.md')
    check('readme_measured_counts_and_limits',all(x in readme for x in ['24 EXPLAINED / 21 CHECKED / 0 INFERRED',str(page_counts['paper'])+' pages',str(page_counts['derivations'])+' pages','PENDING','No global replay','SHA256SUMS']) and not any(c in readme for c in ['—','–']))
meminfo = text(Path('/proc/meminfo'))
memory_gib = round(int(re.search(r'^MemTotal:\s+(\d+) kB',meminfo,re.M).group(1))/1048576,2)
swap_kib = sum(map(int,re.findall(r'^SwapTotal:\s+(\d+) kB',meminfo,re.M)))
chktex = 'unavailable, not passed' if shutil.which('chktex') is None else 'available, not run'

result = {
    'status':'pass_with_recorded_limitations','review_verdict':'accepted local self-review; not independent referee approval',
    'grade_counts':grades,'phase6_starting_counts_used_in_phase7':{'EXPLAINED':11,'CHECKED':27,'INFERRED':7},
    'entries_total':len(entries),'coverage_agreement':agreement,'promotions':promotions,
    'rubinstein_v2':{'verdicts':verdicts,'counts':{'CLOSED BY COMPACT':v2counts['CLOSED BY COMPACT'],'PARTIAL':v2counts['PARTIAL'],'OPEN':v2counts['OPEN']}},
    'sources_read':['06-what-understanding-means.md','rh-outline.pdf','zeta-paper_v2.pdf','zeta-paper_v2.tex'],
    'eight_part_gate_quote':quote,
    'attribution':{'spine-data':{'reference':'Montgomery and Vaughan Corollary 11.19','status':'PENDING','lean':'exists_prime_modEq_one_log_mem','location':'AuxiliaryPrimes.lean:69-71'},'spine-landau':{'reference':'Montgomery and Vaughan Lemma 15.1','status':'PENDING','lean':'IsPolar.landau','location':'PolarLandau.lean:88-89'}},
    'official_preview':{'pages':58,'sha256':preview_sha,'scope':'Metadata and contents only; neither exact primary statement obtained.'},
    'pages':page_counts,'bundle_sum':bundle_sum,
    'legacy':{'phase5':{'manifest_file_checks':len(phase5_ok),'exit_code':phase5.returncode},'documents':legacy,'phase6':{'handoff_metadata_checksum_discrepancies':PHASE6_CHANGED,'current_manifest_file_checks':len(phase6_list),'current_manifest_matching_entries':len(phase6_ok),'current_metadata_checksum_discrepancies':sorted(phase6_bad),'whole_current_tree_passes_current_manifest':phase6.returncode == 0,'exit_code':phase6.returncode,'note':'The eight discrepancies belong to the recorded handoff state. The live Phase 6 tree and manifest subsequently changed and are measured independently. The retained 42-page snapshot is not claimed byte-identical to the later live 246-page supplement.'}},
    'log_metrics':metrics,'fonts':fonts,'selected_lean':{'version':lean_version,'checks':focus},
    'compact':{'source_commit':COMMIT,'source_lean':'4.35.0','source_mathlib':source_mathlib,'global_replay':False,'lake_build_run':False,'print_axioms_riemannHypothesis_run':False,'print_axioms_New_grh_run':False,'source_full_build_allowance':'24 GB','observed_memory_gib':memory_gib,'observed_swap_kib':swap_kib,'selected_scope':'Fourteen module-independent files import installed Mathlib only. No compact module is replayed.'},
    'independent_referee':False,'prove2me_writes':0,'prove2me_authentication_imports':0,'chktex':chktex,'synchronization':synchronized,
    'checks':checks,'checks_passed':sum(checks.values()),
    'limitations':['All grades and source comparisons are self-review, not independent referee approval.','Twenty-one entries remain CHECKED with precise prose gaps.','No global Lean 4.35.0 compact replay or global axiom printout was run. Only fourteen module-independent checks ran under Lean 4.33.1.','Deep inputs remain cited at exact Lean interfaces and are not independently reproved by these presentation grades.','Both primary textbook comparisons remain PENDING.','Overfull and underfull box warnings are measured on the final logs, not zeroed.','The handoff record has exactly eight Phase 6 metadata discrepancies. The live Phase 6 supplement and manifest subsequently changed: current manifest status and snapshot identity are reported separately, with no false byte-identity claim.','chktex is '+chktex+'. No browser or UI verification is claimed.','No Prove2Me writes or authentication imports were part of this packaging work.'],
}
assert not any(c in json.dumps(result,ensure_ascii=False) for c in ['—','–'])


def emit(manifest):
    result['checksum_manifest'] = manifest
    result['checks']['final_manifest_verifies'] = manifest.get('verified',False)
    result['checks_passed'] = sum(result['checks'].values())
    result['status'] = 'pass_with_recorded_limitations' if all(result['checks'].values()) else 'failed'
    (OUT/'VALIDATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    lines = [
        '# Phase 7 validation','',
        '## Execution verdict: '+result['status'].upper(),'',
        'The validator was executed. The current gate outcomes are recorded here. All 45 grades and comparisons remain **local self-review, not independent referee approval**. This packaging verdict does not upgrade any mathematical theorem status.','',
        '## Counts and source comparisons','',
        '- Ledger: **24 EXPLAINED / 21 CHECKED / 0 INFERRED**. INFERRED defaults to zero when absent from the Counter.',
        '- All 45 current coverage grades and duplicate status fields match the ledger; all 13 promotion hashes match original, working and delivered reports.',
        '- Rubinstein v2: **0 CLOSED BY COMPACT / 5 PARTIAL / 8 OPEN**. PARTIAL is H0, H1, H4, H7 and H12.',
        '- The exact eight-part quote from `06-what-understanding-means.md` is checked against the attachment and residual report.',
        '- `spine-data`, Corollary 11.19, and `spine-landau`, Lemma 15.1: **PENDING**, because neither exact primary statement was obtained. The official preview has the recorded SHA-256 and 58 pages but only metadata and contents.','',
        '## Measured PDF and log results','',
        '| Document | Pages | Overfull hbox | Underfull hbox | Overfull vbox | Underfull vbox |','|---|---:|---:|---:|---:|---:|',
    ]
    for name,label,metric in [('paper','Main paper','paper'),('supplement','Phase 7 supplement','supplement'),('cover','Cover','cover'),('referee_packet','Referee packet','referee_packet')]:
        m=metrics[metric]
        lines.append(f"| {label} | {page_counts[name]} | {m['overfull_hbox']} | {m['underfull_hbox']} | {m['overfull_vbox']} | {m['underfull_vbox']} |")
    lines += [
        f"| Combined derivations | {page_counts['derivations']} | merged PDF | merged PDF | merged PDF | merged PDF |",'',
        f"Bundle sum: 2 + 135 + 127 + 42 + {page_counts['supplement']} = **{bundle_sum}**. There is no page target and no padding requirement. Counts are actual `pdfinfo` measurements.",'',
        'All five current PDFs have all fonts embedded. Fatal errors, unresolved references or citations, missing glyphs, multiply defined labels and required rerun warnings are **0** in the final source logs. Overfull and underfull counts above are retained actual diagnostics, not automatic zero defaults. New rendered text has no U+2013 or U+2014; legacy material is unmodified. `chktex` is '+chktex+'.','',
        '## Lean and verification scope','',
        '- Fourteen selected files all returned 0 under `'+lean_version+'`. Source hashes match. Each imports only installed `Mathlib`, with no selected-source placeholder or custom axiom declaration and expected diagnostics only.',
        '- Only the compact GRH toy check prints axioms: `propext`, `Quot.sound`, plus `Classical.choice` for epsilon inequalities.',
        '- Compact remains commit `'+COMMIT+'`, requesting Lean 4.35.0 and Mathlib `'+source_mathlib+'`, with its documented 24 GB full-build allowance. Observed VM memory: '+str(memory_gib)+' GiB, swap: '+str(swap_kib)+' KiB.',
        '- **No full compact replay, global `lake build`, `#print axioms riemannHypothesis`, or `#print axioms New.grh` was run.** The fourteen arithmetic files import no compact module and do not independently establish the main theorems.','',
        '## Legacy checks','',
        'Phase 5: **80 / 80** listed file checks pass. The retained paper and Blueprint match their supplied original files byte-for-byte, with 135 and 127 pages.','',
        'The retained 42-page Phase 6 snapshot has recorded SHA-256 `'+snapshot_sha+'`. The handoff report compared it as byte-identical to the then-current live file. During packaging, live Phase 6 produced a later 246-page supplement with SHA-256 `'+str(legacy['phase6_supplement_snapshot']['current_live_phase6_sha256'])+'`. **The retained snapshot is not claimed byte-identical to the later live file**, and it was not replaced in the Phase 7 bundle.','',
        'The earlier handoff record disclosed exactly **8** metadata and script discrepancies against the older supplied manifest. Those historical items are:','',
    ]
    lines += ['- `'+p+'`' for p in PHASE6_CHANGED]
    lines += ['',
        f"At final measurement the independently changed live Phase 6 manifest has {len(phase6_list)} files, exit code {phase6.returncode}, and {len(phase6_ok)} OK lines. Its current discrepancies are {len(phase6_bad)}. Current and historical states are not conflated; no Phase 6 file was overwritten by this packaging work to force either state to pass.",'',
        '## Manifest and review limits','',
        f"`SHA256SUMS` lists **{manifest.get('files',0)} files**, excluding itself and `gates/phase7-sha256-verify.txt`. The recorded final manifest verification has exit code **{manifest.get('returncode',1)}** and failed-check lines **{len(manifest.get('failed_checks',[]))}**. Full output is retained in the excluded log.",'',
        'The 21 CHECKED entries retain their exact remaining explanatory gaps. Named deep inputs remain dependencies at their exact Lean interfaces. No independent expert referee or browser/UI verdict is claimed. No Prove2Me writes or authentication imports occurred in this packaging work.','',
        '## Reproduction','',
        'From the project root, with the same pinned input checkout, preserved focused-check sources and measured build directories:','',
        '```sh','python3 work/phase7/validate_package.py','(cd deliver/phase7 && sha256sum -c SHA256SUMS)','```','',
    ]
    markdown='\n'.join(lines)
    assert not any(c in markdown for c in ['—','–'])
    (OUT/'VALIDATION.md').write_text(markdown)


def manifest_write_verify():
    excluded={Path('SHA256SUMS'),Path('gates/phase7-sha256-verify.txt')}
    paths=sorted(p for p in OUT.rglob('*') if p.is_file() and p.relative_to(OUT) not in excluded)
    (OUT/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(OUT).as_posix()+'\n' for p in paths))
    proc=run(['sha256sum','-c','SHA256SUMS'],cwd=OUT)
    output=proc.stdout+proc.stderr
    (OUT/'gates/phase7-sha256-verify.txt').write_text(output)
    return {'files':len(paths),'returncode':proc.returncode,'failed_checks':[x for x in output.splitlines() if 'FAILED' in x],'verified':proc.returncode == 0 and 'FAILED' not in output,'excluded':sorted(str(p) for p in excluded)}


excluded={Path('SHA256SUMS'),Path('gates/phase7-sha256-verify.txt')}
count = len([p for p in OUT.rglob('*') if p.is_file() and p.relative_to(OUT) not in excluded])
emit({'files':count,'returncode':1,'failed_checks':[],'verified':False,'excluded':sorted(str(p) for p in excluded)})
first = manifest_write_verify()
emit(first)
final = manifest_write_verify()
if final != first:
    result['status'] = 'failed'
summary = {'status':result['status'],'checks_passed':result['checks_passed'],'failed_checks':[k for k,v in result['checks'].items() if not v],'grade_counts':grades,'rubinstein_v2':result['rubinstein_v2']['counts'],'pages':page_counts,'metrics':metrics,'phase6_handoff_metadata_discrepancies':PHASE6_CHANGED,'phase6_current_metadata_discrepancies':sorted(phase6_bad),'manifest':final}
print(json.dumps(summary,indent=2,ensure_ascii=False))
if result['status'] != 'pass_with_recorded_limitations' or final['returncode'] != 0 or final['failed_checks']:
    sys.exit(1)
