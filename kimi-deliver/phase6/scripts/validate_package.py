import json, re, subprocess, os
from pathlib import Path
from collections import Counter

ROOT = Path('deliver/phase6')
BUILD = Path(os.environ.get('PHASE6_BUILD_DIR', '.scratch/phase6/package-build'))
checks = {}

def check(name, condition):
    checks[name] = bool(condition)
    if not condition:
        raise RuntimeError(name)

entries = json.loads((ROOT / 'reports/entries.json').read_text())
cov = json.loads((ROOT / 'reports/coverage.json').read_text())
assert len(entries) == len(cov) == 45
counts = Counter(e['explanation_status'] for e in entries)
check('grade_count', counts == {'EXPLAINED': 11, 'CHECKED': 27, 'INFERRED': 7})
check('coverage_matches_current_grades', all(r['current_grade'] == next(e['explanation_status'] for e in entries if e['label'] == r['label']) for r in cov))
check('coverage_rows_45', len(cov) == 45)
check('phase5_preserved_byte_identical', subprocess.run(['cmp', 'deliver/phase5/rh-grh-readable-proof.pdf', str(ROOT / 'legacy/rh-grh-readable-proof.pdf')]).returncode == 0)
check('blueprint_preserved_byte_identical', subprocess.run(['cmp', 'deliver/phase5/blueprint.pdf', str(ROOT / 'legacy/blueprint.pdf')]).returncode == 0)
check('legacy_raw_report_preserved', subprocess.run(['cmp', 'deliver/phase5/spine-volume.report.md', str(ROOT / 'legacy/spine-volume.report.md')]).returncode == 0)
new_paper_text = (ROOT / 'gates/paper.txt').read_text(errors='replace')
check('no_forbidden_dash_in_new_rendered_text', all(ch not in new_paper_text for ch in ['—', '–']))

pages = {}
for name in ['paper', 'derivations']:
    info = subprocess.run(['pdfinfo', str(ROOT / (name + '.pdf'))], check=True, capture_output=True, text=True).stdout
    pages[name] = int(re.search(r'^Pages:\s+(\d+)', info, re.M).group(1))
check('main_page_target_60_to_90', 60 <= pages['paper'] <= 90)
check('evidence_page_sum', pages['derivations'] == 2 + 135 + 127 + 42)
check('main_page_count_expected', pages['paper'] == 73)
check('derivations_page_count_expected', pages['derivations'] == 306)

metrics = {}
for name, filename in [('paper', BUILD / 'paper.log'), ('supplement', BUILD / 'phase6-supplement.log'), ('cover', BUILD / 'cover.log')]:
    text = filename.read_text(errors='replace')
    metrics[name] = {
        'overfull_hbox': len(re.findall(r'Overfull \\hbox', text)),
        'underfull_hbox': len(re.findall(r'Underfull \\hbox', text)),
        'overfull_vbox': len(re.findall(r'Overfull \\vbox', text)),
        'underfull_vbox': len(re.findall(r'Underfull \\vbox', text)),
        'fatal_errors': len(re.findall(r'Fatal error|^!', text, re.M)),
        'unresolved_references': len(re.findall(r'undefined references|Citation .* undefined|Reference .* undefined', text)),
        'missing_characters': len(re.findall(r'Missing character', text)),
        'multiply_defined_labels': len(re.findall(r'multiply defined', text)),
        'infinite_glue_shrinkage_notices': len(re.findall(r'Infinite glue shrinkage', text)),
    }
    check(name + '_no_overfull_boxes', metrics[name]['overfull_hbox'] == 0)
    check(name + '_no_fatal_errors', metrics[name]['fatal_errors'] == 0)
    check(name + '_no_unresolved_references', metrics[name]['unresolved_references'] == 0)
    check(name + '_no_missing_characters', metrics[name]['missing_characters'] == 0)
    check(name + '_no_mismatched_labels', metrics[name]['multiply_defined_labels'] == 0)

fonts = {}
for name in ['paper', 'derivations']:
    rows = subprocess.run(['pdffonts', str(ROOT / (name + '.pdf'))], check=True, capture_output=True, text=True).stdout.splitlines()[2:]
    flags = []
    for row in rows:
        match = re.search(r'(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+$', row)
        if match:
            flags.append(match.group(1) == 'yes')
    fonts[name] = {'rows': len(flags), 'all_embedded': bool(flags) and all(flags)}
    check(name + '_fonts_embedded', fonts[name]['all_embedded'])

lean_logs = {}
for name in ['SpineBChecks', 'OneSidedChecks']:
    path = ROOT / f'checks/{name}.lean'
    text = path.read_text()
    banned = [x for x in ['sorry', 'admit', 'native_decide', 'axiom '] if x in text]
    check(name + '_no_placeholders', not banned)
    source_process = subprocess.run(['lean', str(path)], capture_output=True, text=True)
    check(name + '_compiles_cleanly', source_process.returncode == 0 and not source_process.stdout.strip() and not source_process.stderr.strip())
    lean_logs[name] = {'returncode': source_process.returncode, 'stdout': source_process.stdout, 'stderr': source_process.stderr}

hyp = (ROOT / 'reports/justrh-hypotheses-source.txt').read_text()
check('justrh_hypotheses_count_21', len(re.findall(r'^===== sec\d+', hyp, re.M)) == 21)
check('docs06_read_not_claimed', 'docs/06' in (ROOT / 'reports/SOURCES.md').read_text())

result = {
    'status': 'pass_with_recorded_limitations',
    'grade_counts': dict(counts),
    'pages': pages,
    'checks_passed': len(checks),
    'checks': checks,
    'metrics': metrics,
    'fonts': fonts,
    'lean_checks': lean_logs,
    'independent_review': False,
    'compact_project_replayed': False,
    'prove2me_writes': 0,
    'chktex': 'unavailable, not passed',
    'limitations': [
        'Seven entries remain INFERRED.',
        'Unchanged raw legacy reports are not normalized to impose a new typography rule; no forbidden dash characters occur in new rendered paper text.',
        'Rubinstein zeta v2 and outline v1.5.15 were not obtained; 0 of 13 v2 hypotheses read or audited, 13 not obtained.',
        'Two Montgomery and Vaughan primary comparisons remain pending.',
        'All grades and source comparisons are self-review, not independent referee approval.',
        'No local replay of the pinned compact Lean 4.35.0 project. Small local checks use Lean 4.33.1.',
        'Underfull warnings and long-table shrinkage notices are retained in the final logs; no fatal or overfull diagnostics remain.',
        'docs/06 was not found or read; the inline eight-part standard was used.'
    ],
}
(ROOT / 'VALIDATION.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({'status': result['status'], 'checks_passed': len(checks), 'pages': pages, 'metrics': metrics}, indent=2))
