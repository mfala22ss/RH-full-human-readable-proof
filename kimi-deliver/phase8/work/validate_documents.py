from pathlib import Path
import hashlib, json, re, subprocess

ROOT = Path.cwd().resolve()
OUT = ROOT / 'deliver/phase8'
DOCS = ['paper', 'derivations', 'provenance', 'referees']
ALLOWED_FONTS = {
    'LatinModernMath-Regular', 'LMMono10-Regular', 'LMMonoSlant10-Regular', 'LMMonoLt10-Bold',
    'LMRoman10-Regular', 'LMRoman10-Bold', 'LMRoman10-BoldItalic', 'LMRoman10-Italic',
    'LMRoman9-Regular', 'LMRoman9-Bold', 'LMRoman9-Italic', 'LMRoman8-Regular', 'LMRoman8-Bold',
    'LMRomanCaps10-Regular',
}


def abstract_count(document):
    text = (OUT / f'{document}.tex').read_text()
    abstract = re.search(r'\\begin\{abstract\}\s*(.*?)\\end\{abstract\}', text, re.S).group(1)
    abstract = re.sub(r'\$\$.*?\$\$|\$[^$]+\$', ' MATH ', abstract, flags=re.S)
    abstract = re.sub(r'\\[A-Za-z]+\*?', ' ', abstract)
    return len(re.findall(r"[A-Za-z]+(?:[’'\-][A-Za-z]+)*|\bMATH\b", abstract))


def font_report(document):
    output = subprocess.check_output(['pdffonts', str(OUT / f'{document}.pdf')], text=True)
    (OUT / 'logs' / f'{document}-fonts.txt').write_text(output)
    entries = []
    for line in output.splitlines():
        if not re.match(r'^[A-Z0-9]+\+', line):
            continue
        fields = line.split()
        name = re.sub(r'^[A-Z0-9]+\+', '', fields[0])
        assert name in ALLOWED_FONTS, (document, name)
        assert fields[-5:-2] == ['yes', 'yes', 'yes'], (document, line)
        entries.append(name)
    return sorted(set(entries))


def document_report(document):
    log = (OUT / 'logs' / f'{document}.log').read_text()
    pdf_info = subprocess.check_output(['pdfinfo', str(OUT / f'{document}.pdf')], text=True)
    pages = int(re.search(r'(?m)^Pages:\s+(\d+)', pdf_info).group(1))
    subprocess.run(['pdftotext', '-layout', str(OUT / f'{document}.pdf'), str(OUT / 'logs' / f'{document}-text.txt')], check=True)
    overfull = [float(n) for n in re.findall(r'Overfull \\[hv]box \(([-0-9.]+)pt too (?:wide|high)\)', log)]
    return {
        'pages': pages,
        'abstract_words': abstract_count(document),
        'fatal_errors': len(re.findall(r'(?m)^! |==> Fatal error', log)),
        'undefined_references': len(re.findall(r'Reference .*undefined|There were undefined references|LaTeX failed to resolve', log)),
        'undefined_citations': len(re.findall(r'Citation .*undefined|There were undefined citations', log)),
        'duplicate_destinations': len(re.findall(r'destination with the same identifier|multiply defined', log)),
        'missing_glyphs': len(re.findall(r'Missing character:', log)),
        'font_shape_substitutions': len(re.findall(r'LaTeX Font Warning: Font shape', log)),
        'rerun_warnings': len(re.findall(r'Rerun to get cross-references right|LaTeX Warning: Rerun|Latex Warning: Rerun', log)),
        'overfull_boxes': overfull,
        'overfull_hboxes': len(re.findall(r'Overfull \\hbox', log)),
        'overfull_vboxes': len(re.findall(r'Overfull \\vbox', log)),
        'underfull_hboxes': len(re.findall(r'Underfull \\hbox', log)),
        'underfull_vboxes': len(re.findall(r'Underfull \\vbox', log)),
        'embedded_latin_modern_fonts': font_report(document),
        'bytes': (OUT / f'{document}.pdf').stat().st_size,
        'sha256': hashlib.sha256((OUT / f'{document}.pdf').read_bytes()).hexdigest(),
    }


reports = {document: document_report(document) for document in DOCS}
papers = json.loads((ROOT / 'work/phase8/declaration-locations.json').read_text())
assert len(papers['checks']) == 45
assert papers['commit'] == '72fead102f663d5c7a407964a13dc0cf9d977207'
companion = json.loads((ROOT / 'work/phase8/companions-lean4.35/validation.json').read_text())
assert companion['counts'] == {'companions': 12, 'axiom_reports': 92, 'unexpected_axiom_reports': 0}
lint = json.loads((OUT / 'LINT-REVIEW.json').read_text())
assert all(row['warnings_after_documented_scope'] == 0 for row in lint['documents'])

paper = (OUT / 'paper.tex').read_text()
compact = re.sub(r'\s+', '', paper)
rh = re.search(r'\\begin\{theorem\}\\label\{thm:rh\}(.*?)\\end\{theorem\}', paper, re.S)
assert rh
assert '\\zeta(s)=0$' in rh.group(1) and '$s\\neq1$' in rh.group(1) and '$s\\neq-2(n+1)$' in rh.group(1)
assert 'There is no additional requirement that $s$ belong to the critical strip' in rh.group(1)
assert '\\operatorname{Re}s=\\frac12' in rh.group(1)
B = chr(92)
assert B+'frac{m'+B+'mathrm{rem}_{'+B+'rmexplicit}}{maT}' in compact
assert B+'frac{('+B+'logb)^2'+B+'mathfrakB}{maT}' in compact
assert 'm'+B+'MainRemainder(D)'+B+'le('+B+'logb)^2'+B+'mathfrakB.' in compact
assert '\\varepsilon<1/100' in paper
assert '\\mathrm{rem}_{\\rm explicit}' in paper
assert 'This function is not a gamma-completed Dirichlet function' in paper
assert B+'prod_{p'+B+'midN}(1-p^{-1})' in compact
assert not re.search(r'\b(?:CHECKED|EXPLAINED|INFERRED|UNVERIFIED|Crossref)\b|Phase [0-9]|source audit', paper)

source = (OUT / 'derivations.tex').read_text()
assert B+'|c_{'+B+'mathfrak M,'+B+'nu}'+B+'|^2=C'+B+','+B+'Pi_{'+B+'mathfrak M,'+B+'nu}(e)' in source
assert '$A=B+2e$' in source or 'A=B+2e' in source
assert '\\kappa\\ne0' not in (ROOT / 'work/phase8/exchange-fragment.tex').read_text()
assert '\\label{supp:spine-A}' in source and '\\label{supp:spine-B}' in source
assert len(set(re.findall(r'\\label\{([^}]+)\}', source))) == len(re.findall(r'\\label\{([^}]+)\}', source))
assert 'Extracurricular' not in source and '\\paragraph{Component:' not in source

for document, report in reports.items():
    limit = 150 if document == 'paper' else 100
    assert 0 < report['abstract_words'] <= limit, (document, report['abstract_words'])
    assert all(value <= 1.0 for value in report['overfull_boxes']), report['overfull_boxes']
    for key in ['fatal_errors', 'undefined_references', 'undefined_citations', 'duplicate_destinations', 'missing_glyphs', 'font_shape_substitutions', 'rerun_warnings']:
        assert report[key] == 0, (document, key, report[key])
assert reports['referees']['pages'] == 2

validation = {
    'schema': 'phase8-document-validation-1',
    'passed': True,
    'documents': reports,
    'lean_companions': companion,
    'declaration_location_checks': {'count': 45, 'commit': papers['commit'], 'passed': True},
    'statement_fidelity_checks': [
        'The zeta theorem excludes the pole at 1 and the negative even zeros without adding a critical-strip hypothesis.',
        'Dirichlet half-plane and critical-line statements use arbitrary characters at every nonzero modulus; primitivity is only a specialization.',
        'The prime-error formula includes the full positive denominator maT and the signed polar-window residual.',
        'The regularized principal function is distinguished from both ordinary L-functions and gamma completions.',
        'The exchange-normalization calculation preserves complementary ranks/signs, nonzero common L-value factor and the distinction from the possibly zero sequential square-law scalar.',
    ],
    'review_boundary': 'The local document review is not independent mathematical referee approval. Formal certification applies to the pinned Lean development and the usual three foundational axioms, not to a new standalone ordinary-mathematical proof of every imported argument.',
}
(OUT / 'VALIDATION.json').write_text(json.dumps(validation, indent=2) + '\n')

rows = '\n'.join(
    f'{document} & {reports[document]["pages"]} & {reports[document]["abstract_words"]} & '
    f'{len(reports[document]["overfull_boxes"])} & {reports[document]["missing_glyphs"]} & '
    f'{reports[document]["undefined_references"] + reports[document]["undefined_citations"]} \\\\'
    for document in DOCS)
quality = r'''\section{Quality measurements}

The final documents were compiled independently with LuaLaTeX. Cross-references and citations resolve within each document. No document has a fatal error, duplicate destination, missing glyph, font-shape substitution, unresolved rerun warning, or overfull box greater than $1$ point in either direction. Every PDF font is embedded and belongs to Latin Modern Roman, Latin Modern Math or Latin Modern Mono. Word counts below treat each inline or displayed mathematical span as one word.

\begin{center}\small
\begin{tabular}{lrrrrr}
\toprule
Document & Pages & Abstract words & Overfull $>1$ pt & Missing glyphs & Undefined refs.\ and cites. \\
\midrule
''' + rows + r'''
\bottomrule
\end{tabular}
\end{center}

The referee note occupies exactly two pages. The paper's abstract is within 150 words; each supplementary abstract is within 100 words. The complete text of all four PDFs was extracted successfully. Central statements and representative pages were inspected after rendering, not merely inferred from a compiler exit status. The extraction files and font reports are retained with the build logs.

All 45 declaration names and source starting lines were checked against the pinned source revision. Source paths and exact line identifiers in their links use that same revision. All twelve mathematical companion files were also recompiled with Lean 4.35.0 and the pinned Mathlib environment. They produced 92 axiom reports, with no unexpected axiom and no \texttt{sorryAx}. This is separate from the successful complete build of the pinned compact project.

Chk\TeX{} version 1.7.10 was run with its explicit local resource file. All findings are retained in unfiltered logs. Optional typographic preferences are suppressed only for the documented categories in \texttt{LINT-REVIEW.json}; every remaining diagnostic after that scoped review is a build failure. This is a scoped TeX lint check, not an independent mathematical proof review.
'''
(ROOT / 'work/phase8/quality.tex').write_text(quality)
print(json.dumps({'documents': {k: {'pages': v['pages'], 'abstract_words': v['abstract_words']} for k, v in reports.items()}, 'passed': True}, indent=2))
