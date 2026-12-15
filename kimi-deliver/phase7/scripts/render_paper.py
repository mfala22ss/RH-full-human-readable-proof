import json, re, subprocess, os
from pathlib import Path
from collections import Counter

ROOT = Path.cwd()
WORK = ROOT / os.environ.get('PHASE7_WORK', 'work/phase7')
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
assert sum(counts.values()) == 45 and set(counts).issubset({'EXPLAINED', 'CHECKED', 'INFERRED'})


def tt(s):
    """The conservative code/math separation already used by the Phase 5 source."""
    s = re.sub(r'(?<!\w)\*\*([^\n*]+?)\*\*(?!\w)', r'\\textbf{\1}', s)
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
    def markdown_link(match):
        label = match.group(1).replace('_', r'\_')
        return r'\href{\detokenize{' + match.group(2) + '}}{' + label + '}'
    s = re.sub(r'\[([^\]\n]+)\]\(([^)\n]+)\)', markdown_link, s)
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
        5: '>{\\raggedright\\arraybackslash}p{.12\\linewidth}>{\\raggedright\\arraybackslash}p{.20\\linewidth}>{\\raggedright\\arraybackslash}p{.22\\linewidth}>{\\raggedright\\arraybackslash}p{.20\\linewidth}>{\\raggedright\\arraybackslash}p{.20\\linewidth}',
        6: '>{\\raggedright\\arraybackslash}p{.11\\linewidth}>{\\raggedright\\arraybackslash}p{.17\\linewidth}>{\\raggedright\\arraybackslash}p{.19\\linewidth}>{\\raggedright\\arraybackslash}p{.17\\linewidth}>{\\raggedright\\arraybackslash}p{.15\\linewidth}>{\\raggedright\\arraybackslash}p{.15\\linewidth}',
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
            lines.append('\\begin{Verbatim}[breaklines=true,breakanywhere=true]' if in_fence else '\\end{Verbatim}')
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
    if in_fence: lines.append('\\end{Verbatim}')
    return tt('\n'.join(lines))


def report_body(path, start='## 1.', stop='## Attempt and validation'):
    text = (ROOT / path).read_text()
    if start in text: text = text[text.index(start):]
    if stop in text: text = text[:text.index(stop)]
    return markdown_to_tex(text)


def break_bare_lean_names(text):
    return re.sub(r'(?<!\\)\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+){2,}\b',
        lambda m: '\\texttt{\\seqsplit{' + m.group(0) + '}}', text)


def escape_percent_signs(text):
    out=[]
    in_verbatim=False
    for line in text.splitlines():
        if line.startswith('\\begin{Verbatim}') or line.startswith('\\begin{verbatim}'):
            in_verbatim=True
        elif line.startswith('\\end{Verbatim}') or line.startswith('\\end{verbatim}'):
            in_verbatim=False
        if not in_verbatim and not line.lstrip().startswith('%'):
            line=re.sub(r'(?<!\\)%', r'\\%', line)
        out.append(line)
    return '\n'.join(out)


def break_long_word_tokens(text):
    lines = []
    in_verbatim = False
    pattern = re.compile(r'(?<![\\A-Za-z0-9])([A-Za-z0-9]{16,})(?![A-Za-z0-9])')
    for line in text.splitlines():
        if line.startswith('\\begin{Verbatim}') or line.startswith('\\begin{verbatim}'):
            in_verbatim=True
        elif line.startswith('\\end{Verbatim}') or line.startswith('\\end{verbatim}'):
            in_verbatim=False
        if not in_verbatim and not any(key in line for key in ['\\href', '\\url', '\\nolinkurl', '\\includegraphics']):
            line = pattern.sub(lambda m: '\\allowbreak{}'.join(m.group(1)[i:i+8] for i in range(0,len(m.group(1)),8)), line)
        lines.append(line)
    return '\n'.join(lines)


def normalize_camel_math_names(text):
    known = {'alpha','beta','gamma','delta','epsilon','zeta','eta','theta','iota','kappa','lambda','mu','nu','xi','pi','rho','sigma','tau','upsilon','phi','chi','psi','omega',
             'Gamma','Delta','Theta','Lambda','Xi','Pi','Sigma','Upsilon','Phi','Psi','Omega',
             'mathbb','mathcal','mathfrak','mathsf','mathbf','mathit','mathrm','mathnormal','mathbfit',
             'operatorname','text','textbf','texttt','emph','begin','end','left','right','Re','Im','log','exp','max','min','sup','inf','det','ker','dim','lim',
             'bigl','bigr','Bigl','Bigr','Big','big','langle','rangle','lfloor','rfloor','lceil','rceil',
             'leq','geq','le','ge','neq','ne','lt','gt','in','notin','in','ni','iff','to','from','times','cdot','cdots','pm','mp','times','mid','setminus',
             'forall','exists','nexists','top','bot','and','or','not','neg','iff','therefore','vdash','models','sim','simeq','cong','approx','equiv','subset','subseteq','supset','supseteq','subsetneq','cap','cup','bigcap','bigcup','sum','prod','coprod','int','oint','iint','iiint',
             'quad','qquad','textbf','emph','url','href','mathrel','mathbin','mathord','mathop','mathpunct','mathinner','displaystyle','scriptstyle','textstyle','smash','phantom','vphantom','hphantom','left','right','span','div','tag',
             'ast','star','prime','lVert','rVert','Vert','dagger','ddagger','bullet','diamond','wedge','vee','oplus','ominus','circ','dot','ddot','bar','vec','tilde','hat','check','breve','acute','grave','overline','underline','overbrace','underbrace','widehat','widetilde',
             'square','Box','infty','emptyset','partial','nabla','ell','hbar','varpi','varphi','varepsilon','varrho','vartheta','varkappa','Re','Im','Pr','Prnt','mathrm','allowbreak','url','href'}
    pattern = re.compile(r'\\([A-Za-z]+[A-Z][A-Za-z]*)(?![a-zA-Z])')
    def repl(m):
        if m.group(1) in known:
            return m.group(0)
        return '\\operatorname{' + m.group(1) + '}'
    return pattern.sub(repl, text)


def break_detokenized_identifiers(text):
    pattern = re.compile(r'\\texttt\{\\detokenize\{([^{}]+)\}\}')
    def repl(m):
        output = []
        for piece in re.split(r'([./_])', m.group(1)):
            if not piece:
                continue
            output.append(r'\texttt{\detokenize{' + piece + '}}')
            if piece in {'.', '/', '_'}:
                output.append(r'\allowbreak{}')
        return ''.join(output)
    return pattern.sub(repl, text)


def normalize_seqsplit_to_verb(text):
    pattern = re.compile(r'\\texttt\{\\seqsplit\{([^{}]+)\}\}')
    def verb(match):
        body = match.group(1).replace(r'\_', '_').replace(r'\allowbreak{}', '')
        return r'\texttt{\detokenize{' + body + '}}'
    return pattern.sub(verb, text)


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


def escape_prose_underscores(text):
    """Escape only prose subscripts, not math or raw diagnostic/code blocks."""
    out = []
    in_math = False
    verbatim = False
    math_env = False
    i = 0
    while i < len(text):
        if text.startswith(r'\begin{Verbatim}', i) or text.startswith(r'\begin{verbatim}', i):
            verbatim = True
        elif text.startswith(r'\end{Verbatim}', i) or text.startswith(r'\end{verbatim}', i):
            verbatim = False
        if not verbatim and not in_math:
            match = re.match(r'\\begin\{(?:equation\*?|align\*?|aligned|gather\*?|gathered|multline\*?|array)\}', text[i:])
            if match:
                math_env = in_math = True
        elif not verbatim and in_math and not math_env:
            match = re.match(r'\\end\{(?:equation\*?|align\*?|aligned|gather\*?|gathered|multline\*?|array)\}', text[i:])
            if match:
                math_env = in_math = False
        if not verbatim:
            if text.startswith(r'\[', i):
                in_math = math_env = True
            elif text.startswith(r'\(', i):
                in_math = math_env = True
            elif text.startswith(r'\]', i):
                in_math = math_env = False
            elif text.startswith(r'\)', i):
                in_math = math_env = False
            elif text[i] == '$' and text[i-1] != '\\':
                j = i + 1
                while j < len(text) and text[j] == '$':
                    j += 1
                in_math = math_env = not in_math
                out.append(text[i:j])
                i = j
                continue
        if text[i] == '_' and not in_math and not verbatim and text[i-1] != '\\':
            out.append(r'\_\allowbreak{}')
        else:
            out.append(text[i])
        i += 1
    return ''.join(out)


def toy_text(s):
    s = tt(s)
    return '\\par\\noindent\\textbf{Numerical example.} ' + s


def coverage():
    out = [r"""\appendix
\section{Current grade audit and thirteen-hypothesis comparison}\label{sec:grades}
The labels describe this project's exposition. They do not alter the proof status of a Lean declaration. The earlier correction record is retained as provenance; the current grades and repairs are in the chapters and evidence supplement.
""", report_body('work/phase7/GRADE-REAUDIT.md', '## Standard and outcome'),
       report_body('work/phase7/RUBINSTEIN-V2-13.md', '## Status, scope, and exact versions')]
    return '\n'.join(out)


def coverage_rows():
    out = [r"""\clearpage
\section{Coverage against external expositions}\label{sec:coverage}
These comparisons are self-review, not another kernel verification or independent acceptance. Exact compact-object matching is tested separately from thematic resemblance. The complete multidocument table is in the Phase 7 evidence supplement.
""", r'\begingroup\setlength{\tabcolsep}{2pt}\scriptsize', r'\begin{longtable}{>{\raggedright\arraybackslash}p{.15\linewidth}>{\raggedright\arraybackslash}p{.11\linewidth}>{\raggedright\arraybackslash}p{.37\linewidth}>{\raggedright\arraybackslash}p{.31\linewidth}}', '\n']
    out.append(table_row(['Entry', 'Current', 'Rubinstein zeta v2', 'Outline v1.5.14 and v1.5.15']))
    out.append(r'\midrule\endhead'+'\n')
    for r in COV:
        out.append(table_row([r['label'], r['current_grade'], r['rubinstein_zeta_v2'], r['rubinstein_outline_v1_5_14_and_1_5_15']]))
    out.append(r'\end{longtable}\endgroup\normalsize'+'\n')
    return '\n'.join(out)


def landmines():
    out = [r'\clearpage\section{Adriazola landmine comparison}\label{sec:landmines}', report_body('work/phase7/LANDMINES-AUDIT.md', '## Verdict and scope')]
    return '\n'.join(out)


def limitations():
    return r"""\clearpage
\section{Source availability and verification limits}
The attached `06-what-understanding-means.md`, Rubinstein zeta v2 and outline v1.5.15 have now been read. Older Phase 6 records saying that these were unavailable are historical only. Section 3 of the first document opens: \emph{Every step in the paper gets these eight parts, in this order. A step is EXPLAINED only when all eight are present; CHECKED remains the lower grade "prose matches the Lean".} That is the promotion rule used here.
""" + r"""\subsection{Textbook comparisons still pending}

Two exact primary Montgomery and Vaughan comparisons remain PENDING: Corollary 11.19 for `spine-data` and Lemma 15.1 for `spine-landau`. The official 58-page preview confirms the book and lists Section 15.1 at page 463, but does not carry either required statement. No primary-book wording has been reconstructed from secondary texts or memory. See the Phase 7 attribution report for precise local hypotheses to compare.

\subsection{Local checks and global limits}

The pinned project requests Lean 4.35.0 and has not been replayed locally. Focused new arithmetic checks use Lean 4.33.1, commit \texttt{819816b2e0a3bf405af45ae5c7af2491d8f5bee6}; they are module-independent and do not recheck the compact project. The source documented 24 GB RAM allowance and the approximately 15 GiB available here explain why the global replay was not attempted in this phase.

All grades and comparisons are self-review, not independent referee approval. Every unexpanded residual and every outside deep input is named in the Phase 7 reports and referee packet, together with the exact declaration used at the selected dependency level. No external theorem name alone closes a local entry. No Prove2Me writes or authentication imports occurred.

`chktex` is unavailable, not passed. PDF build and source scans are not semantic certification. Phase 4 through Phase 7 reports remain preserved unchanged in evidence rather than being rewritten as current results.
"""


def bibliography():
    return r"""\clearpage
\begin{thebibliography}{99}
\bibitem{Sernau}
L. Sernau with colleagues at Anthropic and Claude, \emph{GRH for Dirichlet $L$-functions, in Lean 4}. Compact edition, commit \texttt{72fead102f663d5c7a407964a13dc0cf9d977207}, 25 November 2026. \url{https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207}.

\bibitem{Banks}
W. D. Banks, \emph{The Alpoge-Claude proof of the Riemann Hypothesis}. arXiv:2612.09198v1, 5 December 2026. \url{https://arxiv.org/abs/2612.09198v1}.

\bibitem{RubinsteinOutline}
M. O. Rubinstein, \emph{An outline of the shortened proof of the Riemann Hypothesis}. Version 1.5.15, 11 December 2026, with the older local v1.5.14 PDF and TeX used for comparison. \url{https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/}.

\bibitem{RubinsteinZeta}
Claude Fable 5.2, Codex Astra 6.2 and Gemini Carbon at the behest of M. O. Rubinstein, \emph{The Alpoge-Claude proof of the Riemann hypothesis explained for the Riemann zeta function}. Version 2, working draft 22 November 2026, revised 9 December 2026. \url{https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf}.

\bibitem{Adriazola}
J. Adriazola, \emph{RH-Alpoge-Reconstruction}. Revision \texttt{4996191fc9c2e2e988efa2bd8fb6de4dca58b3eb}, with manuscript and audit documents kept distinct. \url{https://github.com/jimjamzola/RH-Alpoge-Reconstruction}.

\bibitem{MV}
H. L. Montgomery and R. C. Vaughan, \emph{Multiplicative Number Theory I: Classical Theory}. The contents and metadata in the official preview were checked; the required exact Corollary 11.19 and Lemma 15.1 statements were not obtained, so both comparisons remain pending.

\end{thebibliography}
"""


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


PREAMBLE = r'''% Generated Phase 7 main paper. No external proof is replaced by its outline.
\documentclass[11pt,reqno]{amsart}
\usepackage{fvextra}
\usepackage[a4paper,margin=23mm]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage{mathrsfs,booktabs,longtable,array,tabularx}
\usepackage{graphicx,enumitem,seqsplit}
\graphicspath{{work/phase7/paper/}}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\usepackage{unicode-math}
\usepackage{xurl}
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
\setlength{\emergencystretch}{6em}
\setlength{\parskip}{.4em}
\setlength{\parindent}{1.7em}
\numberwithin{equation}{section}
\title[The compact RH and Dirichlet GRH proof: a guided reading]{The compact proof of the Riemann Hypothesis and Dirichlet GRH\\[3pt]
\large A guided reading with explicit verification limits}
\author{Meshaal Alenezi with AI assistance}
\date{15 December 2026}
\thanks{Preprint. Drafted with AI assistance; not refereed. All Phase 4 through Phase 7 exposition verdicts are self-review. External source comparisons are not independent kernel checks. No Prove2Me proof, definition, vote, or milestone write is part of this paper; later discussion uploads are explanatory comments, not verification.}
\subjclass[2020]{11M06,11F80,11G50,11R56,68V20}
\begin{document}
\begin{abstract}
I explain the compact formal proof of the Riemann hypothesis and Dirichlet GRH due to Alpöge with Claude, at fixed compact commit 72fead102f663d5c7a407964a13dc0cf9d977207. The paper derives the analytic reduction, visits the admissible-data construction, develops short and sufficiently spanning forms, factors the chain covolume, and compares reciprocal determinant heights to obtain the star prime-estimate. It compares this account with Banks, Rubinstein and Adriazola, with exact source versions and explicit audit limits. The current local judgment is PHASE7_COUNTS_PLACEHOLDER. Those grades describe exposition, not formal proof status. The compact Lean 4.35.0 project is not replayed here, and no independent referee approval is claimed.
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
    text = PREAMBLE.replace('work/phase7/paper', WORK.relative_to(ROOT).as_posix() + '/paper')
    text = text.replace('PHASE7_COUNTS_PLACEHOLDER', f"{counts['EXPLAINED']} EXPLAINED entries, {counts['CHECKED']} CHECKED entries and {counts['INFERRED']} INFERRED entries")
    for p in sorted((WORK / 'chapters').glob('*.tex')):
        text += '\n' + insert(p.read_text()) + '\n'
    text += '\n' + coverage() + '\n' + coverage_rows() + '\n' + landmines() + '\n' + limitations() + '\n' + bibliography() + '\n\\end{document}\n'
    text = text.replace('𝔷', 'z').replace('𝔮', 'q').replace('𝔪', 'M').replace('𝔠', 'c').replace('𝒥', 'J').replace('ℓ', 'l').replace('ℳ', 'M').replace('₀', '0').replace('⧸', '/')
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
    text = text.replace('RH-Alpöge-Reconstruction', 'RH-Alpoge-Reconstruction')
    text = text.replace('.fst ..).', '.fst ..)$.')
    text = re.sub(r'\\in([A-Za-z])(?![A-Za-z])', r'\\in \1', text)
    text = re.sub(r'(?m)^-{1,2}\s*$', '', text)
    text = text.replace(r'D.\iotaAtLevel', r'D.\operatorname{iotaAtLevel}')
    text = escape_prose_underscores(text)
    text = re.sub(r'\\texttt\{\\{', r'\\texttt{{', text)
    text = tt(text)
    assert not any(c in text for c in ['—', '–'])
    text = normalize_seqsplit_to_verb(text)
    text = break_detokenized_identifiers(text)
    text = normalize_camel_math_names(text)
    text = normalize_percent_preserving_percent(text) if False else escape_percent_signs(text)
    (OUT / 'paper.tex').write_text(text)
    (OUT / 'spine.dot').write_text(DOT)
    subprocess.run(['dot', '-Tpdf', str(OUT / 'spine.dot'), '-o', str(OUT / 'spine.pdf')], check=True)
    (WORK / 'build-manifest.json').write_text(json.dumps({'counts': counts, 'chapter_sources': [str(p.relative_to(ROOT)) for p in sorted((WORK/'chapters').glob('*.tex'))], 'source_commit': '72fead102f663d5c7a407964a13dc0cf9d977207'}, indent=2)+'\n')


if __name__ == '__main__':
    write_tex()
    print('wrote Phase 6 paper source in', OUT)
