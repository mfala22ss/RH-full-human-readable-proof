import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path.cwd()
path = ROOT / 'blueprint/entries.json'
entries = json.loads(path.read_text())
source = (ROOT / 'work/phase5/apply_step2.py').read_text()
start = source.index('def markdown_to_tex')
end = source.index('def derivation', start)
ns = {'re': re}
exec(source[start:end], ns)
markdown_to_tex = ns['markdown_to_tex']

def convert(text):
    tex = markdown_to_tex(text)
    return re.sub(r'\\tag\{([^{}]+)\}', lambda m: r'\qquad\text{(' + m.group(1).replace('_', r'\_') + ')}', tex)

original = (ROOT / 'deliver/phase5/ch3-exchange.report.md').read_text()
start = original.index('## 3. Step-by-step derivation')
end = original.index('## 4. Exact source map', start)
proof = convert(original[start:end])
components = [
    ('top-period', 'Top standard exchange A: period and scalar package'),
    ('top-real-pair', 'Top standard exchange B: Witt frame, cutoff, and hc'),
    ('one-plane-constant-term', 'One-plane descent A: constant term and normalization'),
    ('one-plane-scalars', 'One-plane descent B: determinant vectors and induction'),
    ('equal-rank-applications', 'Equal-rank value A: the two exchange applications'),
    ('equal-rank-final-scalar', 'Equal-rank value B: norm comparison and nonzero common ratio'),
]
for filename, title in components:
    report = (ROOT / f'work/phase5/exchange/{filename}.report.md').read_text()
    proof += f'\n\n\\paragraph{{Component: {title}.}}\n' + convert(report)
proof += '\n\nThe Phase 4 scalar/modulus analysis and six Phase 5 component reports are archived under \\nolinkurl{deliver/phase5/ch3-exchange.report.md} and \\nolinkurl{work/phase5/exchange/}.'
for entry in entries:
    if entry['label'] == 'ch3-exchange':
        entry['checked'] = 'CHECKED'
        entry['proof'] = proof
        entry['faithfulness'] = 'CHECKED (self-review). ExchangeTheorem.lean:16-46 and EqualRankValue.lean:97-209 were checked, together with LowRankIdentity.lean:107-205 and RealPair.lean:19-132. The top standard exchange, one-plane constant term and determinant induction, both equal-rank applications, and the final nonzero common ratio are expanded with exact measure, character, support, quotient, and scalar normalizations. The compact custom argument replaces any need for a drop-in Gan-Qiu-Takeda application.'
        entry['attribution'] = 'NOT_NEEDED'
        entry['attribution_note'] = 'The complete custom compact argument is expanded from the Lean source. Gan-Qiu-Takeda Theorem 1.2(ii), Section 2.5, and Section 3.4 remain background with different hypotheses and measure conventions; no external theorem is invoked as a premise.'
path.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + '\n')
print(Counter(e['checked'] for e in entries))
print(Counter(e['attribution'] for e in entries))
