import argparse,json,os,sqlite3
from pathlib import Path
from .core import Store,read_rows,schema_products,margin

def main():
    p=argparse.ArgumentParser(description='MERCÚRIO — inteligência comercial local')
    p.add_argument('--db',default=str(Path(os.environ.get('LOCALAPPDATA',Path.home()/'.local/share'))/'Mercurio'/'mercurio.sqlite'))
    p.add_argument('--demo',action='store_true'); sp=p.add_subparsers(dest='cmd')
    for name in ('import','search','report','backup','html','collect'):
        c=sp.add_parser(name)
        if name in ('import','backup','html'): c.add_argument('file')
        if name=='html': c.add_argument('--source',required=True)
        if name=='collect':
            c.add_argument('url'); c.add_argument('--authorized',action='store_true')
        if name=='search': c.add_argument('query')
        if name=='report': c.add_argument('--output')
    r=sp.add_parser('rank-identity',help='Triagem experimental somente em --demo.')
    r.add_argument('--source',required=True);r.add_argument('--id',required=True)
    r.add_argument('--model',required=True);r.add_argument('--limit',type=int,default=20)
    a=p.parse_args()
    if a.cmd=='rank-identity' and not a.demo: p.error('Rank experimental exige --demo.')
    if a.cmd!='rank-identity': Path(a.db).parent.mkdir(parents=True,exist_ok=True)
    if not a.cmd:
        from .ui import run
        return run(a.db)
    try: s=Store(a.db,readonly=a.cmd=='rank-identity')
    except sqlite3.Error as exc:
        if a.cmd!='rank-identity': raise
        p.exit(2,f'Catálogo de demonstração indisponível: {exc}\n')
    try:
        if a.cmd in ('import','html'):
            rows=read_rows(a.file) if a.cmd=='import' else schema_products(a.file,a.source)
            if a.demo: rows=[dict(r,demo=True) for r in rows]
            print('Registros novos:',s.ingest(rows))
        elif a.cmd=='collect':
            from .collection import collect
            try:
                print(json.dumps(collect(s,a.url,authorized=a.authorized,demo=a.demo),ensure_ascii=False,indent=2))
            except (ValueError, OSError, UnicodeError) as exc:
                p.exit(2, f'Coleta não concluída: {exc}\n')
        elif a.cmd=='rank-identity':
            from .identity_rank import rank_store
            try: print(json.dumps(rank_store(s,a.source,a.id,a.model,a.limit,demo=a.demo),ensure_ascii=False,indent=2))
            except (ValueError,OSError,sqlite3.Error) as exc: p.exit(2,f'Triagem não concluída: {exc}\n')
        elif a.cmd=='search': print(json.dumps([o.__dict__ for o in s.search(a.query,a.demo)],ensure_ascii=False,indent=2))
        elif a.cmd=='backup': s.backup(a.file)
        elif a.cmd=='report':
            raw=json.dumps(s.report(a.demo),ensure_ascii=False,indent=2)
            if a.output: Path(a.output).write_text(raw,encoding='utf-8')
            else: print(raw)
    finally: s.close()
if __name__=='__main__': main()
