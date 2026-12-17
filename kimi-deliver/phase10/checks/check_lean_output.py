import json,re
from pathlib import Path
D=Path('reproductions/covolume-height-paper')
text=(D/'logs/lean-audit.txt').read_text()
records=dict(re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",text))
new=['Phase09Section01.source_sign_for_constant_one','Phase09Section02.det_bound_of_eigenvalues',
 'Phase09Section02.adjoint_injective_of_surjective','Phase09Section02.compressed_det_ne_zero_of_comparison',
 'Phase09Section03.nonneg_of_reciprocal_squares','Phase09Section03.covolume_reciprocal_squares',
 'Phase09Section03.theoremC_scalar_remainder']
sources=['HeightLe.nonneg','Data.norm_det_compressedGramOp_arch_le','Data.heightLe_liftVolume_ratio',
 'Data.volume_iota_eq_prod_liftVolume','Data.heightLe_volume_rows','Data.heightLe_volume_ratio_sq','Data.integral_forms_long']
expected=new+sources
assert set(records)==set(expected), (set(expected)-set(records),set(records)-set(expected))
allowed={'propext','Classical.choice','Quot.sound'}
for name,vals in records.items():
    assert {v.strip() for v in vals.split(',') if v.strip()}<=allowed,(name,vals)
source='\n'.join(p.read_text() for p in (D/'lean/Paper').rglob('*.lean'))
for token in ['sorry','admit','native_decide','decide +native']:
    assert token not in source,token
assert not re.search(r'^\s*axiom\s+',source,re.M)
result={'lean_version':'4.35.0','companion_reports':len(new),'source_reports':len(sources),
 'allowed_axioms':sorted(allowed),'unexpected_axioms':0,'all_expected_records_present':True,
 'forbidden_tokens_present':False,'build_logs':[str(p) for p in sorted(D.glob('logs/*lean.log'))]+['logs/lean-audit.txt']}
(D/'logs/lean-validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
