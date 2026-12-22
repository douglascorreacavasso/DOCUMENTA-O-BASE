"""Transforma contratos do Godot e recibos Windows em envelopes MOTRIZ, sem executar fontes."""
from hashlib import sha256
import json
from pathlib import Path

P=Path(__file__).resolve().parent
REV="6b1d9928daae3867beddb1110a99468b4b09cf34"
EXE="8c7728414c31641c0ce9411dc0e00f2f06915890d7fbf94e63b6592379ee491c"

def canon(o):
    return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False)

def digest(p):
    return sha256((P/p).read_bytes()).hexdigest()

def linhas(p,lista):
    (P/p).write_text("".join(canon(x)+"\n" for x in lista),encoding="utf8")

def usar():
    rows=json.loads((P/"contratos-fontes.json").read_text("utf-8-sig"))
    hits={}
    for lote,log in [("a","lote-a.log"),("b","lote-b-final.log")]:
        r=json.loads((P/f"recibo-{lote}.json").read_text("utf-8-sig"))
        assert r["revisao"]==REV
        for op,k in r["casos"].items():
            assert op not in hits and k["passou"] is True
            entry={"schema":"godot.windows.operation-proof/1","operacao":op,"upstream":REV,"executavel_sha256":EXE,
                   "fixture":"sintetica","verificacoes":k["verificacoes"],"status":"passou","lote":lote,
                   "script_sha256":digest(f"prova_{lote}.gd"),"log_sha256":digest(log),
                   "recibo_lote_sha256":digest(f"recibo-{lote}.json")}
            hits[op]=entry
    events=[];recs=[];ids={o["id"] for o in rows}
    assert len(rows)==len(ids)==82
    for r in rows:
        name=r["id"]; fonte=r["fonte"]; formula=r["formula"]
        evidence={"nivel":r["estado"],"fixture":"nenhuma","status":"nao-executado","verificacoes":0,"recibo_sha256":None}
        if r["estado"]=="teste-funcional":
            p=hits[name]
            h=sha256(canon(p).encode()).hexdigest()
            recs.append({"sha256":h,"recibo":p})
            evidence.update(fixture="sintetica",status="passou",verificacoes=p["verificacoes"],recibo_sha256=h)
        else:
            assert name not in hits
        assert len(fonte["blob_sha"])==40 and fonte["url"].startswith("https://github.com/godotengine/godot/blob/"+REV+"/")
        assert set(r["dependencias"]+r["interacoes"])<=ids
        o={"schema":"motriz.operacao.v1","programa":"Godot","versao":"4.8-stable","operacao":name,
           "origem":{"tipo":"fonte-oficial","url":fonte["url"],"revisao":REV,"licenca":"MIT"},
           "contrato":{"entrada":r["entrada"],"saida":r["saida"]},
           "dependencias":r["dependencias"],"interacoes":r["interacoes"],
           "regras":[{"id":name+".guarda","enunciado":r["guarda"]}],
           "formulas":[dict(formula,id=name+".formula")] if formula else [],
           "receitas":[{"id":name+".receita","passos":r["receita"]}],
           "evidencia":evidence}
        events.append(o)
    assert set(hits)-{r["recibo"]["operacao"] for r in recs}=={"runtime.source-revision"}
    linhas("eventos-godot-operacoes.jsonl",events)
    linhas("recibos-operacoes.jsonl",recs)
    out={"operacoes":len(events),"api_headless_funcional":len(recs),"editor_sem_execucao":len(events)-len(recs),
         "regras":sum(len(x["regras"]) for x in events),"receitas":sum(len(x["receitas"]) for x in events),
         "formulas":sum(len(x["formulas"]) for x in events),"verificacoes_windows_inclui_runtime":len(hits),
         "upstream":REV,"executavel_sha256":EXE,"eventos_sha256":digest("eventos-godot-operacoes.jsonl"),
         "recibos_sha256":digest("recibos-operacoes.jsonl"),"treino_realizado":False}
    (P/"resumo.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=="__main__": usar()

