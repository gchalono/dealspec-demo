from html.parser import HTMLParser
from pathlib import Path
s=(Path(__file__).resolve().parent.parent/'index.html').read_text()
class Check(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);assert tag not in ('iframe','form');assert not any(k in a for k in ('src','srcset'))
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a':self.links.append(a.get('href'))
p=Check();p.feed(s);assert len(p.ids)==len(set(p.ids));allowed={'https://github.com/gchalono/dealspec-demo','https://github.com/gchalono/dealspec-demo/commit/9e5e27dc68a32395bd58adf757a40a8b6c330b1c','https://github.com/gchalono/dealspec-demo/actions/runs/50935041053'}
assert all(x in allowed or (x.startswith('#') and (x[1:] in p.ids or x in ('#g4','#g5'))) for x in p.links)
# Public provenance anchors only; no external assets or runtime network destinations.
for url in allowed:
    assert s.count(url+'"')==1
    s=s.replace('href="'+url+'"','href="#main"')
for bad in ('RubrYc','iBio','GI Dynamics','/api/state','Authorization:','Bearer ','https://','fetch(','XMLHttpRequest','localStorage','sessionStorage','innerHTML','document.write','eval(','gchalono','aws_access_key','412 local','398 passes','PR #71','PRIVATE_Evaluator'):
    assert bad not in s,bad
assert "connect-src 'none'" in s
print('PASS static confidentiality, no external assets/network calls, unique IDs and anchor boundary.')
