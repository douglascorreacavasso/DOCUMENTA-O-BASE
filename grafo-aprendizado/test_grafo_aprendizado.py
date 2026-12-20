import json, os, tempfile, threading, unittest
from grafo_aprendizado import GrafoAprendizado, wilson, SCHEMA_MNEMOS


class TestGrafo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.arq = os.path.join(self.tmp, "sub", "grafo.sqlite")
        self.g = GrafoAprendizado(self.arq, "TESTE")

    def tearDown(self):
        self.g.fechar()

    def test_registra_e_soma_pesos(self):
        self.g.registrar("inicio", "abrir", "editor", True)
        self.g.registrar("inicio", "abrir", "editor", True)
        self.g.registrar("inicio", "abrir", "erro", False)
        a = {(x["acao"], x["destino"]): x for x in self.g.arestas("inicio")}
        self.assertEqual(a[("abrir", "editor")]["acertos"], 2)
        self.assertEqual(a[("abrir", "erro")]["erros"], 1)
        self.assertEqual(self.g.estatisticas(), {"estados": 3, "acoes": 1, "arestas": 2, "eventos": 3})

    def test_sugere_pela_confianca(self):
        for _ in range(20):
            self.g.registrar("s", "confiavel", "t", True)
        self.g.registrar("s", "sorte", "t", True)
        for _ in range(5):
            self.g.registrar("s", "ruim", "t", False)
        sug = self.g.sugerir("s", limite=3)
        self.assertEqual([x["acao"] for x in sug], ["confiavel", "sorte", "ruim"])
        self.assertGreater(sug[0]["nota"], sug[1]["nota"])
        self.assertEqual(sug[2]["nota"], 0.0)
        self.assertEqual(self.g.sugerir("s", minimo=0.5)[0]["acao"], "confiavel")
        self.assertEqual(self.g.sugerir("desconhecido"), [])

    def test_probabilidade_laplace(self):
        self.assertAlmostEqual(self.g.probabilidade("x", "y"), 0.5)
        self.g.registrar("x", "y", "z", True)
        self.assertAlmostEqual(self.g.probabilidade("x", "y"), 2 / 3)

    def test_persistencia_entre_aberturas(self):
        self.g.registrar("a", "b", "c", True)
        self.g.fechar()
        g2 = GrafoAprendizado(self.arq, "TESTE")
        self.assertEqual(g2.estatisticas()["eventos"], 1)
        self.g = g2

    def test_evento_idempotente(self):
        self.g.registrar("a", "b", "c", True, evento_id="e1")
        self.g.registrar("a", "b", "c", True, evento_id="e1")
        self.assertEqual(self.g.arestas()[0]["acertos"], 1)

    def test_validacao(self):
        with self.assertRaises(ValueError):
            self.g.registrar("", "b", "c", True)
        with self.assertRaises(ValueError):
            self.g.registrar("a", "b", "c", True, peso=0)
        with self.assertRaises(ValueError):
            GrafoAprendizado(":memory:", "")

    def test_exporta_formato_mnemos(self):
        self.g.registrar("a", "b", "c", False, contexto={"tela": 1})
        ev = self.g.exportar_mnemos()[0]
        for k in ("project", "task", "schema_id", "x", "y", "event_id", "source"):
            self.assertIn(k, ev)
        self.assertEqual(ev["schema_id"], SCHEMA_MNEMOS)
        self.assertIs(ev["y"], False)
        self.assertEqual(ev["x"]["contexto"], {"tela": 1})
        json.dumps(ev)

    def test_json_ida_e_volta(self):
        self.g.registrar("a", "b", "c", True)
        self.g.registrar("a", "b", "d", False)
        dados = json.loads(json.dumps(self.g.exportar_json()))
        g2 = GrafoAprendizado(":memory:", "OUTRO")
        self.assertEqual(g2.importar_json(dados), 2)
        self.assertEqual(g2.importar_json(dados), 0)
        self.assertEqual(g2.arestas(), self.g.arestas())

    def test_concorrencia(self):
        def trabalho():
            for _ in range(50):
                self.g.registrar("a", "b", "c", True)
        ts = [threading.Thread(target=trabalho) for _ in range(4)]
        [t.start() for t in ts]; [t.join() for t in ts]
        self.assertEqual(self.g.arestas()[0]["acertos"], 200)

    def test_wilson(self):
        self.assertEqual(wilson(0, 0), 0.0)
        self.assertLess(wilson(1, 1), wilson(100, 100))


if __name__ == "__main__":
    unittest.main()
