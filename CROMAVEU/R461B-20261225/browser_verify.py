"""Edge verification of six native HTML preview results, two viewport widths."""
import json,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
from oracle import ratio
ROOT=Path(__file__).resolve().parent
E=ROOT/'evidence';cases=json.loads((E/'browser-fixtures.json').read_text('utf8'))
def hexrgb(s):
 import re
 m=re.match(r'rgba?\(\s*(\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)',s)
 return '#'+''.join(f'{int(v):02x}' for v in m.groups()[:3]) if m and (m[4] is None or float(m[4])==1) else None
results=[]
with sync_playwright() as p:
 browser=p.chromium.launch(channel='msedge',headless=True,args=['--disable-gpu','--disable-background-networking','--no-first-run'])
 for row in cases:
  for width,height in [(390,844),(1000,700)]:
   pg=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
   net=[];pg.on('request',lambda r:net.append(r.url));pg.route('**/*',lambda r:r.abort())
   pg.set_content(row['document'],wait_until='domcontentloaded')
   state=pg.evaluate("""() => {
    const para=document.querySelector('p'),title=document.querySelector('h1'),button=document.querySelector('button');
    let ancestry=[];
    for(let e=para;e;e=e.parentElement){const s=getComputedStyle(e);ancestry.push({tag:e.tagName,color:s.color,bg:s.backgroundColor,image:s.backgroundImage})}
    return {title:title?.textContent,bodyText:para?.textContent,button:button?.textContent,disabled:button?.disabled,paragraphVisible:!!(para&&para.getBoundingClientRect().width>0&&para.getBoundingClientRect().height>0),overflow:document.documentElement.scrollWidth>innerWidth+1,ancestry,bodyWidth:document.documentElement.scrollWidth};
   }""")
   color=hexrgb(state['ancestry'][0]['color']);surfaces=[]
   import re
   for a in state['ancestry']:
    if a['image'] and a['image']!='none':
     surfaces=[hexrgb(x) for x in re.findall(r'rgb\([^)]*\)',a['image']) if hexrgb(x)]
     if surfaces:break
    s=hexrgb(a['bg'])
    if s:surfaces=[s];break
   minimum=min((ratio(color,x) for x in surfaces),default=0) if color else 0
   checks={'sentinel':state['title']==row['sentinel'],'paragraphVisible':state['paragraphVisible'],'buttonPreviewDisabled':state['disabled'] is True,'noHorizontalOverflow':not state['overflow'],'noNetwork':not net,'actualComputedSurfaceContrastAA':minimum>=4.5}
   image=E/f"edge-{row['case']}-{width}.png";pg.screenshot(path=str(image),animations='disabled')
   results.append({'case':row['case'],'viewport':[width,height],'checks':checks,'min_actual_text_surface_ratio':minimum,'observed':state,'screenshot_sha256':hashlib.sha256(image.read_bytes()).hexdigest(),'passed':all(checks.values())})
   pg.close()
 browser.close()
out={'engine':'Microsoft Edge headless (Playwright msedge)','results':results,'total':len(results),'pass':sum(r['passed'] for r in results),'scope':'Native generated preview rendering in actual browser, synthetic inputs only; no GUI of installed app, no claim exact visual approval; gradient contrast uses observed stops.'}
(E/'browser-proof.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf8')
print(json.dumps({k:v for k,v in out.items() if k!='results'}))
for r in results:
 if not r['passed']:print('FAIL',r['case'],r['viewport'],r['checks'],r['min_actual_text_surface_ratio'])

