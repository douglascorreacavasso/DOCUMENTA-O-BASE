"""Create a self-contained local dashboard from the audit report (no network)."""
import argparse
from collections import Counter
from html import escape
import json
from pathlib import Path
import re

LABELS = {
    "head_observed": "Commit localizado",
    "not_found_or_restricted": "Ausente ou acesso restrito",
    "empty_or_conflict": "Vazio ou conflito",
    "empty": "Sem commits retornados",
    "http_error": "Erro de acesso",
    "unverified": "Não verificado",
    "not_checked": "Não consultado",
}

def e(value):
    return escape(str(value), quote=True)

def render(report):
    projects = report["projects"]
    counts = Counter(p["status"] for p in projects)
    broken = report["missing_document_links"]
    rows = []
    tasks = sum(bool(p.get("task")) for p in projects)
    for p in sorted(projects, key=lambda x: x["number"]):
        name, status = p["repository"], p["status"]
        repo_ok = re.fullmatch(r"douglascorreacavasso/[A-Za-z0-9_.-]+", name)
        sha = p.get("sha", "")
        url = f"https://github.com/{name}"
        repo = f'<a href="{e(url)}">{e(name.split("/")[-1])}</a>' if repo_ok else e(name)
        commit = (f'<a href="{e(url)}/commit/{e(sha)}">{e(sha[:12])}</a>'
                  if repo_ok and re.fullmatch("[a-f0-9]{40}", sha) else "—")
        rows.append(f'<tr data-status="{e(status)}"><td>{int(p["number"]):02}</td><td>{repo}</td>'
                    f'<td>{e(LABELS.get(status,status))}</td><td>{commit}</td>'
                    f'<td>{e(p.get("committed_at","—"))}</td>'
                    f'<td class="task">{e(p.get("task","—"))}</td>'
                    f'<td class="task">{e(p.get("continuity","—"))}</td></tr>')
    options = "".join(f'<option value="{e(k)}">{e(LABELS.get(k,k))} ({v})</option>' for k,v in sorted(counts.items()))
    problems = "".join(f'<li>#{int(x["number"])} — {e(x["path"])}</li>' for x in broken) or "<li>Nenhum link local quebrado.</li>"
    return """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Auditoria do portfólio</title>
<style>
:root{color-scheme:dark;font:16px system-ui;background:#07131d;color:#e4f3fa}body{max-width:1150px;margin:auto;padding:24px}a{color:#7be6ff}h1{font-size:clamp(1.6rem,4vw,2.7rem)}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:12px}.card{background:#102b3a;border:1px solid #275567;border-radius:12px;padding:18px}.card strong{display:block;font-size:2rem;color:#8cf1db}.filters{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0}input,select{font:inherit;background:#122e3d;color:#fff;border:1px solid #50899d;border-radius:8px;padding:10px;max-width:100%}table{border-collapse:collapse;width:100%;text-align:left}td,th{padding:12px;border-bottom:1px solid #345365}th{background:#102b3a}.table{overflow:auto}p{line-height:1.6}small{color:#b6d3df}tr[hidden]{display:none}.task{min-width:220px;font-size:.88rem;line-height:1.5}button{font:inherit;border:1px solid #50899d;background:#122e3d;color:#fff;border-radius:8px;padding:10px;cursor:pointer}
</style><main><h1>Portfólio • Auditoria de continuidade</h1>
<p>Instantâneo de leitura, não teste funcional. Um commit localizado não comprova aprovação ou funcionamento. Dados locais, sem carregamento externo.</p>""" + f"""
<small>Coleta UTC: {e(report["generated_at_utc"])}</small>
<div class="cards">
<div class="card"><strong>{len(projects)}</strong>Projetos</div>
<div class="card"><strong>{counts["head_observed"]}</strong>Commits localizados</div>
<div class="card"><strong>{len(projects)-counts["head_observed"]}</strong>Sem confirmação</div>
<div class="card"><strong>{len(broken)}</strong>Links quebrados</div>
<div class="card"><strong>{tasks}</strong>Tarefas registradas</div>
</div>
<div class="filters"><label>Buscar <input id="query" type="search" placeholder="Nome ou número"></label>
<label>Estado <select id="status"><option value="">Todos</option>{options}</select></label>
<button id="download">Exportar linhas visíveis (CSV)</button><button id="clear">Limpar filtros</button></div>
<p id="result" aria-live="polite">{len(projects)} projetos exibidos</p>
<div class="table"><table><thead><tr><th>Nº</th><th>Projeto</th><th>Estado</th><th>Commit</th><th>Data UTC</th><th>Próxima bateria</th><th>Registro de continuidade</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<h2>Referências locais</h2><ul>{problems}</ul></main>
""" + r"""<script>
const q=document.getElementById('query'),s=document.getElementById('status'),rs=[...document.querySelectorAll('tbody tr')];
function filter(){let n=0;for(const row of rs){const show=(!s.value||row.dataset.status===s.value)&&row.textContent.toLowerCase().includes(q.value.trim().toLowerCase());row.hidden=!show;n+=Number(show)}document.getElementById('result').textContent=n+' projetos exibidos'}
q.addEventListener('input',filter);s.addEventListener('change',filter);
document.getElementById('clear').addEventListener('click',()=>{q.value='';s.value='';filter();});
document.getElementById('download').addEventListener('click',()=>{
  const safe=value=>{let v=value.trim();if(/^[=+@-]/.test(v))v="'"+v;return '"'+v.replace(/"/g,'""')+'"';};
  const lines=[...document.querySelectorAll('thead tr'),...rs.filter(r=>!r.hidden)].map(r=>[...r.cells].map(c=>safe(c.textContent)).join(';'));
  const url=URL.createObjectURL(new Blob(['\ufeff'+lines.join('\r\n')],{type:'text/csv;charset=utf-8'}));
  const a=document.createElement('a');a.href=url;a.download='portfolio-filtrado.csv';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
</script></html>"""

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("report",type=Path)
    p.add_argument("--out",type=Path,default=Path("painel-portfolio.html"))
    a=p.parse_args()
    report=json.loads(a.report.read_text(encoding="utf-8"))
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(render(report),encoding="utf-8")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
