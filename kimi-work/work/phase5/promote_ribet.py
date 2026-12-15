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
original = (ROOT / 'deliver/phase5/ch3-ribet.report.md').read_text()
start = original.index('## 5. Step-by-step derivation')
end = original.index('## 6. Exact source map', start)
proof = markdown_to_tex(original[start:end])
resolution = (ROOT / 'work/phase5/ribet-k/RESOLUTION.md').read_text()
proof += '\n\n' + markdown_to_tex(resolution)
proof += '\n\nSource maps are archived at \\nolinkurl{deliver/phase5/ch3-ribet.report.md} and \\nolinkurl{work/phase5/ribet-k/RESOLUTION.md}.'
for entry in entries:
    if entry['label'] == 'ch3-ribet':
        entry['checked'] = 'CHECKED'
        entry['proof'] = proof
        entry['faithfulness'] = 'CHECKED (self-review). RibetFirstOrder.lean:91-245 was checked. The Phase 4 expansion covers the block determinant, Fitting ideal, ordered support, Cramer coefficient, and valuation. Phase 5 additionally checks the normaliser evaluation at lines 178-180 and the module and nonunit calculation at lines 181-184. No residual mathematical step remains in this entry and no literature substitution is used.'
path.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + '\n')
print(Counter(e['checked'] for e in entries))
