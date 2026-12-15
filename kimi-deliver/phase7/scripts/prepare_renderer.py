"""Adapt the Phase 6 renderer while retaining it as legacy, never resetting grades."""
from pathlib import Path
import re

p = Path('work/phase7/render_paper.py')
try:
    s = p.read_text()
except FileNotFoundError:
    s = Path('work/phase6/render_paper.py').read_text()
s = s.replace('PHASE6_WORK', 'PHASE7_WORK').replace('work/phase6', 'work/phase7')
s = s.replace("assert counts == {'EXPLAINED': 11, 'CHECKED': 27, 'INFERRED': 7}", "assert sum(counts.values()) == 45 and set(counts).issubset({'EXPLAINED', 'CHECKED', 'INFERRED'})")
start = s.index('def coverage():')
end = s.index('def landmines():')
s = s[:start] + '''def coverage():
    out = [r"""\\appendix
\\section{Current grade audit and thirteen-hypothesis comparison}\\label{sec:grades}
The labels describe this project's exposition. They do not alter the proof status of a Lean declaration. The earlier correction record is retained as provenance; the current grades and repairs are in the chapters and evidence supplement.
""", report_body('work/phase7/GRADE-REAUDIT.md', '## Standard and outcome'),
       report_body('work/phase7/RUBINSTEIN-V2-13.md', '## Status, scope, and exact versions')]
    return '\\n'.join(out)


def coverage_rows():
    out = [r"""\\clearpage
\\section{Coverage against external expositions}\\label{sec:coverage}
These comparisons are self-review, not another kernel verification or independent acceptance. Exact compact-object matching is tested separately from thematic resemblance. The complete multidocument table is in the Phase 7 evidence supplement.
""", r'\\begingroup\\setlength{\\tabcolsep}{2pt}\\scriptsize', r'\\begin{longtable}{>{\\raggedright\\arraybackslash}p{.15\\linewidth}>{\\raggedright\\arraybackslash}p{.11\\linewidth}>{\\raggedright\\arraybackslash}p{.37\\linewidth}>{\\raggedright\\arraybackslash}p{.31\\linewidth}}', '\\n']
    out.append(table_row(['Entry', 'Current', 'Rubinstein zeta v2', 'Outline v1.5.14 and v1.5.15']))
    out.append(r'\\midrule\\endhead'+'\\n')
    for r in COV:
        out.append(table_row([r['label'], r['current_grade'], r['rubinstein_zeta_v2'], r['rubinstein_outline_v1_5_14_and_1_5_15']]))
    out.append(r'\\end{longtable}\\endgroup\\normalsize'+'\\n')
    return '\\n'.join(out)


''' + s[end:]
start = s.index('def limitations():')
end = s.index('def insert(body):')
s = s[:start] + '''def limitations():
    return r"""\\clearpage
\\section{Source availability and verification limits}
The attached `06-what-understanding-means.md`, Rubinstein zeta v2 and outline v1.5.15 have now been read. Older Phase 6 records saying that these were unavailable are historical only. Section 3 of the first document opens: \\emph{Every step in the paper gets these eight parts, in this order. A step is EXPLAINED only when all eight are present; CHECKED remains the lower grade "prose matches the Lean".} That is the promotion rule used here.
""" + r"""\\subsection{Textbook comparisons still pending}

Two exact primary Montgomery and Vaughan comparisons remain PENDING: Corollary 11.19 for `spine-data` and Lemma 15.1 for `spine-landau`. The official 58-page preview confirms the book and lists Section 15.1 at page 463, but does not carry either required statement. No primary-book wording has been reconstructed from secondary texts or memory. See the Phase 7 attribution report for precise local hypotheses to compare.

\\subsection{Local checks and global limits}

The pinned project requests Lean 4.35.0 and has not been replayed locally. Focused new arithmetic checks use Lean 4.33.1, commit \\texttt{819816b2e0a3bf405af45ae5c7af2491d8f5bee6}; they are module-independent and do not recheck the compact project. The source documented 24 GB RAM allowance and the approximately 15 GiB available here explain why the global replay was not attempted in this phase.

All grades and comparisons are self-review, not independent referee approval. Every unexpanded residual and every outside deep input is named in the Phase 7 reports and referee packet, together with the exact declaration used at the selected dependency level. No external theorem name alone closes a local entry. No Prove2Me writes or authentication imports occurred.

`chktex` is unavailable, not passed. PDF build and source scans are not semantic certification. Phase 4 through Phase 6 reports remain preserved unchanged in evidence rather than being rewritten as current results.
"""


''' + s[s.index('def bibliography():'):]
start = s.index('def bibliography():')
end = s.index('def insert(body):')
s = s[:start] + '''def bibliography():
    return r"""\\clearpage
\\begin{thebibliography}{99}
\\bibitem{Sernau}
L. Sernau with colleagues at Anthropic and Claude, \\emph{GRH for Dirichlet $L$-functions, in Lean 4}. Compact edition, commit \\texttt{72fead102f663d5c7a407964a13dc0cf9d977207}, 25 November 2026. \\url{https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207}.

\\bibitem{Banks}
W. D. Banks, \\emph{The Alpoge-Claude proof of the Riemann Hypothesis}. arXiv:2612.09198v1, 5 December 2026. \\url{https://arxiv.org/abs/2612.09198v1}.

\\bibitem{RubinsteinOutline}
M. O. Rubinstein, \\emph{An outline of the shortened proof of the Riemann Hypothesis}. Version 1.5.15, 11 December 2026, with the older local v1.5.14 PDF and TeX used for comparison. \\url{https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/}.

\\bibitem{RubinsteinZeta}
Claude Fable 5.2, Codex Astra 6.2 and Gemini Carbon at the behest of M. O. Rubinstein, \\emph{The Alpoge-Claude proof of the Riemann hypothesis explained for the Riemann zeta function}. Version 2, working draft 22 November 2026, revised 9 December 2026. \\url{https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf}.

\\bibitem{Adriazola}
J. Adriazola, \\emph{RH-Alpoge-Reconstruction}. Revision \\texttt{4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb}, with manuscript and audit documents kept distinct. \\url{https://github.com/jimjamzola/RH-Alpoge-Reconstruction}.

\\bibitem{MV}
H. L. Montgomery and R. C. Vaughan, \\emph{Multiplicative Number Theory I: Classical Theory}. The contents and metadata in the official preview were checked; the required exact Corollary 11.19 and Lemma 15.1 statements were not obtained, so both comparisons remain pending.

\\end{thebibliography}
"""


''' + s[end:]
s = s.replace('% Generated Phase 6 main paper.', '% Generated Phase 7 main paper.')
s = s.replace('Phase 4 through Phase 6', 'Phase 4 through Phase 7')
# Retain the supplied Phase 7 revision date.
s = s.replace('11 EXPLAINED entries, 27 CHECKED entries and 7 INFERRED entries', 'PHASE7_COUNTS_PLACEHOLDER')
s = s.replace("text = PREAMBLE.replace('work/phase7/paper', WORK.relative_to(ROOT).as_posix() + '/paper')", "text = PREAMBLE.replace('work/phase7/paper', WORK.relative_to(ROOT).as_posix() + '/paper')\n    text = text.replace('PHASE7_COUNTS_PLACEHOLDER', f\"{counts['EXPLAINED']} EXPLAINED entries, {counts['CHECKED']} CHECKED entries and {counts['INFERRED']} INFERRED entries\")")
p.write_text(s)

e = Path('work/phase7/render_evidence.py')
try:
    ev = e.read_text()
except FileNotFoundError:
    ev = Path('work/phase6/render_evidence.py').read_text()
ev = ev.replace('work/phase6', 'work/phase7').replace('Phase 4 to 6', 'Phase 4 to 7').replace('Phase 6 evidence', 'Phase 7 evidence')
ev = ev.replace('phase6-supplement', 'phase7-supplement')
ev = ev.replace('attached_phase7_extras_marker', 'attached_phase7_extras_marker')
# Phase 7 bundle has the frozen Phase 6 supplement as a separate fourth component.
ev = ev.replace('Its three components are deliberately ordered', 'Its four components are deliberately ordered')
ev = ev.replace("\\item The present Phase 7 evidence supplement: source provenance, corrected grade audit, residual work, all 45 coverage rows, the current JustRH hypothesis comparison, and full new explanatory reports.",
 "\\item The preserved Phase 6 supplement, 42 pages, included unchanged as a PDF.\n\\item The new Phase 7 supplement: read sources, all thirteen hypotheses, outline comparison, eight-part repairs, residuals, deep-input ledger and referee questions.")
ev = ev.replace("External papers are read only in the exact obtained versions. Rubinstein's zeta v2 and shortened-outline v1.5.15 were not obtained, so no thirteen-hypothesis v2 audit is claimed. `docs/06` was not found and is not described as read. The remaining attribution tasks are explicitly pending.",
 "External papers are read only in the exact obtained versions. The attached zeta v2 and shortened outline v1.5.15 are now read, and all thirteen v2 hypotheses are compared against compact. The attached `06-what-understanding-means.md` was also read. The earlier Phase 6 supplement remains a historical record of the period before these documents were obtained. Two textbook attributions remain pending.")
ev = ev.replace('The accepted Phase 5 main paper starts after this cover. The accepted Phase 5 blueprint follows. The Phase 6 supplement contains',
 'The accepted Phase 5 main paper starts after this cover. The preserved Phase 5 blueprint follows. The unchanged Phase 6 supplement follows that. The new Phase 7 supplement contains')
ev = ev.replace("the new Phase 7 evidence supplement. The earlier documents retain their own grades. The supplement corrects the current exposition status to 11 EXPLAINED, 27 CHECKED and 7 INFERRED. No external source's missing version is inferred.",
 "the new Phase 7 evidence supplement. Earlier documents retain their own grades, and Phase 6 material is retained unchanged. The current exposition status and all thirteen v2 hypothesis verdicts are reported separately. No external source's unavailable version is inferred.")
ev = ev.replace("body += '\\n' + R.coverage() + '\\n' + '\\n' + R.coverage_rows() + '\\n' + R.landmines() + '\\n'",
 "body += '\\n' + R.landmines() + '\\n'")
ev = ev.replace('\\section{Rubinstein v2: unavailable hypothesis list}', '\\section{Phase 6 historical limitation: unavailable v2 hypothesis list}')
ev = ev.replace("['checks/numerical.py', 'checks/numerical.json', 'checks/SpineBChecks.lean', 'checks/OneSidedChecks.lean', 'checks/SpineBChecks-attempt1.log']",
 "['checks-legacy/numerical.py', 'checks-legacy/numerical.json', 'checks-legacy/SpineBChecks.lean', 'checks-legacy/OneSidedChecks.lean', 'checks-legacy/SpineBChecks-attempt1.log']")

# Keep older historical reports, then add the now-read sources and Phase 7 verdicts.
needle = "body += '\\\\section{Errata to earlier exposition}\\\\n' + full('work/phase7/ERRATA.md') + '\\\\n'"
# More robust exact line insertion before the checks records.
marker = next((line for line in ev.splitlines() if line.startswith('body +=') and 'Local proof-check records' in line), '')
ex = r'''body += '\n\\\\section{Phase 7: corrected source availability and hypothesis audit}\n' + full('work/phase7/reports/SOURCE-REVISIONS.md') + '\n'
body += '\n\\\\section{Rubinstein v2: all thirteen hypotheses}\n' + full('work/phase7/RUBINSTEIN-V2-13.md') + '\n'
body += '\n\\\\section{Outline v1.5.15 compared with v1.5.14}\n' + full('work/phase7/reports/OUTLINE-V1.5.15.md') + '\n'
body += '\n\\\\section{Full Phase 7 crosswalk}\n' + full('work/phase7/COVERAGE.md') + '\n'
body += '\n\\\\section{Phase 7 attribution tasks}\n' + full('work/phase7/reports/ATTRIBUTION.md') + '\n'
for report in sorted((WORK / 'promotions').glob('*.report.md')):
    body += '\n\\\\section{Complete Phase 7 explanatory report}\n' + full(str(report.relative_to(ROOT))) + '\n'
for report in sorted((WORK / 'residuals').glob('*.report.md')):
    body += '\n\\\\section{Phase 7 residual investigation}\n' + full(str(report.relative_to(ROOT))) + '\n'
for filename in ['STATUS.md', 'GAPS.md', 'DEEP-INPUTS.md', 'REFEREE-PACKET.md']:
    if (WORK / 'reports' / filename).exists():
        body += '\n\\\\section{Phase 7 status and referee inputs}\n' + full(str((WORK / 'reports' / filename).relative_to(ROOT))) + '\n'
'''
if marker and 'SOURCE-REVISIONS.md' not in ev:
    ev = ev.replace(marker, ex + marker)
# Do not alter the actual revision date in imported evidence boilerplate.
e.write_text(ev)
print('Phase 7 renderer prepared')
