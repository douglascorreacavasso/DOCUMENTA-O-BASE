"""Bancada PERSUAS: comparacao tecnica local, somente leitura."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re

LIMIT = 2 * 1024 * 1024
LIMITACOES = ["HTML/CSS/JS nao sao executados; estilos calculados, foco, leitor de tela e layout nao foram medidos.",
             "URLs externas e caminhos fora da pasta nao sao abertos.",
             "Texto compara somente contagens e ordem estrutural; nao determina equivalencia de sentido.",
             "Contagens nao sao indice de persuasao, qualidade editorial global ou conformidade WCAG."]

class Scanner(HTMLParser):
    H = frozenset(f"h{i}" for i in range(1,7))
    SEM = frozenset(("main","nav","header","footer","article","section","aside","table","form"))
    SKIP = frozenset(("script","style","template","noscript"))
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.metrics = Counter()
        self.achados = []
        self.hidden = []
        self.headings = []
        self.refs = []
        self.ids = Counter()
        self.idrefs = []
        self.langs = []
        self.title = []
        self.in_title = False
        self.in_head = False
        self.has_base = False

    def aviso(self, codigo, tag=None):
        self.achados.append({"codigo": codigo, "linha": self.getpos()[0], "tag": tag})

    def handle_starttag(self, tag, attrs):
        if self.hidden:
            if tag in self.SKIP:
                self.hidden.append(tag)
            return
        if tag in self.SKIP:
            self.hidden.append(tag)
            return
        at = dict(attrs)
        if tag == "head":
            self.in_head = True
        if tag == "title":
            self.in_title = True
            self.title.append("")
        if tag == "base":
            self.has_base = True
        if tag == "html":
            self.langs.append((at.get("lang") or "").strip())
        if tag in self.SEM:
            self.metrics[tag] += 1
        if tag in self.H:
            self.headings.append(int(tag[1]))
        if at.get("id"):
            self.ids[at["id"]] += 1
            if self.ids[at["id"]] > 1:
                self.aviso("id_duplicado", tag)
        for key in ("aria-labelledby","aria-describedby","aria-controls"):
            self.idrefs.extend((ref, self.getpos()[0], tag) for ref in (at.get(key) or "").split())
        if tag == "img":
            self.metrics["imagens"] += 1
            if "alt" not in at or at["alt"] is None:
                self.aviso("imagem_sem_alt", tag)
            elif at["alt"] == "":
                self.metrics["imagens_alt_vazio"] += 1
            for a in ("width","height"):
                v=at.get(a)
                if v is not None and not re.fullmatch(r"[1-9][0-9]*",v.strip()):
                    self.aviso("dimensao_atributo_" + a + "_nao_positiva_ou_nao_inteira",tag)
        if tag in ("a","link","img","source","video","audio"):
            atributo = "href" if tag in ("a","link") else "src"
            if atributo in at and at[atributo] and at[atributo].strip():
                self.refs.append((at[atributo].strip(),self.getpos()[0],tag))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag,attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if self.hidden:
            if tag == self.hidden[-1]:
                self.hidden.pop()
            return
        if tag == "head":
            self.in_head = False
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.hidden:
            return
        if self.in_title:
            self.title[-1] += data
        elif not self.in_head:
            self.metrics["palavras"] += len(data.split())

def _finding(codigo, linha=None, tag=None):
    return {"codigo":codigo,"linha":linha,"tag":tag}

def _refs(parser, pasta):
    achados = []
    for ref, linha, tag in parser.refs:
        if parser.has_base:
            parser.metrics["refs_nao_verificadas_base_html"] += 1
            continue
        try:
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                parser.metrics["refs_externas_nao_abertas"] += 1
                continue
            if not url.path and url.fragment:
                parser.metrics["refs_ancora"] += 1
                if unquote(url.fragment) not in parser.ids:
                    achados.append(_finding("ancora_sem_id_ou_alvo_dinamico",linha,tag))
                continue
            if not url.path:
                continue
            local = unquote(url.path)
            parts = Path(local)
            if local.startswith(("/", "\\")) or parts.drive or "\\" in local or ".." in parts.parts:
                parser.metrics["refs_fora_da_pasta_nao_abertas"] += 1
                continue
            # Do not follow symlinks/junctions; classify only same-directory simple filenames.
            if len(parts.parts) != 1:
                parser.metrics["refs_subpastas_nao_verificadas"] += 1
                continue
            alvo = pasta / parts
            if alvo.is_symlink() or (hasattr(alvo,"is_junction") and alvo.is_junction()):
                parser.metrics["refs_fora_da_pasta_nao_abertas"] += 1
                continue
            parser.metrics["refs_locais_verificadas"] += 1
            if not alvo.exists():
                achados.append(_finding("referencia_local_ausente",linha,tag))
        except (OSError, ValueError, RuntimeError):
            parser.metrics["refs_invalidas_ou_inacessiveis"] += 1
    return achados

def auditar_documento(caminho):
    p=Path(caminho)
    ext=p.suffix.lower()
    if ext not in (".txt",".md",".html",".htm"):
        raise ValueError("Formato nao suportado: use .txt, .md, .html ou .htm (UTF-8).")
    if not p.is_file():
        raise ValueError("Selecione um arquivo local.")
    with p.open("rb") as stream:
        bruto=stream.read(LIMIT+1)
    if len(bruto)>LIMIT:
        raise ValueError("Documento excede o limite de 2 MiB.")
    try:
        texto=bruto.decode("utf-8-sig",errors="strict")
    except UnicodeDecodeError:
        raise ValueError("Documento precisa estar codificado em UTF-8.") from None
    if "\x00" in texto:
        raise ValueError("Entrada contem bytes nulos.")
    metricas={"bytes":len(bruto),"linhas":len(texto.splitlines())}
    achados=[]
    ordem=[]
    if ext in (".html",".htm"):
        scanner=Scanner()
        try:
            scanner.feed(texto)
            scanner.close()
        except (AssertionError, RecursionError, ValueError):
            raise ValueError("HTML malformado ou complexo demais para a analise estatica.") from None
        if not any(scanner.langs):
            achados.append(_finding("html_sem_lang_no_markup"))
        if not any(s.strip() for s in scanner.title):
            achados.append(_finding("html_sem_title_no_markup"))
        elif len(scanner.title)>1:
            achados.append(_finding("html_multiplos_title_no_markup"))
        if scanner.metrics["main"]>1:
            achados.append(_finding("multiplos_main_revisar_visibilidade"))
        achados += scanner.achados
        achados.extend(_finding("aria_referencia_sem_id_ou_alvo_dinamico",linha,tag)
                       for ref,linha,tag in scanner.idrefs if ref not in scanner.ids)
        achados += _refs(scanner,p.parent)
        ordem=scanner.headings
        metricas.update(scanner.metrics)
        for chave in ("palavras","imagens","imagens_alt_vazio","main"):
            metricas.setdefault(chave,0)
        tipo="html_estatico"
    else:
        metricas["palavras"]=len(texto.split())
        tipo="texto_bruto"
    if not texto.strip():
        achados.append(_finding("documento_vazio"))
    return {"tipo":tipo,"metricas":metricas,"niveis_titulos":ordem,"achados":achados}

def comparar_documentos(a,b):
    a,b=auditar_documento(a),auditar_documento(b)
    mesmo_tipo=(a["tipo"]==b["tipo"])
    chaves=a["metricas"].keys() | b["metricas"].keys() if mesmo_tipo else {"bytes","linhas"}
    return {"modo":"comparacao_tecnica_estatica_v1","a":a,"b":b,
            "diferencas":{"metricas_b_menos_a":{k:b["metricas"].get(k,0)-a["metricas"].get(k,0) for k in sorted(chaves)},
                          "ordem_titulos_igual":a["niveis_titulos"]==b["niveis_titulos"] if a["tipo"]==b["tipo"]=="html_estatico" else None},
            "avisos":LIMITACOES.copy() + ([] if mesmo_tipo else ["Tipos diferentes; apenas bytes e linhas comparados."])}

def contraste_cores(frente, fundo):
    """Razao luminancia para duas cores sRGB opacas declaradas, nao analise de CSS."""
    def luminancia(cor):
        if not isinstance(cor,str) or not re.fullmatch(r"#[0-9a-fA-F]{6}",cor):
            raise ValueError("Use duas cores opacas #RRGGBB.")
        rgb=[int(cor[i:i+2],16)/255 for i in (1,3,5)]
        lin=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb]
        return sum(c*v for c,v in zip((.2126,.7152,.0722),lin))
    a,b=sorted((luminancia(frente),luminancia(fundo)))
    return {"razao":(b+.05)/(a+.05),"modo":"cores_srgb_opacas_declaradas",
            "limite":"Nao mede cor renderizada, gradientes, transparencia nem tamanho/fontes."}

