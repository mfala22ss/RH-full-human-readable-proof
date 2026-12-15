import json
import math
from pathlib import Path

ROOT = Path.cwd()
out = ROOT / 'work/phase5'
toys = json.loads((ROOT / 'work/phase3/toy-examples.json').read_text())

# A scale check and a completely explicit density-chain example.
a = 0.0008
y = 250000
n = 7
W = math.exp(a * y)
h3 = 1e12 * y ** 2
hL = (8019 + 2) * 10368 ** n * y ** (n + 1)
h5 = 2 * 3 + 1e6
hC = 8019 * 2 ** n * n * y
assert h3 <= W and hL <= W and h5 <= W and hC <= W
A, n2, W2, H, Z, card = 1, 2, 100, 2, 20, 1
q = H ** n2 / (n2 * H ** 2)
assert q <= card
assert A * n2 * 2 ** n2 <= W2
assert H ** 2 <= W2 ** 2
assert Z <= W2 * 2 ** n2 * H ** n2
assert A * Z <= card * W2 ** 4
toys['spine-data'] = {
    'toy': 'a=0.0008, y=250000, n=7; density example A=1, n=2, W=100, H=2, Z=20, card=1',
    'computation': f'W=exp(16)={W:.6e}; h3={h3:.6e}, hL={hL:.6e}, h5={h5:.6e}, hC={hC:.6e}, all <= W={W:.6e}. Density: q=H^n/(nH^2)={q:g}; AZ={A*Z}; card*W^4={card*W2**4}; card*W^6={card*W2**6}.',
    'interpretation': 'The first numerical check shows the eventual inequalities used in the constructor, not an actual prime or Behrend witness. The second example has all hypotheses of (D0)-(D3) and verifies towerDeg=20 <= 100000000 = card*W^4 <= card*W^6 = 1000000000000. These are computations with explicit real data, not asymptotic assertions.'
}

# Scalar recurrences for two links, plus the zero-scalar branch.
eta_beta = [(2, 3), (4, 1)]
k0 = 5
k1 = eta_beta[0][0] * eta_beta[0][1] * k0
k2 = eta_beta[1][0] * eta_beta[1][1] * k1
assert (k1, k2) == (30, 120)
assert [(n + n * n, (n + 1) ** 2) for n in range(3)] == [(0, 1), (2, 4), (6, 9)]
toys['spine-volume'] = {
    'toy': 'kappa0=5, eta0*beta0=6, eta1*beta1=4; weights and beta may be zero',
    'computation': 'kappa1=6*5=30; kappa2=4*30=120. Costs: 0+0^2=0<=1, 1+1^2=2<=4, 2+2^2=6<=9. At beta_n=0: q_n=0, so chain injectivity gives z_t(x)=0 and then x=0 without division. Volume example: |c|^D*lambda_1*lambda_2 = 3^2*2*5=90.',
    'interpretation': 'The numerical recurrence uses the actual update kappa(n+1)=(eta_n beta_n)kappa_n and cost n+n^2<=(n+1)^2. The zero branch does not divide by beta_n. The final product illustrates that nonzero chain volume can come from the injectivity theorem and the volume formula, not from proving an exchange scalar nonzero.'
}

# The exact numerical shape of the star comparison.
d, main, mrem, L, n, delta = 2, 50, 10, 3, 1, 24
h = main - mrem + L
left = d * (main - 3 * L)
right = d * h + (d - n) * (-h) + 2 * delta
assert (h, left, right) == (43, 82, 91)
logB, budget = 3, 6
target = logB ** 2 * budget
assert mrem <= target
toys['spine-star'] = {
    'toy': 'd=2, mainHeight=50, m rem=10, L=3, n=1, delta=24, logB=3, budget=6',
    'computation': f'h={h}; d(mainHeight-3L)={left} <= d*h+(d-n)(-h)+2delta={right}. Then m rem={mrem} <= (logB)^2*budget={target}.',
    'interpretation': 'This is the exact direction used at Main.lean:137-146: first compare Theorem C with the family h, then cancel d*h after division by d>0. The final displayed budget is checked numerically; no square-root or positivity claim is made for mainHeight or for the two errors separately.'
}

(out / 'toy-examples.json').write_text(json.dumps(toys, indent=2, ensure_ascii=False) + '\n')
print('Wrote numerical examples for spine-data, spine-volume, and spine-star.')
