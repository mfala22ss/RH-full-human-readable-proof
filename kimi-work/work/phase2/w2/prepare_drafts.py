from pathlib import Path

root = Path.cwd()
source = (root / 'work/phase2/w2/87ce1f5d-723a-52bd-bf81-a8faaaa4f617.accepted.lean').read_text().splitlines()
# These are line ranges in the accepted Lean 4.33.1 port. They copy the
# published source proof and only the local supporting sections it needs.
prime = '\n'.join(source[1114:1164]) + '\n'
re_start = prime.index('/-- For a prime d')
prime_start = prime.index('variable [NeZero M]')
re_only = prime[:prime_start] + 'end\n\nend GRHLean\nend\n'
prime_only = prime[:re_start] + prime[prime_start:]
remainder_support = '\n'.join(source[1114:1410]) + '\n'
header = '''/-
DRAFT ONLY. NOT SUBMITTED TO PROVE2ME.

Source: Anthropic, grh-compact, commit
72fead102f663d5c7a407964a13dc0cf9d977207, Apache-2.0.
Proof: Levent Alpoge's argument, with Claude.
The theorem statement and proof below are extracted from the accepted Lean 4.33.1
GRHLean port in submission `87ce1f5d-723a-52bd-bf81-a8faaaa4f617`.
The compact originals are identified separately in the accompanying manifest.
This is not a new proof and not a replay of the compact Lean 4.35.0 environment.
-/

import Definitions.Def_GRHLeanT007

'''
(root / 'drafts/re_logDerivMean_one.lean').write_text(header + re_only + '\n#print axioms GRHLean.re_logDerivMean_one\n')
(root / 'drafts/primeError_eq_sum.lean').write_text(header + prime_only + '\n#print axioms GRHLean.primeError_eq_sum\n')
(root / 'drafts/Data.remainder_eq.lean').write_text(header + remainder_support + '\n#print axioms GRHLean.Data.remainder_eq\n')
for name in ('re_logDerivMean_one', 'primeError_eq_sum', 'Data.remainder_eq'):
    p = root / 'drafts' / f'{name}.lean'
    print(name, len(p.read_text().splitlines()), 'lines')
