"""Compare pinned documentation snapshots with the existing portfolio audit.
No network calls, no source modifications and no claim of functional quality.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import quote
from auditoria_portfolio import ROOT, OWNER, read_rows

SHA = re.compile(r"^[0-9a-f]{40}$")
BASELINE = re.compile(r"^\[HEAD fixado\]\(https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/commit/([a-f0-9]{40})\)", re.M)
PRIVATE_MARKER = "**Estado:** privado; detalhes omitidos."
PUBLIC_MARKER = "**Estado:** HEAD público observado."
FOLDER = Path("atualizacoes/2026-12-15/revisao-integral")
LABELS = {"aligned": "Mesmo commit", "changed": "HEAD diferente: revisar",
          "unobserved": "HEAD remoto não confirmado", "no_baseline": "Sem referência documental",
          "private_omitted": "Privado: omitido", "invalid_baseline": "Referência inconsistente"}

def baseline(root, n, repo, folder=FOLDER):
    # Accept only files inside the selected folder; do not read private content.
    directory = (root / folder).resolve()
    if not directory.is_relative_to(root.resolve()):
        raise ValueError("Pasta documental fora da raiz")
    files = list(directory.glob(f"{n:02} - *.md"))
    if not files:
        return {"status": "no_baseline"}
    if len(files) != 1 or files[0].is_symlink() or not files[0].is_file():
        return {"status": "invalid_baseline"}
    path = files[0]
    text = path.read_text(encoding="utf-8")
    if PRIVATE_MARKER in text:
        return {"status": "private_omitted"}
    links = BASELINE.findall(text)
    if PUBLIC_MARKER not in text:
        return {"status": "no_baseline"}
    if len(links) != 1 or links[0][:2] != (OWNER, repo):
        return {"status": "invalid_baseline"}
    return {"status": "baseline", "sha": links[0][2], "path": path.relative_to(root.resolve()).as_posix()}

def compare(root, audit, folder=FOLDER):
    rows = read_rows(root / "INDICE-ATUALIZADO.md")
    remote = {}
    for item in audit["projects"]:
        n = item["number"]
        if type(n) is not int or n in remote:
            raise ValueError("Número inválido ou duplicado na auditoria")
        remote[n] = item
    if set(rows) != set(remote):
        raise ValueError("Auditoria e índice têm conjuntos diferentes")
    projects = []
    for n, row in sorted(rows.items()):
        repo = row["repo"]
        observed = remote[n]
        if observed["repository"] != OWNER+"/"+repo:
            raise ValueError("Identidade divergente na auditoria")
        base = baseline(root, n, repo, folder)
        result = {"number": n, "repository": OWNER+"/"+repo, "status": base["status"]}
        if base["status"] == "baseline":
            result.update(documented_sha=base["sha"], document=base["path"])
            current = observed.get("sha")
            if observed.get("status") != "head_observed" or not isinstance(current, str) or not SHA.fullmatch(current):
                result["status"] = "unobserved"
            else:
                result["observed_sha"] = current
                result["status"] = "aligned" if current == base["sha"] else "changed"
        projects.append(result)
    counts = Counter(x["status"] for x in projects)
    return {"schema": 1, "audit_generated_at_utc": audit.get("generated_at_utc"),
            "project_count": len(projects), "counts": {k: counts[k] for k in LABELS},
            "projects": projects,
            "note": "SHA diferente exige triagem, não prova que funcionalidade mudou. Não calcula ancestralidade nem homologação."}

def render_md(report):
    lines = ["# Atualidade documental — comparação de snapshots", "",
             report["note"], "", "| Estado | Quantidade |", "|---|---:|"]
    lines += [f"| {LABELS[k]} | {v} |" for k,v in report["counts"].items()]
    lines += ["", "| Nº | Projeto | Estado | Documentado | Observado |", "|---:|---|---|---|---|"]
    for item in report["projects"]:
        repo = item["repository"]
        url = "https://github.com/"+repo
        def sha_link(key):
            sha = item.get(key)
            return f"[{sha[:10]}]({url}/commit/{sha})" if sha else "—"
        lines.append(f"| {item['number']} | [{repo.split('/')[-1]}]({url}) | {LABELS[item['status']]} | {sha_link('documented_sha')} | {sha_link('observed_sha')} |")
    return "\n".join(lines)+"\n"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("audit", type=Path)
    p.add_argument("--out", type=Path, default=Path("atualidade-documental.json"))
    p.add_argument("--markdown", type=Path, default=Path("atualidade-documental.md"))
    a = p.parse_args()
    report = compare(ROOT, json.loads(a.audit.read_text(encoding="utf-8")))
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    a.markdown.write_text(render_md(report), encoding="utf-8")
    print(json.dumps(report["counts"], ensure_ascii=False))
    return int(bool(report["counts"]["invalid_baseline"]))

if __name__ == "__main__":
    raise SystemExit(main())
