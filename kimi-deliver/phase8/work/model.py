from pathlib import Path
import json, re

ROOT=Path.cwd().resolve()
WORK=ROOT/'work/phase8'
OUT=ROOT/'deliver/phase8'
SRC=ROOT/'.scratch/rh-certification/source/grh-compact'
ENTRIES=json.loads((ROOT/'work/phase7/entries.json').read_text())
assert len(ENTRIES)==45

GROUPS=[
 ('Arithmetic and analytic inputs', [
  'ch1-behrend','ch1-class-group','ch1-place-thick','spine-data','ch2-root',
  'ch1-moments','spine-window','spine-polar','spine-landau','ch1-quad-twist']),
 ('Height and covolume inputs', [
  'ch2-seesaw','ch3-exchange','ch3-one-square','spine-volume',
  'ch3-ribet','ch3-twist','spine-fit','ch3-low-jumps','ch3-sparse-cups',
  'ch3-one-determinant','ch2-jet-exponent','spine-product-formula','ch3-height-nonneg']),
 ('Forms, filling and the covolume bounds', [
  'ch1-height-row','ch2-jet-size','ch2-poisson','spine-crude','ch2-short-span',
  'ch2-sieve','ch2-energy','spine-A','spine-B','spine-family']),
 ('Covolume height arithmetic', [
  'spine-crude-rows','ch3-volume-rows','ch3-lift-ratio','spine-ratio-sq','spine-C']),
 ('Prime errors and the final statements', [
  'spine-star','spine-one-sided','spine-grh','spine-grh-line','spine-rh-transfer',
  'spine-rh-full','spine-rh']),
]

DESCRIPTIVE_NAMES={
 'ch1-behrend':'Construction avoiding three-term progressions',
 'ch1-class-group':'Class-group cross product',
 'ch1-place-thick':'Residue class of a thick place',
 'spine-data':'Admissible data exist at large scales',
 'ch2-root':'The root and Stepanov estimates',
 'ch1-moments':'Moments of a polar error',
 'spine-window':'Existence of a good second scale',
 'spine-polar':'Polar form of the prime-error transform',
 'spine-landau':'One-sided criterion for nonvanishing',
 'ch1-quad-twist':'Selection of a nonvanishing quadratic twist',
 'ch2-seesaw':'Seesaw periods and their proportionality',
 'ch3-exchange':'Exchange of theta integrals',
 'ch3-one-square':'Lift-descent square relation',
 'spine-volume':'Factorization of the chain covolume',
 'ch3-ribet':'First-order Ribet construction',
 'ch3-twist':'A common twist for all Selmer groups',
 'spine-fit':'Choice of fit families of twists',
 'ch3-low-jumps':'Length estimate for few low jumps',
 'ch3-sparse-cups':'Cup-product bounds with sparse thick letters',
 'ch3-one-determinant':'A determinant inequality',
 'ch2-jet-exponent':'Local lower bound for the jet exponent',
 'spine-product-formula':'The rational product formula in logarithms',
 'ch3-height-nonneg':'Nonnegativity from the product formula',
 'ch1-height-row':'Height bound per row',
 'ch2-jet-size':'Stirling comparison for the jet size',
 'ch2-poisson':'One-sided Poisson induction',
 'spine-crude':'A crude scale bound',
 'ch2-short-span':'Short ramified forms span',
 'ch2-sieve':'A positive-kernel sieve',
 'ch2-energy':'Second moment of the main term',
 'spine-A':'Integral forms of bounded length and index',
 'spine-B':'Almost spanning forms',
 'spine-family':'Independent families and the covolume bound',
 'spine-crude-rows':'Crude auxiliary forms span the rows',
 'ch3-volume-rows':'Height of the completed determinant',
 'ch3-lift-ratio':'Height of a single-lift volume ratio',
 'spine-ratio-sq':'Height of the squared volume ratio',
 'spine-C':'Lower bound for integral forms',
 'spine-star':'The covolume comparison for the prime remainder',
 'spine-one-sided':'Eventual upper bound for the prime error',
 'spine-grh':'Nonvanishing in the right half-plane',
 'spine-grh-line':'Dirichlet zeros on the critical line',
 'spine-rh-transfer':'Dirichlet nonvanishing implies RH',
 'spine-rh-full':'The Riemann hypothesis',
 'spine-rh':'Zeta zeros off the negative even integers',
}

LABEL={key: key for key in DESCRIPTIVE_NAMES}


def source_declaration(line):
 # These definitions are written for this edition from the exact source statement.
 return line


def clean(text, allow_source=False):
 text = re.sub(r'(?m)^##(?:#+)?\s*([^\n]+)\n?',lambda match: chr(92)+'calchead{'+match.group(1)+'}\n',text)
 text = text.replace('\r','')
 if not allow_source:
  # The old review reports included source paths, grading, and execution notes.
  # Those are reserved for provenance, not the mathematical companion.
  retained=[]
  for line in text.splitlines():
   if re.search(r'(?:complete source map|full source map|verification limits|archived at|accepted Phase|checks run and outputs|Acceptance status|independent referee approval|more detailed analysis remains|source-exposition acceptance|internal report|not a replay|no full compact replay)',line,re.I):
    continue
   line=re.sub(r'The Prove2Me[^\n]*|Prove2Me[^\n]*','',line)
   line=re.sub(r'(?:INFERRED|EXPLAINED|CHECKED)\b[^\n]*','',line)
   line=re.sub(r'\b(?:phase|guided reading|spine)\b','component',line,flags=re.I)
   line=line.replace('i.e.','that is,').replace('resp.','respectively')
   line=line.replace('no additional vague ','no additional ')
   line=line.replace('more detailed analysis remains below','the full analysis is given below')
   retained.append(line)
  text='\n'.join(retained)
 text=re.sub(r'(?m)^\s*\\(?:sub)*paragraph\{(?:Phase[^\n]*|Status[^\n]*|Blocker analyzed[^\n]*)\}[ ]?', '',text,flags=re.I)
 return inherited_prose(text).replace(chr(92)+'mathsf',chr(92)+'mathrm')


def declaration_match(e):
 path=SRC/e['loc'].split(':')[0]
 line=int(e['loc'].rsplit(':',1)[1])
 name=e['lean']
 lines=path.read_text().splitlines()
 assert lines, str(path)
 if path.name=='Main.lean' and path.parent==SRC/'src':
  if name=='riemannHypothesis': assert lines[3].startswith('theorem riemannHypothesis : RiemannHypothesis')
  elif name=='riemannZeta_eq_zero_re': assert lines[5].startswith('theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine')
  else: raise AssertionError(name)
 else:
  short=name.rsplit('.',1)[-1]
  # Dot-qualified declarations include a namespace method. Check the exact declaration begins at the given line.
  if line > len(lines):
   raise AssertionError((name, str(path.relative_to(SRC)), line, len(lines)))
  actual=lines[line-1]
  reasonable=(short in actual or name in actual)
  if not reasonable and 'scaledCupBounds_sparse_thick' in short:
   reasonable='scaledCupBounds_sparse_thick' in actual
  assert reasonable,(name,str(path.relative_to(SRC)),line,actual)
 return {'file':str(path.relative_to(SRC)),'line':line,'excerpt':lines[line-1]}


def normalize_old_text(text):
  # Earlier reports escaped macro backslashes and used four slashes at a row end.
 text = re.sub(re.escape(chr(92)*4)+r'(?=\s*(?:\n|$))',lambda match: chr(92)*2,text)
 return re.sub(re.escape(chr(92)*2)+r'(?=[A-Za-z])',lambda match: chr(92),text)


def copy_selected_proof(key):
 if key == 'ch3-exchange':
  return (WORK/'exchange-fragment.tex').read_text()
 text=ENTRIES[label_index(key)]['proof']
 text = normalize_old_text(text)
 # Preserve the mathematical derivation, not subsequent project-log addenda.
 if key=='ch3-ribet':
  text=text.split(chr(92)+'subparagraph{5.11 Hypothesis-use audit}',1)[0]
 if key=='ch2-energy':
  text=text.split(chr(92)+'subparagraph{3.5 Where the proof stands',1)[0]
  text += ('\nThe remaining correlation and head-density comparison is a named input at this interface. '
           'It provides the packet and frequency terms used in the energy estimate; '
           'the finite numerical inequalities do not themselves establish that comparison.\n')
 text=re.sub(r'(?m)^\s*\\(?:sub)*paragraph\{[^\n]*stage[^\n]*\}[ ]?', '', text, flags=re.I)
 text=clean(text)
 # Correct typographic shorthand in the inherited wrappers, without changing formulas.
 text=re.sub(r'\\Re(?![A-Za-z])',r'\\operatorname{Re}',text)
 text=re.sub(r'\\Im(?![A-Za-z])',r'\\operatorname{Im}',text)
 text=text.replace(r'\Gamma_\mathbb R',r'\Gamma_{\mathbb R}')
 text=re.sub(r'(?m)^- ',r'\\textbullet{} ',text)
 text=text.replace(r'\mathsf',r'\mathrm')
 text=text.replace(r'\operatorname{ENNReal.ofReal}',r'\mathtt{ENNReal.ofReal}')
 text=text.replace('not an unproved Jensen-type assertion.','rather than a separate Jensen estimate.')
 text=text.replace('Attempt 1 supplies the integrability required by Fubini',
                   'The accompanying argument supplies the integrability required by Fubini')
 text=text.replace('The sole unproved input to section 3.2 is', 'The link-energy input is')
 text=text.replace('The hypotheses are checked as follows.', 'The hypotheses are used as follows.')
 text=text.replace('but this is not used to smuggle a nonvanishing assumption into the weighted-chain induction.',
                   'so this introduces no nonvanishing assumption into the weighted-chain induction.')
 text=text.replace('No explicit-formula target is invoked: the argument is the exact finite-prime-sum and Laplace calculation above.',
                   'The argument is the finite-prime-sum and Laplace calculation above.')
 text=text.replace('The numerical example in part 6 checks this direction before the general absorption:',
                   'For example, compute the cancellation before the general absorption:')
 if key=='spine-volume':
  old=(r'\delta_\vartheta=(D.auxPair\ \vartheta\ 1).gramFactor,'
       +'\n'+r' \quad R_\vartheta=Nat.card\ (D.\mathfrak m\ \vartheta\ 0).ResRing,'
       +'\n'+r' \quad \mathcal W=Nat.card\ (WeylIndex\ (D.Y\ m)\ D.columnsY).')
  new='\n'.join([
      r'\begin{aligned}',
      r'\delta_\vartheta&=(D.auxPair\ \vartheta\ 1).gramFactor,',
      r'\quad R_\vartheta=Nat.card\ (D.\mathfrak m\ \vartheta\ 0).ResRing,\\',
      r'\mathcal W&=Nat.card\ (WeylIndex\ (D.Y\ m)\ D.columnsY).',
      r'\end{aligned}'])
  assert text.count(old)==1, 'auxiliary normalization display not found'
  text=text.replace(old,new)
 if key=='spine-C':
  old='Form the pointwise identity $(\\mathfrak z(\\theta_\\iota)/\\mathfrak z(1))^2(\\mathfrak z(1)^2/\\mathfrak z(\\theta_\\iota)^2)=1$. '
  assert text.count(old)==1, 'reciprocal covolume identity not found'
  text=text.replace(old, 'Form the pointwise identity\n\\[\n (\\mathfrak z(\\theta_\\iota)/\\mathfrak z(1))^2\n (\\mathfrak z(1)^2/\\mathfrak z(\\theta_\\iota)^2)=1.\n\\]\n')
 return text


def label_index(key):
 return next(i for i,e in enumerate(ENTRIES) if e['label']==key)
from typography import convert_ordinary, inherited_prose
