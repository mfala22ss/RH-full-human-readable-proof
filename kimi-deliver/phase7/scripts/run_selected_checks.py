import json, re, subprocess
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone

checks = [
 ('grh','.ultramath/smxowuwo4/m1/checks/GRHChecks.lean'),
 ('polar','.ultramath/smxowuwo4/m2/PolarChecks.lean'),
 ('window','.ultramath/smxowuwo4/m3/checks/WindowChecks.lean'),
 ('crude','.ultramath/smxowuwo4/m4/checks/CrudeArithmeticChecks.lean'),
 ('height-arith','.ultramath/smxowuwo4/m5/checks/HeightArithmeticChecks.lean'),
 ('height-toy','.ultramath/smxowuwo4/m5/checks/HeightToyChecks.lean'),
 ('ratio-sq','.ultramath/smxowuwo4/m6/checks/RatioSqToy.lean'),
 ('twist','.ultramath/smxoxhta6/m1/TwistToyChecks.lean'),
 ('sparse-cups','.ultramath/smxoxhta6/m2/checks/SparseCupsChecks.lean'),
 ('root','.ultramath/smxoxhta6/m3/RootLemmaChecks.lean'),
 ('lift-ratio','.ultramath/smxoxhta6/m4/Checks.lean'),
 ('crude-rows','.ultramath/smxoxhta6/m5/CrudeRowsChecks.lean'),
 ('low-jumps','.ultramath/smxoxhta6/m6/checks/ArithmeticChecks.lean'),
 ('fit','.ultramath/smxoxhta6/m7/FitChecks.lean'),
]
assert len(checks) == 14
folder=Path('deliver/phase7/gates/final-lean'); folder.mkdir(parents=True,exist_ok=True)
date=datetime.now(timezone.utc)
log=[]
version=subprocess.run(['lean','--version'],capture_output=True,text=True).stdout.strip()
log += [version, 'Installed Lean 4.33.1 only. These checks do not import or replay compact Lean 4.35.0.']
records=[]
for name,path in checks:
 source=Path(path)
 if not source.exists():
  raise RuntimeError(f'missing focused check: {path}')
 src=source.read_text()
 forbidden=re.findall(r'(?m)^\s*(?:sorry|admit|native_decide|axiom)\b',src)
 assert not forbidden,(name,forbidden)
 proc=subprocess.run(['lean',path],capture_output=True,text=True,timeout=300)
 (folder/f'{name}.log').write_text(proc.stdout+proc.stderr)
 out=proc.stdout+proc.stderr
 record={'name':name,'path':path,'sha256':sha256(source.read_bytes()).hexdigest(),'returncode':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr}
 records.append(record)
 log += [f'{name}: exit {proc.returncode}, {len(out.strip())} diagnostic characters',out]
 if proc.returncode != 0:
  raise RuntimeError(f'focused check failed: {name}')
 if name != 'grh' and out.strip():
  raise RuntimeError(f'focused check had unexpected diagnostics: {name}: {out}')
 assert not re.search(r'\bsorryAx\b',out)
log_path=folder/'ALL.log'; log_path.write_text('\n'.join(log)+'\n')
assert len(records)==14
print(json.dumps({'count':len(records),'compiled':True,'all_no_placeholders':True,'lean_version':version,'log':str(log_path),'grh_axiom_output':next(r for r in records if r['name']=='grh')['stdout']},indent=2))
Path('work/phase7/selected-checks.json').write_text(json.dumps({'lean_version':version,'checks':records},indent=2)+'\n')
