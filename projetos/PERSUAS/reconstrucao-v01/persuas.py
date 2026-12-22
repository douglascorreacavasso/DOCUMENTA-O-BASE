"""PERSUAS V0.1 — laboratório local de qualidade editorial, sem publicação."""
import argparse
from collections import defaultdict
from contextlib import closing
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
import json
import math
from pathlib import Path
import re
import sqlite3

ROOT = Path(__file__).resolve().parent
MODO = "qualidade_editorial/1"
REGRAS = {"referencias_validas", "controles_rotulados", "cabecalhos_consistentes",
          "consistencia_visual", "leitura_tecnica"}
FONTES = {"sintetico", "auditoria_tecnica_autorizada"}
CAMPOS = {"schema", "lote", "fonte", "particao", "medidas"}
M_MED = {"metrica", "variante", "verificados", "conformes"}
ID = re.compile(r"[a-z0-9][a-z0-9_-]{2,47}", re.ASCII)


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False)


def abrir_json(path):
    p = Path(path)
    if not p.is_file() or p.stat().st_size > 400_000:
        raise ValueError("Selecione um JSON local de até 400 kB.")
    return json.loads(p.read_text(encoding="utf-8-sig"))


def validar(obj):
    if not isinstance(obj, dict) or set(obj) != CAMPOS or obj["schema"] != MODO:
        raise ValueError("Somente experiências agregadas do schema qualidade_editorial/1.")
    if not isinstance(obj["lote"], str) or not ID.fullmatch(obj["lote"]):
        raise ValueError("Use um identificador técnico opaco, sem nome de pessoa.")
    if not isinstance(obj["fonte"],str) or not isinstance(obj["particao"],str) or obj["fonte"] not in FONTES or obj["particao"] not in {"treino", "reserva"}:
        raise ValueError("Origem/partição inválida.")
    rows = obj["medidas"]
    if not isinstance(rows,list) or not 1 <= len(rows) <= 10:
        raise ValueError("Forneça de 1 a 10 medidas agregadas.")
    vistos = set()
    for r in rows:
        if not isinstance(r,dict) or set(r) != M_MED or not isinstance(r["metrica"],str) or r["metrica"] not in REGRAS or r["variante"] not in ("A","B"):
            raise ValueError("Métrica ou variante fora do contrato técnico.")
        n,k = r["verificados"],r["conformes"]
        if type(n) is not int or type(k) is not int or not 1 <= n <= 100_000 or not 0 <= k <= n:
            raise ValueError("Contagens inválidas.")
        chave = (r["metrica"],r["variante"])
        if chave in vistos:
            raise ValueError("Medida duplicada no lote.")
        vistos.add(chave)
    return obj


def wilson(k,n):
    if not n: return None
    z = 1.959963984540054
    p = k/n
    d = 1+z*z/n
    meio = (p+z*z/(2*n))/d
    dist = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0.,meio-dist),min(1.,meio+dist)


def ab(a,b):
    ka,na = a; kb,nb = b
    out = {"A":{"conformes":ka,"verificados":na},"B":{"conformes":kb,"verificados":nb},
           "escopo":"Descritivo. IC aproxima independência entre itens/variantes; não presume causalidade."}
    if not na or not nb:
        return {**out,"estado":"abster_sem_duas_variantes"}
    pa,pb = ka/na,kb/nb
    al,ah = wilson(ka,na); bl,bh = wilson(kb,nb)
    delta = pb-pa
    return {**out,"estado":"descritivo","diferenca_B_menos_A":delta,
            "ic95_independente":[max(-1.,delta-math.hypot(pb-bl,ah-pa)),
                                 min(1.,delta+math.hypot(bh-pb,pa-al))]}


class Store:
    def __init__(self, path):
        self.p = Path(path); self.p.parent.mkdir(parents=True,exist_ok=True)
        with closing(self.db()) as db, db:
            db.executescript("""CREATE TABLE IF NOT EXISTS lote(
            id TEXT PRIMARY KEY, digest TEXT NOT NULL, payload TEXT NOT NULL, ativo INTEGER NOT NULL DEFAULT 1);
            CREATE TABLE IF NOT EXISTS revisao(lote TEXT PRIMARY KEY, status TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS evento(
            seq INTEGER PRIMARY KEY, quando TEXT NOT NULL, acao TEXT NOT NULL, lote TEXT NOT NULL);
            """)

    def db(self):
        return sqlite3.connect(self.p,timeout=5)

    @staticmethod
    def log(db,acao,lote):
        db.execute("INSERT INTO evento(quando,acao,lote) VALUES(?,?,?)",
                   (datetime.now(timezone.utc).isoformat(),acao,lote))

    def importar(self,obj):
        validar(obj); payload=canonical(obj); h=sha256(payload.encode()).hexdigest()
        with closing(self.db()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            anterior=db.execute("SELECT digest,ativo FROM lote WHERE id=?",(obj["lote"],)).fetchone()
            if anterior:
                if anterior[0]!=h: raise ValueError("ID existente com conteúdo diferente.")
                return "ja_registrado" if anterior[1] else "arquivado_use_restaurar"
            db.execute("INSERT INTO lote(id,digest,payload) VALUES(?,?,?)",(obj["lote"],h,payload))
            self.log(db,"importar",obj["lote"])
        return "importado"

    def alternar(self,lote,ativo):
        if not isinstance(lote,str) or not ID.fullmatch(lote): raise ValueError("Lote inválido.")
        with closing(self.db()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            n=db.execute("UPDATE lote SET ativo=? WHERE id=? AND ativo<>?",(int(ativo),lote,int(ativo))).rowcount
            if not n: raise ValueError("Lote ausente ou já no estado indicado.")
            self.log(db,"restaurar" if ativo else "arquivar",lote)

    def revisar(self,lote,confirmar):
        if not isinstance(lote,str) or not ID.fullmatch(lote) or type(confirmar) is not bool:
            raise ValueError("Revisão técnica inválida.")
        status="confirmado" if confirmar else "requer_revisao"
        with closing(self.db()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            if db.execute("SELECT ativo FROM lote WHERE id=?",(lote,)).fetchone()!=(1,):
                raise ValueError("Revise apenas lote ativo.")
            atual=db.execute("SELECT status FROM revisao WHERE lote=?",(lote,)).fetchone()
            if atual==(status,): return "revisao_ja_registrada"
            db.execute("INSERT INTO revisao(lote,status) VALUES(?,?) ON CONFLICT(lote) DO UPDATE SET status=excluded.status",(lote,status))
            self.log(db,"revisao_"+status,lote)
        return "revisao_"+status

    def revisoes(self):
        with closing(self.db()) as db:
            return dict(db.execute("SELECT lote,status FROM revisao ORDER BY lote"))

    def rows(self,ativo=True):
        with closing(self.db()) as db:
            sql="SELECT payload FROM lote"+(" WHERE ativo=1" if ativo else "")+" ORDER BY id"
            return [json.loads(row[0]) for row in db.execute(sql)]

    def graph(self):
        rows=self.rows(); edges=[]
        for lot in rows:
            for r in lot["medidas"]:
                edges.append({"origem":lot["lote"],"destino":r["metrica"]+":"+r["variante"],
                              "relacao":"mediu", "n":r["verificados"]})
        return {"lotes":len(rows),"revisoes_tecnicas":self.revisoes(),"nos_metrica":len({e["destino"] for e in edges}),"arestas":edges}

    def resumo_ab(self,m):
        if m not in REGRAS: raise ValueError("Métrica técnica desconhecida.")
        d={"A":[0,0],"B":[0,0]}
        # Só lotes que têm A e B para a mesma verificação; sem comparar populações distintas deliberadamente.
        lotes=0
        for lot in self.rows():
            p=[r for r in lot["medidas"] if r["metrica"]==m]
            if len(p)!=2: continue
            lotes+=1
            for row in p:
                v=d[row["variante"]]; v[0]+=row["conformes"];v[1]+=row["verificados"]
        return {**ab(d["A"],d["B"]),"lotes_pareados":lotes,
                "aviso_agregacao":"IC descritivo ilustrativo; use análise por lote com dependência ou heterogeneidade."}

    def calibrar(self,min_lotes=3):
        # Baseline global Beta(1,1); candidato aprende taxa específica por métrica técnica.
        groups=defaultdict(lambda:[0,0,set()])
        rows=self.rows(); notas=self.revisoes()
        rows=[lot for lot in rows if notas.get(lot["lote"])!="requer_revisao"
              and (lot["fonte"]=="sintetico" or notas.get(lot["lote"])=="confirmado")]
        for lot in rows:
            if lot["particao"]!="treino": continue
            for r in lot["medidas"]:
                d=groups[r["metrica"]]
                d[0]+=r["conformes"];d[1]+=r["verificados"];d[2].add(lot["lote"])
        gk=sum(d[0] for d in groups.values());gn=sum(d[1] for d in groups.values())
        base=(gk+1)/(gn+2)
        fitted={m:(d[0]+1)/(d[1]+2) for m,d in groups.items() if len(d[2])>=min_lotes and d[1]>=30}
        totals=[0.,0.,0,0]
        reservas={lot["lote"] for lot in rows if lot["particao"]=="reserva"}
        for lot in rows:
            if lot["particao"]!="reserva": continue
            for r in lot["medidas"]:
                k,n=r["conformes"],r["verificados"]
                p=fitted.get(r["metrica"],base)
                for j,v in enumerate((base,p)):
                    totals[j]+=k*(1-v)**2+(n-k)*v*v
                totals[2]+=n
                totals[3]+=n if r["metrica"] not in fitted else 0
        return {"metodo":"calibração Beta-binomial descritiva, não neural; não altera verificação",
                "escore_global":base if gn else None,"probabilidades_experimentais":fitted,
                "abstencoes":[m for m in sorted(REGRAS) if m not in fitted],
                "reserva_lotes":len(reservas),"reserva_itens":totals[2],"reserva_sem_suporte":totals[3],
                "brier_global":totals[0]/totals[2] if totals[2] and gn else None,
                "brier_candidato":totals[1]/totals[2] if totals[2] and gn else None,
                "ativacao":"nenhuma"}

    def eventos(self):
        with closing(self.db()) as db:
            return [dict(zip(("seq","quando","acao","lote"),r)) for r in db.execute("SELECT * FROM evento ORDER BY seq")]

    def exportar(self,dest):
        data={"schema":"persuas-auditoria/1","lotes_ativos":self.rows(),"grafo":self.graph(),"eventos":self.eventos()}
        with Path(dest).open("x",encoding="utf8") as f: json.dump(data,f,indent=2,ensure_ascii=False)

    def backup(self,dest):
        dst=Path(dest)
        # Exclusivo: não sobrescreve cópia anterior.
        with dst.open("xb"): pass
        with closing(self.db()) as a, closing(sqlite3.connect(dst)) as b:
            a.backup(b)


class Checklist(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.ids=set();self.dups=0;self.links=[];self.imagens=0
        self.alt=0;self.title=False;self.lang=False;self.headings=[];self.tags=0
    def handle_starttag(self,tag,attrs):
        d=dict(attrs);self.tags+=1
        if d.get("id"):
            self.dups+=int(d["id"] in self.ids)
            self.ids.add(d["id"])
        if tag=="a" and isinstance(d.get("href"),str) and d["href"].startswith("#"):
            self.links.append(d["href"][1:])
        if tag=="img":
            self.imagens+=1; self.alt+=int("alt" in d)
        if tag=="title": self.title=True
        if tag=="html": self.lang=bool(d.get("lang"))
        if tag in ("h1","h2","h3","h4","h5","h6"): self.headings.append(int(tag[1]))


def verificar_html(path):
    p=Path(path)
    if not p.is_file() or p.suffix.lower() not in (".html",".htm") or p.stat().st_size>1_000_000:
        raise ValueError("Selecione HTML local de até 1 MB.")
    q=Checklist(); q.feed(p.read_text(encoding="utf-8-sig"))
    return {"titulo_presente":q.title,"idioma_declarado":q.lang,"ids_repetidos":q.dups,
            "links_internos_quebrados":sum(i not in q.ids for i in q.links),
            "imagens_sem_atributo_alt":q.imagens-q.alt,
            "saltos_de_cabecalho":sum(b>a+1 for a,b in zip(q.headings,q.headings[1:])),
            "revisao_humana":"Obrigatória: teste estático parcial, não prova acessibilidade nem qualidade do texto.",
            "rede_executada":False}



def verificar_texto(path):
    p=Path(path)
    if not p.is_file() or p.suffix.lower() not in (".txt",".md") or p.stat().st_size>400_000:
        raise ValueError("Selecione um texto local UTF-8 de até 400 kB.")
    s=p.read_text(encoding="utf-8-sig"); linhas=s.splitlines()
    paras=[x for x in re.split(r"\n\s*\n",s) if x.strip()]
    return {"linhas":len(linhas),"palavras_aproximadas":len(re.findall(r"\b\w+\b",s)),
            "paragrafos":len(paras),"linhas_acima_de_120_colunas":sum(len(x)>120 for x in linhas),
            "caracteres_de_substituicao":s.count("\ufffd"),
            "revisao_humana":"Contagens de estrutura, não julgam argumento, estilo ou pessoas.",
            "texto_salvo":False}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db",type=Path,default=ROOT/"dados-locais"/"persuas.sqlite")
    parser.add_argument("--importar",type=Path)
    parser.add_argument("--checklist",type=Path)
    parser.add_argument("--texto",type=Path)
    parser.add_argument("--relatorio",type=Path)
    args=parser.parse_args()
    if args.texto:
        print(canonical(verificar_texto(args.texto)));return
    if args.checklist:
        print(canonical(verificar_html(args.checklist)));return
    s=Store(args.db)
    if args.importar:
        print(s.importar(abrir_json(args.importar)));return
    if args.relatorio:
        s.exportar(args.relatorio);print("exportado");return
    from desktop import run
    run(s)


if __name__=="__main__":
    main()

