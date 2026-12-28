"""Reconstruct source-only candidate on a NEW copy of sanitized R6."""
import pathlib,shutil,argparse,json,hashlib
R=pathlib.Path(__file__).parent;p=argparse.ArgumentParser();p.add_argument('--base',required=True,type=pathlib.Path);p.add_argument('--output',required=True,type=pathlib.Path);a=p.parse_args();base=a.base.resolve(strict=True);out=a.output.resolve();assert not out.exists() and not out.is_relative_to(base)
m=json.loads((R/'OVERLAY-MANIFEST.json').read_text(encoding='utf8'));t=lambda q:q.read_text(encoding='utf-8-sig').replace('\r\n','\n');h=lambda x:hashlib.sha256(x.encode('utf8')).hexdigest()
for n,v in m['normalized_lf_sha_before'].items():assert h(t(base/n))==v,n
for n,v in m['normalized_lf_sha_after'].items():assert h(t(R/'source-overlay'/n))==v,n
shutil.copytree(base,out)
for n,v in m['normalized_lf_sha_after'].items():
 (out/n).write_text(t(R/'source-overlay'/n),encoding='utf8',newline='\n');assert h(t(out/n))==v
shutil.copyfile(R/'test_retry_contract.py',out/'test_retry_contract.py')
print('R7 source overlay verified; no install')
