import json
from hashlib import sha256
from pathlib import Path

ROOT = Path('.')
Epath = Path('work/phase7/entries.json')
verified = json.loads(Path('work/phase7/promotion-review.json').read_text()) if Path('work/phase7/promotion-review.json').exists() else {}
completed = verified.get('completed_order', [])
assert len(completed) == len(set(completed))
for label in completed:
    item = verified[label]
    assert item['review'] == 'accepted'
    source = Path(item['report'])
    destination = Path('work/phase7/promotions') / f'{label}.report.md'
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists():
        destination.write_bytes(source.read_bytes())
    assert destination.read_bytes() == source.read_bytes(), label
    assert sha256(destination.read_bytes()).hexdigest() == item['sha256'], label
entries = json.loads(Epath.read_text())
for label in completed:
    row = next(e for e in entries if e['label'] == label)
    assert row['explanation_status'] in {'CHECKED','INFERRED','EXPLAINED'}, (label, row['explanation_status'])
for label in completed:
    next(e for e in entries if e['label'] == label)['explanation_status'] = 'EXPLAINED'
Epath.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + '\n')
from collections import Counter
counts = Counter(e['explanation_status'] for e in entries)
assert sum(counts.values()) == 45
Path('work/phase7/current-counts.json').write_text(json.dumps(counts, indent=2) + '\n')
print(dict(counts))
