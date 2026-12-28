"""Explicit, deterministic preservation guard. No training or visual redesign claim."""
import re,unicodedata,json
from pathlib import Path
TARGETS={
 'preserve_palette':r'\b(?:palet[aa]s?|palhetas?|cores?|tons?|esquema cromatico|combinacao cromatica)\b',
 'preserve_identity':r'\b(?:nomes?|icones?|logos?|logotipos?|simbolos?|identidade(?: visual)?|marca)\b',
 'preserve_layout':r'\b(?:layouts?|leiautes?|estruturas?|arranjos?|esqueletos?|disposicao|fluxograma|area de trabalho|componentes|paineis)\b'}
PRESERVE=r'\b(?:mant(?:er|enha|em|enho|enha-se)|preserv(?:ar|e|a)|conserv(?:ar|e|a)|fix(?:ar|e|a)|nao\s+(?:mud(?:e|ar|a)|alter(?:e|ar|a)|troqu(?:e|ar)|mex(?:a|er)|substitu(?:a|ir))|sem\s+(?:mud(?:ar|ancas)|alterar|trocar|substituir|deformar|desmontar|deslocar|mexer)|permane[çc]a|intact[oa]s?)\b'
CHANGE=r'\b(?:mud(?:ar|e|a)|troc(?:ar|a)|troqu(?:e)|alter(?:ar|e|a)|substitu(?:ir|a)|renome(?:ar|ie))\b'
PERMISSION=r'\b(?:nao\s+(?:precisa|necessita|e necessario|e obrigatorio)\s+(?:manter|preservar|conservar)|nao\s+(?:mantenha|preserve|conserve)|livre\s+para\s+(?:mudar|trocar|alterar)|pode\s+(?:mudar|trocar|alterar))\b'
UNCLEAR=r'\b(?:nao sei|nao decidi|nao quero que voce adivinhe|peca esclarecimento|pergunte antes|confirme antes)\b'
def clean(x):return ''.join(c for c in unicodedata.normalize('NFKD',x.lower()) if not unicodedata.combining(c))
def explicit_guard(prompt):
    if not isinstance(prompt,str):return {'required':[],'conflicts':[],'clarify':True,'evidence':[]}
    text=clean(prompt)
    # split only on adversative clauses or explicit new verbs; noun conjunctions stay in the same scope.
    clauses=re.split(r'\s*(?:[.!?;]|\b(?:mas|porem|entretanto|enquanto)\b|\be\s+(?=(?:mudar|mud[eae]|trocar|troque|alterar|altere|substituir|substitua|manter|mantenha|preservar|preserve|conservar|conserve)\b))\s*',text)
    required=set();changes=set();ev=[]
    for c in clauses:
        # Separate explicit actions on different comma-delimited objects; keep enumerated object nouns in same clause.
        parts=re.split(r',\s*(?=(?:mudar|mude|trocar|troque|alterar|altere|pode|nao precisa|manter|mantenha|preservar|preserve|conservar|conserve)\b)',c)
        for x in parts:
            targets={k for k,p in TARGETS.items() if re.search(p,x)}
            if not targets:continue
            # Permission is not a preservation requirement. A request to change is also not automatic permission
            # to override an existing explicit preservation command.
            if re.search(PERMISSION,x):
                ev.append({'kind':'change_allowed_or_requested','labels':sorted(targets),'clause':x[:250]});changes.update(targets);continue
            pres=bool(re.search(PRESERVE,x))
            # Remove non-change passages from the change expression before testing.
            extra=re.sub(r'\b(?:nao|sem)\s+(?:mude|mudar|muda|altere|alterar|altera|troque|trocar|mexa|mexer|substitua|substituir|deformar|desmontar|deslocar)\b','',x)
            ch=bool(re.search(CHANGE,extra))
            if pres:required.update(targets);ev.append({'kind':'preserve','labels':sorted(targets),'clause':x[:250]})
            if ch:changes.update(targets);ev.append({'kind':'change_requested','labels':sorted(targets),'clause':x[:250]})
    conflicts=required&changes
    return {'required':sorted(required),'changes':sorted(changes),'conflicts':sorted(conflicts),'clarify':bool(conflicts or re.search(UNCLEAR,text)),'evidence':ev,'scope':'explicit lexical evidence only; uncertain phrasing requires review; no authority to alter original'}
if __name__=='__main__':
    probes=[
     ('manter paleta de cores',{'preserve_palette'},set(),False),
     ('manter a palheta de cores original e ícone e nome',{'preserve_palette','preserve_identity'},set(),False),
     ('Mantenha a paleta de cores, o ícone e o nome.',{'preserve_palette','preserve_identity'},set(),False),
     ('não precisa manter a paleta anterior, preserve o layout',{'preserve_layout'},set(),False),
     ('Não mude as cores. Preserve o ícone e o nome.',{'preserve_palette','preserve_identity'},set(),False),
     ('Manter paleta e mudar todas as cores.',{'preserve_palette'},{'preserve_palette'},True),
     ('Manter a paleta de cores; trocar o ícone.',{'preserve_palette'},set(),False),
     ('Não sei se quero preservar o layout.',{'preserve_layout'},set(),True),
     ('Quero estilo futurista, sem vidro.',set(),set(),False),
     ('manter a palheta de cores original e ícone e nome. Melhore o design atual sem substituir a estrutura.',{'preserve_palette','preserve_identity','preserve_layout'},set(),False),
     ('melhore o layout sem deslocar os componentes.',{'preserve_layout'},set(),False),
     ('Melhore o design do CCS sem deformar a área de trabalho.',{'preserve_layout'},set(),False),
     ('Manter a paleta, mas mudar os tons.',{'preserve_palette'},{'preserve_palette'},True)]
    out=[]
    for text,required,conflict,clarify in probes:
       v=explicit_guard(text);ok=set(v['required'])==required and set(v['conflicts'])==conflict and v['clarify']==clarify;out.append({'prompt':text,'expected':{'required':sorted(required),'conflicts':sorted(conflict),'clarify':clarify},'result':v,'pass':ok})
    report={'scope':'nine hand-written explicit Portuguese command probes, not general language comprehension','passed':sum(x['pass'] for x in out),'total':len(out),'probes':out}
    Path(__file__).with_name('guard_probes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps({k:report[k] for k in ('passed','total')},ensure_ascii=False))
    for x in out:
        if not x['pass']:print('FAIL',x['prompt'],x['result'])
    raise SystemExit(0 if report['passed']==report['total'] else 1)