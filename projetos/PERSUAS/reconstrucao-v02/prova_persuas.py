"""Regressão Windows: lógica e botões reais; diálogos usam somente fixtures."""
import argparse,io,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from persuas import ROOT,Store,abrir_json,verificar_html,verificar_texto
from desktop import construir,NOMES


class Regressao(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory();self.dir=Path(self.t.name)
        self.s=Store(self.dir/"qa.sqlite");self.lotes=abrir_json(ROOT/"fixtures"/"lotes-sinteticos.json")
    def tearDown(self):self.t.cleanup()
    def carregar(self):
        for row in self.lotes:self.s.importar(row)
    def test_importacao_idempotente_e_conflito(self):
        self.assertEqual(self.s.importar(self.lotes[0]),"importado")
        self.assertEqual(self.s.importar(self.lotes[0]),"ja_registrado")
        with self.assertRaises(ValueError):self.s.importar(dict(self.lotes[0],particao="reserva"))
        self.assertEqual(len(self.s.eventos()),1)
    def test_rejeita_dados_individuais(self):
        for x in (dict(self.lotes[0],contato="X"),dict(self.lotes[0],fonte=[]),
                  dict(self.lotes[0],medidas=[{"metrica":"conversao","variante":"A","verificados":2,"conformes":1}])):
            with self.assertRaises(ValueError):self.s.importar(x)
    def test_ab_e_grafo(self):
        self.carregar();r=self.s.resumo_ab("referencias_validas")
        self.assertEqual(r["lotes_pareados"],8);self.assertGreater(r["diferenca_B_menos_A"],0)
        self.assertEqual(len(self.s.graph()["arestas"]),32)
        self.assertEqual(self.s.resumo_ab("leitura_tecnica")["estado"],"abster_sem_duas_variantes")
    def test_reserva_sem_retreino(self):
        self.carregar();r=self.s.calibrar()
        self.assertEqual(r["reserva_lotes"],3);self.assertGreater(r["brier_global"],r["brier_candidato"])
        self.assertIn("leitura_tecnica",r["abstencoes"])
        self.assertEqual(r["ativacao"],"nenhuma")
        self.s.alternar(self.lotes[-1]["lote"],False)
        self.assertEqual(self.s.calibrar()["probabilidades_experimentais"],r["probabilidades_experimentais"])
    def test_feedback_humano_controla_calibracao(self):
        self.carregar(); antes=self.s.calibrar()["reserva_itens"]
        x=dict(self.lotes[-1],lote="externo-neutro",fonte="auditoria_tecnica_autorizada")
        self.s.importar(x)
        self.assertEqual(self.s.calibrar()["reserva_itens"],antes)
        self.assertEqual(self.s.revisar("externo-neutro",True),"revisao_confirmado")
        self.assertGreater(self.s.calibrar()["reserva_itens"],antes)
        self.assertEqual(self.s.revisar("externo-neutro",True),"revisao_ja_registrada")
        self.s.revisar("externo-neutro",False)
        self.assertEqual(self.s.calibrar()["reserva_itens"],antes)
    def test_rollback_e_backup(self):
        self.carregar();i=self.lotes[0]["lote"];self.s.alternar(i,False)
        self.assertEqual(len(self.s.rows()),7)
        self.assertEqual(self.s.importar(self.lotes[0]),"arquivado_use_restaurar")
        self.s.alternar(i,True)
        p=self.dir/"save.sqlite";self.s.backup(p)
        self.assertEqual(len(Store(p).rows()),8)
        with self.assertRaises(FileExistsError):self.s.backup(p)
    def test_exportacao_reutiliza_nao_sobrescreve(self):
        self.carregar();p=self.dir/"export.json";self.s.exportar(p)
        d=abrir_json(p);self.assertEqual(len(d["lotes_ativos"]),8)
        with self.assertRaises(FileExistsError):self.s.exportar(p)
    def test_html_e_texto(self):
        p=self.dir/"bad.html";p.write_text('<h1 id="duplicado">R</h1><h3 id="duplicado">S</h3><a href="#X">x</a><img src="http://invalid.example/t.png">')
        r=verificar_html(p)
        for k in ["saltos_de_cabecalho","ids_repetidos","links_internos_quebrados","imagens_sem_atributo_alt"]:
            self.assertEqual(r[k],1)
        self.assertFalse(r["rede_executada"])
        t=verificar_texto(ROOT/"fixtures"/"editorial-exemplo.txt")
        self.assertEqual(t["paragrafos"],2);self.assertFalse(t["texto_salvo"])
    def test_entrada_cli(self):
        p=self.dir/"import.json";p.write_text(json.dumps(self.lotes[0]),encoding="utf8")
        q=subprocess.run([sys.executable,str(ROOT/"persuas.py"),"--db",str(self.s.p),"--importar",str(p)],check=True,capture_output=True,text=True)
        self.assertEqual(q.stdout.strip(),"importado")
        self.assertEqual(len(self.s.rows()),1)


def caption_e_print(win,p):
    # Só o HWND da janela de teste; não captura área de trabalho, outros apps nem diálogos.
    import ctypes
    import win32gui,win32ui,win32con
    from ctypes import wintypes
    from PIL import Image
    child=win.winfo_id();hwnd=win32gui.GetParent(child) or child
    if win32gui.GetWindowText(hwnd)!=win.title(): raise RuntimeError("Janela de teste não identificada")
    l,t,r,b=win32gui.GetWindowRect(hwnd);w,h=r-l,b-t
    hdc=win32gui.GetWindowDC(hwnd); src=win32ui.CreateDCFromHandle(hdc); mem=src.CreateCompatibleDC()
    bmp=win32ui.CreateBitmap();bmp.CreateCompatibleBitmap(src,w,h);mem.SelectObject(bmp)
    try:
        f=ctypes.windll.user32.PrintWindow;f.argtypes=[wintypes.HWND,wintypes.HDC,wintypes.UINT]
        if not f(hwnd,mem.GetSafeHdc(),2): raise RuntimeError("PrintWindow não retornou imagem")
        img=Image.frombuffer('RGB',(w,h),bmp.GetBitmapBits(True),'raw','BGRX',0,1)
        cores=img.getcolors(150)
        if cores is not None and len(cores)<10: raise RuntimeError("Captura demasiado uniforme")
        img.save(p)
    finally:
        mem.DeleteDC();src.DeleteDC();win32gui.ReleaseDC(hwnd,hdc);win32gui.DeleteObject(bmp.GetHandle())


def gui(capturas=None):
    from tkinter import ttk
    from tkinter import filedialog,messagebox
    with tempfile.TemporaryDirectory() as d:
        base=Path(d);s=Store(base/"qa.sqlite");win,book,refresh=construir(s)
        win.update()
        def descend(x):
            for y in x.winfo_children():
                yield y
                yield from descend(y)
        def botao(t):
            return next(w for w in descend(win) if isinstance(w,ttk.Button) and w.cget("text")==t)
        def clicar(t):
            botao(t).invoke();win.update()
        def entrar(i):
            book.select(i);win.update()
            assert book.tab(book.select(),'text')==NOMES[i]
        try:
            with patch.object(messagebox,"showerror",side_effect=AssertionError("Erro em um botão da UI")):
                entrar(0); assert len(s.rows())==0; print("PASS Painel montado")
                entrar(1); clicar("Carregar 8 lotes sintéticos"); assert len(s.rows())==8
                clicar("Carregar 8 lotes sintéticos");assert len(s.rows())==8; print("PASS Cadastro agregado + idempotente")
                entrar(2); clicar("Comparar A e B");assert s.resumo_ab("referencias_validas")["lotes_pareados"]==8; print("PASS Comparação A/B")
                if capturas:
                    try:caption_e_print(win,capturas/"PERSUAS-AB.png");print("CAPTURA A/B PASS")
                    except Exception as e:print("CAPTURA A/B INDISPONIVEL:",e)
                entrar(3)
                with patch.object(filedialog,"askopenfilename",return_value=str(ROOT/"web"/"index.html")):clicar("Inspecionar HTML local")
                with patch.object(filedialog,"askopenfilename",return_value=str(ROOT/"fixtures"/"editorial-exemplo.txt")):clicar("Inspecionar texto local")
                print("PASS Revisão HTML e texto; seleção de fixture substitui o diálogo")
                entrar(4);assert len(s.graph()["arestas"])==32;print("PASS Grafo de evidências")
                entrar(5);assert s.calibrar()["reserva_lotes"]==3
                rev=next(w for w in descend(win.nametowidget(book.tabs()[5])) if isinstance(w,ttk.Entry))
                rev.insert(0,"fixture-08");clicar("Marcar para revisão");assert s.calibrar()["reserva_lotes"]==2
                clicar("Confirmar medição");assert s.calibrar()["reserva_lotes"]==3
                print("PASS Calibração, reserva e feedback técnico")
                entrar(6)
                edit=next(w for w in descend(win.nametowidget(book.tabs()[6])) if isinstance(w,ttk.Entry))
                edit.insert(0,"fixture-01")
                clicar("Arquivar lote");assert len(s.rows())==7
                clicar("Restaurar lote");assert len(s.rows())==8
                with patch.object(filedialog,"asksaveasfilename",return_value=str(base/"relatorio.json")):clicar("Exportar JSON")
                with patch.object(filedialog,"asksaveasfilename",return_value=str(base/"backup.sqlite")):clicar("Backup SQLite")
                assert len(abrir_json(base/"relatorio.json")["lotes_ativos"])==8 and len(Store(base/"backup.sqlite").rows())==8
                print("PASS Exportar e desfazer; backup reaberto")
                if capturas:
                    entrar(0)
                    try:caption_e_print(win,capturas/"PERSUAS-Painel.png");print("CAPTURA Painel PASS")
                    except Exception as e:print("CAPTURA PAINEL INDISPONIVEL:",e)
        finally:win.destroy()


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gui",action="store_true");parser.add_argument("--capturas",type=Path)
    args=parser.parse_args()
    if args.gui:
        if args.capturas: args.capturas.mkdir(exist_ok=True)
        gui(args.capturas)
    else:
        suite=unittest.defaultTestLoader.loadTestsFromTestCase(Regressao)
        sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

