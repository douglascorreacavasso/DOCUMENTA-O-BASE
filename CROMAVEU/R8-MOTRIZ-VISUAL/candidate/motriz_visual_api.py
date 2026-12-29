"""Local read-only MOTRIZ design token inspector."""
import json,re
import motriz_harmonia as h
import motriz_estilo as e
PROFILES=('livre','neon_futuro','luxo_real','natureza','pastel','retro','glitch')
TOKENS=('surface','primary','accent','warm','success','ink')
def analyze(obj):
    if not isinstance(obj,dict) or set(obj)!= {'tokens','estilo'} or obj['estilo'] not in PROFILES:raise ValueError('scope')
    t=obj['tokens']
    if not isinstance(t,dict) or not set(TOKENS)<=set(t)<=set(TOKENS)|{'textPrimary','textSecondary'} or any(not isinstance(v,str) or not re.fullmatch(r'#[0-9a-fA-F]{6}',v) for v in t.values()):raise ValueError('tokens')
    t={k:v.upper() for k,v in sorted(t.items())}
    text=t.get('textPrimary',t['ink'])
    p=h.executar({'dados':{'cores':list(t.values()),'fundo':t['surface'],'texto':text,'base':t['primary']}})
    if 'resultado' not in p:raise ValueError('harmony')
    p=p['resultado']
    variants={'atual':t}
    for item in p['variantes']:
        v={**t,**dict(zip(('accent','warm','success'),item['cores'][1:4]))}
        if v!=t and v not in variants.values():variants[item['modo']]=v
    cands=[{'id':k,'cores':list(v.values()),'fundo':v['surface'],'texto':text} for k,v in variants.items()]
    rank=e.executar({'dados':{'estilo':obj['estilo'],'candidatos':cands,'exigir_texto':True,'min_contraste':4.5}})
    if 'resultado' not in rank:raise ValueError('style')
    rd=rank['resultado'];selected=rd['id_escolhido']
    separate=[{'token':k,'razao':round(h.contraste(v,t['surface']),6),'passa_4_5':h.contraste(v,t['surface'])>=4.5} for k,v in t.items() if k in ('ink','textPrimary','textSecondary')]
    blocked=not all(row['passa_4_5'] for row in separate)
    cur=next((r['score'] for r in rd['ranking'] if r['id']=='atual'),None);best=rd['score_escolhido']
    improve=not blocked and selected not in (None,'atual') and cur is not None and best>cur+0.005
    return {'schema':'cromaveu.motriz-direcao/v1','contrastes':separate,'harmonia':p,'direcao':rd,'alternativas':variants,'sugestao':selected if improve else None,'bloqueado':blocked,'score_atual':cur,'score_melhor':best,'escopo':'Aderência heurística. Contraste contra surface, não medição de todos elementos. Identidade e texto preservados; nenhuma aplicação.'}
def handle(handler):
    if not handler.local() or handler.headers.get('Origin')!=f'http://127.0.0.1:{handler.server.server_port}':return handler.j(403,{'error':'local_origin'})
    try:
        n=int(handler.headers.get('Content-Length','0'))
        if not 2<=n<=1024 or handler.headers.get('Content-Type')!='application/json' or handler.headers.get('Transfer-Encoding'):raise ValueError('scope')
        return handler.j(200,analyze(json.loads(handler.rfile.read(n))))
    except (ValueError,TypeError,KeyError,AttributeError):return handler.j(422,{'error':'visual_input_refused'})

