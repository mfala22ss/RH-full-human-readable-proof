import re
from pathlib import Path
import render_paper as R

ROOT = R.ROOT
WORK = R.WORK
OUT = WORK / 'evidence'
OUT.mkdir(exist_ok=True)


def escape_prose_underscores(text):
    out = []
    in_math = False
    in_code = False
    in_verbatim = False
    i = 0
    while i < len(text):
        if text.startswith(chr(92) + 'begin{verbatim}', i):
            in_verbatim = True
        elif text.startswith(chr(92) + 'end{verbatim}', i):
            in_verbatim = False
        if text.startswith(chr(92) + '[', i) or text.startswith(chr(92) + '(', i):
            in_math = True
        elif text.startswith(chr(92) + ']', i) or text.startswith(chr(92) + ')', i):
            in_math = False
        ch = text[i]
        prev = text[i - 1] if i else ''
        if ch == '`' and prev != chr(92) and not in_verbatim:
            in_code = not in_code
            out.append(ch)
            i += 1
            continue
        if ch == '$' and prev != chr(92) and not in_code and not in_verbatim:
            j = i + 1
            while j < len(text) and text[j] == '$':
                j += 1
            in_math = not in_math
            out.append(text[i:j])
            i = j
            continue
        if ch == '_' and prev != chr(92) and not in_math and not in_code and not in_verbatim:
            out.append(chr(92) + '_')
        else:
            out.append(ch)
        i += 1
    return ''.join(out)

def input_path(path):
    if path.startswith('deliver/phase5/'):
        candidate = WORK / 'legacy' / Path(path).name
        if candidate.exists():
            return candidate
    source = ROOT / path
    if not source.exists() and path.startswith('work/phase6/'):
        candidate = WORK / 'reports' / Path(path).name
        if candidate.exists():
            return candidate
    return source


def full(path):
    return escape_prose_underscores(R.markdown_to_tex(input_path(path).read_text()))


body = r'''
\section*{How to read this record}
\addcontentsline{toc}{section}{How to read this record}
This is a combined evidence record, not a new proof or an independent referee report. Its three components are deliberately ordered so that earlier frozen evidence cannot be confused with the corrected current status.

\begin{enumerate}
\item The original accepted Phase 5 main paper, 135 pages, included unchanged as a PDF.
\item The original accepted Phase 5 blueprint, 127 pages, also included unchanged.
\item The present Phase 6 evidence supplement: source provenance, corrected grade audit, residual work, all 45 coverage rows, the current JustRH hypothesis comparison, and full new explanatory reports.
\end{enumerate}

External papers are read only in the exact obtained versions. Rubinstein's zeta v2 and shortened-outline v1.5.15 were not obtained, so no thirteen-hypothesis v2 audit is claimed. `docs/06` was not found and is not described as read. The remaining attribution tasks are explicitly pending.

All new local Checks in this supplement use Lean 4.33.1 unless explicitly identified otherwise. The pinned compact project specifies Lean 4.35.0 and was not replayed globally. Failed and rejected small checks are included next to their corrections. No Prove2Me writes were made.
'''

body += '\n\\section{Source register}\n' + full('work/phase6/SOURCES.md') + '\n'
body += '\n\\section{Grade re-audit}\n' + full('work/phase6/GRADE-REAUDIT.md') + '\n'
body += '\n\\section{Current attribution ledger}\n' + full('work/phase6/ATTRIBUTION.md') + '\n'
body += '\n\\section{Residual work}\n' + full('work/phase6/RESIDUAL-WORK.md') + '\n'
body += '\n' + R.coverage() + '\n' + '\n' + R.coverage_rows() + '\n' + R.landmines() + '\n'
body += '\n\\section{Rubinstein v2: unavailable hypothesis list}\n' + full('work/phase6/RUBINSTEIN-V2-HYPOTHESES.md') + '\n'
body += '\n\\section{Expanded data construction}\n'
body += full('deliver/phase5/spine-data.report.md') + '\n'
body += '\n\\section{Expanded chain-volume factorization}\n'
body += full('deliver/phase5/spine-volume.report.md') + '\n'
body += '\n\\section{Theorem B: enough forms}\n' + full('work/phase6/spine-B.report.md') + '\n'
body += '\n\\section{One-sided prime-error bound}\n' + full('work/phase6/spine-one-sided.report.md') + '\n'
body += '\n\\section{Errata to earlier exposition}\n' + full('work/phase6/ERRATA.md') + '\n'
body += '\n\\section{Local proof-check records}\n'
body += r'''
The following numerical script was run successfully. Its two rejected small-check attempts and their causes are recorded in the residual report. The final two Lean files compile with empty logs under Lean 4.33.1. No `sorry`, `admit` or `native_decide` occurs in them.
'''+ '\n'
for filename in ['checks/numerical.py', 'checks/numerical.json', 'checks/SpineBChecks.lean', 'checks/OneSidedChecks.lean', 'checks/SpineBChecks-attempt1.log']:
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
\hypersetup{pdftitle={Phase 4 to 6 derivations and evidence},pdfauthor={Meshaal Alenezi with AI assistance},pdfsubject={Phase 4 to 6 derivations and evidence},pdfkeywords={Lean, automorphic forms, heights, source audit}}
\title[Phase 4 to 6 derivations and evidence]{Phase 4 to 6 derivations and evidence\\[5pt]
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
text = preamble + body
volume_source = input_path('deliver/phase5/spine-volume.report.md').read_text().splitlines()
start = next(i for i, line in enumerate(volume_source) if line.startswith(' \\delta_\\vartheta='))
needle = '\n'.join(volume_source[start:start + 3])
aligned = '\n'.join([r'\begin{aligned}', needle.splitlines()[0].replace('=', '&=', 1) + chr(92) * 2, needle.splitlines()[1].replace('=', '&=', 1) + chr(92) * 2, needle.splitlines()[2].replace('=', '&=', 1), r'\end{aligned}'])
assert needle in text
text = text.replace(needle, aligned)
text = text.replace('𝔷', 'z').replace('𝔮', 'q').replace('𝔪', 'M').replace('𝔠', 'c').replace('𝒥', 'J').replace('ℓ', 'l').replace('ℳ', 'M').replace('₀', '0')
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
text = R.tt(text)
# An inserted section title uses only a literal short title, no macros.
(OUT / 'phase6-supplement.tex').write_text(text)
print('wrote evidence source in', OUT)

cover = r'''
\documentclass[11pt]{amsart}
\usepackage[a4paper,margin=28mm]{geometry}
\usepackage{amsmath,amssymb}
\usepackage[colorlinks=true,linkcolor=blue,urlcolor=blue]{hyperref}
\hypersetup{pdftitle={Phase 4 to 6 derivations and evidence},pdfauthor={Meshaal Alenezi with AI assistance}}
\title{Derivations supporting the compact RH and Dirichlet GRH proof}
\author{Meshaal Alenezi with AI assistance}
\date{15 December 2026}
\begin{document}
\maketitle
\begin{abstract}
This file bundles the accepted 135-page Phase 5 main paper, the accepted 127-page Phase 5 blueprint, and the new Phase 6 evidence supplement. The earlier documents retain their own grades. The supplement corrects the current exposition status to 11 EXPLAINED, 27 CHECKED and 7 INFERRED. No external source's missing version is inferred. All new review is self-review, not independent referee approval. The compact 4.35.0 project is not replayed locally, and no Prove2Me writes were made.
\end{abstract}
\tableofcontents
\clearpage
\section*{Contents of this record}
The accepted Phase 5 main paper starts after this cover. The accepted Phase 5 blueprint follows. The Phase 6 supplement contains its source register, corrected grade and attribution ledgers, remaining residuals, 45-row external coverage map, complete current JustRH hypothesis comparison, expanded reports, errata and local validation records.
\end{document}
'''
(OUT / 'cover.tex').write_text(cover)
