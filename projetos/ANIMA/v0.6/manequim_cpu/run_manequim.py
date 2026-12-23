"""Run the actual Manequim CPU on explicitly declared virtual marker boxes, JSON stdin/stdout."""
import json,sys,pathlib,os,math
here=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(here))
deps=os.environ.get("ANIMA_MANEQUIM_NUMPY_DIR")
if deps:
    p=pathlib.Path(deps)
    if not p.is_absolute() or not p.is_dir():print('{"estado":"abster","reason":"dependencia invalida"}');raise SystemExit(0)
    sys.path.insert(0,str(p))
def valid(raw):
    if not isinstance(raw,dict) or set(raw)!={"schema","quadros"} or raw["schema"]!="anima.virtual-markers.v1" or not isinstance(raw["quadros"],list) or not 2<=len(raw["quadros"])<=120:raise ValueError("marcadores virtuais declarados")
    for f in raw["quadros"]:
        if not isinstance(f,dict) or set(f)!={"t","caixas"} or type(f["t"]) not in (int,float) or not math.isfinite(f["t"]) or not isinstance(f["caixas"],list) or len(f["caixas"])>2:raise ValueError("quadro invalido")
        for b in f["caixas"]:
            if not isinstance(b,list) or len(b)!=4 or any(type(v) not in (int,float) or not math.isfinite(v) or abs(v)>10000 for v in b):raise ValueError("caixa invalida")
    return {"quadros":raw["quadros"]}
def main():
    try:
        data=sys.stdin.buffer.read(200001)
        if not 0<len(data)<=200000:raise ValueError("limite JSON")
        raw=valid(json.loads(data))
        from motor import executar
        r=executar(raw)
        print(json.dumps(r,ensure_ascii=True,allow_nan=False,separators=(",",":")))
    except (ValueError,TypeError,ImportError,OverflowError) as e:
        print(json.dumps({"estado":"abster","reason":type(e).__name__},ensure_ascii=True))
if __name__=="__main__":main()

