import http.client,json,re,sqlite3,subprocess,sys,tempfile,unittest
from pathlib import Path
from cerberus.core import Store
from cerberus.regression_schedule import run

class RegressionScheduleTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);self.root=Path(tmp.name)
        self.store=Store(self.root/'evidence')
    def fixture(self,project,family,fault='none'):
        root=self.root/project;root.mkdir(exist_ok=True)
        geo=root/'mesh.obj';lat=root/'metrics.json';db=root/'book.sqlite'
        size=2+(sum(project.encode())%7)/10
        geo.write_text(f'v 0 0 0\nv {size} 0 0\nv 0 {0 if fault=="mesh" else size} 0\nf 1 2 3\n')
        lat.write_text(json.dumps({'samples':[{'ok':True,'latency_ms':125 if fault=='metrics' else 15+size}]*7}))
        with sqlite3.connect(db) as c:c.execute('CREATE TABLE IF NOT EXISTS estoque(q INTEGER)')
        return {'project':project,'family':family,'controls':[
            {'type':'metrics','values':[str(lat),100,7]},
            {'type':'mesh','values':[str(geo),1,'não']},
            {'type':'persistence','values':[str(db)]}]}
    def test_holdout_by_project_and_time(self):
        for i in range(8):
            family,fault=('geometria','mesh') if i<3 else ('monitoramento','metrics')
            self.store.save(run(self.fixture(f'treino-{i}',family,fault),self.store,'default'))
        metrics={'default':[],'historical':[],'contextual':[]}
        for i in range(6):
            family,fault=('geometria','mesh') if i<3 else ('monitoramento','metrics')
            d=self.fixture(f'holdout-{i}',family,fault)
            orders=[]
            for mode in metrics:
                r=run(d,self.store,mode);metrics[mode].append(r['first_fail_at'])
                self.assertEqual(r['status'],'REPROVADO')
                self.assertEqual(len(r['outcomes']),3)
                self.assertTrue(any(x['status']=='NOT_RUN' for x in r['results']))
                orders.append({(x['id'],x['status'],x['required']) for x in r['results']})
            self.assertEqual(orders[0],orders[1]);self.assertEqual(orders[1],orders[2])
        self.assertEqual(metrics['default'],[2,2,2,1,1,1])
        self.assertEqual(metrics['historical'],metrics['default'])
        self.assertEqual(metrics['contextual'],[1]*6)
        print('CERBERUS_HOLDOUT',metrics)

    def test_loopback_reports_complete_runs(self):
        d=self.fixture('sem-historico','geometria')
        with subprocess.Popen([sys.executable,'-m','cerberus.studio','--home',str(self.root/'studio'),'--no-browser'],
                              stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True) as app:
            try:
                port,token=re.search(r':(\d+)/#(\S+)',app.stdout.readline()).groups()
                c=http.client.HTTPConnection('127.0.0.1',int(port),timeout=15)
                c.request('POST','/api/action',json.dumps({'action':'regression_schedule','manifest':d}),
                          {'Content-Type':'application/json','X-Cerberus-Token':token})
                r=c.getresponse();self.assertEqual(r.status,200)
                body=json.loads(r.read())
                self.assertEqual(body['status'],'INCONCLUSIVO')
                self.assertEqual(len(body['outcomes']),3)
                self.assertTrue(Path(body['report_path']).is_file())
                self.assertTrue(all(x['support']==0 for x in body['plan']))
                c.close()
            finally:app.terminate();app.wait(timeout=10)
