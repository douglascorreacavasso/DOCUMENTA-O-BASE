"""CPU neural intent/constraint multilabel classifier, with deterministic lexical baseline."""
from __future__ import annotations
import json, re, time, unicodedata, os, sys, argparse, hashlib, warnings
from pathlib import Path
os.environ.setdefault('OMP_NUM_THREADS','1')
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('MKL_NUM_THREADS','1')
import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import f1_score, accuracy_score, precision_recall_fscore_support, log_loss
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from generate_corpus import INTENTS,LABELS
ROOT=Path(__file__).resolve().parent
VERSION="cromaveu-design-intent-v2-family-compositional"
OUTPUTS=INTENTS+LABELS
VECTOR={'analyzer':'char_wb','ngram_range':(3,4),'n_features':8192,'alternate_sign':False,'norm':'l2','lowercase':True,'dtype':np.float32}
CRITICAL=['preserve_palette','preserve_identity','preserve_layout','contradiction','abstain']
def strip(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
BASE_PATTERNS={
 'preserve_palette':r'(?:mant\w*|preserv\w*|conserv\w*|nao mud\w*|nao toqu\w*|nao troqu\w*)\s+(?:(?:a|as|os|o|na|nas|exatamente)\s+)?(?:palet\w*|palhet\w*|cores|tons|esquema cromatico)|paleta original.{0,25}(?:permanec|intac)|mesm[oa]s?\s+(?:palet\w*|cores|tons)',
 'preserve_identity':r'(?:preserv\w*|mant\w*|conserv\w*|nao alter\w*|nao mud\w*|fix\w*)\s+(?:(?:a|as|o|os)\s+)?(?:nome|icone|logotipo|logo|identidade|marca)|(?:icone|nome|logo|marca|simbolo).{0,30}(?:intact|nao mud|nao troc)',
 'preserve_layout':r'(?:preserv\w*|mant\w*|conserv\w*|nao desmont\w*|nao mex\w*|nao desloc\w*)\s+(?:(?:a|as|o|os|no|na)\s+)?(?:layout|estrutur|arranjo|organizac|esqueleto|posicao)',
 'contrast':r'contraste|legibil|texto.{0,20}fundo|falta de leitura|conteudo apagado',
 'hierarchy':r'hierarqui|prioridade visual|relevancia visual|acao principal|primari.{0,10}secundari|destaque.{0,20}(?:acao|controle)',
 'objective_ux':r'fluxo de uso|objetivo da tela|objetivo da mesa|finalidade da mesa|area de trabalho|bancada central|canvas tem prioridade|controles frequentes|ferramentas.{0,15}(?:frequente|proxim)',
 'dark':r'dark mode|tema escuro|interface escura|fundo escuro|modo visual noturno|estetica noturna|aparencia escura',
 'glass':r'glassmorphism|vidro|superficies translucidas|pain[eé]is translucid',
 'illustrated':r'ilustrad|ilustrac|cartoon|estilo desenho|estetica de desenho',
 'anime':r'anime|manga|animacao japonesa',
 'cyberpunk':r'cyberpunk|neon cyber|urbana distopica',
 'futuristic':r'futurist|sci-fi|ficcao cientifica|futuro tecnologico',
 'professional':r'profissional|corporativ|empresarial|produto profissional|visual de negocios',
 'minimal':r'minimalis|visual limpo|excesso visual|ruido visual|composicao enxuta',
 'contradiction':r'ao mesmo tempo|simultaneamente|exige.{0,90}agora quer|preserve.{0,100}(?:sem manter|sem preservar)|exclusivamente tema claro',
 'abstain':r'nao gerar ainda|peca esclarec|pausar e perguntar|nao decidir|aguardar uma definic|pedir confirmacao|pare ate|nao execute|confirme a intencao|nao sei|nao decidi|nao quero.{0,20}adivinhar|sem referencia suficiente'}
INTENT_PATTERNS=[
 ('abstain',BASE_PATTERNS['abstain']),
 ('compare',r'comparar|comparacao|lado a lado|antes e depois|duas versoes|duas telas|confrontar|visao conjunta'),
 ('annotate',r'anotar|anotac|guardar.{0,20}marc|registrar.{0,20}observac|assinalar|marcar pontos|feedback visual'),
 ('diagnose',r'diagnosticar|auditar|acessibilidade|ergonomia|investigar|levantar falhas|apontar.{0,10}problemas|revisao critica|localizar falhas'),
 ('learn',r'aprender|aprendizado|registrar.{0,20}regra|memorizar|conhecimento|grafo|preferencia.{0,25}historico|guardar.{0,20}evidencia'),
 ('adjust',r'ajustar|retocar|retoc|aperfeicoar|refinar|ajuste localizado|corrigir|polir|intervencao pontual|dar um trato'),
 ('redesign',r'redesenhar|refazer.{0,10}visual|reformular|gerar variac|propor alternativas|reimaginar|propostas diferentes|novas versoes|novos arranjos')]
NEG_PREFIX=r'(?:nao use|nao quero|evite|sem|nao precisa(?: ser| manter| de)?|nao exijo|pode mudar|pode alterar|pode trocar|livre para mudar|nao preserve|nao e necessario|nao precisa conservar)\s*$'
def baseline(text):
    t=strip(text); labels=set()
    # Per match, reject a lexical cue when immediately negated. Never suppress "não mude" prescriptions.
    for k,p in BASE_PATTERNS.items():
        for m in re.finditer(p,t):
            if k not in ('abstain','contradiction') and re.search(NEG_PREFIX,t[max(0,m.start()-45):m.start()].rstrip()):continue
            labels.add(k);break
    intent='redesign'
    for k,p in INTENT_PATTERNS:
        if re.search(p,t):intent=k;break
    if 'contradiction' in labels or 'abstain' in labels or intent=='abstain':intent='abstain';labels.add('abstain')
    return intent, labels
def read(split):
    rows=[json.loads(x) for x in (ROOT/(split+'.jsonl')).open(encoding='utf8')]
    texts=[x['prompt'] for x in rows]
    y=np.zeros((len(rows),len(OUTPUTS)),np.int8)
    ix={x:i for i,x in enumerate(OUTPUTS)}
    for i,r in enumerate(rows):
        y[i,ix[r['intent']]]=1
        for k in r['constraints']:y[i,ix[k]]=1
    return texts,y
def decode(prob,threshold=.5):
    pred=np.zeros_like(prob,dtype=np.int8)
    pred[np.arange(len(prob)),np.argmax(prob[:,:len(INTENTS)],axis=1)]=1
    pred[:,len(INTENTS):]=(prob[:,len(INTENTS):]>=threshold).astype(np.int8)
    return pred
def baseline_predict(texts):
    mat=np.zeros((len(texts),len(OUTPUTS)),np.int8)
    ix={v:i for i,v in enumerate(OUTPUTS)}
    for i,x in enumerate(texts):
        a,b=baseline(x);mat[i,ix[a]]=1
        for k in b:mat[i,ix[k]]=1
    return mat
def scores(y,p):
    a=y[:,:len(INTENTS)];b=p[:,:len(INTENTS)];c=y[:,len(INTENTS):];d=p[:,len(INTENTS):]
    pr,rec,f,support=precision_recall_fscore_support(c,d,average=None,zero_division=0)
    by={k:{'precision':round(float(pr[i]),5),'recall':round(float(rec[i]),5),'f1':round(float(f[i]),5),'support':int(support[i])} for i,k in enumerate(LABELS)}
    return {'intent_accuracy':round(float(accuracy_score(a.argmax(1),b.argmax(1))),5),'constraint_micro_f1':round(float(f1_score(c,d,average='micro',zero_division=0)),5),'constraint_macro_f1':round(float(f1_score(c,d,average='macro',zero_division=0)),5),'constraint_exact':round(float(np.mean(np.all(c==d,axis=1))),5),'all_exact':round(float(np.mean(np.all(y==p,axis=1))),5),'per_constraint':by,'critical_min_recall':min(by[k]['recall'] for k in CRITICAL)}
def writej(path,o):path.write_text(json.dumps(o,ensure_ascii=False,indent=2),encoding='utf8')
def train():
    t0=time.time();v=HashingVectorizer(**VECTOR)
    tr,yt=read('train');va,yv=read('validation');te,ye=read('test')
    print('Vectorizing train/validation/holdout',flush=True)
    X=v.transform(tr);V=v.transform(va);T=v.transform(te)
    del tr
    print(f'Matrices {X.shape} nnz={X.nnz}, {V.shape}, {T.shape}',flush=True)
    model=MLPClassifier(hidden_layer_sizes=(64,),activation='relu',solver='adam',alpha=0.0005,batch_size=256,learning_rate_init=.003,max_iter=1,random_state=24122026,shuffle=True)
    base_val=scores(yv,baseline_predict(va));base_test=scores(ye,baseline_predict(te))
    curve=[];best_score=-1;best=None;chosen=None
    import copy
    for epoch in range(1,7):
        e=time.time()
        if epoch==1:model.partial_fit(X,yt,classes=np.arange(len(OUTPUTS)))
        else:model.partial_fit(X,yt)
        prob=model.predict_proba(V)
        candidates=[]
        for thr in (.25,.30,.35,.40,.45,.50,.55,.60):
            m=scores(yv,decode(prob,thr));quality=(m['intent_accuracy']+m['constraint_micro_f1']+m['constraint_exact'])/3
            candidates.append((quality,thr,m))
        chosen_local=max(candidates,key=lambda x:x[0]);quality,thr,m=chosen_local
        row={'epoch':epoch,'train_loss':float(model.loss_),'threshold':thr,'validation':{k:m[k] for k in ('intent_accuracy','constraint_micro_f1','constraint_macro_f1','constraint_exact','critical_min_recall')},'seconds':round(time.time()-e,3)}
        curve.append(row);writej(ROOT/'training_curve.json',curve);print(json.dumps(row),flush=True)
        if quality>best_score:best_score=quality;best=copy.deepcopy(model);chosen=thr
    prob=best.predict_proba(T);neural=scores(ye,decode(prob,chosen))
    val=scores(yv,decode(best.predict_proba(V),chosen))
    # Strong gate: improvement over lexical baseline on held-out, plus critical constraints.
    gate={'strict_intent_improvement':neural['intent_accuracy']>base_test['intent_accuracy'],
          'strict_constraint_f1_improvement':neural['constraint_micro_f1']>base_test['constraint_micro_f1'],
          'no_critical_recall_regression':all(neural['per_constraint'][k]['recall']>=base_test['per_constraint'][k]['recall'] for k in CRITICAL),
          'critical_recall_at_least_90_percent':neural['critical_min_recall']>=.90,
          'constraint_exact_at_least_80_percent':neural['constraint_exact']>=.80}
    # Candidate only; never silently replace deterministic parser.
    status='eligible_for_human_review' if all(gate.values()) else 'consultive_not_promoted'
    np.savez_compressed(ROOT/'weights.npz',W0=best.coefs_[0],b0=best.intercepts_[0],W1=best.coefs_[1],b1=best.intercepts_[1])
    cfg={'schema':'cromaveu-design-intent-model/1','source':'synthetic','version':VERSION,'vectorizer':dict(VECTOR,dtype='float32',ngram_range=list(VECTOR['ngram_range'])),'intents':INTENTS,'constraints':LABELS,'threshold':chosen,'hidden':[64],'status':status,'weights_sha256':hashlib.sha256((ROOT/'weights.npz').read_bytes()).hexdigest()}
    writej(ROOT/'model_config.json',cfg)
    # Validate portable inference arithmetic against sklearn by reconstructing logits.
    w=np.load(ROOT/'weights.npz',allow_pickle=False)
    p=np.maximum(0,T[:256]@w['W0']+w['b0'])@w['W1']+w['b1'];p=1/(1+np.exp(-np.clip(p,-60,60)))
    equivalence=float(np.max(np.abs(p-prob[:256])))
    assert equivalence<1e-5,equivalence
    result={'scope':'synthetic Portuguese intent and constraints only; no visual rendering, no real user corpus; candidate not automatically promoted','rows':{'train':len(yt),'validation':len(yv),'test':len(ye)},'portable_inference_max_abs_error_256':equivalence,'baseline_validation':base_val,'baseline_test':base_test,'neural_validation':val,'neural_test':neural,'threshold_selected_on_validation':chosen,'gates':gate,'status':status,'duration_seconds':round(time.time()-t0,3),'curves':curve}
    writej(ROOT/'metrics.json',result)
    print(json.dumps({'status':status,'baseline':{k:base_test[k] for k in ('intent_accuracy','constraint_micro_f1','constraint_exact','critical_min_recall')},'neural':{k:neural[k] for k in ('intent_accuracy','constraint_micro_f1','constraint_exact','critical_min_recall')},'gates':gate,'seconds':result['duration_seconds']},ensure_ascii=False),flush=True)
if __name__=='__main__':train()