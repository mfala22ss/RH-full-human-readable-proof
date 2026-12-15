import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path.cwd()
OUT = ROOT / 'work/phase5'
OUT.mkdir(exist_ok=True)
source = ROOT / 'blueprint/entries.json'
backup = OUT / 'entries.phase3.json'
if not backup.exists():
    shutil.copy2(source, backup)
entries = json.loads(backup.read_text())
labels = {
    'spine-data': ('spine-data', 'DataExist.lean:52-108'),
    'spine-volume': ('spine-volume', 'TriangleNorms.lean:20-66 and RowVolume.lean:37-58'),
    'ch1-quad-twist': ('ch1-quad-twist', 'ZeroFreeTwist.lean:25-188'),
    'ch3-one-square': ('ch3-one-square', 'OneSquare.lean:22-134'),
}

def markdown_to_tex(body):
    lines = []
    in_fence = False
    for raw in body.splitlines():
        line = raw.rstrip()
        stripped = line.lstrip()
        if stripped.startswith('```'):
            in_fence = not in_fence
            lines.append('\\begin{verbatim}' if in_fence else '\\end{verbatim}')
            continue
        if in_fence:
            lines.append(raw)
            continue
        if line.startswith('#### '):
            line = '\\subparagraph{' + line[5:].strip() + '}'
        elif line.startswith('### '):
            line = '\\subparagraph{' + line[4:].strip() + '}'
        elif line.startswith('## '):
            line = '\\paragraph{' + line[3:].strip() + '}'
        elif line.startswith('# '):
            line = '\\paragraph{' + line[2:].strip() + '}'
        else:
            indent = len(line) - len(stripped)
            if stripped.startswith('* ') or stripped.startswith('- '):
                line = ('\\par\\noindent\\hspace{' + str(indent // 2 + 1) + 'em}' +
                        '\\textbullet\\ ' + stripped[2:])
            elif len(stripped) > 2 and stripped[0].isdigit() and '. ' in stripped[:4]:
                number, rest = stripped.split('. ', 1)
                line = '\\par\\noindent\\textbf{' + number + '.} ' + rest
        lines.append(line)
    if in_fence:
        lines.append('\\end{verbatim}')
    return '\n'.join(lines)


def derivation(label):
    text = (ROOT / f'deliver/phase5/{label}.report.md').read_text()
    start = text.index('## 3. Step-by-step derivation')
    end = text.index('## 4. Exact source map', start)
    body = text[start:end]
    tex = markdown_to_tex(body)
    tex = re.sub(r'\\tag\{([^{}]+)\}', lambda m: r'\qquad\text{(' + m.group(1).replace('_', r'\_') + ')}', tex)
    return tex.strip() + f'\n\nThe complete source map and verification limits are archived at \\nolinkurl{{deliver/phase5/{label}.report.md}}.'

faith = {
    'spine-data': 'CHECKED (self-review). Lines 52-108 of DataExist.lean were checked: the rank brackets, modulus and prime-window bounds, Behrend order condition, all five scale fields, and the final tower-degree density chain are expanded. The analytic prime-window declaration remains a named input, not a literature comparison.',
    'spine-volume': 'CHECKED (self-review). TriangleNorms.lean:20-66 and RowVolume.lean:37-58 were checked, including both inductions, the beta=0 injectivity branch, the Hecke hypothesis, determinant product, cost recurrence, and normalization. No nonvanishing claim is made for the `one_square` scalar.',
    'ch1-quad-twist': 'CHECKED (self-review). ZeroFreeTwist.lean:25-188 was checked, including the three-lines estimate, exceptional and nonsquare Jacobi pairs, integrated tail estimate, primitive and conductor preparation, reciprocity, and scale chain. No direct application of Jutila Theorem 2 is asserted.',
    'ch3-one-square': 'CHECKED (self-review). OneSquare.lean:22-134 was checked, including weighted-norm approximation, closedness of the scalar line, both equivariance fields, support-dependent integrability, finite-sum Fubini, and division only by c different from zero. The sequential scalar may still vanish.',
}
for entry in entries:
    label = entry['label']
    if label in labels:
        report, lines = labels[label]
        entry['checked'] = 'CHECKED'
        entry['proof'] = derivation(report)
        entry['faithfulness'] = faith[label]
        entry['phase4_report'] = f'deliver/phase5/{report}.report.md'
source.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + '\n')
from collections import Counter
print('Source grades:', Counter(e['checked'] for e in entries))
