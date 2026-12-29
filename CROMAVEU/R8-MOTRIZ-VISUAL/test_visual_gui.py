"""Real Chromium plannerPanel UI against candidate MiningHandler on an isolated fixture."""
import json,threading
from pathlib import Path
from http.server import ThreadingHTTPServer
from test_visual_route import MiningHandler,T
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent
HTML='''<!doctype html><meta charset="utf-8"><main id="workspace"></main><script type="module">
import * as c from './candidate/core.mjs';
import {plannerPanel} from './candidate/planner-view.mjs';
window.p=c.createProject('synthetic','synthetic');
p.tokens=JSON.parse(new URLSearchParams(location.search).get('t'));
window.original=JSON.stringify(p);
plannerPanel(document.querySelector('#workspace'),p,{action:()=>{throw Error("unexpected mutation")},open:()=>{},refresh:()=>{}});
</script>'''
class BrowserFixture(MiningHandler):
    def do_GET(self):
        p=self.path.split('?')[0]
        if p=='/':
            b=HTML.encode('utf8');mime='text/html; charset=utf-8'
        elif p.startswith('/candidate/') and p.endswith(('.mjs','.js','.json')):
            file=(R/p[1:]).resolve()
            if not file.is_relative_to((R/'candidate').resolve()) or not file.is_file():return self.j(404,{'error':'missing'})
            b=file.read_bytes();mime='application/json' if p.endswith('.json') else 'text/javascript; charset=utf-8'
        else:return self.j(404,{'error':'missing'})
        self.send_response(200);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
if __name__=='__main__':
    import urllib.parse
    with ThreadingHTTPServer(('127.0.0.1',0),BrowserFixture) as s:
        th=threading.Thread(target=s.serve_forever,daemon=True);th.start()
        try:
            with sync_playwright() as pw:
                browser=pw.chromium.launch(channel='msedge',headless=True,args=['--disable-gpu','--disable-background-networking','--no-first-run'])
                page=browser.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
                checks=[]
                for tokens,expected in [(T,'Alternativa triadico'),({**T,'ink':'#000000'},'Corrija o contraste')]:
                    page.goto(f'http://127.0.0.1:{s.server_port}/?t='+urllib.parse.quote(json.dumps(tokens)))
                    page.get_by_label('Perfil de direção visual').select_option('neon_futuro')
                    page.get_by_role('button',name='Analisar paleta atual').click()
                    page.get_by_text(expected,exact=False).wait_for()
                    assert page.evaluate('JSON.stringify(p)===original')
                    checks.append(expected)
                assert not errs,errs
                browser.close()
            (R/'PROOF-GUI-VISUAL.json').write_text(json.dumps({'ok':True,'checks':checks,'project_unchanged':True,'scope':'Headless Microsoft Edge Chromium actual plannerPanel; isolated candidate route; not installed WebView2'},indent=2),encoding='utf8')
            print('GUI 2/2, no mutation')
        finally:s.shutdown();th.join(2)

