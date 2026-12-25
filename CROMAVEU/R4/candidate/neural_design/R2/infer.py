"""Portable, auditable inference for CROMAVÉU candidate (not automatically promoted)."""
from __future__ import annotations
import os, sys, json, hashlib, argparse
from pathlib import Path
os.environ.setdefault('OMP_NUM_THREADS','1')
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('MKL_NUM_THREADS','1')
import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer
from motor import baseline
from guard import explicit_guard

ROOT=Path(__file__).resolve().parent
def predict(prompt,minimum_confidence=.60):
    if not isinstance(prompt,str) or not prompt.strip() or len(prompt)>2000:
        return {'schema':'cromaveu-design-intent-prediction/1','decision':'abstain','reason':'invalid_or_empty_prompt'}
    cfg=json.loads((ROOT/'model_config.json').read_text('utf8'))
    file=ROOT/'weights.npz'
    if hashlib.sha256(file.read_bytes()).hexdigest()!=cfg['weights_sha256']:raise ValueError('weights SHA mismatch')
    vec=dict(cfg['vectorizer']);vec['dtype']=np.float32;vec['ngram_range']=tuple(vec['ngram_range'])
    x=HashingVectorizer(**vec).transform([prompt])
    with np.load(file,allow_pickle=False) as w:
        logits=np.maximum(0,x@w['W0']+w['b0'])@w['W1']+w['b1']
    p=(1/(1+np.exp(-np.clip(logits,-60,60))))[0]
    ni=cfg['intents'];nl=cfg['constraints'];i=int(np.argmax(p[:len(ni)]))
    nc=[k for k,v in zip(nl,p[len(ni):]) if v>=cfg['threshold']]
    ri,rl=baseline(prompt)
    guard=explicit_guard(prompt)
    confirmed=['preserve_palette','preserve_identity','preserve_layout']
    # No program mutation. If deterministic and neural disagree on hard constraints, ask rather than infer consent.
    disagreement=sorted(k for k in confirmed if (k in nc)!=(k in rl))
    resolved=sorted(set(disagreement)&(set(guard['required'])|set(guard['changes'])))
    unresolved=sorted(set(disagreement)-set(resolved))
    needs_review=('contradiction' in nc or 'contradiction' in rl or 'abstain' in nc or 'abstain' in rl or ri=='abstain' or ni[i]=='abstain' or p[i]<minimum_confidence or bool(unresolved) or guard['clarify'])
    return {'schema':'cromaveu-design-intent-prediction/1','source':'synthetic_neural_candidate','model_status':cfg['status'],'decision':'ask_or_abstain' if needs_review else 'consultive_review','neural':{'intent':ni[i],'confidence':round(float(p[i]),5),'constraints':nc,'intent_probabilities':{k:round(float(v),5) for k,v in zip(ni,p)},'constraint_probabilities':{k:round(float(v),5) for k,v in zip(nl,p[len(ni):])}},'lexical_baseline':{'intent':ri,'constraints':sorted(rl)},'hard_constraint_disagreement':disagreement,'resolved_by_explicit_guard':resolved,'unresolved_hard_constraints':unresolved,'explicit_preservation_guard':guard,'scope':'candidate for routing and review only, not visual reconstruction and not authority to alter or override an explicit command'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--text');a=p.parse_args()
    text=a.text if a.text is not None else sys.stdin.read()
    print(json.dumps(predict(text),ensure_ascii=False,indent=2))
if __name__=='__main__':main()