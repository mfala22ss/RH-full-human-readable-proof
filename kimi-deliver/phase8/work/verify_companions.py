from pathlib import Path
import hashlib, json, os, re, subprocess

ROOT = Path.cwd().resolve()
PROJECT = Path(os.environ.get('GRH_CERTIFICATION_PROJECT', str(ROOT / '.scratch/rh-certification/source/grh-compact'))).resolve()
LAKE = Path(os.environ.get('GRH_LAKE', str(Path.home() / '.elan/toolchains/leanprover--lean4---v4.35.0/bin/lake'))).resolve()
assert PROJECT.is_dir(), PROJECT
assert LAKE.is_file(), LAKE
OUT = ROOT / 'work/phase8/companions-lean4.35'
OUT.mkdir(parents=True, exist_ok=True)
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
DEFAULT_TIMEOUT = {'timeout': 300}
env = dict(os.environ)
env['ELAN_HOME'] = str(Path.home() / '.elan')
env['PATH'] = str(LAKE.parent) + ':/opt/lean/bin:/opt/math/bin:/usr/local/bin:/usr/bin:/bin'

version = subprocess.run([str(LAKE.parent / 'lean'), '--version'], capture_output=True, text=True, check=True).stdout.strip()
records = []
total_axioms = 0
for source in sorted((ROOT / 'deliver/section-audits').glob('[0-9][0-9]-*/section-*.lean')):
    text = source.read_text()
    assert not re.findall(r'(?m)^\s*(?:sorry|admit|native_decide|axiom)\b', text), source
    process = subprocess.run([str(LAKE), 'env', 'lean', '-DautoImplicit=false', str(source)], cwd=PROJECT,
                             env=env, capture_output=True, text=True, **DEFAULT_TIMEOUT)
    output = process.stdout + process.stderr
    (OUT / (source.parent.name + '.log')).write_text(output)
    axiom_reports = re.findall(r"(?m)^'[^']+' depends on axioms: \[([^\]]*)\]", output)
    unexpected = []
    for report in axiom_reports:
        names = {name.strip() for name in report.split(',') if name.strip()}
        if names - ALLOWED:
            unexpected.append(sorted(names - ALLOWED))
    axiom_count = len(axiom_reports)
    total_axioms += axiom_count
    record = dict(section=source.parent.name, source=str(source.relative_to(ROOT)),
                  sha256=hashlib.sha256(source.read_bytes()).hexdigest(), returncode=process.returncode,
                  axiom_reports=axiom_count, unexpected_axioms=unexpected,
                  sorryAx=('sorryAx' in output), diagnostics=output)
    records.append(record)
    print(source.parent.name, 'exit', process.returncode, 'axiom reports', axiom_count, flush=True)

assert len(records) == 12, len(records)
assert total_axioms == 92, total_axioms
assert all(r['returncode'] == 0 and not r['unexpected_axioms'] and not r['sorryAx'] for r in records)
report = dict(environment={'lean': version, 'invocation': 'lake env lean -DautoImplicit=false',
                          'compact_project': str(PROJECT.relative_to(ROOT)) if PROJECT.is_relative_to(ROOT) else str(PROJECT),
                          'environment_location': 'inside archive' if PROJECT.is_relative_to(ROOT) else 'external pinned workspace environment',
                          'scope': 'Twelve module-independent companion files, not another compact build.'},
              counts={'companions': 12, 'axiom_reports': total_axioms, 'unexpected_axiom_reports': 0},
              companions=records)
(OUT / 'validation.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report['counts'], indent=2))
