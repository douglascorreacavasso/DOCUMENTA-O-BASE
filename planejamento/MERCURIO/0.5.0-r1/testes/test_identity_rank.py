import hashlib,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from mercurio.core import Offer,Store,match
from mercurio.identity_rank import SCHEMA,FEATURES,assess,rank_pairs,load_model
ROOT=Path(__file__).resolve().parents[1]
def row(source,key,**fields):
    return dict(source=source,external_id=key,title='Zeta JX cartão compacto 128gb série grafite',
      currency='BRL',price=1,observed_at='2026-01-01T00:00:00Z',brand='Zeta',
      model='JX',variant='grafite',condition='new',unit='1 peça',category='cartão',demo=True)|fields
M=dict(schema=SCHEMA,scope='synthetic_demo',features=list(FEATURES),
       weights=[3]+[0]*len(FEATURES),threshold=.90)

class IdentityRank(unittest.TestCase):
    def test_hard_conflict_same_gtin_and_explicit_measure(self):
        a=Offer.parse(row('A','1',gtin='4006381333931'))
        b=Offer.parse(row('B','2',gtin='4006381333931',variant='prata'))
        self.assertEqual(assess(a,b,M)['decision'],'blocked_conflict')
        c=Offer.parse(row('B','3',title='Zeta JX cartão compacto 256gb série grafite'))
        self.assertFalse(match(a,c)['conflicts'])
        self.assertIn('medida_literal_incompativel:gb',assess(a,c,M)['conflicts'])
    def test_scope_missing_pack_and_near_ties(self):
        a=Offer.parse(row('A','1'))
        x=Offer.parse(row('X','1',unit=''))
        self.assertEqual(assess(a,x,M)['decision'],'abstain')
        g=Offer.parse(row('X','2'))
        h=Offer.parse(row('Y','3'))
        self.assertEqual(assess(a,g,M)['decision'],'candidate_review')
        self.assertTrue(all(v['decision']=='abstain' for v in rank_pairs(a,[g,h],M)))
        with self.assertRaises(ValueError):assess(a,Offer.parse(row('Z','1',demo=False)),M)
    def test_cli_demo_readonly_and_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            db=p/'catalogue.db'
            model=p/'model.json';model.write_text(json.dumps(M))
            s=Store(db)
            try:s.ingest([row('A','1'),row('B','1'),row('C','real',demo=False)])
            finally:s.close()
            old=hashlib.sha256(db.read_bytes()).hexdigest()
            def call(database,with_demo):
                return subprocess.run([sys.executable,'-m','mercurio','--db',str(database),
                  *(['--demo'] if with_demo else []),'rank-identity','--source','A','--id','1','--model',str(model)],
                  cwd=ROOT,capture_output=True,text=True,check=False)
            r=call(db,True)
            self.assertEqual(r.returncode,0,r.stderr)
            out=json.loads(r.stdout)
            self.assertEqual(len(out['matches']),1)
            self.assertEqual(out['matches'][0]['decision'],'candidate_review')
            self.assertFalse(out['automerged'])
            self.assertEqual(hashlib.sha256(db.read_bytes()).hexdigest(),old)
            nonexistent=p/'missing.db'; self.assertEqual(call(nonexistent,False).returncode,2)
            self.assertFalse(nonexistent.exists())
            model.write_text('{"scope":"real"}')
            with self.assertRaises(ValueError):load_model(model)

    def test_legacy_operations_keep_explicit_verdict(self):
        from mercurio.benchmark import evaluate
        with tempfile.TemporaryDirectory() as d:
            base=Path(d); s=Store(base/'old.db')
            try:
                rows=[row('A','a',gtin='4006381333931'),row('B','b',gtin='4006381333931'),
                      row('C','c',gtin='4006381333931',variant='prata')]
                self.assertEqual(s.ingest(rows),3)
                self.assertEqual(s.ingest(rows),0)
                self.assertEqual(len(s.search('JX',demo=True)),3)
                pairs=[{'left':['A','a'],'right':['B','b'],'same':True},
                       {'left':['A','a'],'right':['C','c'],'same':False}]
                out=evaluate(s,pairs,True); self.assertEqual((out['tp'],out['tn']),(1,1))
                p=base/'backup.db';s.backup(p)
                self.assertTrue(p.exists())
            finally:s.close()
