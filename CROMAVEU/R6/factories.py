from pathlib import Path
import sys,importlib.util,hashlib,os
import numpy as np
from ux_guard import POLICY_SHA
G=Path(os.environ['CV_FACTORY_REPOS_ROOT'])
rules=next(p for p in G.iterdir() if p.name.startswith('F') and p.name.endswith('brica de Regras'))/'PROGRAMA'/'mre.py'
recipes=next(p for p in G.iterdir() if p.name.startswith('F') and p.name.endswith('brica de Receitas'))/'src'/'fabrica.py'
formulas=G/'FABRICA_DE_FORMULAS'/'fabrica'/'engine.py'
meta=G/'Fabrica_Metacognicao'/'app'/'cognicao_dados.py'
def load(p,name):
 spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
R=load(rules,'cv_rules');F=load(formulas,'cv_formulas');M=load(meta,'cv_meta')
sys.path.insert(0,str(recipes.parent))
try:C=load(recipes,'cv_recipes')
finally:sys.path.remove(str(recipes.parent))
PINS={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [rules,recipes,formulas,meta,recipes.parent/'mrc.py']}
def derive(row,h):
 for p,x in PINS.items():
  if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=x:raise ValueError('factory source changed')
 w,hh=row['analysis_size'];reg=row['regions'];words=row['ocr'];pal=row['palette'];mask=np.zeros((hh,w),dtype=bool)
 for r in reg:
  x,y,bw,bh=r['box'];mask[y:y+bh,x:x+bw]=True
 occupancy=float(F.evaluate("occupied/total",["occupied","total"],[[int(mask.sum()),w*hh]])[0])
 lum=[]
 for v in pal:
  a=[int(v['hex'][i:i+2],16)/255 for i in (1,3,5)]
  z=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in a];lum.append(.2126*z[0]+.7152*z[1]+.0722*z[2])
 contrast=float(F.evaluate("(maximum+0.05)/(minimum+0.05)",["maximum","minimum"],[[max(lum),min(lum)]])[0])
 gaps=[];ordered=sorted(words,key=lambda x:(x['box'][1]//12,x['box'][0]))
 for a,b in zip(ordered,ordered[1:]):
  x1,y1,x2,y2=a['box'];bx1,by1,bx2,by2=b['box']
  if min(y2,by2)>max(y1,by1) and bx1>=x2:gaps.append(bx1-x2)
 rule=R.Regra('layout-review',((('has_regions',True),('has_words',True)),),'revisar alinhamento entre regiões e texto',estado='candidato')
 R.validar_regra(rule);facts=[R.Observacao('has_regions',bool(reg),h),R.Observacao('has_words',bool(words),h)]
 plan=C.planejar({'inicio':['observacao'],'objetivo':['revisao_pronta'],'acoes':[{'nome':'comparar paleta e contraste','requer':['observacao'],'acrescenta':['paleta_revisada']},{'nome':'revisar caixas OCR e hierarquia','requer':['observacao','paleta_revisada'],'acrescenta':['geometria_revisada']},{'nome':'submeter hipótese ao titular','requer':['geometria_revisada'],'acrescenta':['revisao_pronta']}]})
 rgb=row.get('rgb_mean');dispersao=row.get('rgb_std')
 hypotheses=M.hypotheses({'modalidade':'imagem','estado':'observado' if rgb is not None else 'incompleto','sha256':h,'observacoes':{'media_rgb':rgb,'contraste_amostra':dispersao}})
 return {'source_sha256':h,'ux_policy_sha':POLICY_SHA,'native_pins':PINS,'state':'hypothesis','regras':{'rule':rule.texto(),'signature':rule.assinatura(),'conditions':{x.chave:R.valor_fato(facts,x.chave).value for x in facts},'evidence':{'regions':len(reg),'words':len(words)},'limit':'candidato; não validado em holdout'},'formulas':{'occupancy_box_union':occupancy,'palette_luminance_ratio':contrast,'median_text_gap_px':float(np.median(gaps)) if gaps else None,'gap_samples':len(gaps),'parent_links':sum(x['parent'] is not None for x in reg),'limits':'Amostra raster; contraste entre extremos da paleta não implica WCAG nem texto/fundo.'},'receitas':{'simulation':plan,'preconditions':'observação raster e análise concluída; revisão humana','limits':'Sequência simbólica de revisão; não prova eficácia de design.'},'metacognicao':{'hypotheses':hypotheses,'review_next':['Verificar agrupamentos e significado dos componentes','Validar contraste do texto/fundo real','Confirmar estilo e objetivo no original'],'ocr_confidence_median':float(np.median([x['confidence'] for x in words])) if words else None,'limits':'Média e desvio RGB da imagem reduzida; limitação amostral e sem confiança global.'}}


