"""Regressão de integração V0.2 - somente dados falsos."""
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import argparse,json,sqlite3,subprocess,sys,tempfile,unittest
from unittest.mock import patch
from persuas import Store,ROOT,abrir_json
from persuas_v02 import StoreV02,consistencia,migrar_copia
from desktop_v02 import MESAS,inicializar

F=ROOT/"fixtures-v02"

class Integracao(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.p=Path(self.temp.name)
        self.s=StoreV02(self.p/"v02.sqlite")
        self.plano=abrir_json(F/"plano.json")
    def tearDown(self): self.temp.cleanup()

    def test_pre_registro_revisao_selo(self):
        self.assertEqual(self.s.registrar_plano(self.plano),1)
        self.assertEqual(self.s.registrar_plano(self.plano),1)
        self.assertEqual(self.s.registrar_plano(dict(self.plano,alvo_por_braco=120)),2)
        self.assertEqual(self.s.selar(self.plano["plano"]),2)
        with self.assertRaises(ValueError):self.s.registrar_plano(dict(self.plano,alvo_por_braco=180))
        self.assertTrue(self.s.historico()[-1]["selado"])
        self.assertEqual(len(StoreV02(self.s.p).historico()),2)
    def test_pre_registro_rejeita_fora_escopo(self):
        invals=(dict(self.plano,objetivo="conversao"),dict(self.plano,desenho="descritivo"),
                dict(self.plano,unidade="sessao_pessoa"),dict(self.plano,delta_min_pp=float("nan")))
        for d in invals:
            with self.assertRaises(ValueError):self.s.registrar_plano(d)
    def test_dedup_contagem_unidade(self):
        d=abrir_json(F/"consistencia.json");r=consistencia(d)
        self.assertEqual(r["elegiveis_sem_reescrita"],2)
        self.assertEqual(r["pares_A_B"],1)
        self.assertEqual({x["codigo"] for x in r["achados"]},{"duplicata_exata","contagem_faltante","contagem_incoerente"})
        d["linhas"].append(dict(d["linhas"][0],conformes=8))
        self.assertIn("original_excluida_por_conflito",[x["codigo"] for x in consistencia(d)["achados"]])
        d["linhas"].append(dict(d["linhas"][0],unidade="checagens",lote="prova-03"))
        self.assertIn("unidades_misturadas_na_metrica",[x["codigo"] for x in consistencia(d)["achados"]])
    def test_evidencias_idempotentes(self):
        digest=sha256(b"prova sintetica").hexdigest()
        self.assertEqual(self.s.registrar_prova("fixture-cis","CIS","nao_verificada",digest),"registrada")
        self.assertEqual(self.s.registrar_prova("fixture-cis","CIS","nao_verificada",digest),"ja_registrada")
        self.assertEqual(len(self.s.evidencias()),1)
        with self.assertRaises(ValueError):self.s.registrar_prova("fixture-cis","CIS","executada",digest)
        self.assertNotIn("conteudo",self.s.evidencias()[0])
    def test_migracao_backup_rollback(self):
        src=self.p/"v01.sqlite"; v1=Store(src)
        lote=abrir_json(ROOT/"fixtures"/"lotes-sinteticos.json")[0]
        v1.importar(lote);v1.revisar(lote["lote"],True)
        antes=sha256(src.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):StoreV02(src)
        dst=self.p/"migrada.sqlite";r=migrar_copia(src,dst)
        self.assertEqual(r["schema"],2)
        self.assertEqual(sha256(src.read_bytes()).hexdigest(),antes)
        v2=StoreV02(dst);self.assertEqual(v2.rows(),v1.rows())
        self.assertEqual(v2.revisoes(),v1.revisoes())
        v2.registrar_plano(self.plano);v2.alternar(lote["lote"],False)
        self.assertEqual(len(v2.rows()),0)
        self.assertEqual(len(v1.rows()),1)          # rollback é abrir o original (permanece intacto).
        before=sha256(dst.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):migrar_copia(src,dst)
        self.assertEqual(sha256(dst.read_bytes()).hexdigest(),before)
        self.assertEqual(sha256(src.read_bytes()).hexdigest(),antes)
        with closing(v2.db()) as db:self.assertEqual(db.execute("PRAGMA integrity_check").fetchone(),("ok",))
    def test_cli(self):
        r=subprocess.run([sys.executable,"-B",str(ROOT/"persuas_v02.py"),"--diagnostico"],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(r.stdout)["schema"],2)


def gui(capturas=None,neural=True):
    import tkinter as tk
    from tkinter import ttk,filedialog,messagebox
    from prova_persuas import caption_e_print
    with tempfile.TemporaryDirectory() as t:
        s=StoreV02(Path(t)/"prova-gui.sqlite")
        root,legacy,_=inicializar(s); root.update()
        def desc(w):
            for c in w.winfo_children():
                yield c
                yield from desc(c)
        def button(w,t):
            return next(c for c in desc(w) if isinstance(c,ttk.Button) and c.cget("text")==t)
        def click(w,t):
            button(w,t).invoke();root.update()
        try:
            assert len(legacy.tabs())==7
            click(root,"Abrir bancadas técnicas V0.2")
            w=next(c for c in root.winfo_children() if isinstance(c,tk.Toplevel))
            book=next(c for c in w.winfo_children() if isinstance(c,ttk.Notebook))
            def selecionar(i):
                book.select(i);root.update()
                assert book.tab(book.select(),"text")==MESAS[i]
                return w.nametowidget(book.select())
            def output(i):
                t=next(c for c in desc(w.nametowidget(book.tabs()[i])) if isinstance(c,tk.Text))
                return json.loads(t.get("1.0","end-1c"))
            def evidence(name):
                if not capturas:return
                try: caption_e_print(w,capturas/name); print("CAPTURA PASS",name)
                except Exception as e:print("CAPTURA indisponivel",name,type(e).__name__,e)
            with patch.object(messagebox,"showerror",side_effect=AssertionError("Erro em callback V0.2")):
                tab=selecionar(0)
                click(tab,"Carregar plano sintético")
                assert output(0)["versao"]==1
                click(tab,"Selar versão");assert s.historico()[0]["selado"];print("PASS Pré-registro e selo")
                tab=selecionar(1);click(tab,"Auditar fixture sintética")
                assert output(1)["nao_elegiveis"]==3;print("PASS Consistência")
                tab=selecionar(2);click(tab,"Simular fixture")
                assert output(2)["estado"] in ("abster","diferenca_detectada","inconclusivo");print("PASS Cenário sintético/placebo")
                tab=selecionar(3);click(tab,"Comparar fixture")
                assert {"a","b","diferencas"}.issubset(output(3));print("PASS Qualidade comparada")
                evidence("PERSUAS-V02-Qualidade.png")
                tab=selecionar(4);click(tab,"Testar deriva sintética")
                assert output(4)["estado"] in ("mudanca_detectada","inconclusivo","abster");print("PASS Variância/deriva")
                tab=selecionar(5);click(tab,"Atualizar histórico")
                assert output(5)["planos"][0]["selado"];print("PASS Histórico e versões")
                tab=selecionar(6)
                field=next(c for c in desc(tab) if isinstance(c,ttk.Entry) and not isinstance(c,ttk.Combobox))
                field.insert(0,"janela-prova")
                with patch.object(filedialog,"askopenfilename",return_value=str(F/"plano.json")):click(tab,"Vincular hash do log")
                assert s.evidencias()[0]["estado"]=="nao_verificada";print("PASS Integrações e provas (registro, não execução)")
                if neural:
                    tab=selecionar(7);click(tab,"Estado neural")
                    estado=output(7)
                    assert estado["promovido"] is False
                    if estado["backend"]:
                        from neural_v02 import NeuralStore,fixtures
                        ns=NeuralStore(s.p.parent/(s.p.stem+"-ml")/"neural-v02.sqlite")
                        linhas=list(fixtures(63,[f"layout-{i}" for i in range(12)],36))
                        primeiro=Path(t)/"revisao.json";primeiro.write_text(json.dumps(linhas[0]),encoding="utf8")
                        with patch.object(filedialog,"askopenfilename",return_value=str(primeiro)):
                            click(tab,"Adicionar revisão técnica")
                        assert output(7)["revisoes"]==1
                        for item in linhas[1:]:ns.adicionar(item)
                        click(tab,"Treinar em sombra")
                        assert output(7)["estado"]=="sombra" and output(7)["promovido"] is False
                        # O treino é demonstrado, mas o caso de família fora do treino precisa abster.
                        primeiro.write_text(json.dumps({"familia":"familia-nova","features":linhas[0]["features"]}),encoding="utf8")
                        with patch.object(filedialog,"askopenfilename",return_value=str(primeiro)):
                            click(tab,"Triar JSON")
                        assert output(7)["estado"]=="abstencao" and output(7)["promovido"] is False
                        click(tab,"Estado neural");evidence("PERSUAS-V02-Neural.png")
                        with patch.object(messagebox,"askyesno",return_value=True):click(tab,"Reverter pesos")
                        assert output(7)["sha"] is None and output(7)["revisoes"]==len(linhas)
                        print("PASS Neural, revisão técnica, treino MLP, abstenção fora do suporte e rollback")
                    else:
                        click(tab,"Treinar em sombra")
                        assert output(7)["estado"]=="abstencao"
                        print("PASS Neural em fallback; dependência não configurada")
        finally:root.destroy()


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--gui",action="store_true")
    p.add_argument("--sem-neural",action="store_true")
    p.add_argument("--capturas",type=Path)
    a=p.parse_args()
    if a.gui:
        if a.capturas:a.capturas.mkdir(exist_ok=True)
        gui(a.capturas,not a.sem_neural)
    else:
        suite=unittest.defaultTestLoader.loadTestsFromTestCase(Integracao)
        sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())

