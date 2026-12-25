"""Independent R461 audit oracle for synthetic CROMAVEU cases.
No imports from adapter or native modules; graph edges are observed immutable input."""
import math,re,hashlib
from html.parser import HTMLParser
class Tree(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.tags=[];self.data=[]
 def handle_starttag(self,tag,attrs):self.tags.append(tag)
 def handle_data(self,text):
  if text.strip():self.data.append(text.strip())
def compare_sanitized(original,body):
 a,b=Tree(),Tree();a.feed(original);b.feed(body)
 return a.tags==b.tags and a.data==b.data
def rel_lum(c):
 if len(c)==4:c='#'+''.join(i*2 for i in c[1:])
 channels=[int(c[i:i+2],16)/255 for i in (1,3,5)]
 l=[(x/12.92 if x<=0.04045 else math.pow((x+0.055)/1.055,2.4)) for x in channels]
 return l[0]*0.2126+l[1]*0.7152+l[2]*0.0722
def ratio(a,b):
 a,b=sorted([rel_lum(a),rel_lum(b)])
 return (b+0.05)/(a+0.05)
def route_bellman_ford(graph,origin,target):
 nodes={x['id'] for x in graph['nodes']}
 edges=[(x['src'],x['dst'],1+round((1-x['weight'])*1000)) for x in graph['edges']]
 if origin not in nodes or target not in nodes:return None
 best={origin:(0,(origin,))}
 for _ in range(len(nodes)-1):
  improved=False
  for a,b,w in edges:
   if a not in best:continue
   v=(best[a][0]+w,best[a][1]+(b,))
   if b not in best or v<best[b]:best[b]=v;improved=True
  if not improved:break
 return None if target not in best else {'cost':best[target][0],'path':list(best[target][1])}
def check(q,result,expected,graph):
 approved=result['final']['approved']
 if expected is False:return not approved
 if not approved or not result['native']:return False
 n=result['native'];p=n['preview'];r=n['route'];oracle=route_bellman_ford(graph,q['routeOrigin'],q['routeTarget'])
 fg,bg=p['recipe']['colors'][2],p['recipe']['colors'][1]
 return (compare_sanitized(q['html'],p['body']) and p['sourceSha']==hashlib.sha256(q['html'].encode()).hexdigest() and p['documentSha']==hashlib.sha256(p['document'].encode()).hexdigest() and ratio(fg,bg)>=4.5 and abs(ratio(fg,bg)-n['nativeChecks']['contrastRatio'])<1e-9 and oracle is not None and r['cost']==oracle['cost'] and r['path']==oracle['path'] and n['trace']==['pulse','preview','route'] and not n['pulse']['promoted'])

