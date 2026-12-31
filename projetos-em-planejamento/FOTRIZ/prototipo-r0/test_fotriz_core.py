import unittest,copy,json
from fotriz_core import compile_series,checkpoint,simulate,convergence,digest
H=lambda c:c*64
R=lambda workers=1,cpu=1,ram=256,vram=0:{'workers':workers,'cpu':cpu,'ram_mb':ram,'vram_mb':vram}
def cap(name,ports,out,duration=4,**kw):
    return dict(engine=name,version='1.0.0',artifact_sha=digest([name,'source']),contract_sha=digest([name,'contract']),proof_sha=digest([name,'proof']),proof_status='verified',effect='none',ports=ports,output=out,resources=R(),duration=duration,retry_safe=True,**kw)
def stage(id,lane,engine,inputs,timeout=20,max_attempts=2):
    return dict(id=id,lane=lane,capability=engine+'@1.0.0',inputs=inputs,timeout=timeout,max_attempts=max_attempts)
def fixture(workers=2):
    catalog=[cap('analyze',{'x':'sample.v1'},'measure.v1',4),cap('alternative',{'x':'sample.v1'},'proposal.v1',6),cap('check',{'x':'measure.v1'},'report.v1',3),cap('merge',{'a':'report.v1','b':'proposal.v1'},'candidate.v1',2),cap('audit',{'x':'candidate.v1'},'proof.v1',3)]
    spec={'series_id':'synthetic','seed':19,'budget':R(workers,workers,256*workers),'source':{'schema':'sample.v1','sha':H('a')},'stages':[stage('a','laneA','analyze',{'x':'source'}),stage('a_copy','laneB','analyze',{'x':'source'}),stage('b','laneB','alternative',{'x':'source'}),stage('c','laneA','check',{'x':'a'}),stage('d','laneC','merge',{'a':'c','b':'b'}),stage('e','laneC','audit',{'x':'d'})]}
    return spec,catalog
class Fotriz(unittest.TestCase):
    def plan(self,workers=2):
        return compile_series(*fixture(workers))
    def test_parallel_and_sequential(self):
        p=self.plan();r=simulate(p)['state'];s=simulate(self.plan(1))['state']
        self.assertTrue(all(t['status']=='verified' for t in r['tasks'].values()))
        self.assertEqual(r['tasks']['a']['output'],r['tasks']['a_copy']['output'])
        self.assertEqual(sum(x['kind']=='cache_hit' for x in r['events']),1)
        self.assertLess(r['now'],s['now']);self.assertEqual(r['tasks']['e']['output'],s['tasks']['e']['output'])
        self.assertEqual(r['peak']['workers'],2)
        print('SIMULATED',{'parallel_ticks':r['now'],'serial_ticks':s['now'],'peak':r['peak'],'cache_hits':1})
    def test_resume(self):
        p=self.plan();part=simulate(p,stop_at=3);self.assertEqual(part['state']['now'],3)
        self.assertEqual(simulate(p,cp=part),simulate(p))
    def test_checkpoint_tampered(self):
        p=self.plan();cp=checkpoint(p);cp['state']['now']=999
        with self.assertRaisesRegex(ValueError,'checkpoint_tampered'):simulate(p,cp)
    def test_plan_tamper_resume(self):
        p=self.plan();cp=checkpoint(p);p['plan']['budget']['workers']=999
        with self.assertRaisesRegex(ValueError,'plan_tampered'):simulate(p,cp)
    def test_missing_cap(self):
        s,c=fixture();s['stages'][0]['capability']='absent@1'
        with self.assertRaisesRegex(ValueError,'capability_missing'):compile_series(s,c)
    def test_missing_proof(self):
        s,c=fixture();c[0]['proof_status']='unverified'
        with self.assertRaisesRegex(ValueError,'proof_missing'):compile_series(s,c)
    def test_type_mismatch(self):
        s,c=fixture();s['stages'][2]['inputs']={'x':'a'}
        with self.assertRaisesRegex(ValueError,'type_mismatch'):compile_series(s,c)
    def test_cycle(self):
        s,c=fixture();c[0]['ports']={'x':'measure.v1'};s['stages'][0]['inputs']={'x':'a_copy'};s['stages'][1]['inputs']={'x':'a'}
        with self.assertRaisesRegex(ValueError,'cycle_detected'):compile_series(s,c)
    def test_external_denied(self):
        s,c=fixture();c[0]['effect']='external'
        with self.assertRaisesRegex(ValueError,'effect_denied'):compile_series(s,c)
    def test_budget(self):
        s,c=fixture();c[0]['resources']['ram_mb']=9999
        with self.assertRaisesRegex(ValueError,'resource_unsatisfiable'):compile_series(s,c)
    def test_retry(self):
        p=self.plan();s=simulate(p,outcomes={'b':['fail','ok']})['state'];self.assertEqual(s['tasks']['b']['attempts'],2);self.assertEqual(s['tasks']['e']['status'],'verified')
    def test_failed_parent(self):
        p=self.plan();s=simulate(p,outcomes={'b':['fail','bad_schema']})['state'];self.assertEqual(s['tasks']['b']['status'],'failed');self.assertEqual(s['tasks']['d']['status'],'blocked');self.assertEqual(s['tasks']['e']['status'],'blocked')
    def test_timeout(self):
        s,c=fixture();s['stages'][2]['timeout']=2;p=compile_series(s,c);o=simulate(p)['state'];self.assertEqual(o['tasks']['b']['status'],'failed')
        self.assertTrue(any(x.get('reason')=='timeout' for x in o['events']))
    def test_unsafe_retry(self):
        s,c=fixture();c[0]['retry_safe']=False
        with self.assertRaisesRegex(ValueError,'unsafe_retry'):compile_series(s,c)
    def test_100_jobs(self):
        catalog=[cap(f'eng{i}',{'x':'sample.v1'},'output.v1',duration=1+i%5) for i in range(100)]
        spec={'series_id':'stress','seed':21,'budget':R(4,4,1024),'source':{'schema':'sample.v1','sha':H('a')},'stages':[stage(f's{i:03}',f'lane{i%4}',f'eng{i}',{'x':'source'}) for i in range(100)]}
        r=simulate(compile_series(spec,catalog))['state'];serial=copy.deepcopy(spec);serial['budget']=R();b=simulate(compile_series(serial,catalog))['state']
        self.assertEqual(sum(t['status']=='verified' for t in r['tasks'].values()),100)
        self.assertEqual(r['peak']['workers'],4);self.assertEqual(r['peak']['ram_mb'],1024);self.assertLess(r['now'],b['now'])
        print('SIMULATED_100',{'parallel_ticks':r['now'],'serial_ticks':b['now'],'peak':r['peak']})
    def test_gate(self):
        a={'error':.5,'regression':False,'proof_sha':H('a'),'holdout_sha':H('f')};b={'error':.3,'regression':False,'proof_sha':H('b'),'holdout_sha':H('f')}
        self.assertEqual(convergence(a,b)['verdict'],'candidate_for_review');self.assertFalse(convergence(a,b)['promotion_authorized'])
        self.assertEqual(convergence(a,{**b,'regression':True})['verdict'],'baseline_preserved')
        self.assertEqual(convergence(a,{**b,'error':.51})['verdict'],'baseline_preserved')
if __name__=='__main__':unittest.main()
