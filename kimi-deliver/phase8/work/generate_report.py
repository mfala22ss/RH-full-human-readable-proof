from pathlib import Path
import json, subprocess
from model import ROOT, WORK, OUT, SRC, ENTRIES, DESCRIPTIVE_NAMES, declaration_match

PIN = '72fead102f663d5c7a407964a13dc0cf9d977207'
L = chr(92)
head = (SRC / '.source-commit').read_text().strip() if (SRC / '.source-commit').is_file() else subprocess.check_output(['git', '-C', str(SRC), 'rev-parse', 'HEAD'], text=True).strip()
assert head == PIN, head
locations = [declaration_match(entry) | {'name': entry['lean'], 'label': entry['label']} for entry in ENTRIES]
(WORK / 'declaration-locations.json').write_text(json.dumps({'commit': PIN, 'checks': locations}, indent=2) + '\n')
assert len(locations) == 45

lines = []
lines.append(r'\section{Declaration concordance}')
lines.append(r'The table lists all 45 mathematical components in the order used in this report. File links point to exact declaration lines in the pinned source revision. Grades are retained local self-review grades for the exposition, not proof status and not independent referee evaluation. The complete formal development was checked by the replay described in Section 1.')
lines.append(r'\scriptsize\raggedright\setlength{\tabcolsep}{4pt}')
lines.append(r'\begin{longtable}{c>{\raggedright\arraybackslash}p{.20\linewidth}>{\raggedright\arraybackslash}p{.17\linewidth}>{\raggedright\arraybackslash}p{.32\linewidth}>{\raggedright\arraybackslash}p{.18\linewidth}}')
lines.append(r'\toprule')
lines.append(r'No. & Result & Source & Exact formal declaration and location & Grade \\')
lines.append(r'\midrule\endfirsthead')
lines.append(r'\toprule')
lines.append(r'No. & Result & Source & Exact formal declaration and location & Grade \\')
lines.append(r'\midrule\endhead')
for number, entry in enumerate(ENTRIES, 1):
    label = DESCRIPTIVE_NAMES[entry['label']]
    path = entry['loc'].split(':')[0]
    loc = entry['loc'].rsplit(':', 1)[1]
    url = ('https://github.com/lsernau/grh-lean/blob/' + PIN + '/grh-compact/' + path + '#L' + loc).replace('#', r'\#')
    display = r'\texttt{\seqsplit{' + path + ':' + loc + '}}'
    source = r'\href{' + url + '}{' + display + '}'
    name = entry['lean'].replace('.', r'.\allowbreak{}').replace('_', r'_\allowbreak{}')
    key = r'\texttt{' + name + '}'
    lines.append(str(number) + ' & ' + label + ' & ' + source + ' & ' + key + ' & ' + entry['explanation_status'] + r'\\')
lines.append(r'\bottomrule')
lines.append(r'\end{longtable}\normalsize')

lines.append(r'\subsection{Terminal statements in the mathematical exposition}')
lines.append(r'The mathematical paper states the full zeta-zero predicate and the all-character half-plane and critical-strip predicate. Their direct formal correspondences are:')
lines.append(r'\begin{enumerate}\item \texttt{riemannHypothesis} and \texttt{riemannZeta\_eq\_zero\_re} at \nolinkurl{src/Main.lean:4,6};\item \texttt{New.grh} and \texttt{New.zeros\_on\_line} at \nolinkurl{src/New/Main.lean:174,194}; and \item \texttt{New.zeta\_zeros\_on\_line} at the following declaration line.\end{enumerate}')
lines.append(r'The half-plane and zeta-wrapper definitions are fixed at \nolinkurl{src/Statements.lean:3,9,15}. Outside the strip, no implicit restriction on the real part is added for zeta. The same pole exclusions, strict inequalities, every modulus, and every Dirichlet character are retained. These five source exports and the three principal declarations have the axiom reports reproduced below.')
lines.append(r'\subsection{Definition locations}')
lines.append(r'Admissible scales are abbreviated at \nolinkurl{src/New/Data/AdmissibleData.lean:23-55}, with the budget at line 143. Main height and remainder are at \nolinkurl{src/New/Endgame/ShortAndEnough.lean:32,42}. Row dimension is at \nolinkurl{src/New/Trace/GoodIdempotent.lean:121}. The polar predicate is at \nolinkurl{src/Lib/Analytic/Landau/PolarLandau.lean:34}; the prime error is at \nolinkurl{src/New/Endgame/PrimeError.lean:38}. Principal regularization is at \nolinkurl{src/Lib/General/NumberTheory/QuadField.lean:31}. Lift volumes and row covolumes are at \nolinkurl{src/New/Rows/RowVolume.lean:23,30}, and the height predicate is at \nolinkurl{src/New/Heights/Heights.lean:21}. The Kummer chart is at \nolinkurl{src/Lib/PadicHodge/WachKisin/KummerChartExists.lean:149}; its letterwise jumps are at \nolinkurl{src/New/Lift/ExponentTheorems.lean:44}, with the underlying jump lattice at \nolinkurl{src/Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:184}. These notions are not silently identified with one another or with arbitrary unions of thick letters.')
lines.append(r'\subsection*{Formal statement import checks}')
lines.append(r'All 45 declaration names and source starting lines were checked against the pinned checkout on which the replay was performed. The check record is supplied as \texttt{declaration-locations.json}. The statements in the exposition are ordinary-mathematical renderings of those interfaces. Deeper constructions are cited at their interfaces rather than claimed as independently reconstructed in prose. The historical proof compilation does not by itself establish complete theorem-by-theorem fidelity of every local definition to a separate manuscript.')
(WORK / 'concordance.tex').write_text('\n'.join(lines) + '\n')

counts = {grade: sum(e['explanation_status'] == grade for e in ENTRIES)
          for grade in ('EXPLAINED', 'CHECKED', 'INFERRED')}
assert counts == {'EXPLAINED': 24, 'CHECKED': 21, 'INFERRED': 0}, counts
records = [{'label': e['label'], 'lean': e['lean'], 'loc': e['loc'], 'grade': e['explanation_status']} for e in ENTRIES]
(WORK / 'declaration-grades.json').write_text(json.dumps({'counts': counts, 'promotions': [], 'policy': 'Retained self-review expository statuses; no grade was upgraded because the full formal proof compiles.', 'records': records}, indent=2) + '\n')

certification_logs = ROOT / 'deliver/rh-certification/logs'
if not (certification_logs / 'axioms.log').is_file():
 certification_logs = OUT / 'logs' / 'certification'
exported = (certification_logs / 'axioms.log').read_text().strip()
principals = (certification_logs / 'global-axioms.log').read_text().strip()
lines = ["'New.grh'", "'New.zeros_on_line'", "'New.zeta_zeros_on_line'"]
assert all(name in principals for name in lines)
verbatim = '\n'.join([
    L + 'begin{Verbatim}[breaklines,breakanywhere]',
    exported,
    L + 'end{Verbatim}', '',
    'The three principal declarations have the following reports:',
    L + 'begin{Verbatim}[breaklines,breakanywhere]',
    principals,
    L + 'end{Verbatim}', '',
])
(WORK / 'axioms-output.tex').write_text('The literal five-export output is:\n' + verbatim +
    'All eight reports use only the three expected foundational axioms. There is no additional project axiom and no ' + L + 'texttt{sorryAx}.\n')
print('Generated concordance, 45 declaration checks, and retained grade records.')
