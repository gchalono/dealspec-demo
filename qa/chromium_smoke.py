"""Run on a machine with Python Playwright and its supported Chromium installed.
No external document uploads or requests; local file only.
"""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright, expect
URL=(Path(__file__).resolve().parent.parent/'index.html').as_uri()
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width,height in [(1440,900),(768,1024),(390,844)]:
        ctx=browser.new_context(viewport={'width':width,'height':height},offline=True)
        page=ctx.new_page(); errors=[]; network=[]
        page.on('pageerror', lambda exc:errors.append(str(exc)))
        page.on('console',lambda msg:errors.append(msg.text) if msg.type=='error' else None)
        page.on('request',lambda req:network.append(req.url) if req.url.startswith(('http:','https:')) else None)
        page.goto(URL);expect(page.locator('#source-detail mark')).to_contain_text('2× non-participating')
        expect(page.locator('#delta-text')).to_contain_text('+$3,000,000');expect(page.locator('#holder-delta')).to_contain_text('Combined Juniper proceeds: +$1,000,000')
        assert page.locator('main h2 .section-no').all_text_contents()==['01','02','03','04','05','06','07']
        assert page.locator('.prose').first.bounding_box()['width']<=760
        assert page.evaluate("getComputedStyle(document.querySelector('h1')).fontFamily").startswith('Georgia')
        page.keyboard.press('Tab');expect(page.locator('.skip')).to_be_focused()
        page.keyboard.press('Enter')
        page.locator('#inspect-schedule').click();expect(page.locator('#source-detail mark')).to_contain_text('$4,000,000');expect(page.locator('#source-detail')).to_be_focused()
        page.locator('#inspect-report').click();expect(page.locator('#source-detail mark')).to_contain_text('$4,200,000')
        page.locator('#walk-next').click();expect(page.locator('#source-detail mark')).to_contain_text('1× non-participating')
        page.locator('#continue-review').click();expect(page.locator('#source-detail mark')).to_contain_text('2× non-participating')
        page.locator('#continue-review').click();expect(page.locator('#exit-value')).to_have_text('$8m')
        page.locator('#presets').get_by_role('button',name='$4m',exact=True).click();expect(page.locator('#delta-text')).to_contain_text('+$1,000,000');expect(page.locator('#holder-delta')).to_contain_text('Combined Juniper proceeds: $0')
        page.locator('#exit').press('ArrowRight');expect(page.locator('#exit-value')).to_have_text('$4.5m')
        page.locator('#presets').get_by_role('button',name='$0m',exact=True).click();expect(page.locator('#holder-delta')).to_contain_text('Combined Juniper proceeds: $0')
        page.locator('#presets').get_by_role('button',name='$80m',exact=True).click();expect(page.locator('#holder-delta')).to_contain_text('Combined Juniper proceeds: $0')
        page.locator('#continue-waterfall').click();expect(page.locator('#continue-gaps')).to_be_visible()
        page.locator('#g0').get_by_role('button',name='E07 · Series B draft amended charter').click();expect(page.locator('#source-detail mark')).to_contain_text('2× non-participating')
        expect(page.locator('#g4')).to_contain_text('do not establish whether any particular consent');expect(page.locator('#g5')).to_contain_text('$200,000');page.locator('#g5').get_by_role('button',name='E02 · Closing summary').click();expect(page.locator('#source-detail mark')).to_contain_text('$4,200,000');expect(page.locator('#finding-detail')).to_contain_text('$200,000');
        page.locator('#right-filter').select_option('historical');expect(page.locator('#right-rows .right')).to_have_count(2)
        page.locator('#right-filter').select_option('proposed');expect(page.locator('#right-rows .right')).to_have_count(1)
        page.get_by_text('Conceptual technical architecture and demo boundaries',exact=True).click();expect(page.get_by_text('Document extraction',exact=True)).to_be_visible()
        assert page.evaluate("Array.from(document.querySelectorAll('main .section')).every(s=>s.getBoundingClientRect().height>0)")
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'Horizontal overflow at {width}'
        assert not errors,errors;assert not network,network
        ctx.close();print(f'PASS Chromium {width}×{height}: walkthrough, evidence, waterfall, rights, architecture, no horizontal overflow, no external requests')
    browser.close()
