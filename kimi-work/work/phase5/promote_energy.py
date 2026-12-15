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
original = (ROOT / 'deliver/phase5/ch2-energy.report.md').read_text()
start = original.index('## 3. Step-by-step derivation')
end = original.index('## 4. The two analytic inputs', start)
proof = markdown_to_tex(original[start:end])
proof += '\n\n' + markdown_to_tex((ROOT / 'work/phase5/energy/RESOLUTION.md').read_text())
proof += '\n\nThe Phase 4 map and Phase 5 residual resolution are archived at \\nolinkurl{deliver/phase5/ch2-energy.report.md} and \\nolinkurl{work/phase5/energy/RESOLUTION.md}.'
for entry in entries:
    if entry['label'] == 'ch2-energy':
        entry['checked'] = 'CHECKED'
        entry['proof'] = proof
        entry['faithfulness'] = 'CHECKED (self-review). CrudeEnergy.lean:180-191 and Moments.lean:105-182 were checked. Phase 4 supplies the outer energy decomposition, scale estimates, support, determinant transport, and two limits. Phase 5 supplies packet injectivity and hypotheses, local correlation and head-density normalization, the frame-scale cancellation, and the numerical sieve comparison including the tail. The remaining hypotheses are identified in GlobalToLocal.lean:175-208, FiniteSystem.lean:150-169 and 229-242, GlobalSieve.lean:166-179, Setup.lean:266-318, and BesselSystem.lean:47-77.'
path.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + '\n')
print(Counter(e['checked'] for e in entries))
