import unittest
from pathlib import Path
from unittest.mock import patch
import io
from qualidade_v02 import auditar_documento, comparar_documentos, contraste_cores, LIMIT

BOM = b'<!DOCTYPE html><html lang="pt-BR"><head><title>Fixture</title></head><body><main><h1 id="inicio">Ficha</h1><img src="https://invalid.example/x" alt=""><a href="#inicio">Topo</a><p aria-describedby="inicio">Uma nota</p></main><script>throw 9</script></body></html>'
RUIM = b'<html><head></head><body><main><main><h2 id="a">Um</h2><h3 id="a">Dois</h3><img src="sumiu.png" width="0"><a href="#x">Link</a><a href="../fora">Fora</a><p aria-labelledby="x">Teste</p></main></main></body></html>'

class Auditoria(unittest.TestCase):
    def with_files(self,a=BOM,b=RUIM):
        self.enterContext(patch.object(Path,"is_file",return_value=True))
        self.enterContext(patch.object(Path,"is_symlink",return_value=False))
        if hasattr(Path,"is_junction"):
            self.enterContext(patch.object(Path,"is_junction",return_value=False))
        self.enterContext(patch.object(Path,"exists",return_value=False))
        self.enterContext(patch.object(Path,"open",autospec=True,side_effect=lambda p,*_:io.BytesIO(a if p.stem=="a" else b)))

    def test_controle_sem_falso_positivo(self):
        self.with_files()
        r=auditar_documento("a.html")
        self.assertEqual(r["achados"],[])
        self.assertEqual(r["metricas"]["imagens_alt_vazio"],1)
        self.assertEqual(r["metricas"]["refs_externas_nao_abertas"],1)
        self.assertEqual(r["metricas"]["palavras"],4)

    def test_diagnosticos_objetivos(self):
        self.with_files()
        r=comparar_documentos("a.html","b.html")
        self.assertEqual({f["codigo"] for f in r["b"]["achados"]},
            {"html_sem_lang_no_markup","html_sem_title_no_markup","multiplos_main_revisar_visibilidade",
             "id_duplicado","imagem_sem_alt","dimensao_atributo_width_nao_positiva_ou_nao_inteira",
             "aria_referencia_sem_id_ou_alvo_dinamico","ancora_sem_id_ou_alvo_dinamico","referencia_local_ausente"})
        self.assertEqual(r["b"]["metricas"]["refs_fora_da_pasta_nao_abertas"],1)
        self.assertFalse(r["diferencas"]["ordem_titulos_igual"])

    def test_base_e_subpastas_nao_abertos(self):
        self.with_files(a=b'<html lang="x"><title>a</title><base href="https://invalid.example"><a href="#missing">Link</a><img alt="" src="assets/a.png">')
        r=auditar_documento("a.html")
        self.assertEqual(r["achados"],[])
        self.assertEqual(r["metricas"]["refs_nao_verificadas_base_html"],2)

    def test_texto_e_html_sem_comparacao_enganosa(self):
        self.with_files(b=b'Ola amigo\n')
        r=comparar_documentos("a.html","b.txt")
        self.assertEqual(set(r["diferencas"]["metricas_b_menos_a"]),{"bytes","linhas"})
        self.assertIsNone(r["diferencas"]["ordem_titulos_igual"])

    def test_limite_e_codificacao(self):
        self.with_files(a=b'\xff',b=b'x'*(LIMIT+1))
        for arquivo in ("a.html","b.txt","b.pdf"):
            with self.subTest(arquivo=arquivo), self.assertRaises(ValueError):
                auditar_documento(arquivo)

    def test_contraste(self):
        self.assertAlmostEqual(contraste_cores("#ffffff","#000000")["razao"],21)
        self.assertAlmostEqual(contraste_cores("#ffffff","#ffffff")["razao"],1)
        self.assertAlmostEqual(contraste_cores("#777777","#ffffff")["razao"],4.478089453577214)
        with self.assertRaises(ValueError):
            contraste_cores("#ffffff00","#ffffff")

    def test_fixtures_locais_reais(self):
        pasta=Path(__file__).parent/"fixtures_quality"
        if not pasta.is_dir():
            self.skipTest("Fixtures em disco nao disponiveis.")
        r=comparar_documentos(pasta/"a.html",pasta/"b.html")
        self.assertEqual(r["a"]["achados"],[])
        self.assertEqual(len(r["b"]["achados"]),9)

if __name__=="__main__":
    unittest.main(verbosity=2)

