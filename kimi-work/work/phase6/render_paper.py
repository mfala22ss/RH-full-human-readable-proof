import json, re, subprocess, os
from pathlib import Path
from collections import Counter

ROOT = Path.cwd()
WORK = ROOT / os.environ.get('PHASE6_WORK', 'work/phase6')
OUT = WORK / 'paper'
OUT.mkdir(exist_ok=True)
def input_file(name):
    candidate = WORK / name
    if candidate.exists():
        return candidate
    return WORK / 'reports' / name


E = json.loads(input_file('entries.json').read_text())
COV = json.loads(input_file('coverage.json').read_text())
TOY = json.loads(input_file('toy-examples.json').read_text())

counts = Counter(e['explanation_status'] for e in E)
assert counts == {'EXPLAINED': 11, 'CHECKED': 27, 'INFERRED': 7}


def tt(s):
    """The conservative code/math separation already used by the Phase 5 source."""
    s = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', s, flags=re.S)
    def code(match):
        body = match.group(1)
        if '\\' in body or '{' in body or '}' in body:
            return '$' + body + '$'
        if '://' in body:
            return '\\nolinkurl{' + body + '}'
        if len(body) > 24 and ' ' not in body:
            return '\\texttt{\\seqsplit{' + body.replace('_', r'\_') + '}}'
        wrapped = body.replace('^', '\\textasciicircum{}').replace('_', '\\_\\allowbreak{}')
        wrapped = wrapped.replace('.', '.\\allowbreak{}').replace('/', '/\\allowbreak{}')
        return '\\texttt{' + wrapped + '}'
    s = s.replace('``', '\x00')
    s = re.sub(r'`([^`$\n]{1,160})`', code, s)
    s = s.replace('`', '$').replace('\x00', '``')
    s = re.sub(r'\\mathbb\s+([A-Z])', r'\\mathbb{\1}', s)
    return s.replace('\\Gamma_\\mathbb{R}', '\\Gamma_{\\mathbb{R}}')


def convert_markdown_tables(body):
    rows = body.splitlines()
    starts = []
    i = 0
    while i < len(rows) - 1:
        if rows[i].lstrip().startswith('|') and rows[i + 1].lstrip().startswith('|'):
            a = [x.strip() for x in rows[i].strip().strip('|').split('|')]
            b = [x.strip() for x in rows[i + 1].strip().strip('|').split('|')]
            if len(a) == len(b) and len(a) >= 2 and all(re.fullmatch(r':?-{3,}:?', x) for x in b):
                j = i + 2
                while j < len(rows) and rows[j].lstrip().startswith('|'):
                    j += 1
                starts.append((i, j, len(a)))
                i = j
            else:
                i += 1
        else:
            i += 1
    if not starts:
        return body
    sizes = {
        2: 'p{.24\\linewidth}p{.70\\linewidth}',
        3: 'p{.15\\linewidth}p{.40\\linewidth}p{.39\\linewidth}',
        4: '>{\\raggedright\\arraybackslash}p{.15\\linewidth}>{\\raggedright\\arraybackslash}p{.28\\linewidth}>{\\raggedright\\arraybackslash}p{.36\\linewidth}>{\\raggedright\\arraybackslash}p{.15\\linewidth}',
    }
    output, previous = [], 0
    for start, end, ncols in starts:
        output.extend(rows[previous:start])
        output.append('\\begingroup\\setlength{\\tabcolsep}{2pt}\\scriptsize')
        output.append('\\begin{longtable}{' + sizes.get(ncols, sizes[4]) + '}')
        header = [x.strip() for x in rows[start].strip().strip('|').split('|')]
        output.append('\\toprule')
        output.append(table_row(header))
        output.append('\\midrule\\endhead')
        for line in rows[start + 2:end]:
            vals = [x.strip() for x in line.strip().strip('|').split('|')]
            if len(vals) == ncols:
                output.append(table_row(vals))
        output.append('\\bottomrule')
        output.append('\\end{longtable}\\endgroup\\normalsize')
        previous = end
    output.extend(rows[previous:])
    return '\n'.join(output)


def markdown_to_tex(body):
    body = convert_markdown_tables(body)
    lines, in_fence = [], False
    for raw in body.splitlines():
        line = raw.rstrip()
        stripped = line.lstrip()
        if stripped.startswith('```'):
            in_fence = not in_fence
            lines.append('\\begin{verbatim}' if in_fence else '\\end{verbatim}')
            continue
        if in_fence:
            lines.append(raw)
            continue
        if line.startswith('#### '): line = '\\subparagraph{' + line[5:].strip() + '}'
        elif line.startswith('### '): line = '\\subparagraph{' + line[4:].strip() + '}'
        elif line.startswith('## '): line = '\\paragraph{' + line[3:].strip() + '}'
        elif line.startswith('# '): line = '\\paragraph{' + line[2:].strip() + '}'
        else:
            indent = len(line) - len(stripped)
            if stripped.startswith(('* ', '- ')):
                line = '\\par\\noindent\\hspace{' + str(indent // 2 + 1) + 'em}\\textbullet\\ ' + stripped[2:]
            elif len(stripped) > 2 and stripped[0].isdigit() and '. ' in stripped[:4]:
                number, rest = stripped.split('. ', 1)
                line = '\\par\\noindent\\textbf{' + number + '.} ' + rest
        lines.append(line)
    if in_fence: lines.append('\\end{verbatim}')
    return tt('\n'.join(lines))


def report_body(path, start='## 1.', stop='## Attempt and validation'):
    text = (ROOT / path).read_text()
    if start in text: text = text[text.index(start):]
    if stop in text: text = text[:text.index(stop)]
    return markdown_to_tex(text)


def break_bare_lean_names(text):
    return re.sub(r'\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+){2,}\b',
        lambda m: '\\texttt{\\seqsplit{' + m.group(0) + '}}', text)


def unwrap_breakable_code_math(text):
    marker = '$' + chr(92) + 'texttt{' + chr(92) + 'seqsplit{'
    while marker in text:
        start = text.index(marker)
        end = text.find('}}$', start)
        if end < 0:
            break
        text = text[:start] + text[start + 1:end + 2] + text[end + 3:]
    return text


def table_row(items):
    # These columns are ordinary source prose, not TeX. Escaping underscores
    # before code-span conversion handles both marked and unmarked identifiers.
    return ' & '.join(unwrap_breakable_code_math(tt(break_bare_lean_names(x).replace('_', r'\_'))) for x in items) + '\\\\\n'


def toy_text(s):
    s = tt(s)
    return '\\par\\noindent\\textbf{Numerical example.} ' + s


def coverage():
    out = [r'''\appendix
\section{Corrected grade audit and remaining gaps}\label{sec:grades}
The grade labels below describe this paper's exposition only. They do not alter the proof status of a Lean declaration. The starting Phase 5 grades were re-audited before any paper assembly.
''']
    # Retain the full audit as evidence, but keep the main body concise.
    out.append(report_body('work/phase6/GRADE-REAUDIT.md', '## Standard and outcome'))
    return '\n'.join(out)


def coverage_rows():
    out = [r'''\clearpage
\section{Coverage against external expositions}\label{sec:coverage}
This is a map of presentation, not another kernel verification or independent acceptance of the external texts. The literal labels used in the table retain their meanings from Chapter 3. "From Lean" and "outlined" never mean that an ordinary complete proof has been supplied.
''', r'\begingroup\setlength{\tabcolsep}{2pt}\scriptsize', r'\begin{longtable}{>{\raggedright\arraybackslash}p{.14\linewidth}p{.10\linewidth}p{.23\linewidth}p{.21\linewidth}p{.25\linewidth}}', '\n']
    out.append(table_row(['Entry', 'Local', 'Rubinstein v1.5.14', 'Banks v1', 'Adriazola JustRH']))
    out.append(r'\midrule\endhead'+'\n')
    for r in COV:
        out.append(table_row([r['label'], r['current_grade'], r['rubinstein_outline_v1_5_14'], r['banks_v1'], r['adriazola_current_justrh']]))
    out.append(r'\end{longtable}\endgroup\normalsize'+'\n')
    out.append(r'''The older Rubinstein zeta v1 follows the original two-prime, windows and lattice-slope architecture and does not prove (M). The shortened-outline availability limitation and the zeta v2 limitation are version restrictions, not mathematical results. Our mapping of Adriazola follows the current TeX checked out at the recorded revision, while citing the older triage only as a dated secondary source.
''')
    return '\n'.join(out)


def landmines():
    out = [r'\clearpage\section{Adriazola landmine comparison}\label{sec:landmines}', report_body('work/phase6/LANDMINES-AUDIT.md', '## Verdict and scope')]
    return '\n'.join(out)


def limitations():
    return r'''
\clearpage
\section{Source availability, pending attribution and proof limits}
''' + report_body('work/phase6/RUBINSTEIN-V2-HYPOTHESES.md', '## Status') + r'''
\subsection{Textbook comparisons still pending}

Two Phase 5 attribution tasks remain open independently of the exposition grades above. For `spine-data`, the exact hypotheses of `exists_prime_modEq_one_log_mem` must be compared with Montgomery and Vaughan Corollary 11.19: eventual uniformity, $k>1$, $M^k\le W^A$, $4\mid M$, and $\log p\in[U,U+W]$. For `spine-landau`, `IsPolar.landau` must be compared with Lemma 15.1 subject to its meromorphic continuation, residue, growth and normalization conventions. No book wording is reconstructed from memory.

Available external expositions describe the expected positivity mechanism. They are secondary references for those mechanisms and do not remove the need for this primary statement-level match. The attribution labels therefore remain PENDING even where the mathematical source proof has been expanded and graded at its declared dependency level.

\subsection{Local checks and global limits}

The pinned compact project specifies Lean 4.35.0 and was not replayed locally. The small Phase 6 checks were run with Lean 4.33.1, commit \texttt{819816b2e0a3bf405af45ae5c7af2491d8f5bee6}. They independently verify only their own elementary statements. A full source proof is never inferred from an isolated numeric calculation. An actual compiled Lean check distinguishes its green elementary result from the separately read compact source.

`chktex` is unavailable in this VM, not passed. PDF checks concern builds, references, fonts and page inspection, not semantics. No claim is made that a browser render of a third-party document was tested. No external source's readers are represented as referees of this project.

The seven entries still INFERRED are listed explicitly in the evidence record. Their remaining steps are local: the root-lemma filtration computation, low-jump depth estimates, sparse-cup packing, crude-row delta and rescaling, anticyclotomic twist preparation, the fit-family representation rows and budget, and the archimedean and p-adic compressed-determinant bounds. For each residual, future proof attempts remain capped by the user's limit. No vague "well understood theorem" label closes them.
'''


def bibliography():
    return r'''
\clearpage
\begin{thebibliography}{99}

\bibitem{Sernau}
L. Sernau with colleagues at Anthropic and Claude,
\emph{GRH for Dirichlet $L$-functions, in Lean 4}.
Compact edition, \texttt{grh-compact}, commit
\texttt{72fead102f663d5c7a407964a13dc0cf9d977207},
25 November 2026.
\url{https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207}.

\bibitem{Banks}
W. D. Banks,
\emph{The Alpoge-Claude proof of the Riemann Hypothesis}.
arXiv:2612.09198v1, 5 December 2026, 39 pages.
\url{https://arxiv.org/abs/2612.09198v1}.
Sections read in the downloaded PDF. Its architectural proof levels are described in Section 3 of the present paper.

\bibitem{RubinsteinOutline}
M. O. Rubinstein,
\emph{An outline of the shortened proof of the Riemann Hypothesis}.
Version 1.5.14, 11 December 2026, 61 pages.
\url{https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/outline_versions/rh-outline-v1.5.14.pdf}.
The linked v1.5.15 was not obtained.

\bibitem{RubinsteinZeta}
M. O. Rubinstein,
\emph{The Alpoge-Claude proof of the Riemann hypothesis explained for the Riemann zeta function}.
Version 1, 21 November 2026, 164 pages.
\url{https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf}.
The linked v2, whose index description names thirteen hypotheses, was not obtained.

\bibitem{Adriazola}
J. Adriazola,
\emph{RH-Alpoge-Reconstruction}.
Cloned revision \texttt{4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb}, including \texttt{JustRH}, canonical sources and audit records.
\url{https://github.com/jimjamzola/RH-Alpoge-Reconstruction}.
The local manuscript is incomplete and conditional. The older triage and current TeX are distinguished at the source level.

\bibitem{MV}
H. L. Montgomery and R. C. Vaughan,
\emph{Multiplicative Number Theory I: Classical Theory}.
The primary text needed for the remaining comparisons with Corollary 11.19 and Lemma 15.1 was not obtained. This entry records a pending task, not a claim that those comparisons were completed.

\end{thebibliography}
'''


def insert(body):
    for e in E:
        marker = f'%%INSERT:{e["label"]}-proof'
        if marker in body:
            proof = e['proof']
            if e['label'] == 'spine-volume':
                proof = proof.replace('The cost also matches. Since', '\\par\\noindent The cost also matches. Since')
            if e['label'] == 'ch1-quad-twist':
                proof = proof.replace('where $\\mathcal M$ is the Mellin transform. `mellin_differentiableOn_and_bounded`', 'where $\\mathcal M$ is the Mellin transform.\\par\\noindent `mellin_differentiableOn_and_bounded`')
            if e['label'] == 'ch2-energy':
                proof = proof.replace('If $D_l(\\gamma)=\\operatorname{leadingMinor}(\\operatorname{frameProducts}(\\gamma),l)=0$,', 'If\n\\[\n\\begin{aligned}\n D_l(\\gamma)&=\\operatorname{leadingMinor}(\\operatorname{frameProducts}(\\gamma),l)\\\\\n &=0,\n\\end{aligned}\n\\]')
            if e['label'] == 'spine-landau':
                proof = proof.replace('The prime also satisfies', '\\par\\noindent The prime also satisfies')
            body = body.replace(marker, markdown_to_tex(proof))
    for raw in re.findall(r'%%REPORT:[^\n]+', body):
        body = body.replace(raw, report_body(raw.removeprefix('%%REPORT:')))
    assert '%%INSERT:' not in body and '%%REPORT:' not in body
    return body


PREAMBLE = r'''% Generated Phase 6 main paper. No external proof is replaced by its outline.
\documentclass[11pt,reqno]{amsart}
\usepackage[a4paper,margin=23mm]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{mathrsfs,booktabs,longtable,array,tabularx}
\usepackage{graphicx,enumitem,seqsplit}
\graphicspath{{work/phase6/paper/}}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\usepackage{unicode-math}
\hypersetup{pdftitle={The compact proof of the Riemann Hypothesis and Dirichlet GRH: a guided reading},pdfauthor={Meshaal Alenezi with AI assistance},pdfsubject={Lean-linked proof exposition with explicit verification limits},pdfkeywords={Riemann hypothesis, generalized Riemann hypothesis, Lean, automorphic forms, heights}}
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
\newcommand{\ceil}{}
\setlist{nosep,leftmargin=2.2em}
\setdescription{font=\normalfont\bfseries}
\allowdisplaybreaks[1]
\setlength{\emergencystretch}{3em}
\setlength{\parskip}{.4em}
\setlength{\parindent}{1.7em}
\numberwithin{equation}{section}
\title[The compact RH and Dirichlet GRH proof: a guided reading]{The compact proof of the Riemann Hypothesis and Dirichlet GRH\\[3pt]
\large A guided reading with explicit verification limits}
\author{Meshaal Alenezi with AI assistance}
\date{15 December 2026}
\thanks{Preprint. Drafted with AI assistance; not refereed. All Phase 4 through Phase 6 exposition verdicts are self-review. External source comparisons are not independent kernel checks. No Prove2Me writes were made.}
\subjclass[2020]{11M06,11F80,11G50,11R56,68V20}
\begin{document}
\begin{abstract}
I explain the compact formal proof of the Riemann hypothesis and Dirichlet GRH due to Alpöge with Claude, at fixed compact commit 72fead102f663d5c7a407964a13dc0cf9d977207. The paper derives the analytic reduction, visits the admissible-data construction, develops short and sufficiently spanning forms, factors the chain covolume, and compares reciprocal determinant heights to obtain the star prime-estimate. It compares this account with Banks, Rubinstein and Adriazola, with exact source versions and explicit unavailable sources. The current local judgment is 11 EXPLAINED entries, 27 CHECKED entries and 7 INFERRED entries. Those grades describe exposition, not formal proof status. The compact Lean 4.35.0 project is not replayed here, and no independent referee approval is claimed.
\end{abstract}
\maketitle
\keywords{Riemann hypothesis, Dirichlet $L$-functions, automorphic forms, heights, Lean, mathematical exposition}
\tableofcontents
\clearpage
'''


DOT = r'''digraph spine {
  graph [rankdir=LR, bgcolor="white", pad="0.22", nodesep="0.26", ranksep="0.42"];
  node [shape=box, style="rounded,filled", fontname="DejaVu Sans", fontsize=10, penwidth=0.8, fillcolor="#edf3f8", color="#334455"];
  edge [fontname="DejaVu Sans", fontsize=8, color="#37474f"];
  data [label="Admissible data\nscale gaps and thick places"];
  A [label="Theorem A\nshort forms"];
  B [label="Theorem B\nenough forms"];
  C [label="Theorem C\nintegral forms are long"];
  family [label="A and B basis\nupper covolume estimate"];
  star [label="Star inequality\nm rem <= (log b)^2 budget"];
  window [label="Polar window\nsmall second scale", style="dashed,rounded,filled"];
  one [label="One-sided bound\nprimeError <= x^(8 epsilon-1/2)"];
  zeros [label="Dirichlet half-plane\nand critical line"];
  rh [label="Riemann hypothesis\ncritical strip"];
  data -> A;
  data -> B;
  A -> family;
  B -> family;
  family -> star;
  C -> star;
  star -> one;
  window -> one;
  one -> zeros;
  zeros -> rh;
}
'''


def write_tex():
    text = PREAMBLE.replace('work/phase6/paper', WORK.relative_to(ROOT).as_posix() + '/paper')
    for p in sorted((WORK / 'chapters').glob('*.tex')):
        text += '\n' + insert(p.read_text()) + '\n'
    text += '\n' + coverage() + '\n' + coverage_rows() + '\n' + landmines() + '\n' + limitations() + '\n' + bibliography() + '\n\\end{document}\n'
    text = text.replace('𝔷', 'z').replace('𝔮', 'q').replace('𝔪', 'M').replace('𝔠', 'c').replace('𝒥', 'J').replace('ℓ', 'l').replace('ℳ', 'M').replace('₀', '0')
    text = text.replace(' \\delta_\\vartheta=(D.auxPair\\ \\vartheta\\ 1).gramFactor,\n \\quad R_\\vartheta=Nat.card\\ (D.\\mathfrak m\\ \\vartheta\\ 0).ResRing,\n \\quad \\mathcal W=Nat.card\\ (WeylIndex\\ (D.Y\\ m)\\ D.columnsY).', ' \\begin{aligned}\n \\delta_\\vartheta&=(D.auxPair\\ \\vartheta\\ 1).gramFactor,\\\\\n R_\\vartheta&=Nat.card\\ (D.\\mathfrak m\\ \\vartheta\\ 0).ResRing,\\\\\n \\mathcal W&=Nat.card\\ (WeylIndex\\ (D.Y\\ m)\\ D.columnsY).\n \\end{aligned}')
    text = re.sub(r'\\tag\{([^{}]+)\}', r'\\qquad\\text{(\1)}', text)
    def escape_hash(match):
        i = match.start()
        j = i - 1
        while j >= 0 and text[j] == '\\':
            j -= 1
        # An even run means TeX starts another escape at the last backslash.
        # Insert a harmless cardinal escape there; an odd run already has \#.
        return '#' if (i - 1 - j) % 2 else r'\#'
    text = re.sub('#', escape_hash, text)
    text = text.replace('—', '-').replace('–', '-').replace('--', '-')
    text = text.replace('Alpogre', 'Alpöge').replace('Alpoge', 'Alpöge')
    text = text.replace('.fst ..).', '.fst ..)$.')
    text = re.sub(r'\\in([A-Za-z])(?![A-Za-z])', r'\\in \1', text)
    text = re.sub(r'(?m)^-{1,2}\s*$', '', text)
    text = tt(text)
    assert not any(c in text for c in ['—', '–'])
    (OUT / 'paper.tex').write_text(text)
    (OUT / 'spine.dot').write_text(DOT)
    subprocess.run(['dot', '-Tpdf', str(OUT / 'spine.dot'), '-o', str(OUT / 'spine.pdf')], check=True)
    (WORK / 'build-manifest.json').write_text(json.dumps({'counts': counts, 'chapter_sources': [str(p.relative_to(ROOT)) for p in sorted((WORK/'chapters').glob('*.tex'))], 'source_commit': '72fead102f663d5c7a407964a13dc0cf9d977207'}, indent=2)+'\n')


if __name__ == '__main__':
    write_tex()
    print('wrote Phase 6 paper source in', OUT)
