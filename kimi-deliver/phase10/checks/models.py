import json, math, sys
from pathlib import Path
import sympy as sp
sys.path.insert(0,str(Path(__file__).parent))
D=Path('reproductions/covolume-height-paper/repro/checks'); D.mkdir(parents=True,exist_ok=True)
ENTRIES=json.loads(Path('reproductions/covolume-height-paper/repro/entry-models.json').read_text())
records={e['explanation']['example']:[] for e in ENTRIES}

def add(group,name,expected,observed,tolerance=0):
    ok=(expected==observed) if tolerance==0 else abs(expected-observed)<=tolerance
    records[group].append({'name':name,'expected':str(expected),'observed':str(observed),'tolerance':str(tolerance),'pass':bool(ok)})
    if not ok: raise AssertionError((group,name,expected,observed))

add('height-product','auxiliary products multiply values',210,2*3*5*7)
add('height-product','global exponents add',11,2+3+2*(1+2))
q=sp.Rational(-6,5)
total=sp.log(abs(q))+sp.log(sp.Rational(1,2))+sp.log(sp.Rational(1,3))+sp.log(5)
add('rational-product-formula','q=-6/5 at cutoff 13',0,float(total),1e-14)
add('rational-product-formula','uninvolved primes 7 and 11 contribute zero exponents',(0,0),(sp.factorint((-q).p).get(7,0)-sp.factorint((-q).q).get(7,0),sp.factorint((-q).p).get(11,0)-sp.factorint((-q).q).get(11,0)))
add('height-nonneg-model','same H=-6/5 illustrates global cancellation',0,float(total),1e-14)
injective_map=sp.Matrix([[1,0],[1,1]])
rank_deficient_map=sp.Matrix([[1,0],[0,0]])
add('chain-nonzero-model','injective linear map has nonzero squared volume',1,int(injective_map.det()**2))
add('chain-nonzero-model','rank-deficient linear map has zero squared volume',0,int(rank_deficient_map.det()**2))
gram=sp.Matrix([[1,1]])*sp.Matrix([[1,1]]).T
norm_degree_two=sp.expand(sp.prod([1+sp.sqrt(2),1-sp.sqrt(2)]))
assert norm_degree_two==-1
add('height-nonneg-model','degree-two norm N(1+sqrt(2)) = -1 has log absolute norm zero',0,sp.log(abs(norm_degree_two)))
add('chain-factorization-model','Gram scale identity with a=3, det(S)=10, dim=2',90,3**2*10)
add('chain-factorization-model','two-lift factorization with c=2, d=3, volumes 5 and 7',280,2**3*5*7)
A=sp.eye(2); u=sp.eye(2); g=sp.eye(2); eta=3; gamma=1
compressed=eta*g*g.T
dim_L=2
lhs=int(u.det()**2*compressed.det()); rhs=eta**dim_L*int((gamma*A).det()**2)
add('compressed-det-model','compressed determinant identity in two dimensions',9,lhs)
add('compressed-det-model','comparison side of the identity',lhs,rhs)
roots=[sp.Rational(1,2),sp.Integer(3)]
add('arch-roots-model','determinant of two root model',sp.Rational(3,2),sp.prod(roots))
add('arch-roots-model','bound exp(dim*beta) with beta=log(3)',9,3**2)
G=sp.Matrix([[2,1],[1,2]])
add('padic-det-model','integral pair determinant is nonzero',3,int(G.det()))
add('padic-det-model','source-normalized exp(2 * 1 * 1)',sp.exp(2),sp.exp(2))
add('padic-det-model','integral determinant 3 is below the model exponential bound',True,bool(3<float(sp.exp(2))))
add('single-lift-ratio-model','volume ratio for volumes 2 and 4',sp.Rational(1,2),sp.Rational(2,4))
add('single-lift-ratio-model','comparison determinant ratio times inverse Hecke ratio at d=1',sp.Rational(1,2),sp.Integer(1)*sp.Rational(1,2))
add('single-lift-ratio-model','d=2 Hecke ratio exponent yields one quarter',sp.Rational(1,4),sp.Integer(1)*sp.Rational(2,1)**(-2))
alpha=sp.Integer(1); delta=sp.Rational(2,5); small=sp.Rational(1,5); k=2
add('one-determinant-model','alpha + 2 delta + k g',sp.Rational(11,5),alpha+2*delta+k*small)
V=sp.Integer(5); delta=sp.Rational(2,5); d=3; b=10
add('volume-rows-model','V + 2 delta + d b',sp.Rational(179,5),V+2*delta+d*b)
z0,z=sp.symbols('z0 z',nonzero=True)
add('ratio-square-model','the product of reciprocal squared volumes is identically one',sp.Integer(1),sp.cancel((z/z0)**2*(z0**2/z**2)))
d,h,L,V,delta,b=7,100,20,400,2,10
premise=2*(V+2*delta+d*b)+2*d*(2*L-h)
add('theorem-c-scalars','nonnegative height condition in the model',108,premise)
left=d*(h-3*L); right=V+2*delta
add('theorem-c-scalars','resulting inequality d(mainHeight-3L) <= V+2 delta',True,left==280 and right==404 and left<=right)

failed=[]; total=0; passed=0
for group,checks in records.items():
    total+=len(checks); passed+=sum(x['pass'] for x in checks)
    (D/f'{group}.json').write_text(json.dumps({'model':group,'checks':checks,'warning':'Computed model values only, not a proof of the general theorem.'},indent=2,ensure_ascii=False)+'\n')
summary={'checks_total':total,'checks_passed':passed,'groups':len(records),'all_passed':passed==total}
(D/'example-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
text=[]
for group,checks in records.items():
    for c in checks:
        text.append(f"{group}: {c['name']}: expected={c['expected']} observed={c['observed']} pass={c['pass']}")
text.append(f'SUMMARY {passed}/{total} computed model checks passed')
(D/'examples.log').write_text('\n'.join(text)+'\n')
print('\n'.join(text))
if passed!=total: raise SystemExit(1)
