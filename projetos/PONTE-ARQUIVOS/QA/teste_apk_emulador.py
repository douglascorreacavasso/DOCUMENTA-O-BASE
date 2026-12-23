"""Prova do APK entregue: instala no emulador, abre e pareia de verdade com o receptor (10.0.2.2)."""
import re, subprocess, sys, tempfile, time
import xml.etree.ElementTree as ET
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "desktop"))
from receiver import serve
PACOTE = "br.com.ponte.arquivos"
SAIDA = Path("evidencias-apk"); SAIDA.mkdir(exist_ok=True)

def adb(*a):
    r = subprocess.run(["adb", *a], capture_output=True)
    if r.returncode: raise SystemExit(f"adb {a[0:2]}: {r.stdout!r} {r.stderr!r}")
    return r.stdout

def foto(nome): (SAIDA / f"{nome}.png").write_bytes(adb("exec-out", "screencap", "-p"))

def achar(texto, espera=30):
    fim = time.time() + espera
    while time.time() < fim:
        subprocess.run(["adb", "shell", "uiautomator", "dump", "/sdcard/ui.xml"], capture_output=True)
        try:
            for n in ET.fromstring(adb("exec-out", "cat", "/sdcard/ui.xml")).iter("node"):
                if texto.lower() in (n.get("text", "") + "|" + n.get("hint", "")).lower():
                    x1, y1, x2, y2 = map(int, re.findall(r"\d+", n.get("bounds")))
                    return (x1 + x2) // 2, (y1 + y2) // 2
        except ET.ParseError: pass
        time.sleep(1)
    foto("falha"); raise SystemExit(f"Não achei na tela: {texto}")

def tocar(texto): adb("shell", "input", "tap", *map(str, achar(texto))); time.sleep(1)

def escrever(dica, valor):
    tocar(dica); adb("shell", "input", "text", valor); adb("shell", "input", "keyevent", "111"); time.sleep(1)

destino = Path(tempfile.mkdtemp())
srv, rec, pin, _ = serve("127.0.0.1", 8443, destino)
try:
    adb("install", "-r", sys.argv[1])
    adb("logcat", "-c")
    adb("shell", "am", "start", "-W", "-n", f"{PACOTE}/.MainActivity")
    achar("Parear e verificar PC"); foto("1-aberto")
    escrever("IPv4 privado", "10.0.2.2"); escrever("Porta", "8443"); escrever("Fingerprint", pin)
    escrever("Código de 8", rec.new_code()); foto("2-preenchido")
    tocar("Parear e verificar PC"); tocar("Fingerprint confirmado")
    achar("PC pareado"); foto("3-pareado")
    assert rec.token_hash, "receptor não registrou o pareamento"
    assert "FATAL EXCEPTION" not in adb("logcat", "-d", "-s", "AndroidRuntime:E").decode(errors="replace")
    print("APROVADO: instala, abre e pareia com o receptor")
finally: srv.close_receiver()
