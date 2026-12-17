"""Stable launcher; update before starting the versioned executable."""
import sys, json, subprocess, os
from pathlib import Path
from genesis.updater import check, read_pointer, executable, rollback, probe

def main():
    root=Path(sys.executable).parent if getattr(sys,'frozen',False) else Path(__file__).resolve().parent
    config=Path.home()/'.genesis'/'update-config.json'
    lock=root/'launcher.lock'
    # Windows exclusive byte-range lock; released by OS after a crash.
    import msvcrt
    with lock.open('a+b') as f:
        f.seek(0);f.write(b'0');f.flush();f.seek(0)
        try:msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
        except OSError:print('GENESIS já está aberto.');return 1
        if '--rollback' in sys.argv:rollback(root)
        elif config.exists():
            try:check(root,json.loads(config.read_text()))
            except Exception as e:print('Atualização ignorada:',e,flush=True)
        p=read_pointer(root);exe=executable(root,p['active'])
        if not probe(exe):exe=executable(root,rollback(root))
        return subprocess.call([str(exe)],cwd=root)
if __name__=='__main__':raise SystemExit(main())
