from pathlib import Path
import json, re, os, shutil, hashlib
from model import ROOT, WORK, OUT, SRC, ENTRIES, GROUPS, DESCRIPTIVE_NAMES, LABEL, declaration_match, clean, copy_selected_proof, label_index
from typography import convert_ordinary


OUT.mkdir(exist_ok=True)
SHORT='COVOLUME BOUNDS FOR THE RIEMANN HYPOTHESIS'
AUTHOR='Meshaal Alenezi with AI assistance'


def package(short_title, long_title, abstract, toc=False):
 # In this LuaTeX, the implicit output-path component of /ID is not stable
 # across extraction directories. Give each document a deterministic identifier.
 doc_id=hashlib.sha256(('phase8/'+short_title).encode()).hexdigest()[:32]
 chunks=[(WORK/'prelude.tex').read_text(),f'\\providecommand{{\\runtitle}}{{{SHORT if short_title=="paper" else long_title.upper()}}}\n',
         f'\\title[{short_title}]{{{long_title}}}\n',f'\\author{{{AUTHOR}}}\n\\date{{17 December 2026}}\n',
         f'\\pdfvariable trailerid {{[<{doc_id}> <{doc_id}>]}}\n',
         '\\begin{document}\n', '\\begin{abstract}\n'+abstract.strip()+'\n\\end{abstract}\n\\maketitle\n']
 if toc:chunks.append('\\tableofcontents\n\\clearpage\n')
 return '\n'.join(chunks)


def end_bibliography():
 return (WORK/'bibliography-standard.tex').read_text()


def source_declaration_of(e):
 if e['label']=='spine-rh':
  return (r'Assume $\zeta(s)=0$, with $s\ne1$ and with $s\ne-2(n+1)$ for every $n\in\mathbb N$. '
          r'Then $\operatorname{Re}s=1/2$. The direct condition $0<\operatorname{Re}s<1$ is not imposed. '
          r'When that strip is supplied, its pole and negative-even exclusions follow from the real parts, '
          r'giving the critical-strip specialization without diminishing $\operatorname{Re}s=1/2$.')
 if e['label']=='ch3-exchange':
  return (WORK/'exchange-statement.tex').read_text()
 if e['label']=='ch1-quad-twist':
  return clean(e['statement']).replace('completed twisted $L$-function', 'regularized ordinary twisted $L$-function')
 return clean(e['statement'])

def paper():
 abstract=r'''We describe a proof of the Riemann hypothesis and of the generalized Riemann hypothesis for Dirichlet $L$-functions of every modulus and every character, due to Alpöge, with Claude, and formalized in Lean. Short integral forms, enough almost-spanning translates and reciprocal determinant volumes give three complementary covolume estimates. The resulting covolume comparison yields a prime-error bound. Polar transforms and a carefully chosen second scale give an eventual one-sided bound for weighted inert primes. Landau's positivity method now provides half-plane nonvanishing for every Dirichlet $L$-function, with the principal pole at $s=1$ handled separately. The functional equation finally forces nontrivial zeros onto the critical line. We give the arithmetic notation, the exact normalizations, and the deductions from this data, keeping explicit which analytic and automorphic inputs enter the proof.''' 
 foot = (r'\thanks{Mathematical Subject Classification 2020: 11M26, 11N13, 11F27, 11G15, 68V20. The corresponding formal development is identified in the accompanying verification report.}' + chr(10) + r'\keywords{Riemann hypothesis, generalized Riemann hypothesis, Dirichlet $L$-functions, theta lifts, covolumes, heights, polar transforms.}' + chr(10))

 body=package('A covolume proof of the Riemann hypothesis and Dirichlet GRH', r'Covolume bounds and the Riemann hypothesis for Dirichlet $L$-functions', abstract)+foot
 body+=(WORK/'core-sections.tex').read_text()+end_bibliography()
 return body


def supplement():
 abstract=r'''These derivations provide the local arithmetic, analytic and covolume arguments cited in the mathematical exposition. We state the relevant objects in one consistent notation, separate the principal analytic inputs from the scalar comparisons, and present the calculations of the 45 mathematical components without grading or process commentary. Every deep input used in a deduction is identified explicitly, together with its statement and exact role.'''
 text=package('Supplementary derivations',r'Supplementary derivations for the Riemann hypothesis and Dirichlet GRH',abstract)+r'\textbf{Keywords:} prime-power estimates, covolume, determinant heights, Dirichlet $L$-functions, theta lifts.' + '\n'
 text+=r'''\section{Reading the local arguments}
The main text has continuous theorem numbering. The present document has continuous lemma numbering. The 45 components follow the order of the covolume argument. Their names are descriptive mathematical labels. Exact declaration names and code paths are collected in the separate verification report; only those needed to explain a deduction appear in the text. A labelled proposition is either proved explicitly below or is stated as an input at the recorded interface. The formal development is complete. When a chapter only summarizes a deeper argument, that limitation of this presentation is a limitation of local exposition, not a claim that there is a defect in the result imported.
'''
 for title, labels in GROUPS:
  text+='\n\\section{'+title+'}\n'
  for key in labels:
   e=ENTRIES[label_index(key)]
   text+='\n\\begin{lemma}['+DESCRIPTIVE_NAMES[key]+r']\label{supp:'+LABEL[key]+'}\n'
   text+=source_declaration_of(e)+'\n'
   text+='\\end{lemma}\n'
   proof=copy_selected_proof(key)
   if proof.strip():
    text+='\n\\begin{proof}[Calculation]\n'+proof+'\n\\end{proof}\n'
   else:
    text+='\n'+r'\noindent\textit{Supplement No. is a concise description of the source argument. The source statement and its formal proof are cited in the concordance.}'+'\n'
 text+='\n\\section{Assembly of the main argument}\n'
 text+=r'''For admissible data, the covolume comparison is $m\,\mathrm{rem}\le(\log b)^2\mathcal B$, obtained after dividing by the positive row dimension. The prime-error decomposition then divides by all of $m$, $a$ and $T$, each positive, yielding the leading term
\[
 \frac{(\log b)^2\mathcal B}{maT}
 +e^{-10^6\log x}.
\]
The second scale is a point $u\in[t,t^2]$ supplied by the polar window. The one-sided estimate feeds Landau's criterion, and the good quadratic twist removes the subtracted residue channel. Finally, the ordinary Dirichlet and zeta functional equations reflect a putative zero to $1-s$. The strip formulation for Dirichlet characters is therefore deduced without adding a strip hypothesis to the full zeta statement.'''
 text+=end_bibliography()
 return text


def provenance():
 abstract=r'''This report records the full Lean 4.35.0 replay, the exact declaration correspondence for the 45 mathematical components, the course of the disk-quota repair, and the publication and statement audits. It also separates local mathematical self-review from formal kernel checks. No independent referee approval is claimed.'''
 text=package('Verification and provenance',r'Verification and provenance for the covolume proof',abstract)
 text+='\\keywords{formal verification, declaration concordance, statement fidelity, proof provenance.}'+chr(10)
 text+=chr(92)+'enlargethispage{4pt}'+chr(10)
 for filename in ['certification.tex','concordance.tex','gaps-and-limitations.tex','changelog.tex','bibliography-audit.tex','msc.tex','quality.tex']:
  text+=convert_ordinary((WORK/filename).read_text())+chr(10)
 text+=chr(10)+'\\section*{Primary verification output}'+chr(10)+convert_ordinary((WORK/'axioms-output.tex').read_text())
 text+='\\end{document}'+chr(10)
 return text


def railway_note():
 abstract=r'''We advise the reader on the role of referee checking for the Riemann hypothesis and Dirichlet GRH. The first page gives the logical route from covolume and height estimates to the one-sided prime bound and critical-line conclusions. The note then lists mathematical inputs and interfaces for theorem-level judgement.'''
 return package('NOTE FOR REFEREES','Note for referees',abstract)+(WORK/'referee-note-static.tex').read_text()+chr(10)+chr(92)+'end{document}'+chr(10)


for filename,doc in [('paper.tex',paper()),('derivations.tex',supplement()),('provenance.tex',provenance()),('referees.tex',railway_note())]:
 for noun in ('Theorem','Theorems','Lemma','Definition','Proposition','Corollary','Remark','Section','Finally'):
  doc=doc.replace(noun+' '+chr(92)+'ref{',noun+'~'+chr(92)+'ref{')
  doc=doc.replace(noun+' '+chr(92)+'eqref{',noun+'~'+chr(92)+'eqref{')
 doc=doc.replace(' '+chr(92)+'ref{','~'+chr(92)+'ref{')
 doc=doc.replace(' '+chr(92)+'eqref{','~'+chr(92)+'eqref{')
 doc=doc.replace(' '+chr(92)+'cite{','~'+chr(92)+'cite{')
 (WORK/filename).write_text(doc)
 shutil.copyfile(WORK/filename,OUT/filename)
 print(filename,len(doc),'bytes')
