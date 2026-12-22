import unittest

from temis.stress_synthetic_r08 import fit, predict, diagnose_synthetic_batch


class StressTest(unittest.TestCase):
    def setUp(self):
        self.model=fit((i,'warm',int(i%10==0)) for i in range(200))

    def test_frozen_counts_and_probability(self):
        result=predict(self.model,200,'warm')
        self.assertAlmostEqual(result['p_exceedance'],20.5/201)
        self.assertGreater(result['interval95'][1],.10)
        self.assertLess(result['interval95'][0],.10)
        self.assertEqual(self.model[0]['warm'],[20,200])

    def test_unknown_and_sparse_abstain(self):
        self.assertEqual(predict(self.model,200,'unseen')['mode'],'abstain')
        self.assertEqual(predict(self.model,200,'saturated')['mode'],'abstain')

    def test_time_order_and_validation(self):
        with self.assertRaises(ValueError):
            predict(self.model,199,'warm')
        with self.assertRaises(ValueError):
            fit([(2,'warm',1),(1,'warm',0)])
        with self.assertRaises(ValueError):
            fit([(0,'warm',3)])

    def test_native_nominal_coverage(self):
        r=diagnose_synthetic_batch([1,0]*5+[0]*90)
        self.assertEqual(r['expected'],5)
        self.assertEqual(r['kupiec_lr'],0)
        self.assertEqual(r['transitions'],{'00':90,'01':4,'10':5,'11':0})
        self.assertEqual(diagnose_synthetic_batch([0]*20)['christoffersen_ind_p'],None)
        with self.assertRaises(ValueError):
            diagnose_synthetic_batch([0]*19)


if __name__=='__main__':
    unittest.main()
