"""R0.50: local visual-curation gallery. No external URLs, scripts or texture changes."""
import base64, hashlib, html, io, json, re, time, uuid, unicodedata
from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
from playwright.sync_api import sync_playwright
ALLOWED=set('main header footer nav article section aside div h1 h2 h3 h4 h5 h6 p span strong em b i small ul ol li a button form label input textarea select option table thead tbody tr th td img figure figcaption blockquote hr br'.split())
VOID={'img','input','hr','br'}
BLOCK={'script','style','iframe','object','embed','svg','canvas','template','head','noscript'}
PALETTES=[('#f4f4f7','#ffffff','#191825','#6b5ce8'),('#f7f1e7','#fffdf8','#28231f','#a75c37'),('#e9f3ef','#fcfffd','#182d29','#147b65'),('#eff4fb','#fff','#17283b','#2f67bb'),('#171c29','#242c3c','#f1f5ff','#8bb5ff'),('#241b2b','#32263c','#faf0ff','#c69df0'),('#f9eff6','#fffaff','#402333','#bf477c'),('#101c20','#152d32','#e6f4f3','#55d5c5'),('#f5f0e6','#fffdf7','#363623','#727a36'),('#f4f4f4','#fff','#151515','#343434'),('#e8eff8','#f8fbff','#1b2840','#5260a7'),('#f6eee9','#fff8f3','#3c2521','#c34d27')]
NAMES=['Editorial','Aconchegante','Orgânico','Tecnológico','Noturno','Lunar','Expressivo','Aurora','Natural','Minimalista','Contemporâneo','Vibrante']
def hx(x):return hashlib.sha256(x).hexdigest()
def esc(x):return html.escape(str(x),quote=True)
class SafePage(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True);self.out=[];self.stack=[];self.skip=0;self.num=0
 def handle_starttag(self,t,attrs):
  if self.skip:self.skip+=int(t in BLOCK);return
  if t in BLOCK:self.skip=1;return
  if t not in ALLOWED:return
  a=dict(attrs);self.num+=1
  ident=a.get('id','');ident=ident if re.fullmatch('[a-zA-Z][a-zA-Z0-9_-]{0,70}',ident) else ''
  s=f'<{t} data-cv="{self.num}"'+(f' id="{esc(ident)}"' if ident else '')
  if t=='img':
   src=a.get('src','');alt=a.get('alt','Imagem original não incorporada')
   if re.fullmatch(r'data:image/(?:png|jpeg|webp);base64,[A-Za-z0-9+/=]+',src) and len(src)<600000:s+=f' src="{esc(src)}"'
   s+=f' alt="{esc(alt[:250])}"'
  if t in {'input','textarea','select','button'}:s+=' disabled'
  if t=='input':
   s+=' type="text" placeholder="'+esc(a.get('placeholder','')[:250])+'"'
  if t=='a':s+=' href="#"'
  self.out.append(s+'>')
  if t not in VOID:self.stack.append(t)
 def handle_endtag(self,t):
  if self.skip:
   if t in BLOCK:self.skip-=1
   return
  if t in self.stack:
   while self.stack:
    x=self.stack.pop();self.out.append('</'+x+'>')
    if x==t:break
 def handle_data(self,d):
  if not self.skip:self.out.append(esc(d))
 def result(self):
  while self.stack:self.out.append('</'+self.stack.pop()+'>')
  return ''.join(self.out)

SNAP_TAGS=ALLOWED|{'body','svg','g','path','rect','circle','ellipse','line','polyline','polygon','text','tspan','defs','lineargradient','radialgradient','stop','marker','clippath','mask','symbol','use','title','summary','details','output','kbd','code','pre'}
SNAP_ATTR={'id','class','x','y','x1','y1','x2','y2','cx','cy','r','rx','ry','d','points','width','height','viewbox','preserveaspectratio','transform','fill','stroke','stroke-width','stroke-linecap','stroke-linejoin','text-anchor','dominant-baseline','offset','stop-color','stop-opacity','markerwidth','markerheight','refx','refy','orient','marker-end','marker-start','clip-path','mask','xmlns','role','aria-label','title','alt','value','placeholder','type','selected','checked','disabled','open','maxlength','min','max','step'}
SNAP_PROPS=set('display position top right bottom left width height min-width min-height max-width max-height box-sizing padding-top padding-right padding-bottom padding-left margin-top margin-right margin-bottom margin-left overflow overflow-x overflow-y flex flex-direction flex-wrap flex-grow flex-shrink flex-basis align-items align-self justify-content justify-self gap row-gap column-gap grid-template-columns grid-template-rows grid-template-areas grid-area grid-column grid-row grid-auto-flow grid-auto-columns grid-auto-rows order grid-column-start grid-column-end grid-row-start grid-row-end font-family font-size font-weight font-style line-height letter-spacing text-align white-space text-overflow color background-color background-image border-top-width border-bottom-width border-left-width border-right-width border-top-style border-bottom-style border-left-style border-right-style border-top-color border-bottom-color border-left-color border-right-color border-top-left-radius border-top-right-radius border-bottom-left-radius border-bottom-right-radius box-shadow opacity transform transform-origin z-index fill stroke stroke-width stroke-linecap stroke-linejoin text-anchor dominant-baseline'.split())
class SafeSnapshot(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.out=[];self.stack=[];self.skip=0;self.num=0
 def handle_starttag(self,t,attrs):
  if self.skip:self.skip+=int(t in BLOCK and t!='svg');return
  if t in BLOCK and t!='svg':self.skip=1;return
  if t not in SNAP_TAGS:return
  a=dict(attrs);self.num+=1;tag='div' if t=='body' else t;style=[]
  for part in a.get('style','').split(';'):
   if ':' not in part:continue
   key,value=part.split(':',1);key=key.strip().lower();value=value.strip()
   if key in SNAP_PROPS and len(value)<1600 and not re.search(r'url\s*\(|expression\s*\(|javascript:|@import|[<>]',value,re.I):style.append(key+':'+value)
  surface=any(z.startswith('background-color:') and not any(x in z for x in ('rgba(0, 0, 0, 0)','transparent')) for z in style) and t not in ('img','svg','g','path','rect','circle','line','text','tspan')
  out=[f'<{tag} data-cv="{self.num}"',(' data-cv-surface="1"' if surface else ''),(' data-snapshot-body="1"' if t=='body' else '')]
  if style:out.append(' style="'+esc(';'.join(style))+'"')
  for k,v in a.items():
   if v is None:v=''
   if k not in SNAP_ATTR or len(v)>1500 or re.search(r'[<>]|javascript:|data:text|url\s*\(\s*(?!#)',v,re.I):continue
   if k in ('value','placeholder') and a.get('type') in ('password','email','tel','hidden'):continue
   out.append(' '+k+'="'+esc(v)+'"')
  if t=='img':
   src=a.get('src','')
   if re.fullmatch(r'data:image/(?:png|jpeg|webp);base64,[A-Za-z0-9+/=]+',src) and len(src)<600000:out.append(' src="'+esc(src)+'"')
  if t in ('button','input','select','textarea') and 'disabled' not in a:out.append(' disabled')
  self.out.append(''.join(out)+'>')
  if t not in VOID:self.stack.append((t,tag))
 def handle_endtag(self,t):
  if self.skip:
   if t in BLOCK and t!='svg':self.skip-=1
   return
  if any(t==x[0] for x in self.stack):
   while self.stack:
    x,tag=self.stack.pop();self.out.append('</'+tag+'>')
    if x==t:break
 def handle_data(self,d):
  if not self.skip:self.out.append(esc(d))
 def result(self):
  while self.stack:self.out.append('</'+self.stack.pop()[1]+'>')
  return ''.join(self.out)

def normalize_command(text):
 return ''.join(k for k in unicodedata.normalize('NFKD',text.lower()) if not unicodedata.combining(k)).replace('palheta','paleta')
def constraints(command,notes=()):
 q=normalize_command(' '.join([command,*notes]));keep_colors=bool(re.search(r'(manter|preservar|mantenha|preserve|conservar|mesmas?|original)\b.{0,35}\b(cores|paleta)|\b(paleta|cores)\b.{0,18}\borigina',q));identity=bool(re.search(r'\b(icone|logo|logotipo|nome|identidade)\b',q));return {'preserveColors':keep_colors,'preserveIdentity':identity,'requiresStructure':keep_colors or identity or 'layout' in q or 'design' in q}

def load(root):
 p=root/'session.json';return json.loads(p.read_text(encoding='utf8')) if p.exists() else None
def save(root,s):
 root.mkdir(exist_ok=True,parents=True);p=root/'session.tmp';p.write_text(json.dumps(s,ensure_ascii=False),encoding='utf8');p.replace(root/'session.json')
def photo_to_html(raw):
 # OCR-derived approximate layout. It is deliberately not a reconstructed executable.
 import pytesseract
 im=Image.open(io.BytesIO(raw));im.verify();im=Image.open(io.BytesIO(raw)).convert('RGB')
 if im.width*im.height>12000000:raise ValueError('photo pixels')
 d=pytesseract.image_to_data(im,lang='por+eng',output_type=pytesseract.Output.DICT,config='--psm 11',timeout=15)
 lines={}
 for i,w in enumerate(d['text']):
  if not w.strip() or float(d['conf'][i])<35:continue
  k=(d['block_num'][i],d['par_num'][i],d['line_num'][i]);lines.setdefault(k,[]).append((d['left'][i],d['top'][i],d['height'][i],w))
 rows=sorted(lines.values(),key=lambda a:min(x[1] for x in a))
 if not rows:raise ValueError('no readable OCR text; keep as reference')
 heights=sorted(max(x[2] for x in r) for r in rows);mid=heights[len(heights)//2]
 out=[]
 for r in rows:
  t=' '.join(x[3] for x in sorted(r));tag='h2' if max(x[2] for x in r)>mid*1.4 else 'p';out.append('<'+tag+'>'+esc(t)+'</'+tag+'>')
 return '<main>' + ''.join(out)+'</main>'
def source(root,q):
 if set(q)!={'pages','authorized'} or q['authorized'] is not True or not isinstance(q['pages'],list) or not 1<=len(q['pages'])<=6:raise ValueError('source_scope')
 pages=[]
 for v in q['pages']:
  if set(v)!={'name','kind','content'}:raise ValueError('source_shape')
  name=v['name'][:100];kind=v['kind'];content=v['content']
  if not isinstance(content,str) or len(content)>1800000:raise ValueError('source_size')
  if kind=='html':raw=content.encode();h=content;kind='snapshot' if 'name="cromaveu-layout-snapshot"' in content else kind
  elif kind=='photo':
   raw=base64.b64decode(content,validate=True)
   if len(raw)>1300000:raise ValueError('photo_size')
   h=photo_to_html(raw)
  else:raise ValueError('kind')
  p=SafeSnapshot() if kind=='snapshot' else SafePage();p.feed(h);body=p.result()
  if not body.strip() or p.num>1000:raise ValueError('empty_or_complex')
  vp=re.search(r'name="snapshot-viewport" content="(\d{3,4})x(\d{3,4})"',h) if kind=='snapshot' else None;dims=[int(vp.group(1)),int(vp.group(2))] if vp else [1000,700];dims=[max(600,min(1920,dims[0])),max(450,min(1200,dims[1]))];pages.append({'name':name,'kind':kind,'sha':hx(raw),'body':body,'elements':p.num,'original':content,'viewport':dims})
 s={'session':str(uuid.uuid4()),'pages':pages,'generations':[],'votes':{},'selected':None,'created':time.time()};save(root,s);return summary(s)
def summary(s):
 if not s:return None
 return {**{k:s[k] for k in ('session','generations','votes','selected','created')},'pages':[{k:p[k] for k in ('name','kind','sha','elements')}|{'originalPreview':p.get('originalPreview'),'viewport':p.get('viewport',[1000,700])} for p in s['pages']]}
def css(recipe,page_index=0):
 bg,panel,ink,accent=recipe.get('pageColors',[recipe['colors']])[min(page_index,len(recipe.get('pageColors',[recipe['colors']]))-1)];r=recipe['radius'];gap=recipe['gap'];level=recipe['level'];font=recipe['font']
 shadow='none' if level=='simples' else ('0 8px 24px #0002' if level=='equilibrado' else '0 16px 44px #0003, inset 0 1px 0 #ffffff30')
 surface=panel if level!='expressivo' else f'linear-gradient(135deg,{panel},{bg})'
 gradient=bg if level=='simples' else f'linear-gradient(125deg,{bg},{panel})'
 base=f"""*{{box-sizing:border-box}}html{{background:{bg};color:{ink};font-family:{font};font-size:16px}}body{{margin:0;padding:{gap*2}px;background:{gradient};min-height:100vh;line-height:1.5}}main,article,section,aside{{padding:{gap}px;margin:0 0 {gap}px;border-radius:{r}px;background:{surface};border:1px solid {ink}20;box-shadow:{shadow}}}header,nav,footer{{padding:{gap}px;border-radius:{r}px;background:{panel};margin:0 0 {gap}px}}h1,h2,h3,h4{{line-height:1.12;letter-spacing:-.025em;margin:0 0 {gap//2}px}}h1{{font-size:clamp(28px,4.1vw,48px)}}h2{{font-size:clamp(19px,2.6vw,30px)}}p{{margin:0 0 {gap//2}px}}a{{color:{accent};text-decoration:underline}}button,input,select,textarea{{font:inherit;color:{ink};border:1px solid {ink}45;padding:10px 15px;border-radius:{max(r//2,2)}px;background:{panel};margin:3px}}button{{background:{accent};color:{globals()['ink'](accent)};font-weight:700}}button:disabled{{opacity:1}}img{{max-width:100%;height:auto;border-radius:{r}px}}table{{width:100%;border-collapse:collapse}}td,th{{padding:8px;border-bottom:1px solid {ink}30}}nav a{{display:inline-block;margin-right:{gap}px}}@media(max-width:600px){{body{{padding:{gap}px}}main,section{{padding:{max(gap//2,8)}px}}}}"""
 # Twelve visual grammars, not just palette changes. DOM order stays untouched.
 layouts=[
 'header{display:flex;align-items:center;justify-content:space-between;gap:16px}nav{margin:0}main{max-width:880px;margin:auto}section{box-shadow:none;border-width:0 0 1px;border-radius:0}',
 'main{max-width:880px;margin:auto}header{text-align:center}nav{text-align:center}main>section:first-of-type{text-align:center;padding:48px}',
 'main{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}main>section{margin:0}main>section:first-of-type{grid-column:1/-1;padding:36px}header{border-radius:30px}',
 'body{display:grid;grid-template-columns:220px minmax(0,1fr);gap:18px}header{grid-row:1/3}header nav a{display:block;margin:12px 0}main{margin:0}footer{grid-column:2}',
 'main>section:first-of-type{min-height:240px;display:grid;align-content:center;justify-items:start}main>section{border-width:1px 1px 1px 4px}',
 'main{max-width:780px;margin:auto}header{text-align:center}main>section:first-of-type{min-height:230px;display:grid;align-content:center;text-align:center;justify-items:center}main>section:nth-of-type(even){margin-left:12%}',
 'main{display:grid;grid-template-columns:1.2fr .8fr;gap:22px}main>section{margin:0;padding:32px}main>section:nth-of-type(3n){grid-column:1/-1}header{display:flex;align-items:center;justify-content:space-between}',
 'main>section:first-of-type{padding:54px;min-height:270px}main>section:not(:first-of-type){margin-left:16%;padding:26px}header{border-bottom:4px solid currentColor}',
 'main{max-width:860px;margin:auto}main>section{margin:0 0 16px;padding:22px}main>section:nth-of-type(2n){margin-right:12%}header{padding:36px}',
 'header,main,section,footer{box-shadow:none!important;border:0!important;background:transparent!important;border-radius:0!important}main{max-width:800px;margin:auto}section{border-bottom:1px solid #8886!important;padding:18px 0}',
 'header{display:flex;align-items:center;justify-content:space-between}main{display:grid;grid-template-columns:1.1fr .9fr;gap:14px}main>section{margin:0}main>section:first-of-type{padding:36px}footer{margin-top:18px}',
 'header{padding:28px}main>section:first-of-type{padding:36px 36px 52px;border-left:10px solid currentColor}main>section:nth-of-type(2n){margin-left:10%}'
 ]
 base+=layouts[recipe['palette']]
 base+='@media(max-width:650px){body,main,header{display:block!important}main>section{margin:0 0 12px!important;grid-column:auto!important;padding:16px!important}header nav a{display:inline-block}footer{grid-column:auto!important}}'
 # A marked element retains the chosen local styling rather than drawing a mark in the output.
 for focus in recipe.get('focus',[])[:8]:
  n=focus['element']
  if focus.get('page')==page_index and isinstance(n,int) and 1<=n<=1000:base+=f' [data-cv="{n}"]{{border-radius:{focus["radius"]}px;color:{focus["ink"]};}}'
 return base
def ink(c):
 x=[int(c[i:i+2],16)/255 for i in (1,3,5)];v=sum(a*b for a,b in zip(x,[.2126,.7152,.0722]));return '#111111' if v>.55 else '#ffffff'
def source_colors(page):
 # No invented exact fidelity: select the dominant colors observed in original bytes.
 if page['kind']=='photo':
  im=Image.open(io.BytesIO(base64.b64decode(page['original']))).convert('RGB');im.thumbnail((360,360),Image.Resampling.NEAREST);q=im.quantize(colors=32);pal=q.getpalette();cl=[(n,tuple(pal[ix*3:ix*3+3])) for n,ix in sorted(q.getcolors(),reverse=True)]
 else:
  vals=re.findall(r'#[0-9a-fA-F]{6}(?![0-9a-fA-F])',page['original']);rgb=[tuple(int(x[i:i+2],16) for i in (1,3,5)) for x in vals]+[tuple(map(int,x)) for x in re.findall(r'rgb\(\s*(\d{1,3}),\s*(\d{1,3}),\s*(\d{1,3})\)',page['original']) if all(int(z)<=255 for z in x)];from collections import Counter;cl=[(n,x) for x,n in Counter(rgb).most_common(40)]
 if not cl:raise ValueError('O original não contém cores identificáveis para preservar.')
 bg=cl[0][1];dist=lambda a,b:sum(abs(x-y) for x,y in zip(a,b));lum=lambda x:.2126*x[0]+.7152*x[1]+.0722*x[2]
 surface=next((x for _,x in cl if 12<=dist(x,bg)<=130 and abs(lum(x)-lum(bg))<65),bg)
 def rel(x):
  z=[v/255 for v in x];z=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in z];return .2126*z[0]+.7152*z[1]+.0722*z[2]
 def contrast(a,b):
  q=sorted((rel(a),rel(b)));return (q[1]+.05)/(q[0]+.05)
 foreground=max((x for _,x in cl),key=lambda x:min(contrast(x,bg),contrast(x,surface)))
 if min(contrast(foreground,bg),contrast(foreground,surface))<4.5:
  foreground=max(((255,255,255),(17,17,17)),key=lambda x:min(contrast(x,bg),contrast(x,surface)))
 accent=max((x for _,x in cl),key=lambda x:(max(x)-min(x))*min(1,dist(x,bg)/70)*min(1,dist(x,surface)/70))
 return ['#'+''.join(f'{k:02x}' for k in x) for x in [bg,surface,foreground,accent]]

def recipes(s,level,color,n,command=''):

 prior={x['id']:x for g in s['generations'] for x in g['variants']}
 pos=[];neg=[];focus=[];notes=[]
 for ident,v in s['votes'].items():
  if ident not in prior:continue
  if v['vote'] in ('like','keep'):pos.append(prior[ident]['recipe'])
  if v['vote']=='dislike':neg.append(prior[ident]['recipe']['palette'])
  if v.get('note'):notes.append(v['note'].lower())
  if v['vote']!='dislike':
   for a in v.get('marks',[]):
    if a.get('element'):focus.append({'element':a['element'],'page':a['page'],'radius':prior[ident]['recipe']['radius'],'ink':prior[ident]['recipe']['colors'][2]})
 words=' '.join(notes)+' '+command.lower();preserve=constraints(command,notes)['preserveColors'];pagecolors=[source_colors(p) for p in s['pages']] if preserve else None
 base=pos[-1] if pos else None
 ordering=sorted(range(12),key=lambda i:(i in neg,0 if base and i==base['palette'] else 1,(i-n)%12))
 if 'escuro' in words and not preserve:ordering=sorted(ordering,key=lambda i:i not in [4,5,7])
 if 'claro' in words and not preserve:ordering=sorted(ordering,key=lambda i:i in [4,5,7])
 if 'simpl' in words:level='simples'
 elif 'sofistic' in words or 'elaborad' in words:level='expressivo'
 for j,i in enumerate(ordering):
  pal=list(PALETTES[i]);pal[3]=color or pal[3]
  rr=([4,18,12,8,20,28,32,17,10,0,14,6][i]);gg=[20,24,21,14,16,22,18,20,24,12,18,16][i]
  if base and j<4:rr=base['radius']+(j*2);gg=base['gap']+j
  if 'arredond' in words:rr=max(rr,22)
  if 'espaç' in words or 'espa' in words:gg+=6
  yield {'palette':i,'name':NAMES[i],'colors':pagecolors[0] if preserve else pal,**({'pageColors':pagecolors,'preserveColors':True,'paletteSource':'cores dominantes aproximadas do original, texto de contraste ajustado quando necessário; não fidelidade integral'} if preserve else {'preserveColors':False}),'command':command,'constraints':constraints(command,notes),'radius':rr,'gap':gg,'font':['Georgia,serif','system-ui,sans-serif','Arial,sans-serif'][i%3],'level':level,'buttonInk':ink(pal[3]),'focus':focus,'feedbackCount':len(notes)+len(pos)+len(neg),'uninterpretedNotes':notes}
def document(p,r,page_index=0):
 if p['kind']=='snapshot':
  overlay=''
  if r is not None:
   i=r['palette'];radius=max(r['radius'],22+i*2) if 'arredond' in normalize_command(r.get('command','')) else [4,8,12,16,20,24,28,32,36,2,14,26][i]
   surface="[data-cv-surface='1']:not([data-snapshot-body])"
   button="button[data-cv-surface='1']"
   accent=r.get('pageColors',[r['colors']])[min(page_index,len(r.get('pageColors',[r['colors']]))-1)][3]
   overlay=surface+'{border-radius:'+str(radius)+'px!important}'+button+'{border-radius:'+str(max(3,radius//2))+'px!important}'
   treatments=["",button+'{outline:1px solid currentColor;outline-offset:-2px}',surface+'{box-shadow:inset 0 0 0 1px '+accent+'45!important}',button+'{border-radius:999px!important}',surface+'{box-shadow:0 3px 10px #0003!important}',"header strong,h2,h3{font-weight:700!important}",surface+'{outline:1px solid '+accent+'70;outline-offset:-2px}',surface+'{box-shadow:inset 0 1px 4px #0004!important}',button+'{box-shadow:0 2px 5px #0004!important}',surface+'{border-radius:3px!important}',surface+'{box-shadow:0 5px 14px #0003!important}',surface+'{box-shadow:inset 0 0 0 1px '+accent+'70,0 3px 8px #0002!important}']
   overlay+=treatments[i]
  # Layout, text, colors, logo, SVGs and sizes remain unchanged; only radius changes in this constrained candidate.
  return '<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;overflow:hidden;background:#17201e}'+overlay+'</style></head><body>'+p['body']+'</body></html>'
 if p['kind']=='photo' and r.get('preserveColors'):
  # An image-only source has no editable semantic structure. Preserve the exact original (including identity), do not fake a redesign.
  raw=base64.b64decode(p['original']);im=Image.open(io.BytesIO(raw));mime={'PNG':'png','JPEG':'jpeg','WEBP':'webp'}.get(im.format,'png');return '<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#111;overflow:hidden}img{width:100%;height:100vh;object-fit:contain}</style></head><body><img alt="Original preservado, não redesign" src="data:image/'+mime+';base64,'+p['original']+'"></body></html>'
 return '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>'+css(r,page_index)+'</style></head><body>'+p['body']+'</body></html>'
def generate(root,s,q):
 if not {'level','accent'}<=set(q)<={'level','accent','command'} or not isinstance(q.get('command',''),str) or len(q.get('command',''))>2000 or q['level'] not in ('simples','equilibrado','expressivo') or q['accent'] and not re.fullmatch('#[a-fA-F0-9]{6}',q['accent']):raise ValueError('generation')
 if s['selected']:raise ValueError('approved freeze: reopen explicitly')
 if len(s['generations'])>=8:raise ValueError('generation_limit')
 command=q.get('command','');notes=[v.get('note','') for v in s['votes'].values()];contract=constraints(command,notes)
 if any(p['kind']=='photo' for p in s['pages']) and (contract['requiresStructure'] or 'wireframe ocr' not in normalize_command(command)):raise ValueError('Foto é apenas referência visual; para redesenhar preservando paleta, ícone, nome e estrutura, use o projeto CCS — estrutura real. OCR não reconstrói layout. Para estudo textual aproximado, solicite explicitamente wireframe OCR.')
 idx=len(s['generations'])+1;variants=[]
 total=12*len(s['pages']); done=0
 def progress(state):
  q=root/'progress.tmp';q.write_text(json.dumps({'state':state,'done':done,'total':total,'generation':idx,'updated':time.time()}),encoding='utf8');q.replace(root/'progress.json')
 progress('running')
 # Original code never executes. All navigations/network requests are blocked.
 with sync_playwright() as pw:
  browser=pw.chromium.launch(channel='msedge',headless=True,args=['--disable-background-networking','--disable-component-update','--no-first-run'])
  ctx=browser.new_context(viewport={'width':1000,'height':700},java_script_enabled=False,service_workers='block')
  ctx.route('**/*',lambda route:route.abort())
  page=ctx.new_page()
  for k,p in enumerate(s['pages']):
   if p['kind']=='snapshot':
    dims=p.get('viewport',[1000,700]);page.set_viewport_size({'width':dims[0],'height':dims[1]});page.set_content(document(p,None,k),wait_until='load',timeout=4000);original=root/f'original-render-{k}.png';page.screenshot(path=str(original),animations='disabled',timeout=5000);p['originalPreview']={'name':original.name,'sha':hx(original.read_bytes()),'type':'snapshot_static_original'}
  for r in recipes(s,q['level'],q['accent'],idx,q.get('command','')):
   ident=uuid.uuid4().hex;paths=[];regions=[]
   for k,p in enumerate(s['pages']):
    dims=p.get('viewport',[1000,700]) if p['kind']=='snapshot' else [1000,700];page.set_viewport_size({'width':dims[0],'height':dims[1]});page.set_content(document(p,r,k),wait_until='load',timeout=4000)
    dest=root/f'{ident}-{k}.png';page.screenshot(path=str(dest),animations='disabled',timeout=5000)
    # Playwright DOM geometry is measured through CDP even when page scripts disabled.
    for el in page.locator('[data-cv]').all()[:100]:
     box=el.bounding_box()
     if box and box['width']>0 and box['height']>0:
      regions.append({'page':k,'element':int(el.get_attribute('data-cv')),'box':[round(box['x']/dims[0],4),round(box['y']/dims[1],4),round(box['width']/dims[0],4),round(box['height']/dims[1],4)]})
    paths.append({'name':dest.name,'sha':hx(dest.read_bytes())});done+=1;progress('running')
   variants.append({'id':ident,'recipe':r,'images':paths,'regions':regions})
  ctx.close();browser.close()
 s['generations'].append({'number':idx,'variants':variants,'time':time.time(),'command':q.get('command','')});save(root,s);progress('complete');return summary(s)
def item(s,ident):
 return next(v for g in s['generations'] for v in g['variants'] if v['id']==ident)
def feedback(root,s,q):
 if set(q)!={'id','vote','note','marks'} or s['selected'] or q['vote'] not in ('none','like','dislike','keep') or not isinstance(q['note'],str) or len(q['note'])>1000 or not isinstance(q['marks'],list) or len(q['marks'])>20:raise ValueError('feedback')
 v=item(s,q['id'])
 clean=[]
 for mark in q['marks']:
  if set(mark)!={'page','points'} or type(mark['page']) is not int or not 0<=mark['page']<len(s['pages']) or not 1<=len(mark['points'])<=100:raise ValueError('mark')
  points=[]
  for p in mark['points']:
   if not isinstance(p,list) or len(p)!=2 or any(type(x) not in (int,float) or not 0<=x<=1 for x in p):raise ValueError('point')
   points.append(p)
  x,y=points[len(points)//2];hits=[r for r in v['regions'] if r['page']==mark['page'] and (lambda b:b[0]<=x<=b[0]+b[2] and b[1]<=y<=b[1]+b[3])(r['box'])]
  target=min(hits,key=lambda r:r['box'][2]*r['box'][3])['element'] if hits else None
  clean.append({'page':mark['page'],'points':points,'element':target})
 s['votes'][q['id']]={'vote':q['vote'],'note':q['note'],'marks':clean,'time':time.time()};save(root,s);return summary(s)
def artboard(s,v,k):
 # A separate editable approximation of the visible viewport, not a vector-perfect replica.
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='msedge',headless=True,args=['--disable-background-networking'])
  ctx=b.new_context(viewport={'width':1000,'height':700},java_script_enabled=False,service_workers='block');ctx.route('**/*',lambda r:r.abort())
  page=ctx.new_page();page.set_content(document(s['pages'][k],v['recipe'],k),wait_until='load')
  raw=page.locator('[data-cv]').evaluate_all('''(els)=>els.map(e=>{const b=e.getBoundingClientRect(),s=getComputedStyle(e);const texts=[];for(const node of e.childNodes){if(node.nodeType!==3||!node.textContent.trim())continue;const r=document.createRange();r.selectNodeContents(node);const z=r.getBoundingClientRect();texts.push({text:node.textContent.trim(),x:z.x,y:z.y,w:z.width,h:z.height})}return {tag:e.tagName,element:Number(e.dataset.cv),x:b.x,y:b.y,w:b.width,h:b.height,bg:s.backgroundColor,gradient:s.backgroundImage,radius:parseFloat(s.borderTopLeftRadius)||0,color:s.color,size:parseFloat(s.fontSize)||16,weight:parseInt(s.fontWeight)||400,texts}})''')
  b.close()
 def col(c):
  m=re.fullmatch(r'rgb\((\d+),\s*(\d+),\s*(\d+)\)',c)
  return '#'+''.join(f'{int(i):02x}' for i in m.groups()) if m else None
 scale=.72
 def box(a):
  x=max(0,a['x']);y=max(0,a['y']);w=min(1000,a['x']+a['w'])-x;h=min(700,a['y']+a['h'])-y
  if w*scale<10 or h*scale<10:return None
  return {'x':round(x*scale,3),'y':round(y*scale,3),'w':round(w*scale,3),'h':round(h*scale,3)}
 shapes=[{'type':'rect','x':0,'y':0,'w':720,'h':640,'fill':v['recipe']['colors'][0],'radius':0,'text':''}]
 omitted=0
 for a in raw:
  z=box(a);bg=col(a['bg'])
  if a['gradient']!='none' or a['tag']=='IMG':omitted+=1
  if z and bg and len(shapes)<280:shapes.append({'type':'rect',**z,'fill':bg,'radius':min(100,round(a['radius']*scale,2)),'text':''})
  for t in a['texts']:
   q=box(t);ink=col(a['color'])
   if not q or not ink or len(shapes)>=280:omitted+=1;continue
   shapes.append({'type':'text',**q,'text':t['text'][:500],'fill':ink,'radius':0,'fontSize':max(6,min(72,round(a['size']*scale,2))),'fontWeight':min([400,500,600,700],key=lambda x:abs(x-a['weight']))})
 return {'variant':v['id'],'page':k,'sourceSha':s['pages'][k]['sha'],'imageSha':v['images'][k]['sha'],'name':s['pages'][k]['name'],'items':shapes,'height':640,'width':720,'omittedEffectsOrNodes':omitted,'status':'editable_viewport_approximation'}
def handle(root,action,q):
 if action=='source':
  if load(root):raise ValueError('source already present; create another project')
  return source(root,q)
 s=load(root)
 if action=='session':return summary(s)
 if not s:raise ValueError('source required')
 if action=='generate':return generate(root,s,q)
 if action=='feedback':return feedback(root,s,q)
 if action=='select':
  if set(q)!={'id'} or s['selected']:raise ValueError('selection')
  v=item(s,q['id']);s['selected']=v['id'];save(root,s);return summary(s)
 if action=='reopen':
  if q or not s['selected']:raise ValueError('no choice')
  s['selected']=None;save(root,s);return summary(s)
 if action=='artboard':
  if set(q)!={'page'} or not s['selected'] or type(q['page']) is not int or not 0<=q['page']<len(s['pages']):raise ValueError('approve and choose page first')
  return artboard(s,item(s,s['selected']),q['page'])
 if action=='export':
  if set(q)!={'target','language'} or not s['selected']:raise ValueError('approve first')
  if q['target'] not in ('site','executavel') or q['language'] not in ('HTML/CSS','React','Vue','Electron','Tauri','Python/PySide6','C#/WPF'):raise ValueError('target')
  v=item(s,s['selected'])
  return {'target':q['target'],'language':q['language'],'status':'static_preview_only' if q=={'target':'site','language':'HTML/CSS'} else 'handoff_not_compiled','variant':v['id'],'images':v['images'],'recipe':v['recipe'],'pages':[{'name':p['name'],'kind':p['kind'],'sourceSha':p['sha'],'html':document(p,v['recipe'],k)} for k,p in enumerate(s['pages'])],'originalsUntouched':True,'functionalParityVerified':False,'note':'Exportação de prévia visual, não substitui a aplicação original nem gera executável.'}
 raise ValueError('route')


