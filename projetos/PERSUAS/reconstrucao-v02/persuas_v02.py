"""PERSUAS V0.2: planejamento, consistência e auditoria de qualidade técnica local."""
import argparse
from contextlib import closing
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import sqlite3
import tempfile

from persuas import Store, ROOT, ID, REGRAS, abrir_json, canonical

PLANO="persuas-plano-tecnico/2"
TABELA="persuas-consistencia-agregada/2"
VERSAO=2
UNIDADES={"documentos","checagens","itens"}
PLANOS=set("schema plano objetivo metrica desenho unidade alvo_por_braco delta_min_pp analise placebo".split())
ROW=set("lote metrica variante unidade verificados conformes".split())
FERRAMENTAS={"CIS","MRC","HIP","MOTRIZ","MNEMOS"}
DDL="""CREATE TABLE IF NOT EXISTS plano_v2(
 plano TEXT NOT NULL, versao INTEGER NOT NULL, criado TEXT NOT NULL, digest TEXT NOT NULL,
 payload TEXT NOT NULL, PRIMARY KEY(plano,versao));
 CREATE TABLE IF NOT EXISTS selo_v2(plano TEXT PRIMARY KEY, versao INTEGER NOT NULL,
 criado TEXT NOT NULL, FOREIGN KEY(plano,versao) REFERENCES plano_v2(plano,versao));
 CREATE TABLE IF NOT EXISTS prova_v2(
 id TEXT PRIMARY KEY, ferramenta TEXT NOT NULL, estado TEXT NOT NULL, hash TEXT NOT NULL, criada TEXT NOT NULL);
"""


def tempo():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def id_ok(x):
    return isinstance(x,str) and bool(ID.fullmatch(x))


def validar_plano(d):
    if not isinstance(d,dict) or set(d)!=PLANOS or d["schema"]!=PLANO or not id_ok(d["plano"]):
        raise ValueError("Plano técnico inválido; use o JSON modelo.")
    if d["objetivo"] not in ("verificar_consistencia","comparar_fidelidade","avaliar_reproducibilidade","comparar_acessibilidade"):
        raise ValueError("Objetivo técnico fora do catálogo.")
    if not isinstance(d["metrica"],str) or d["metrica"] not in REGRAS:
        raise ValueError("Métrica não cadastrada.")
    if d["unidade"] not in tuple(UNIDADES) or d["desenho"] not in ("descritivo","sintetico_randomizado"):
        raise ValueError("Desenho ou unidade inválida.")
    if type(d["alvo_por_braco"]) is not int or not 5<=d["alvo_por_braco"]<=100_000:
        raise ValueError("Alvo por braço entre 5 e 100.000.")
    if type(d["delta_min_pp"]) not in (int,float) or not 0<d["delta_min_pp"]<=50:
        raise ValueError("Efeito mínimo em pontos percentuais, acima de 0 até 50.")
    if d["analise"] not in ("diferenca_descritiva","estratificada_sintetica") or type(d["placebo"]) is not bool:
        raise ValueError("Análise ou controle inválido.")
    if d["desenho"]=="descritivo" and (d["placebo"] or d["analise"]!="diferenca_descritiva"):
        raise ValueError("Análise estratificada com placebo só no cenário sintético.")
    return d


def consistencia(d):
    if not isinstance(d,dict) or set(d)!={"schema","linhas"} or d["schema"]!=TABELA or not isinstance(d["linhas"],list) or not 1<=len(d["linhas"])<=5000:
        raise ValueError("Somente tabela agregada do schema de consistência, até 5.000 linhas.")
    dados={}; conflitos=set(); units={}; achados=[]
    def falha(i,code): achados.append({"linha":i,"codigo":code})
    for i,r in enumerate(d["linhas"],1):
        if not isinstance(r,dict) or set(r)!=ROW:
            falha(i,"campos_ausentes_ou_extras");continue
        if not id_ok(r["lote"]) or not isinstance(r["metrica"],str) or r["metrica"] not in REGRAS or r["variante"] not in ("A","B"):
            falha(i,"chave_tecnica_invalida");continue
        if r["unidade"] not in tuple(UNIDADES):
            falha(i,"unidade_invalida");continue
        n,k=r["verificados"],r["conformes"]
        if n is None or k is None:
            falha(i,"contagem_faltante");continue
        if type(n) is not int or type(k) is not int or not 1<=n<=100_000 or not 0<=k<=n:
            falha(i,"contagem_incoerente");continue
        key=(r["lote"],r["metrica"],r["variante"])
        if key in dados:
            if dados[key][1]==r: falha(i,"duplicata_exata")
            else:
                conflitos.add(key)
                falha(i,"duplicata_conflitante")
        else:
            dados[key]=(i,r)
        units.setdefault(r["metrica"],set()).add(r["unidade"])
    colidentes={m for m,u in units.items() if len(u)>1}
    pares={}; validas=0
    for key,(i,r) in dados.items():
        lote,metrica,braco=key
        if metrica in colidentes:
            falha(i,"unidades_misturadas_na_metrica");continue
        if key in conflitos:
            falha(i,"original_excluida_por_conflito");continue
        validas+=1
        pares.setdefault((lote,metrica),set()).add(braco)
    n=len(d["linhas"])
    return {"estado":"revisar" if achados else "consistente_na_checagem",
            "linhas_recebidas":n,"elegiveis_sem_reescrita":validas,"nao_elegiveis":n-validas,
            "pares_A_B":sum(len(b)==2 for b in pares.values()),
            "achados":sorted(achados,key=lambda i:(i["linha"],i["codigo"])),
            "limites":"Validação estrutural; nenhuma imputação ou edição. Unidade e origem declaradas requerem confirmação."}


class StoreV02(Store):
    def __init__(self,path,_via_copia=False):
        p=Path(path)
        if p.exists() and p.stat().st_size:
            with closing(sqlite3.connect(p.resolve().as_uri()+"?mode=ro",uri=True)) as db:
                v=db.execute("PRAGMA user_version").fetchone()[0]
                tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if v!=VERSAO and not (_via_copia and v==0 and {"lote","evento"}.issubset(tables)):
                raise ValueError("Base anterior ou desconhecida: use --migrar-fonte para preservar o original.")
        super().__init__(p)
        with closing(self.db()) as db,db:
            db.executescript("BEGIN IMMEDIATE;"+DDL+"PRAGMA user_version=2;COMMIT;")

    def registrar_plano(self,d):
        validar_plano(d); p=canonical(d); h=sha256(p.encode()).hexdigest()
        with closing(self.db()) as db,db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute("SELECT versao FROM selo_v2 WHERE plano=?",(d["plano"],)).fetchone():
                raise ValueError("Plano selado; novo desenho requer outro identificador.")
            antes=db.execute("SELECT versao,digest FROM plano_v2 WHERE plano=? ORDER BY versao DESC LIMIT 1",(d["plano"],)).fetchone()
            if antes and antes[1]==h: return antes[0]
            v=(antes[0] if antes else 0)+1
            db.execute("INSERT INTO plano_v2 VALUES(?,?,?,?,?)",(d["plano"],v,tempo(),h,p))
            self.log(db,"preregistro_v02",d["plano"])
        return v

    def selar(self,id):
        if not id_ok(id): raise ValueError("Identificador técnico inválido.")
        with closing(self.db()) as db,db:
            db.execute("BEGIN IMMEDIATE")
            v=db.execute("SELECT MAX(versao) FROM plano_v2 WHERE plano=?",(id,)).fetchone()[0]
            if v is None: raise ValueError("Cadastre um plano antes de selar.")
            db.execute("INSERT OR IGNORE INTO selo_v2 VALUES(?,?,?)",(id,v,tempo()))
            if db.execute("SELECT changes()").fetchone()[0]:self.log(db,"selar_v02",id)
        return v

    def historico(self):
        with closing(self.db()) as db:
            return [{"plano":a,"versao":b,"criado_utc":c,"sha256":d,"objetivo":json.loads(e)["objetivo"],"selado":bool(f)}
                 for a,b,c,d,e,f in db.execute("SELECT p.*,s.versao IS NOT NULL FROM plano_v2 p LEFT JOIN selo_v2 s ON s.plano=p.plano AND s.versao=p.versao ORDER BY p.plano,p.versao")]

    def registrar_prova(self,id,ferramenta,estado,digest):
        if (not id_ok(id) or ferramenta not in tuple(FERRAMENTAS) or estado not in ("executada","falhou","nao_verificada")
                or not isinstance(digest,str) or len(digest)!=64 or any(c not in "0123456789abcdef" for c in digest)):
            raise ValueError("Registre somente identificador, ferramenta, estado e SHA-256 do log técnico.")
        with closing(self.db()) as db,db:
            db.execute("BEGIN IMMEDIATE")
            prev=db.execute("SELECT ferramenta,estado,hash FROM prova_v2 WHERE id=?",(id,)).fetchone()
            if prev:
                if prev!=(ferramenta,estado,digest): raise ValueError("Identificador de evidência já usado.")
                return "ja_registrada"
            db.execute("INSERT INTO prova_v2 VALUES(?,?,?,?,?)",(id,ferramenta,estado,digest,tempo()))
            self.log(db,"prova_v02",id)
        return "registrada"

    def evidencias(self):
        with closing(self.db()) as db:
            return [dict(zip(("id","ferramenta","estado","sha256","criada_utc"),row))
                    for row in db.execute("SELECT * FROM prova_v2 ORDER BY id")]


def migrar_copia(origem,destino):
    a,b=Path(origem).resolve(),Path(destino).resolve()
    if a==b or b.exists() or not a.is_file():
        raise ValueError("Selecione base existente e destino novo diferente do original.")
    b.parent.mkdir(parents=True,exist_ok=True)
    # Somente a cópia temporária é migrada. Publicação do arquivo respeita não sobrescrita.
    with tempfile.TemporaryDirectory(dir=b.parent) as d:
        temp=Path(d)/"copia.sqlite"
        with closing(sqlite3.connect(a.as_uri()+"?mode=ro",uri=True)) as src,closing(sqlite3.connect(temp)) as dst:
            if src.execute("PRAGMA user_version").fetchone()[0]!=0: raise ValueError("A origem deve ser V0.1.")
            if not {"lote","evento"}.issubset({row[0] for row in src.execute("SELECT name FROM sqlite_master WHERE type='table'")}):
                raise ValueError("A origem não é um banco PERSUAS V0.1.")
            src.backup(dst)
        novo=StoreV02(temp,_via_copia=True)
        with closing(novo.db()) as db:
            if db.execute("PRAGMA integrity_check").fetchone()!=("ok",): raise ValueError("Cópia inválida.")
        os.link(temp,b) # criação atômica e exclusiva; falha sem sobrescrever em filesystem incompatível.
    return {"estado":"migrado_em_copia","schema":VERSAO,"original_alterado":False}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path)
    p.add_argument("--migrar-fonte",type=Path)
    p.add_argument("--consistencia",type=Path)
    p.add_argument("--diagnostico",action="store_true")
    p.add_argument("--diag-output",type=Path)
    p.add_argument("--prova-instalacao",action="store_true")
    a=p.parse_args()
    if a.consistencia:
        print(canonical(consistencia(abrir_json(a.consistencia))));return
    if a.migrar_fonte:
        if a.db is None: p.error("--migrar-fonte requer destino novo via --db")
        print(canonical(migrar_copia(a.migrar_fonte,a.db)));return
    if a.diagnostico:
        import sys
        with tempfile.TemporaryDirectory() as d:
            test=StoreV02(Path(d)/"diagnostico.sqlite")
            with closing(test.db()) as db:
                r={"python":sys.version.split()[0],"sqlite":sqlite3.sqlite_version,"schema":db.execute("PRAGMA user_version").fetchone()[0],"perfil_real_usado":False}
            if a.prova_instalacao:
                from desktop_v02 import inicializar,pesquisa
                from estatistica_v02 import avaliar_experimento,avaliar_deriva
                from qualidade_v02 import comparar_documentos
                from neural_v02 import NeuralStore
                old,book,_=inicializar(test);old.update()
                novo,pesquisas=pesquisa(old,test);old.update()
                try:
                    r["abas_editoriais"],r["abas_pesquisa"]=len(book.tabs()),len(pesquisas.tabs())
                    f=ROOT/"fixtures-v02"
                    r["estatistica"]=avaliar_experimento(abrir_json(f/"estratos.json"))["estado"]
                    r["deriva"]=avaliar_deriva(abrir_json(f/"deriva.json"))["estado"]
                    r["documentos"]=comparar_documentos(f/"documento-a.html",f/"documento-b.html")["modo"]
                    ns=NeuralStore(Path(d)/"neural-v02.sqlite").status()
                    r["neural_estado_disponivel"]=isinstance(ns,dict)
                    r["neural_backend_local"]=ns.get("backend",False)
                    r["neural_modo"]=ns.get("modo")
                finally:old.destroy()
            line=canonical(r)
            if a.diag_output:
                with a.diag_output.open("x",encoding="utf8") as f:f.write(line+"\n")
            else:print(line)
            return
    import sys
    raiz=ROOT if not getattr(sys,"frozen",False) else Path(os.environ.get("LOCALAPPDATA",str(Path.home()))) / "PERSUAS-V02-Candidato"
    s=StoreV02(a.db or raiz/"dados-locais"/"persuas-v02.sqlite")
    from desktop_v02 import run
    run(s)


if __name__=="__main__":
    main()

