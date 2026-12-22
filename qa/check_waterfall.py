from fractions import Fraction as Q
from itertools import product
import json, subprocess
from pathlib import Path
cases=json.loads(subprocess.check_output(['node',str(Path(__file__).with_suffix('.js'))],text=True))
def payouts(e,m,a,b):
    # Independent formula, not a translation of browser allocation loop.
    bp=0 if b else min(e,300_000_000*m)
    ap=0 if a else min(max(0,e-bp),400_000_000)
    residual=Q(e-bp-ap,8+2*a+b)
    return {'B':bp+b*residual,'A':ap+2*a*residual,'Common':8*residual}
for v in cases:
    e,m=int(v['exit']),v['multiple'];states={(a,b):payouts(e,m,a,b) for a,b in product((0,1),repeat=2)}
    stable={k:p for k,p in states.items() if p['A']>=states[1-k[0],k[1]]['A'] and p['B']>=states[k[0],1-k[1]]['B']}
    possible={tuple(p.items()) for p in stable.values()}
    if len(possible)!=1:
        assert v['status']=='unresolved',v;continue
    assert v['status']=='complete',v
    expected=dict(next(iter(possible)))
    assert sum(expected.values())==e and all(x>=0 for x in expected.values())
    assert {k:Q(int(n),int(d)) for k,(n,d) in v['exact'].items()}==expected,v
    assert {(int(x['A']),int(x['B'])) for x in v['elections']}==set(stable),v
    floored={k:int(x) for k,x in expected.items()};order=sorted(expected,key=lambda k:expected[k]-floored[k],reverse=True)
    for k in order[:e-sum(floored.values())]: floored[k]+=1
    assert floored=={k:int(x) for k,x in v['cents'].items()} and sum(floored.values())==e,v
    assert {k:int(x) for k,x in v['holders'].items()}=={'Juniper':floored['A']+floored['B'],'Other':floored['Common']},v
    assert sum(map(int,v['holders'].values()))==e,v
pairs={(int(v['exit']),v['multiple']):v for v in cases}
for exit in set(int(v['exit']) for v in cases):
    a,b=pairs[exit,1],pairs[exit,2]
    if a['status']==b['status']=='complete':
        d={k:int(b['cents'][k])-int(a['cents'][k]) for k in ['A','B','Common']}
        assert int(b['holders']['Juniper'])-int(a['holders']['Juniper'])==d['A']+d['B']
        assert int(b['holders']['Other'])-int(a['holders']['Other'])==d['Common']
        assert sum(d.values())==0
assert int(pairs[800_000_000,2]['holders']['Juniper'])-int(pairs[800_000_000,1]['holders']['Juniper'])==100_000_000
assert pairs[400_000_000,1]['holders']==pairs[400_000_000,2]['holders']
assert pairs[8_000_000_000,1]['cents']==pairs[8_000_000_000,2]['cents']
print(f'PASS {len(pairs)//2} paired exit attribution checks, cent conservation, $4m/$8m/$80m controls.')
print(f'PASS {len(cases)} scenario/multiple cases, all exact payout and election outcomes and rounded cent conservation; {sum(v["status"]=="unresolved" for v in cases)} unresolved.')
for e in [0,400_000_000,800_000_000,1_500_000_000,3_000_000_000,6_000_000_000]:
    print(e//100, [(v['multiple'],v['cents']) for v in cases if int(v['exit'])==e])
