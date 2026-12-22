"""Full-page screenshots plus live DOM output equivalence for every slider position."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
baseline=Path(sys.argv[1]).resolve().as_uri()
candidate=(Path(__file__).resolve().parent.parent/'index.html').as_uri()
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch()
    for name,w,h in [('desktop',1440,900),('tablet',768,1024),('mobile',390,844)]:
        ctx=browser.new_context(viewport={'width':w,'height':h},offline=True,device_scale_factor=1)
        pages=[ctx.new_page(),ctx.new_page()]
        errors=[]; requests=[]
        for page in pages:
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
            page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
        for label,page,url in zip(['before','after'],pages,[baseline,candidate]):
            page.goto(url)
            page.screenshot(path=out/f'{label}-{name}.png',full_page=True,animations='disabled')
        # Compare displayed payout and holder tables, textual deltas, and conversion explanations at every position.
        for i in range(161):
            vals=[]
            for page in pages:
                vals.append(page.evaluate("""v=>{setExit(v);return ['payouts','holder-payouts','delta-text','holder-delta','math-result'].map(id=>document.getElementById(id).textContent)}""",i/2))
            assert vals[0]==vals[1],(name,i,vals)
            if name=='mobile':
                assert pages[1].evaluate("Array.from(document.querySelectorAll('.payout-table td:not(:first-child),.payout-table th:not(:first-child)')).every(c=>c.scrollWidth<=c.clientWidth+1)"),(i,'mobile numeric cell overflow')
        after=pages[1]
        assert after.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert not errors,errors
        assert not requests,requests
        print(f'PASS {name} {w}×{h}: 161 live UI output equivalence positions, screenshots, zero errors/requests')
        ctx.close()
    browser.close()
