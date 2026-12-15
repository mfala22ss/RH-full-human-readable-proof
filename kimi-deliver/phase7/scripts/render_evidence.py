import re
from pathlib import Path
import render_paper as R

ROOT = R.ROOT
WORK = R.WORK
OUT = WORK / 'evidence'
OUT.mkdir(exist_ok=True)


def escape_prose_underscores(text):
    return R.escape_prose_underscores(text)


def input_path(path):
    if path.startswith('deliver/phase5/'):
        candidate = WORK / 'legacy' / Path(path).name
        if candidate.exists():
            return candidate
    source = ROOT / path
    if not source.exists() and path.startswith('work/phase7/'):
        candidate = WORK / 'reports' / Path(path).name
        if candidate.exists():
            return candidate
    return source


def full(path):
    return escape_prose_underscores(R.markdown_to_tex(input_path(path).read_text()))


body = r'''
\section*{How to read this record}
\addcontentsline{toc}{section}{How to read this record}
This is a combined evidence record, not a new proof or an independent referee report. Its four components are deliberately ordered so that earlier frozen evidence cannot be confused with the corrected current status.

\begin{enumerate}
\item The original accepted Phase 5 main paper, 135 pages, included unchanged as a PDF.
\item The original accepted Phase 5 blueprint, 127 pages, also included unchanged.
\item The preserved Phase 6 supplement, 42 pages, included unchanged as a PDF.
\item The new Phase 7 supplement: read sources, all thirteen hypotheses, outline comparison, eight-part repairs, residuals, deep-input ledger and referee questions.
\end{enumerate}

External papers are read only in the exact obtained versions. The attached zeta v2 and shortened outline v1.5.15 are now read, and all thirteen v2 hypotheses are compared against compact. The attached `06-what-understanding-means.md` was also read. The earlier Phase 6 supplement remains a historical record of the period before these documents were obtained. Two textbook attributions remain pending.

All new local Checks in this supplement use Lean 4.33.1 unless explicitly identified otherwise. The pinned compact project specifies Lean 4.35.0 and was not replayed globally. Failed and rejected small checks are included next to their corrections. No Prove2Me writes were made.
'''

body += '\n\\section{Source register}\n' + full('work/phase7/SOURCES.md') + '\n'
body += '\n\\section{Grade re-audit}\n' + full('work/phase7/GRADE-REAUDIT.md') + '\n'
body += '\n\\section{Current attribution ledger}\n' + full('work/phase7/ATTRIBUTION.md') + '\n'
body += '\n\\section{Residual work}\n' + full('work/phase7/RESIDUAL-WORK.md') + '\n'
body += '\n' + R.landmines() + '\n'
body += '\n\\section{Phase 6 historical limitation: unavailable v2 hypothesis list}\n' + full('work/phase7/RUBINSTEIN-V2-HYPOTHESES.md') + '\n'
body += '\n\\section{Expanded data construction}\n'
body += full('deliver/phase5/spine-data.report.md') + '\n'
body += '\n\\section{Expanded chain-volume factorization}\n'
body += full('deliver/phase5/spine-volume.report.md') + '\n'
body += '\n\\section{Theorem B: enough forms}\n' + full('work/phase7/spine-B.report.md') + '\n'
body += '\n\\section{One-sided prime-error bound}\n' + full('work/phase7/spine-one-sided.report.md') + '\n'
body += '\n\\section{Errata to earlier exposition}\n' + full('work/phase7/ERRATA.md') + '\n'
body += '\n\\\\section{Phase 7: corrected source availability and hypothesis audit}\n' + full('work/phase7/reports/SOURCE-REVISIONS.md') + '\n'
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
body += '\n\\section{Local proof-check records}\n'
body += r'''
The following numerical script was run successfully. Its two rejected small-check attempts and their causes are recorded in the residual report. The final two Lean files compile with empty logs under Lean 4.33.1. No `sorry`, `admit` or `native_decide` occurs in them.
'''+ '\n'
for filename in ['checks-legacy/numerical.py', 'checks-legacy/numerical.json', 'checks-legacy/SpineBChecks.lean', 'checks-legacy/OneSidedChecks.lean', 'checks-legacy/SpineBChecks-attempt1.log']:
    body += '\n\\subsection*{\\detokenize{' + filename + '}}\n'
    body += '\\begin{Verbatim}[breaklines=true,breakanywhere=true]\n' + (WORK / filename).read_text() + '\n\\end{Verbatim}\n'
body += '\n\\end{document}\n'

preamble = r'''\documentclass[11pt,reqno]{amsart}
\usepackage[a4paper,margin=23mm]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{mathrsfs,booktabs,longtable,array,tabularx}
\usepackage{graphicx,enumitem,seqsplit}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\usepackage{unicode-math}
\usepackage{xurl}
\usepackage{fvextra}
\setmainfont{TeX Gyre Pagella}
\setmathfont{Latin Modern Math}
\setmonofont{DejaVu Sans Mono}
\theoremstyle{plain}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{remark}[theorem]{Remark}
\providecommand{\lean}[1]{}
\providecommand{\uses}[1]{}
\setlist{nosep,leftmargin=2.2em}
\setdescription{font=\normalfont\bfseries}
\allowdisplaybreaks[1]
\setlength{\emergencystretch}{3em}
\setlength{\parskip}{.4em}
\setlength{\parindent}{1.7em}
\numberwithin{equation}{section}
\hypersetup{pdftitle={Phase 4 to 7 derivations and evidence},pdfauthor={Meshaal Alenezi with AI assistance},pdfsubject={Phase 4 to 7 derivations and evidence},pdfkeywords={Lean, automorphic forms, heights, source audit}}
\title[Phase 4 to 7 derivations and evidence]{Phase 4 to 7 derivations and evidence\\[5pt]
\large Exact source versions, corrected grades, residuals and validation}
\author{Meshaal Alenezi with AI assistance}
\date{15 December 2026}
\thanks{This supplement accompanies the unchanged accepted Phase 5 paper and blueprint. All new exposition verdicts are self-review, not independent referee approval. No Prove2Me write was made.}
\begin{document}
\maketitle
\tableofcontents
\clearpage
'''
text = preamble + body
volume_source = input_path('deliver/phase5/spine-volume.report.md').read_text().splitlines()
start = next(i for i, line in enumerate(volume_source) if line.startswith(' \\delta_\\vartheta='))
needle = '\n'.join(volume_source[start:start + 3])
aligned = '\n'.join([r'\begin{aligned}', needle.splitlines()[0].replace('=', '&=', 1) + chr(92) * 2, needle.splitlines()[1].replace('=', '&=', 1) + chr(92) * 2, needle.splitlines()[2].replace('=', '&=', 1), r'\end{aligned}'])
assert needle in text
text = text.replace(needle, aligned)
text = re.sub(r'(?m)^\\\\(?=section)', r'\\', text)
text = text.replace('𝔷', 'z').replace('𝔮', 'q').replace('𝔪', 'M').replace('𝔠', 'c').replace('𝒥', 'J').replace('ℓ', 'l').replace('ℳ', 'M').replace('₀', '0').replace('⧸', '/')
text = re.sub(r'\\tag\{([^{}]+)\}', lambda m: r'\\qquad\\text{(' + m.group(1).replace('_', r'\_') + ')}', text)
def escape_hash(match):
    i = match.start(); j = i - 1
    while j >= 0 and text[j] == '\\':
        j -= 1
    return '#' if (i - 1 - j) % 2 else r'\#'
text = re.sub('#', escape_hash, text)
text = text.replace('—', '-').replace('–', '-').replace('--', '-')
text = text.replace('Alpogre', 'Alpöge').replace('Alpoge', 'Alpöge')
text = text.replace('.fst ..).', '.fst ..)$.')
text = R.escape_prose_underscores(text)
text = R.tt(text)
# An inserted section title uses only a literal short title, no macros.
text = R.normalize_seqsplit_to_verb(text)
text = R.break_detokenized_identifiers(text)
text = R.normalize_camel_math_names(text)
text = R.escape_percent_signs(text)
(OUT / 'phase7-supplement.tex').write_text(text)
print('wrote evidence source in', OUT)

cover = r'''
\documentclass[11pt]{amsart}
\usepackage[a4paper,margin=28mm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage[colorlinks=true,linkcolor=blue,urlcolor=blue]{hyperref}
\hypersetup{pdftitle={Phase 4 to 7 derivations and evidence},pdfauthor={Meshaal Alenezi with AI assistance}}
\title{Derivations supporting the compact RH and Dirichlet GRH proof}
\author{Meshaal Alenezi with AI assistance}
\date{15 December 2026}
\begin{document}
\maketitle
\begin{abstract}
This file bundles the accepted 135-page Phase 5 main paper, the accepted 127-page Phase 5 blueprint, and the new Phase 7 evidence supplement. Earlier documents retain their own grades, and Phase 6 material is retained unchanged. The current exposition status and all thirteen v2 hypothesis verdicts are reported separately. No external source's unavailable version is inferred. All new review is self-review, not independent referee approval. The compact 4.35.0 project is not replayed locally, and no Prove2Me writes were made.
\end{abstract}
\tableofcontents
\clearpage
\section*{Contents of this record}
The accepted Phase 5 main paper starts after this cover. The preserved Phase 5 blueprint follows. The unchanged Phase 6 supplement follows that. The new Phase 7 supplement contains its source register, corrected grade and attribution ledgers, remaining residuals, 45-row external coverage map, complete current JustRH hypothesis comparison, expanded reports, errata and local validation records.
\end{document}
'''
(OUT / 'cover.tex').write_text(cover)
