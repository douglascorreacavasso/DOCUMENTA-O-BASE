from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
root=Path(__file__).resolve().parent
os.environ['TEMP']=os.environ['TMP']=str(root/'temp')
routes=['fila','entrada','presets','cena','materiais','video','motor','comparacao','cache','integracoes','merge']
report={'desktop':[],'mobile':[],'checks':{},'errors':[],'external_requests':[]}
with sync_playwright() as p:
    ctx=p.chromium.launch_persistent_context(str(root/'edge-perfil'),executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',headless=True,chromium_sandbox=True,args=['--disable-gpu','--no-first-run','--no-default-browser-check'],viewport={'width':1440,'height':900},accept_downloads=False,timeout=20000)
    try:
        page=ctx.pages[0] if ctx.pages else ctx.new_page()
        page.on('pageerror',lambda e:report['errors'].append(str(e)[:200]))
        page.on('request',lambda r:report['external_requests'].append(r.url.split('/')[2]) if r.url.startswith(('http://','https://')) else None)
        page.goto((root/'index.html').as_uri(),wait_until='domcontentloaded',timeout=12000)
        page.wait_for_selector('#view .card',timeout=5000)
        for i,r in enumerate(routes):
            page.locator(f'nav [data-route="{r}"]').click()
            page.wait_for_function(f"location.hash==='{ '#'+r}'")
            page.wait_for_timeout(80)
            assert page.locator('#title').inner_text().startswith(f'{i+1:02d}')
            assert page.locator('.navitem.active').count()==1
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
            page.screenshot(path=str(root/'evidencias'/f'{i+1:02d}-{r}.png'),animations='disabled',full_page=True)
            report['desktop'].append(r)
        page.locator('nav [data-route="fila"]').click();page.wait_for_selector('[data-add]')
        n=page.locator('tbody tr').count();page.locator('[data-add]').click();assert page.locator('tbody tr').count()==n+1
        page.locator('[data-remove]').last.click();assert page.locator('tbody tr').count()==n
        report['checks']['queue_add_remove']=True
        assert page.get_by_role('button',name='Iniciar fila',exact=False).is_disabled()
        report['checks']['render_disabled']=True
        page.locator('nav [data-route="presets"]').click();page.wait_for_selector('#filter');page.locator('#filter').fill('Áudio')
        assert page.locator('[data-preset]').count()==1
        page.locator('[data-preset]').click();assert page.locator('[data-field="format"]').input_value()=='WAV (PCM)'
        report['checks']['preset_filter_apply']=True
        page.locator('nav [data-route="comparacao"]').click();page.wait_for_selector('[data-field="split"]')
        page.locator('[data-field="split"]').evaluate("(el)=>{el.value=70;el.dispatchEvent(new Event('input',{bubbles:true}))}")
        assert page.locator('.compare').evaluate("(e)=>e.style.getPropertyValue('--split')")=='70%'
        report['checks']['split_interactive']=True
        page.set_viewport_size({'width':390,'height':844})
        for i,r in enumerate(routes):
            page.locator(f'nav [data-route="{r}"]').click();page.wait_for_timeout(70)
            assert page.locator('#title').inner_text().startswith(f'{i+1:02d}')
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),r
            if r in ('fila','cena','comparacao'):
                page.screenshot(path=str(root/'evidencias'/f'mobile-{r}.png'),animations='disabled',full_page=True)
            report['mobile'].append(r)
    finally:
        ctx.close()
report['external_requests']=sorted(set(report['external_requests']))
(root/'evidencias'/'proof.json').write_text(json.dumps(report,indent=2),encoding='utf8')
assert not report['errors'],report
print(json.dumps(report,ensure_ascii=False))
