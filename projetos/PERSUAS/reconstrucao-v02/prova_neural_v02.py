"""Windows proof of actual MNEMOS backend, lifecycle and conservative fallback."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest

from neural_v02 import NeuralStore, fixtures, benchmark

BACKEND=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else None
sys.argv[1:]=[]

class Proof(unittest.TestCase):
    def test_real_reference_and_counterproof(self):
        report=benchmark(BACKEND)
        self.assertEqual(report['estado'],'sombra')
        self.assertEqual(report['reserva']['n'],320)
        self.assertLess(report['reserva']['neural'],report['controle_rotulos_embaralhados'])
        self.assertFalse(report['promovido'])
        Path('benchmark_neural_v02.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')

    def test_replay_integrity_and_rollback(self):
        with tempfile.TemporaryDirectory(dir='.') as tmp:
            db=Path(tmp)/'neural-v02-fixture.sqlite'
            store=NeuralStore(db,BACKEND)
            self.assertTrue(store.status()['backend'])
            self.assertEqual(store.ajustar()['estado'],'abstencao')
            rows=list(fixtures(63,[f'layout-{i}' for i in range(12)],36))
            obj=rows[0]
            with self.assertRaises(ValueError):store.adicionar(obj|{'confirmado':False})
            self.assertTrue(store.adicionar(obj)['adicionado'])
            self.assertTrue(store.adicionar(obj)['duplicado'])
            with self.assertRaises(ValueError):store.adicionar(obj|{'rotulo':1-obj['rotulo']})
            for x in rows[1:]:store.adicionar(x)
            a=store.ajustar()
            self.assertEqual(a['estado'],'sombra')
            self.assertEqual(store.ajustar()['sha'],a['sha'])
            graph=store.grafo()
            self.assertEqual(sum(n['tipo']=='candidato_sombra' for n in graph['nodes']),1)
            self.assertEqual(len(graph['edges']),len(a['familias']))
            example={'familia':'heldout-new','features':rows[0]['features']}
            prediction=store.prever(example)
            self.assertEqual(prediction['estado'],'abstencao')
            self.assertFalse(prediction['promovido'])
            with closing(sqlite3.connect(db)) as c, c:
                c.execute('UPDATE neural_versions SET body=body||? WHERE sha=?',(' ',a['sha']))
            self.assertEqual(store.prever(example)['motivo'],'integridade')
            with closing(sqlite3.connect(db)) as c, c:
                c.execute('UPDATE neural_versions SET body=RTRIM(body) WHERE sha=?',(a['sha'],))
            for x in fixtures(70,['new-family'],36):store.adicionar(x)
            b=store.ajustar()
            self.assertNotEqual(a['sha'],b['sha'])
            self.assertEqual(store.rollback()['sha'],a['sha'])
            self.assertEqual(store.rollback()['sha'],None)
            self.assertEqual(store.status()['revisoes'],len(rows)+36)
            out=store.prever({'familia':'layout-0','features':obj['features']})
            self.assertEqual(out['estado'],'abstencao')
            self.assertFalse(out['promovido'])
            with self.assertRaises(ValueError):store.prever({'familia':'layout-0','features':obj['features'],'texto':'não coletar'})

    def test_no_backend_tampering_or_named_database(self):
        with tempfile.TemporaryDirectory(dir='.') as tmp:
            p=Path(tmp)
            fake=p/'fake.py'
            fake.write_text('raise RuntimeError("NUNCA EXECUTAR")',encoding='utf8')
            s=NeuralStore(p/'neural-v02-fixture.sqlite',fake)
            self.assertFalse(s.status()['backend'])
            with self.assertRaises(ValueError):NeuralStore(p/'central.sqlite')

if __name__=='__main__':
    unittest.main(verbosity=2)

