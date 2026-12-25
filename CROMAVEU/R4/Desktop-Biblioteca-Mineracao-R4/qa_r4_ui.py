from pathlib import Path
import sys,subprocess,sqlite3,json,time,urllib.request
from playwright.sync_api import sync_playwright,expect
b=Path(__file__).resolve().parent
with sqlite3.connect((b/'historical-r3-full.sqlite').resolve().as_uri()+'?mode=ro',uri=True) as a,sqlite3.connect(b/'health-data'/'design-mining.sqlite') as z:a.backup(z)
p=subprocess.Popen([sys.executable,'-B',str(b/'entry_final.py'),'--health'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf8')
try:
 url=p.stdout.readline().strip();assert url.startswith('http://127.0.0.1:')
 def status():return json.load(urllib.request.urlopen(url+'/api/miner/status',timeout=20))
 h='3bb01f350cb56fcba7776fa7f665db5db23665fb87e9b140700ea66ce819a099'
 before=status();own=next(x for x in before['items'] if x['sha']==h)
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',headless=True,args=['--disable-gpu','--disable-background-timer-throttling','--renderer-process-limit=1'])
  page=browser.new_page(viewport={'width':1280,'height':850})
  page.goto(url+'/?launch=1&library=1',wait_until='domcontentloaded')
  card=page.locator('.lib-card').filter(has_text='Cria Chat Studio')
  card.get_by_role('button',name='Abrir detalhes').click(timeout=20000)
  expect(page.locator('.lib-mark-controls')).to_be_visible()
  n=page.locator('svg [data-region]').count();exp=len(own['result']['ocr'])+len(own['result']['regions']);assert n==exp,(n,exp)
  page.get_by_role('button',name='Ocultar todas').click();assert page.locator('svg [data-region]').count()==0
  page.get_by_role('button',name='Mostrar todas').click();assert page.locator('svg [data-region]').count()==n
  page.locator('.lib-mark-line button').first.click()
  assert page.locator('svg [data-region][stroke="#ffffff"]').count()==1
  page.locator('.lib-mark-line input').first.check()
  for _ in range(10):
   if next(x for x in status()['items'] if x['sha']==h)['feedback'].get('ocr:0')=='reviewed':break
   time.sleep(.3)
  assert next(x for x in status()['items'] if x['sha']==h)['feedback'].get('ocr:0')=='reviewed'
  page.screenshot(path=str(b/'qa-r4-annotations.png'))
  page.get_by_role('button',name='Voltar à biblioteca').click()
  card=page.locator('.lib-card').filter(has_text='Cria Chat Studio')
  card.get_by_role('button',name='Marcar para remoção').click()
  expect(card).to_have_count(0,timeout=10000)
  qs=status();assert qs['quarantined']==before['quarantined']+1
  assert next(x for x in qs['items'] if x['sha']==h)['result']==own['result']
  page.get_by_role('button',name='Ver quarentena',exact=False).click()
  card=page.locator('.lib-card').filter(has_text='Cria Chat Studio')
  card.get_by_role('button',name='Restaurar').click()
  expect(card).to_have_count(0,timeout=10000)
  assert status()['quarantined']==before['quarantined']
  page.screenshot(path=str(b/'qa-r4-quarantine.png'))
  browser.close()
 (b/'qa-r4-ui-receipt.json').write_text(json.dumps({'annotations':n,'all_none':True,'highlight':True,'feedback_persisted':True,'quarantine_restore':True,'historical_result_unchanged':True,'scope':'isolated health database, no benchmark data changed'},ensure_ascii=False,indent=2),encoding='utf8');print('QA UI PASS',n,flush=True)
finally:
 p.stdin.write('\n');p.stdin.flush();p.wait(timeout=135)

