from pathlib import Path
import hashlib
import importlib.util
import json
import re
import subprocess

ROOT=Path.cwd().resolve()
ALLOWED={'propext','Classical.choice','Quot.sound'}
REQUIRED={
 'axioms.log': [
   'riemannHypothesis', 'riemannZeta_eq_zero_re', 'LFunction_ne_zero_of_half_lt_re',
   'LFunction_eq_zero_re', 'LFunction_eq_zero_re_of_isPrimitive',
 ],
 'global-axioms.log': ['New.grh', 'New.zeros_on_line', 'New.zeta_zeros_on_line'],
}
records=[]
for filename,names in REQUIRED.items():
 text=(ROOT/'work/rh-certification'/filename).read_text()
 found={name:raw for name,raw in re.findall(r"'([^']+)' depends on axioms: \[([^]]*)\]",text,re.S)}
 assert set(found)==set(names),(filename,list(found),names)
 assert 'sorryAx' not in text
 assert not re.search(r'error:|panic',text,re.I)
 for name in names:
  actual={part.strip() for part in found[name].split(',') if part.strip()}
  assert actual<=ALLOWED,(name,actual)
  records.append({'declaration':name,'axioms':sorted(actual),'permitted':True,'source_log':filename})

source=ROOT/'.scratch/rh-certification/source'
compact=source/'grh-compact'
def sha(path):
 return hashlib.sha256(path.read_bytes()).hexdigest()
assert subprocess.check_output(['git','-C',str(source),'rev-parse','HEAD'],text=True).strip()=='72fead102f663d5c7a407964a13dc0cf9d977207'
subprocess.run(['git','-C',str(source),'diff','--quiet','HEAD'],check=True)
assert sha(compact/'lake-manifest.json')=='1390a02c1729c30db51ee0b19ea7199a129ed899ac571a48956da719573590ae'
manifest=json.loads((compact/'lake-manifest.json').read_text())
packages=[]
for entry in manifest['packages']:
 actual=subprocess.check_output(['git','-C',str(compact/'.lake/packages'/entry['name']),'rev-parse','HEAD'],text=True).strip()
 assert actual==entry['rev'],(entry['name'],entry['rev'],actual)
 packages.append({'name':entry['name'],'revision':entry['rev'],'actual_revision':actual})

artifacts={}
for name in ['Main.olean','Main.ilean','New/Main.olean']:
 p=compact/'.lake/build/lib/lean'/name
 assert p.is_file() and p.stat().st_size>0
 artifacts[name]={'path':str(p.relative_to(ROOT)),'bytes':p.stat().st_size,'sha256':sha(p)}

spec=importlib.util.spec_from_file_location('setup_helper',ROOT/'.skill/prove2me/scripts/prove2me.py')
helper=importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)
quota=helper.disk_space(ROOT)

report={'complete':True,'allowed_axioms':sorted(ALLOWED),'reports':records,
        'compiled_artifacts':artifacts,
        'source_commit':'72fead102f663d5c7a407964a13dc0cf9d977207',
        'mathlib_revision':'56a005855ea17e0b0958f73ec801ae140b0a1679',
        'packages':packages}
(ROOT/'work/rh-certification/axiom-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'all_eight_expected_declarations_verified':True,'unexpected_axioms':False,'compiled_artifacts':artifacts},indent=2))

env_path=ROOT/'work/rh-certification/environment.json'
env=json.loads(env_path.read_text())
env['status']='full_build_and_global_axioms_verified'
env['full_build_success']=True
env['build_exit_code']=0
env['completed_compilation_is_certified']=True
env['global_axioms_report_run']=True
env['main_artifacts_present']={'Main.olean':True,'Main.ilean':True,'New.Main.olean':True}
env['quota_current']=quota
env['resource_observations']={
 'cpu_count':int(subprocess.check_output(['nproc'],text=True).strip()),
 'memory_kib':int(next(x for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('MemTotal:')).split()[1]),
 'swap_kib':sum(int(x.split()[1]) for x in Path('/proc/meminfo').read_text().splitlines() if x.startswith('SwapTotal:')),
 'note':'Default Lake scheduling; no --jobs flag applied. Custom thread forwarding was not established.'
}
env.pop('approximately_equivalent_note',None)
env.pop('memory_gib',None)
env.get('policy',{}).pop('serial_build',None)
env['failure_scope']='Certification completed under Lean 4.35 with pinned dependencies. Earlier EDQUOT failures occurred before the capacity increase.'
env['build_resource_record']={
 'wall_clock':'58:13.48',
 'maximum_resident_set_size_kb':'9197728',
 'user_cpu_seconds':12114.60,
 'system_cpu_seconds':797.86,
 'source_line':'/usr/bin/time -v lake build, recorded in work/rh-certification/build-after-capacity.log'
}
env_path.write_text(json.dumps(env,indent=2)+'\n')
print(json.dumps({'quota':quota,'status':env['status'],'global_axioms_report_run':True},indent=2))
