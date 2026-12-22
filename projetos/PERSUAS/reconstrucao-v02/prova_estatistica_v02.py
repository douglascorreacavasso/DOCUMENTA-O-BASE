"""Regressão local, somente agregados fictícios, unittest da biblioteca padrão."""
import json
import math
from pathlib import Path
import unittest
from estatistica_v02 import avaliar_experimento as ab, avaliar_deriva as deriva, _holm
from copy import deepcopy

BASE=Path(__file__).resolve().parent

def row(name,a,k,b,j,pa=None,pb=None):
    d=dict(estrato=name,a_n=a,a_ok=k,b_n=b,b_ok=j)
    if pa is not None:d.update(placebo_a_ok=pa,placebo_b_ok=pb)
    return d

def exp(*r,**k):
    return {"origem":"sintetica","randomizacao_declarada":True,"estratos":list(r),**k}

def best():
    return exp(row("controle-1",800,380,800,495,400,400),row("controle-2",800,360,800,488,396,395))

class V02(unittest.TestCase):
    def test_fixtures_entry(self):
        for f,fn,expected in [("exemplo_experimento.json",ab,"diferenca_detectada"),("exemplo_deriva.json",deriva,"mudanca_detectada")]:
            case=json.loads((BASE/f).read_text(encoding="utf-8"))
            self.assertEqual(fn(case)["estado"],expected)

    def test_significant_effect_and_placebo(self):
        d=ab(best())
        self.assertEqual(d["estado"],"diferenca_detectada")
        self.assertAlmostEqual(d["principal"]["delta"],0.151875)
        self.assertFalse(d["srm"]["srm_detectado"])
        self.assertEqual(d["placebo"]["estado"],"compatibilidade_dentro_da_margem")
        self.assertGreater(d["principal"]["ic"][0],d["efeito_minimo"])

    def test_reference_normal_null_and_oriented_swap(self):
        d=ab(exp(row("a",100,50,100,60),exigir_placebo=False))
        # Independent closed-form reference: fixed margins N=200, K=110, B=100.
        expected=math.erfc((60-55)/math.sqrt(2*100*.55*.45*(100/199)))
        self.assertAlmostEqual(d["principal"]["p"],expected,places=14)
        self.assertEqual(d["estado"],"inconclusivo")
        self.assertEqual(ab(exp(row("a",300,155,300,155),exigir_placebo=False))["principal"]["p"],1)
        z=ab(exp(row("a",100,60,100,50),exigir_placebo=False))
        self.assertAlmostEqual(d["principal"]["delta"],-z["principal"]["delta"])
        self.assertAlmostEqual(d["principal"]["p"],z["principal"]["p"])

    def test_assignment_srm_with_pooled_balance(self):
        d=ab(exp(row("alto",900,720,100,90),row("baixo",100,20,900,270),exigir_placebo=False))
        self.assertEqual(d["srm"]["global"]["p"],1.0)
        self.assertTrue(d["srm"]["srm_detectado"])
        self.assertTrue(d["principal"]["inversao_sinal"])
        self.assertAlmostEqual(d["principal"]["delta"],.1)
        self.assertAlmostEqual(d["principal"]["delta_bruto"],-.38)
        self.assertIn("desequilibrio_de_alocacao",d["motivos"])
        self.assertEqual(d["estado"],"abster")

    def test_declared_unequal_assignment(self):
        d=ab(exp(row("2x1",400,200,800,500),fracao_esperada_b=2/3,exigir_placebo=False))
        self.assertFalse(d["srm"]["srm_detectado"])

    def test_aggregate_placebo_cancellation_not_exoneration(self):
        d=ab(exp(row("A",600,265,600,380,200,390),row("B",600,265,600,380,390,200)))
        self.assertAlmostEqual(d["placebo"]["delta"],0)
        self.assertEqual(d["placebo"]["estado"],"sinal_material")
        self.assertEqual(d["estado"],"abster")

    def test_placebo_missing_or_unproven(self):
        x=best()
        for r in x["estratos"]:
            r.pop("placebo_a_ok");r.pop("placebo_b_ok")
        self.assertIn("placebo_ausente",ab(x)["motivos"])
        d=ab(exp(row("A",60,26,60,45,30,30)))
        self.assertEqual(d["placebo"]["estado"],"inconclusivo")
        self.assertIn("placebo_inconclusivo",d["motivos"])

    def test_nonrandomized(self):
        x=best();x.update(randomizacao_declarada=False)
        self.assertIn("randomizacao_nao_declarada",ab(x)["motivos"])

    def test_operational_significance(self):
        small=ab(exp(row("A",10000,5000,10000,5160),exigir_placebo=False))
        self.assertLess(small["principal"]["p"],0.05)
        self.assertEqual(small["estado"],"inconclusivo")

    def test_sparse_zero_events_and_no_nan(self):
        d=ab(exp(row("A",100,0,100,0),exigir_placebo=False))
        self.assertIsNone(d["principal"]["p"])
        self.assertIn("estratos_esparsos",d["motivos"])
        json.dumps(d,allow_nan=False)

    def test_validates_payload(self):
        invalid=[{},{"origem":"real","estratos":best()["estratos"]},
                 exp(row("z",0,0,50,20)),exp(row("z",50,60,50,20)),
                 exp(row("z",True,0,50,20)),exp(row("z",50,1,50,20),alpha=float("nan")),
                 exp(row("z",50,1,50,20),alpha=10**1000),
                 exp(row("z",50,1,50,20),randomizacao_declarada="sim"),
                 exp(row("z",50,1,50,20),row("z ",50,2,50,1))]
        partial=best();del partial["estratos"][1]["placebo_b_ok"];invalid.append(partial)
        partial=best();del partial["estratos"][1]["placebo_b_ok"];del partial["estratos"][1]["placebo_a_ok"];invalid.append(partial)
        for x in invalid:
            with self.subTest(index=invalid.index(x)),self.assertRaises(ValueError):ab(x)

    def test_holm_matches_reference_vector(self):
        self.assertEqual(_holm([.01,.04,.03]),[.03,.06,.06])
        self.assertEqual(_holm([.01,None,.03]),[.03,None,.06])

    def test_deriva(self):
        x=dict(origem="sintetica",periodos=[
            dict(periodo="ref",n=950,ok=480),dict(periodo="largura",n=950,ok=651),
            dict(periodo="equivalente",n=950,ok=480),dict(periodo="pouca_amostra",n=12,ok=3)])
        a=deriva(x)
        self.assertEqual(a["estado"],"mudanca_detectada")
        self.assertEqual(a["referencia"],"ref")
        self.assertEqual([y["estado"] for y in a["comparacoes"]],["mudanca_detectada","inconclusivo","abster"])
        self.assertEqual(a["n_validas"],2)
        self.assertGreaterEqual(a["comparacoes"][0]["p_holm"],a["comparacoes"][0]["p"])
        x["periodos"]=[x["periodos"][0],x["periodos"][2]]
        self.assertEqual(deriva(x)["estado"],"inconclusivo")
        x["periodos"][1]["ok"]=951
        with self.assertRaises(ValueError):deriva(x)

    def test_rejects_unsafe_limits(self):
        with self.assertRaises(ValueError):ab(exp(*[row(str(i),40,10,40,15) for i in range(21)]))
        with self.assertRaises(ValueError):deriva({"origem":"desconhecida","periodos":[]})

if __name__ == "__main__":unittest.main(verbosity=2)
