# Revisão 21/12/2026 dos documentos do DOCUMENTAÇÃO BASE: ícone + tela principal real + anexo das telas do documento mestre que faltavam
import docx, json, os, sys, zipfile, hashlib, urllib.parse, re, copy
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from PIL import Image
RAIZ=sys.argv[1]; IMG=os.path.join(RAIZ,'imagens-dos-programas')
MAN={int(k):v for k,v in json.load(open(os.path.join(IMG,'manifest.json'),encoding='utf-8')).items()}
OBS=json.load(open(os.path.join(IMG,'observacoes.json'),encoding='utf-8')); OBS={int(k):v for k,v in OBS.items()}
SENTINELA='Revisão de 21/12/2026 — identidade visual e telas reais'
md5=lambda b: hashlib.md5(b).hexdigest()
def midia_docx(path):
    z=zipfile.ZipFile(path); return {md5(z.read(n)) for n in z.namelist() if n.startswith('word/media/')}
def larg(path,maxw=6.3,maxh=8.0):
    w,h=Image.open(path).size; ww=maxw; hh=ww*h/w
    if hh>maxh: ww=maxh*w/h
    return Inches(ww)
def estilo_titulo(d):
    for nome in ('Heading 1','heading 1','Título 1','Ttulo1'):
        try: d.styles[nome]; return nome
        except KeyError: pass
    return None
relatorio=[]
def revisar_docx(caminho,n,extra_nota=''):
    d=docx.Document(caminho)
    if any(SENTINELA in p.text for p in d.paragraphs[:15]): relatorio.append((caminho,'já revisado — pulado')); return
    e=MAN.get(n); body=d.element.body
    tem=midia_docx(caminho)
    pasta=os.path.join(IMG,e['pasta']) if e else None
    faltam=[]; presentes=0
    if e:
        for r in e['imagens']:
            if r['tipo'] in ('MOCKUP',): continue
            b=open(os.path.join(pasta,r['arquivo']),'rb').read()
            if md5(b) in tem: presentes+=1
            else: faltam.append(r)
    # bloco no início
    novos=[]
    ht=estilo_titulo(d)
    p=d.add_paragraph(SENTINELA,style=ht) if ht else d.add_paragraph()
    if not ht: p.add_run(SENTINELA).bold=True
    novos.append(p)
    if e and e['icones']:
        p=d.add_paragraph(); p.add_run().add_picture(os.path.join(pasta,e['icones'][0]['arquivo']),width=Inches(0.9))
        r=p.add_run(f"   Ícone oficial de {e['nome']} — {e['icones'][0]['origem']}. Arquivo: imagens-dos-programas/{e['pasta']}/{e['icones'][0]['arquivo']} (também em .ico)."); r.font.size=Pt(9)
        novos.append(p)
    if e and e['principal']:
        pr=e['principal']; f=os.path.join(pasta,pr['arquivo'])
        p=d.add_paragraph(); p.add_run('Tela principal — imagem original do documento mestre "Documentação dos projetos 2026":').bold=True; novos.append(p)
        p=d.add_paragraph(); p.add_run().add_picture(f,width=larg(f,6.3,4.6)); novos.append(p)
        p=d.add_paragraph(); r=p.add_run(f"{pr['arquivo']} — {pr['legenda'][:220]}"); r.italic=True; r.font.size=Pt(8); novos.append(p)
    elif e:
        p=d.add_paragraph(); p.add_run('Não existe tela deste programa no documento mestre 2026. Capturar a tela real no PC e acrescentar na pasta do programa.').italic=True; novos.append(p)
    txt=(f"Todas as {len(e['imagens'])} imagens deste programa estão separadas e numeradas em imagens-dos-programas/{e['pasta']}/ (índice no LEIA-ME.md da pasta). " if e else '')
    if e and extra_nota: txt+="Documento histórico: as imagens do programa ficam na pasta, sem anexo aqui."
    elif e: txt+=(f"Este documento já tinha {presentes} delas; as {len(faltam)} que faltavam foram acrescentadas no anexo ao final." if faltam else f"Este documento já tinha todas as {presentes} imagens do documento mestre.")
    if txt: p=d.add_paragraph(txt); novos.append(p)
    for nota in ([OBS[n]] if n in OBS else [])+([extra_nota] if extra_nota else []):
        p=d.add_paragraph(); r=p.add_run('Nota: '); r.bold=True; p.add_run(nota); novos.append(p)
    p=d.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE); novos.append(p)
    primeiro=body[0]
    for p in novos: primeiro.addprevious(p._p)
    # anexo
    if faltam and not extra_nota:
        sect=body.find(qn('w:sectPr'))
        anex=[]
        p=d.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE); anex.append(p)
        t='Anexo — telas do documento mestre que faltavam neste documento (21/12/2026)'
        p=d.add_paragraph(t,style=ht) if ht else d.add_paragraph(); 
        if not ht: p.add_run(t).bold=True
        anex.append(p)
        for r in faltam:
            f=os.path.join(pasta,r['arquivo'])
            p=d.add_paragraph(); p.add_run().add_picture(f,width=larg(f)); anex.append(p)
            p=d.add_paragraph(); x=p.add_run(f"Imagem {r['num']} — {r['arquivo']}\n{r['legenda'][:300]} (seção de origem: {r['secao'][:90]})"); x.italic=True; x.font.size=Pt(8); anex.append(p)
        # já ficaram no fim (add_paragraph coloca antes do sectPr)
    d.save(caminho); relatorio.append((caminho,f'ok · {presentes} presentes · {len(faltam)} acrescentadas'))
def revisar_md(caminho,n):
    t=open(caminho,encoding='utf-8').read()
    if SENTINELA in t: relatorio.append((caminho,'já revisado — pulado')); return
    e=MAN[n]; rel=os.path.relpath(os.path.join(IMG,e['pasta']),os.path.dirname(caminho)).replace(os.sep,'/')
    q=lambda s: urllib.parse.quote(s)
    bloco=[f'> **{SENTINELA}**  ',f"> <img src=\"{q(rel)}/{q(e['icones'][0]['arquivo'])}\" width=\"56\" align=\"left\"> Ícone oficial: {e['icones'][0]['origem']}.  "]
    if e['principal']: bloco.append(f"> Tela principal: [{e['principal']['arquivo'][:70]}]({q(rel)}/{q(e['principal']['arquivo'])})  ")
    else: bloco.append('> Não existe tela deste programa no documento mestre 2026 — capturar no PC.  ')
    bloco.append(f"> Pasta de imagens: [{e['pasta']}]({q(rel)}/LEIA-ME.md) · {len(e['imagens'])} imagens.")
    if n in OBS: bloco.append('>\n> Nota: '+OBS[n])
    linhas=t.split('\n'); i=1 if linhas and linhas[0].startswith('#') else 0
    linhas[i:i]=['']+bloco+['']
    open(caminho,'w',encoding='utf-8',newline='').write('\n'.join(linhas)); relatorio.append((caminho,'ok (md)'))
DOCS=json.load(open(os.path.join(IMG,'docs.json'),encoding='utf-8'))
for k,v in DOCS.items():
    n=int(k) if k.isdigit() else None
    for doc,nota in v:
        c=os.path.join(RAIZ,doc)
        if not os.path.exists(c): relatorio.append((c,'NÃO ENCONTRADO')); continue
        try:
            if doc.endswith('.docx'): revisar_docx(c,n,nota)
            elif doc.endswith('.md'): revisar_md(c,n)
        except Exception as ex: relatorio.append((c,'ERRO '+repr(ex)))
for c,s in relatorio: print(os.path.relpath(c,RAIZ),'→',s)
