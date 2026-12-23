"""Prova do APK entregue no emulador: abre o leitor, vincula pelo link do QR Code e copia uma pasta para o receptor real."""
import hashlib, os, re, subprocess, sys, tempfile, time, tarfile
import xml.etree.ElementTree as ET
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "desktop"))
from receiver import serve
PACOTE = "br.com.ponte.arquivos.publico"
ACTIVITY = "br.com.ponte.arquivos.MainActivity"
QUANTOS = 300
SAIDA = Path("evidencias-apk"); SAIDA.mkdir(exist_ok=True)

def adb(*a):
    r = subprocess.run(["adb", *a], capture_output=True)
    if r.returncode: raise SystemExit(f"adb {a[0:2]}: {r.stdout!r} {r.stderr!r}")
    return r.stdout

def foto(nome): (SAIDA / f"{nome}.png").write_bytes(adb("exec-out", "screencap", "-p"))

def tela():
    subprocess.run(["adb", "shell", "uiautomator", "dump", "/sdcard/ui.xml"], capture_output=True)
    itens = []
    try:
        for n in ET.fromstring(adb("exec-out", "cat", "/sdcard/ui.xml")).iter("node"):
            x1, y1, x2, y2 = map(int, re.findall(r"\d+", n.get("bounds")))
            for t in (n.get("text", ""), n.get("content-desc", "")):
                if t: itens.append((t, ((x1 + x2) // 2, (y1 + y2) // 2)))
    except ET.ParseError: pass
    return itens

def achar(*textos, espera=40, exato=False):
    """Primeiro texto da lista que aparecer; a ordem é a preferência."""
    fim = time.time() + espera
    while time.time() < fim:
        itens = tela()
        for alvo in textos:
            for t, p in itens:
                if (t.lower() == alvo.lower()) if exato else (alvo.lower() in t.lower()): return alvo, p
        time.sleep(1)
    foto("falha"); raise SystemExit(f"Não achei na tela: {textos}; havia {[t for t, _ in tela()][:40]}")

def tocar(*textos, **k):
    alvo, p = achar(*textos, **k); adb("shell", "input", "tap", *map(str, p)); time.sleep(1.5); return alvo

with tempfile.TemporaryDirectory() as d:
    origem = Path(d) / "ponte-teste"; origem.mkdir()
    for i in range(QUANTOS): (origem / f"foto-{i:04d}.bin").write_bytes(os.urandom(2000 + i))
    esperado = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in origem.iterdir()}
    destino = Path(d) / "destino"; destino.mkdir()
    def throttle(state,*args):
        if state=="start": time.sleep(.035) # synthetic only, ensures actual in-flight transfer when screen sleeps
    srv, rec, pin, _ = serve("127.0.0.1", 8444, destino, progress=throttle)
    try:
        adb("install", "-r", sys.argv[1]); adb("shell", "pm", "grant", PACOTE, "android.permission.CAMERA"); adb("shell", "pm", "grant", PACOTE, "android.permission.POST_NOTIFICATIONS"); adb("logcat", "-c")
        adb("shell", "am", "start", "-W", "-n", f"{PACOTE}/{ACTIVITY}")
        achar("PC não vinculado"); foto("1-aberto")
        tocar("Ler QR Code do PC"); achar("Aponte para o QR Code"); foto("2-leitor"); adb("shell", "input", "keyevent", "4"); achar("PC não vinculado")
        # É isto que a câmera faz ao ler o QR Code do PC.
        rec.internet = True
        adb("shell", f"am start -W -a android.intent.action.VIEW -d 'ponte-publico://parear?v=1&ip=10.0.2.2&porta=8444&pin={pin}&codigo={rec.new_code()}'")
        achar("PC conectado"); achar("PC com internet"); foto("3-vinculado")
        assert rec.token_hash and rec.last_seen is not None and rec.peer_internet is not None, "o PC não recebeu o sinal do celular"
        # Transfer one archive to emulator shell-owned storage; avoid hundreds of
        # separate FUSE writes while MediaProvider is still initializing.
        archive=Path(d)/"ponte-fixture.tar"
        with tarfile.open(archive,"w") as tar: tar.add(origem, arcname="ponte-teste")
        adb("push",str(archive),"/data/local/tmp/ponte-qa-fixture.tar")
        for attempt in range(4):
            try:
                adb("shell","mkdir -p /sdcard/Download && tar -xf /data/local/tmp/ponte-qa-fixture.tar -C /sdcard/Download")
                count=adb("shell","ls -1 /sdcard/Download/ponte-teste | wc -l").decode().strip()
                if int(count)==QUANTOS: break
            except (SystemExit,ValueError):
                if attempt==3: raise
            time.sleep(4)
        else: raise RuntimeError("Fixture incomplete on emulator; app not tested")
        tocar("Escolher pasta")
        for _ in range(8):
            alvo = tocar("ponte-teste", "Downloads", "Download", "Show roots", exato=True)
            if alvo == "ponte-teste": break
        tocar("Use this folder"); tocar("Allow", exato=True)
        achar(f"0 de {QUANTOS} marcado"); foto("4-pasta"); tocar("Marcar todos"); achar(f"Copiar para PC ({QUANTOS})"); foto("5-marcados")
        adb("shell", "settings", "put", "global", "always_finish_activities", "1")
        tocar("Copiar para PC")
        assert b"TransferService" in adb("shell", "dumpsys", "activity", "services", PACOTE), "serviço não iniciado"
        foto("6-enviando")
        adb("shell", "input", "keyevent", "3")
        adb("shell", "input", "keyevent", "223")
        time.sleep(1)
        power=adb("shell","dumpsys","power").decode(errors="replace")
        assert "mWakefulness=Asleep" in power or "Display Power: state=OFF" in power, "screen-off not verified"
        before_sleep=len([p for p in destino.iterdir() if p.is_file()])
        assert before_sleep<QUANTOS,"fixture finished before screen slept: no background proof"
        deadline = time.time() + 480
        previous=before_sleep; last_report=time.time()
        while time.time() < deadline and len([p for p in destino.iterdir() if p.is_file()]) < QUANTOS:
            time.sleep(1)
            if time.time()-last_report>=30:
                current=len([p for p in destino.iterdir() if p.is_file()])
                service=b"TransferService" in adb("shell","dumpsys","activity","services",PACOTE)
                print(f"Sleep progress {previous} -> {current}; service={service}",flush=True)
                previous=current; last_report=time.time()
        after_sleep=len([p for p in destino.iterdir() if p.is_file()])
        assert after_sleep==QUANTOS and after_sleep>before_sleep, f"screen off transfer incomplete: {before_sleep} -> {after_sleep}"
        print(f"Background progress verified: {before_sleep} -> {after_sleep} while screen off.")
        adb("shell", "input", "keyevent", "224")
        adb("shell", "wm", "dismiss-keyguard")
        adb("shell", "settings", "put", "global", "always_finish_activities", "0")
        adb("shell", "am", "start", "-W", "-n", f"{PACOTE}/{ACTIVITY}")
        achar("Copiado", espera=40); foto("7-pronto")
        recebido = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in destino.iterdir() if p.is_file()}
        assert recebido == esperado, f"{len(recebido)} de {len(esperado)} arquivos iguais"
        srv.close_receiver(); srv = None
        assert "FATAL EXCEPTION" not in adb("logcat", "-d", "-s", "AndroidRuntime:E").decode(errors="replace")
        print(f"APROVADO: QR vincula, serviço em background, {QUANTOS} arquivos copiados idênticos e fila preservada")
    except BaseException:
        # Synthetic runner only: retain crash-stack evidence before emulator shuts down.
        try:
            crash = adb("logcat", "-d", "-s", "AndroidRuntime:E")
            (SAIDA / "android-runtime.txt").write_bytes(crash)
            print(crash.decode(errors="replace"), file=sys.stderr)
            service = adb("shell", "dumpsys", "activity", "services", PACOTE)
            (SAIDA / "service.txt").write_bytes(service)
            activity = adb("shell", "dumpsys", "activity", "activities")
            (SAIDA / "activity.txt").write_bytes(activity)
        except Exception as exc:
            print("Could not collect crash evidence:", type(exc).__name__, file=sys.stderr)
        raise
    finally:
        adb("shell", "settings", "put", "global", "always_finish_activities", "0")
        if srv: srv.close_receiver()
