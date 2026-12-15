import json
from pathlib import Path
D = json.loads(Path('work/phase6/entries-audited.json').read_text())
for e in D:
    if e['label'] == 'spine-B':
        e['explanation_status'] = 'EXPLAINED'
        e['phase6_report'] = 'work/phase6/spine-B.report.md'
        e['faithfulness'] = 'EXPLAINED (Phase 6 self-review). The abstract potential selector at OneDeterminant.lean:97-111, nonzero target at FillingTheorem.lean:45-47, and the instantiation at ShortAndEnough.lean:173-178 are expanded. The earlier energy residual was checked against the accepted Phase 5 packet, correlation and numerical-sieve resolution. No full compact replay.'
    elif e['label'] == 'spine-one-sided':
        e['explanation_status'] = 'EXPLAINED'
        e['phase6_report'] = 'work/phase6/spine-one-sided.report.md'
        e['faithfulness'] = 'EXPLAINED (Phase 6 self-review). New/Main.lean:149-167 is expanded using the explicit exists_data constructor, the maT normalization, the t0 = 10^6 log x window, preservation of the modified data record, the star bound and the final scale absorption. No full compact replay.'
assert __import__('collections').Counter(e['explanation_status'] for e in D) == {'CHECKED': 27, 'EXPLAINED': 11, 'INFERRED': 7}
Path('work/phase6/entries.json').write_text(json.dumps(D, indent=2, ensure_ascii=False) + '\n')
toys = json.loads(Path('deliver/phase5/toy-examples.json').read_text())
toys['spine-B']['computation'] = '4/b^2 = 0.04, so at least (1-4/b^2)20 = 19.2 dimensions remain. The translate budget is #t*5 <= 100*log(101) = 461.512052 approximately.'
toys['spine-one-sided']['computation'] += ' For log x = 2000 and toy phi(N0)=3840, log(3840)+(6 epsilon-1/2)log x = -931.746772 approximately, while log(x^(8 epsilon-1/2)) = -920. The window parameter is t0 = 2 times 10^9.'
toys['spine-data']['computation'] = 'W = exp(200) = 7.225973768e86 approximately; h3 = 6.250000e22, hL = 1.576207920e75 approximately, h5 = 1.000006e6, hC = 1.796256e12, all <= W. Density: q = 0.5; A*n*2^n*W*H^2 = 3200, so q times it is 1600; A*Z = 20 <= 1600 <= card*W^4 = 100000000 <= card*W^6 = 1000000000000.'
toys['spine-data']['interpretation'] = 'The first check uses a*y = 200, not 16. It verifies only the eventual scale inequalities, not a prime or Behrend witness. The second example tests D0 to D3 with exact finite data; its first density comparison is an inequality, not an equality of tower degree with card*W^4.'
Path('work/phase6/toy-examples.json').write_text(json.dumps(toys, indent=2, ensure_ascii=False) + '\n')
