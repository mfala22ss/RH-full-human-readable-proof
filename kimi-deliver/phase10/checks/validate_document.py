import json,re,subprocess,hashlib
from pathlib import Path
D=Path('reproductions/covolume-height-paper')
log=(D/'logs/latexmk-final.log').read_text()
for p in [r'\n! ', 'Fatal error', 'LaTeX Warning', 'Overfull \\hbox', 'Overfull \\vbox', 'Missing character', 'undefined references', 'undefined citation']:
    assert p not in log,p
text=(D/'logs/paper-text.txt').read_text()
for bad in ['\u2013','\u2014','peer reviewed','refereed','landmine','spine','genuine','crucially','it is worth noting','interestingly','trivially','obviously','clearly','WLOG','w.r.t.','RHS','LHS']:
    assert bad not in text,bad
for word in ['pays','costs','budget']:
    for match in re.finditer(word,text,re.I):
        assert 'CostsSquares' in text[max(0,match.start()-5):match.end()+20] or word=='budget',word
for env in ['theorem','lemma','proposition','definition','open dependency','remark','proof']:
    source=(D/'paper.tex').read_text()
    assert source.count('\\begin{'+env+'}')==source.count('\\end{'+env+'}'),env
pages=int(re.search(r'^Pages:\s+(\d+)',subprocess.check_output(['pdfinfo',str(D/'build/paper.pdf')],text=True),re.M).group(1))
lean=json.loads((D/'logs/lean-validation.json').read_text())
assert lean['unexpected_axioms']==0 and lean['companion_reports']==7 and lean['source_reports']==7
summary=json.loads((D/'repro/checks/example-summary.json').read_text())
assert summary['checks_passed']==summary['checks_total']==25 and summary['all_passed']
subprocess.run(['sha256sum','-c','SHA256SUMS'],cwd=D/'source',check=True,capture_output=True,text=True)
commit=subprocess.check_output(['git','-C','.scratch/rh-certification/source/grh-compact','rev-parse','HEAD'],text=True).strip()
assert commit=='72fead102f663d5c7a407964a13dc0cf9d977207'
assert subprocess.run(['git','-C','.scratch/rh-certification/source/grh-compact','status','--porcelain'],capture_output=True,text=True).stdout==''
assert '^{-d}' in (D/'paper.tex').read_text()
record={'passed':True,'source_revision':commit,'pages':pages,'fatal_errors':0,'latex_warnings':0,
 'overfull_hboxes':0,'overfull_vboxes':0,'missing_glyphs':0,'unresolved_references':0,'unresolved_citations':0,
 'computed_model_checks':summary,'lean':lean,'source_worktree_clean':True,
 'roof':'Conditional covolume proof; deep formal inputs recorded as OD-1 to OD-7',
 'old_missing_Hecke_power_repaired':True,'independent_human_review':False,
 'source_policy':'No platform writes, no new toolchain, no complete compact build'}
(D/'logs/layout-validation.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
