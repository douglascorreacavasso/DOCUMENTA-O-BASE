# -*- coding: utf-8 -*-
"""Leitura e validação do instalador.json (fonte única de versão e identidade do programa).

Uso na linha de comando (CI): python configuracao.py <instalador.json> --github-output
grava versao/nome/modo/executavel/instalador/tag em $GITHUB_OUTPUT.
--salvar <arquivo> grava a configuração completa, com padrões preenchidos.
"""
import json
import os
import re
import sys
from pathlib import Path

MODOS = ("python", "web", "pronto")
RE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,80}$")
RE_VERSAO = re.compile(r"^(0|[1-9]\d{0,3})\.(0|[1-9]\d{0,3})\.(0|[1-9]\d{0,3})$")
RE_NOME = re.compile(r"^[A-Za-z0-9À-ÿ][A-Za-z0-9À-ÿ ._-]{0,60}$")
RE_EXE = re.compile(r"^[A-Za-z0-9._-]{1,60}\.exe$", re.IGNORECASE)


class ErroConfig(ValueError):
    pass


def _exigir(cond, msg):
    if not cond:
        raise ErroConfig(msg)


def carregar(caminho):
    caminho = Path(caminho)
    _exigir(caminho.is_file(), f"instalador.json não encontrado: {caminho}")
    try:
        cfg = json.loads(caminho.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as ex:
        raise ErroConfig(f"instalador.json inválido: {ex}") from ex
    _exigir(isinstance(cfg, dict), "instalador.json precisa ser um objeto")

    for campo in ("app_id", "nome", "versao", "modo", "executavel"):
        _exigir(isinstance(cfg.get(campo), str) and cfg[campo].strip(), f"campo obrigatório ausente: {campo}")
    _exigir(RE_ID.match(cfg["app_id"]), "app_id: use só letras, números, ponto, hífen e sublinhado (3 a 81)")
    _exigir(RE_NOME.match(cfg["nome"]), "nome: sem aspas, barras ou símbolos especiais (até 61)")
    _exigir(RE_VERSAO.match(cfg["versao"]), "versao: formato X.Y.Z numérico (ex.: 1.2.3)")
    _exigir(cfg["versao"] != "0.0.0", "versao: 0.0.0 é reservada para o teste de atualização")
    _exigir(cfg["modo"] in MODOS, f"modo: use um de {MODOS}")
    _exigir(RE_EXE.match(cfg["executavel"]), "executavel: nome simples terminado em .exe")

    cfg.setdefault("pasta", re.sub(r"[^A-Za-z0-9._-]+", "-", cfg["nome"]).strip("-") or cfg["app_id"])
    _exigir(isinstance(cfg["pasta"], str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", cfg["pasta"])
            and not cfg["pasta"].endswith("."), "pasta: nome simples e seguro")
    cfg.setdefault("icone", "")
    dados = cfg.setdefault("dados_preservados", [])
    _exigir(isinstance(dados, list), "dados_preservados: lista de diretórios")
    reservados = {"_atualizador", "versao.txt", cfg["executavel"].casefold()}
    usados = set()
    for raiz in dados:
        _exigir(isinstance(raiz, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", raiz)
                and not raiz.endswith(".") and raiz.casefold() not in reservados
                and not raiz.lower().startswith("unins"), "dados_preservados: diretório simples, não reservado")
        _exigir(raiz.casefold() not in usados, "dados_preservados: diretório duplicado")
        usados.add(raiz.casefold())
    cfg["instalador"] = f"{cfg['pasta']}-Setup-Windows-x64.exe"
    cfg["tag"] = f"v{cfg['versao']}"

    if cfg["modo"] == "python":
        py = cfg.setdefault("python", {})
        _exigir(isinstance(py.get("entrada"), str) and py["entrada"].endswith((".py", ".pyw")), "python.entrada: arquivo .py de entrada")
        py.setdefault("requirements", "requirements.txt")
        py.setdefault("janela", True)
        for lista in ("dados", "coletar", "coletar_dados", "ocultos", "caminhos"):
            py.setdefault(lista, [])
            _exigir(isinstance(py[lista], list) and all(isinstance(x, str) for x in py[lista]), f"python.{lista}: lista de textos")
        for item in py["dados"]:
            _exigir(";" in item, f"python.dados: use 'origem;destino' ({item})")
    elif cfg["modo"] == "web":
        web = cfg.setdefault("web", {})
        web.setdefault("raiz", ".")
        web.setdefault("indice", "index.html")
        web.setdefault("excluir", [])
    else:
        pronto = cfg.setdefault("pronto", {})
        _exigir(isinstance(pronto.get("comando"), str) and pronto["comando"].strip(), "pronto.comando: comando PowerShell de build")
        _exigir(isinstance(pronto.get("pasta_saida"), str) and pronto["pasta_saida"].strip(), "pronto.pasta_saida: pasta com o executável")

    fumaca = cfg.setdefault("teste_fumaca", {})
    fumaca.setdefault("argumentos", "")
    fumaca.setdefault("espera_segundos", 15)
    fixtures = fumaca.setdefault("arquivos_mutaveis", [])
    _exigir(isinstance(fixtures, list), "teste_fumaca.arquivos_mutaveis: lista de arquivos")
    for fixture in fixtures:
        _exigir(isinstance(fixture, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)+", fixture)
                and all(not p.endswith(".") for p in fixture.split("/"))
                and fixture.split("/")[0].casefold() in usados,
                "teste_fumaca.arquivos_mutaveis: arquivo relativo dentro de dados_preservados")
    _exigir(len(set(x.casefold() for x in fixtures)) == len(fixtures), "teste_fumaca.arquivos_mutaveis: duplicado")
    return cfg


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    try:
        cfg = carregar(argv[0])
    except ErroConfig as ex:
        print(f"::error::{ex}")
        return 1
    if "--github-output" in argv:
        saida = os.environ.get("GITHUB_OUTPUT")
        _exigir(saida, "GITHUB_OUTPUT não definido")
        with open(saida, "a", encoding="utf-8") as f:
            for k in ("versao", "nome", "modo", "executavel", "instalador", "tag", "app_id", "pasta"):
                f.write(f"{k}={cfg[k]}\n")
    if "--salvar" in argv:
        destino = Path(argv[argv.index("--salvar") + 1])
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: cfg[k] for k in ("app_id", "nome", "versao", "modo", "executavel", "instalador", "tag")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
