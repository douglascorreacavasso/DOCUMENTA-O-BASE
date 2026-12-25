"""User-launched side-by-side local candidate QA, not the installed design program."""
from pathlib import Path
import json,uuid
from adapter import Candidate,ROOT
from oracle import check
c=Candidate()
q={'sourceDigest':c.model_revision,'op':'build_preview','goal':'contrast_clean_dom','prompt':'Melhore a legibilidade e contraste do painel.', 'html':'<main><h1>Amostra de avaliação CROMAVÉU</h1><section><h2>Composição</h2><p>Prévia de demonstração sintética</p><button>Continuar</button></section></main>','palette':4,'level':'equilibrado','intent':'adjust','routeOrigin':'intent:adjust','routeTarget':'recipe:contrast_guard','split':'dev','authorized':True}
r=c.execute(q,'demo-'+uuid.uuid4().hex[:32]);ok=check(q,r,True,c.graph)
if not ok:raise SystemExit('A prova candidata falhou; nenhuma prévia promovida.')
out=ROOT/'avaliacao-demo.html';out.write_text(r['native']['preview']['document'],'utf8')
print('Prévias próprias / não modifica o CROMAVÉU estável.')
print('HTML de avaliação:',out)
print(json.dumps({'verified':ok,'factoryRevision':r['final']['revision'],'ratio':r['native']['nativeChecks']['contrastRatio'],'route':r['native']['route']['path'],'promoted':False},ensure_ascii=False,indent=2))

