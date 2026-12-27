"""Prova do APK entregue no emulador: abre o leitor, vincula pelo link do QR Code e copia uma pasta para o receptor real."""
import hashlib, os, re, subprocess, sys, tempfile, time
import xml.etree.ElementTree as ET
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "desktop"))
from receiver import serve
PACOTE = "br.com.ponte.arquivos"
QUANTOS = int(os.environ.get("PONTE_QUANTOS", 300))
LENTO = float(os.environ.get("PONTE_LENTO", 1))  # multiplica as esperas em emulador sem aceleração
SAIDA = Path("evidencias-apk"); SAIDA.mkdir(exist_ok=True)

def adb(*a):
    r = subprocess.run(["adb", *a], capture_output=True)
    if r.returncode: raise SystemExit(f"adb {a[0:2]}: {r.stdout!r} {r.stderr!r}")
    return r.stdout

def foto(nome): (SAIDA / f"{nome}.png").write_bytes(adb("exec-out", "screencap", "-p"))

def tela():
    itens = []
    r = subprocess.run(["adb", "exec-out", "rm -f /sdcard/ui.xml; uiautomator dump /sdcard/ui.xml >/dev/null 2>&1; cat /sdcard/ui.xml"], capture_output=True)
    try:
        for n in ET.fromstring(r.stdout).iter("node"):
            x1, y1, x2, y2 = map(int, re.findall(r"\d+", n.get("bounds")))
            for t in (n.get("text", ""), n.get("content-desc", "")):
                if t: itens.append((t, ((x1 + x2) // 2, (y1 + y2) // 2)))
    except ET.ParseError: pass
    return itens

def achar(*textos, espera=40, exato=False):
    """Primeiro texto da lista que aparecer; a ordem é a preferência."""
    fim = time.time() + espera * LENTO
    while time.time() < fim:
        itens = tela()
        for alvo in textos:
            for t, p in itens:
                if (t.lower() == alvo.lower()) if exato else (alvo.lower() in t.lower()): return alvo, p
        time.sleep(1)
    parar(f"Não achei na tela: {textos}; havia {[t for t, _ in tela()][:40]}")

def parar(motivo):
    foto("falha"); print("::error title=Teste do APK::" + motivo.replace("\n", " | "), flush=True); raise SystemExit(motivo)

def esperar_atividade(nome, espera=40):
    """O leitor anima sem parar e o uiautomator não consegue ler a tela dele; pergunta ao Android quem está na frente."""
    fim = time.time() + espera * LENTO
    while time.time() < fim:
        if re.search(r"ResumedActivity.*" + re.escape(nome), adb("shell", "dumpsys", "activity", "activities").decode(errors="replace")): return
        time.sleep(1)
    parar(f"A tela {nome} não abriu")

def tocar(*textos, **k):
    alvo, p = achar(*textos, **k); adb("shell", "input", "tap", *map(str, p)); time.sleep(1.5); return alvo

with tempfile.TemporaryDirectory() as d:
    origem = Path(d) / "ponte-teste"; origem.mkdir()
    for i in range(QUANTOS): (origem / f"foto-{i:04d}.bin").write_bytes(os.urandom(2000 + i))
    esperado = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in origem.iterdir()}
    destino = Path(d) / "destino"; destino.mkdir()
    srv, rec, pin, _ = serve("127.0.0.1", 8443, destino)
    try:
        adb("shell", "mkdir", "-p", "/sdcard/Download"); adb("push", str(origem), "/sdcard/Download/")
        adb("install", "-r", sys.argv[1]); adb("shell", "pm", "grant", PACOTE, "android.permission.CAMERA"); adb("logcat", "-c")
        adb("shell", "am", "start", "-W", "-n", f"{PACOTE}/.MainActivity")
        achar("PC não vinculado"); foto("1-aberto")
        tocar("Ler QR Code do PC"); esperar_atividade("LeitorActivity"); time.sleep(3); foto("2-leitor"); adb("shell", "input", "keyevent", "4"); achar("PC não vinculado")
        # É isto que a câmera faz ao ler o QR Code do PC.
        rec.internet = True
        adb("shell", f"am start -W -a android.intent.action.VIEW -d 'ponte://parear?v=1&ip=10.0.2.2&porta=8443&pin={pin}&codigo={rec.new_code()}'")
        achar("PC conectado"); achar("PC com internet"); foto("3-vinculado")
        assert rec.token_hash and rec.last_seen is not None and rec.peer_internet is not None, "o PC não recebeu o sinal do celular"
        tocar("Escolher pasta")
        for _ in range(8):
            alvo = tocar("ponte-teste", "Downloads", "Download", "Show roots", exato=True)
            if alvo == "ponte-teste": break
        tocar("Use this folder"); tocar("Allow", exato=True)
        achar(f"0 de {QUANTOS} marcado"); foto("4-pasta"); tocar("Marcar todos"); achar(f"Copiar para PC ({QUANTOS})"); foto("5-marcados")
        tocar("Copiar para PC"); foto("6-enviando"); achar(f"Pronto: {QUANTOS} de {QUANTOS}", espera=180); foto("7-pronto")
        recebido = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in destino.iterdir() if p.is_file()}
        assert recebido == esperado, f"{len(recebido)} de {len(esperado)} arquivos iguais"
        srv.close_receiver(); srv = None
        achar("PC desligado", "encerrou o vínculo"); foto("8-pc-desligado")
        assert "FATAL EXCEPTION" not in adb("logcat", "-d", "-s", "AndroidRuntime:E").decode(errors="replace")
        print(f"APROVADO: leitor abre, QR vincula, {QUANTOS} arquivos copiados idênticos e queda do PC avisada")
    finally:
        if srv: srv.close_receiver()
