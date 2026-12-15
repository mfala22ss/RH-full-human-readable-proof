import json
import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path.cwd()
path = ROOT / 'blueprint/entries.json'
backup = ROOT / 'work/phase5/entries.step2.json'
if not backup.exists():
    shutil.copy2(path, backup)
entries = json.loads(path.read_text())

# Import only the safe conversion functions from the Step 2 script.
source = (ROOT / 'work/phase5/apply_step2.py').read_text()
start = source.index('def markdown_to_tex')
end = source.index('\nfaith = {', start)
ns = {'re': re}
exec(source[start:end], ns)

text = (ROOT / 'deliver/phase5/spine-landau.report.md').read_text()
start = text.index('## 3. Step-by-step derivation')
end = text.index('## 4. Application to the prime-error criterion')
# Include both the Landau theorem and its prime-error application.
end = text.index('## 5. Exact source map and verification status', start)
tex = ns['markdown_to_tex'](text[start:end])
tex = re.sub(r'\\tag\{([^{}]+)\}', lambda m: r'\qquad\text{(' + m.group(1).replace('_', r'\_') + ')}', tex)
tex += '\n\nThe full source map and bibliographic limitation are archived at \\nolinkurl{deliver/phase5/spine-landau.report.md}.'

notes = {
    'ch1-behrend': ('VERIFIED', 'Shapira Theorem 1 on pages 1-2 of the saved author PDF was compared with DataExist.lean:20-36. The asymptotic integer-set formulation differs from the fully quantified cyclic-coset statement, so the local sphere proof is used instead; this is not claimed as a literal theorem match.'),
    'ch1-quad-twist': ('VERIFIED', 'Jutila Theorem 2 on page 193 of the saved scan was compared with the Lean development. Its character family, exponent, and normalization differ from zero_density_quadTwist. ZeroFreeTwist.lean:25-188 gives its own Gaussian-smoothed argument, so no direct application of Jutila is required.'),
    'spine-data': ('PENDING', 'The local prime-window declaration is fully used, but its attribution to Montgomery and Vaughan Corollary 11.19 has not been compared against a primary full text. The reader must match the exact hypotheses in AuxiliaryPrimes.lean:69-71, including eventual uniformity, $k>1$, $M^k\\le W^A$, $4\\mid M$, and $\\log p\\in[U,U+W]$. No book statement is paraphrased from memory.'),
    'spine-landau': ('PENDING', 'Montgomery and Vaughan Lemma 15.1 was not available at theorem level. The reader must match beta positivity, exponential growth, the far-right Laplace identity, analyticity on the closed right half-plane, punctured residues, the real-residue sign, and the eventual one-sided bound exactly as displayed in PolarLandau.lean:34-36 and 88-89, and restated with all hypotheses in \\nolinkurl{work/phase5/ATTRIBUTION.md}. The comparison must also track the corrected measure, complex MGF, endpoint supremum, and quotient normalizations. No unavailable book wording is supplied here.'),
    'ch3-exchange': ('PENDING', 'Gan-Qiu-Takeda Theorem 1.2(ii), Section 2.5, and Section 3.4 were compared as background, but no exact replacement has been established for the compact top standard exchange, one-plane descent, and equal-rank nonvanishing declarations. The custom Γ.qms and determinant normalizations must be checked directly; Tamagawa positivity is not a substitute for the possibly zero one_square scalar.'),
}
for entry in entries:
    label = entry['label']
    if label == 'spine-landau':
        entry['checked'] = 'CHECKED'
        entry['proof'] = tex
        entry['faithfulness'] = 'CHECKED (self-review). PolarLandau.lean:34-136 was checked in full, including the corrected measure, initial-interval positivity, LUB endpoint, meromorphic identity, removable product, Taylor signs, and lintegral/Tonelli contradiction. PrimeError.lean:69-111, OneSidedCriterion.lean:28-36, and ZeroFreeTwist.lean:193-206 were checked for the application. Only the primary comparison with Montgomery and Vaughan Lemma 15.1 remains open, and it is recorded under attribution rather than as a mathematical gap.'
        entry['phase4_report'] = 'deliver/phase5/spine-landau.report.md'
    attribution, note = notes.get(label, ('NOT_NEEDED', ''))
    entry['attribution'] = attribution
    entry['attribution_note'] = note
    entry = {k: entry[k] for k in entry}

# Put attribution immediately after the source grade in serialized records.
ordered = []
for entry in entries:
    row = {}
    for key, value in entry.items():
        row[key] = value
        if key == 'checked':
            row['attribution'] = entry['attribution']
            row['attribution_note'] = entry['attribution_note']
    ordered.append(row)
path.write_text(json.dumps(ordered, indent=2, ensure_ascii=False) + '\n')
print('Source grades:', Counter(e['checked'] for e in ordered))
print('Attribution:', Counter(e['attribution'] for e in ordered))
