import tempfile
import unittest
from pathlib import Path

import numpy as np

from genesis.physics import DIM, simulate
from genesis.triage_r08 import compare


class TriageTests(unittest.TestCase):
    def setUp(self):
        self.g = np.random.default_rng(9201).uniform(-.65,.65,(12,DIM))

    def test_exact_native_and_preview_finalists(self):
        exact = compare(self.g, mode='exact')
        original = simulate(self.g, 'numpy', 600)
        self.assertEqual(exact['exact_fitness'],original['fitness'])
        res = compare(self.g, mode='preview', budget=4)
        self.assertEqual(len(res['indices']),4)
        self.assertEqual(len(set(res['indices'])),4)
        self.assertEqual(res['fitness_m'],exact['exact_fitness'][res['winner']])

    def test_anchor_and_exact_recheck(self):
        res = compare(self.g, mode='learned', budget=4)
        self.assertEqual(res['mode'],'learned')
        self.assertEqual(len(set(res['indices'])),4)
        self.assertEqual(res['indices'][0],int(np.argmax(simulate(self.g,'numpy',240)['fitness'])))
        self.assertEqual(res['fitness_m'],simulate(self.g,'numpy',600)['fitness'][res['winner']])

    def test_bad_model_and_out_of_support_fall_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'model.json'
            path.write_text('{"schema":0}')
            r = compare(self.g, budget=4, mode='learned', model=path)
            self.assertEqual(r['mode'],'exact')
            self.assertTrue(r['fallback'])
        r=compare(self.g,budget=4,friction=1.95,mode='learned')
        self.assertEqual(r['mode'],'exact')
        self.assertEqual(len(r['indices']),len(self.g))

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            compare(self.g, budget=0)
        with self.assertRaises(ValueError):
            compare(self.g * float('nan'),mode='exact')


if __name__=='__main__':
    unittest.main()
