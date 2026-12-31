import copy, unittest
from research import source_id,canonical,validate,merge,partitions,project_id
def fixture():
 s1='https://example.org/a';s2='https://example.net/b'
 a=source_id(s1);b=source_id(s2)
 p=[{'round':1,'doc':'fixture','legacy_id':'none'}]
 def src(i,url):return dict(id=i,type='source',url=url,label='Fixture',source_ids=[i],provenance=p,evidence_status='source_reference')
 h=dict(id='hypothesis:h',type='hypothesis',text='unproven',source_ids=[a],evidence_status='hypothesis_not_validated',provenance=p)
 t=dict(id='test:t',type='test',text='unexecuted',source_ids=[a],evidence_status='not_run',provenance=p)
 c=dict(id='claim:c',type='claim',text='source reports X',source_ids=[a,b],evidence_status='source_report',provenance=p)
 e=dict(id='edge:1',source='claim:c',target=b,relation='supported_by',evidence_source_ids=[b],evidence_status='source_report',provenance=p)
 e2=dict(id='edge:2',source=b,target='claim:c',relation='fundamenta',evidence_source_ids=[a],evidence_status='source_report',provenance=p)
 return [src(a,s1),src(b,s2),h,t,c],[e,e2]
class QA(unittest.TestCase):
 def test_valid(self):
  n,e=fixture();self.assertEqual(len(validate(n,e)),5)
 def test_alias_utm(self):
  self.assertEqual(source_id('HTTPS://EXAMPLE.org/a?hl=en&utm_source=x#one'),source_id('https://example.org/a/'))
 def test_content_query_retained(self):
  self.assertNotEqual(source_id('https://example.org/a?id=1'),source_id('https://example.org/a?id=2'))
 def test_credential_url_rejected(self):
  with self.assertRaises(ValueError):canonical('https://user:secret@example.org')
 def test_co_citation_and_inverse(self):
  n,e=fixture();g,s=partitions(n,e);self.assertEqual(len(g),1);self.assertEqual(len({v['split'] for v in s}),1)
 def test_no_hypothesis_promotion(self):
  n,e=fixture();e[0]['source']='hypothesis:h'
  with self.assertRaises(ValueError):validate(n,e)
 def test_no_test_promotion(self):
  n,e=fixture();n[3]['evidence_status']='source_report'
  with self.assertRaises(ValueError):validate(n,e)
 def test_dangling_source(self):
  n,e=fixture();n[4]['source_ids']=['source:missing']
  with self.assertRaises(ValueError):validate(n,e)
 def test_dangling_edge(self):
  n,e=fixture();e[0]['target']='claim:missing'
  with self.assertRaises(ValueError):validate(n,e)
 def test_duplicate_node(self):
  n,e=fixture()
  with self.assertRaises(ValueError):validate(n+[n[0]],e)
 def test_duplicate_edge(self):
  n,e=fixture()
  with self.assertRaises(ValueError):validate(n,e+[e[0]])
 def test_unknown_relation(self):
  n,e=fixture();e[0]['relation']='invented'
  with self.assertRaises(ValueError):validate(n,e)
 def test_invalid_provenance(self):
  n,e=fixture();e[0]['provenance']=[{'round':1}]
  with self.assertRaises(ValueError):validate(n,e)
 def test_unknown_alias(self):
  n,e=fixture()
  with self.assertRaises(ValueError):partitions(n,e,[['source:missing',n[0]['id']]])
 def test_merge_preserves_provenance(self):
  n,e=fixture();x=copy.deepcopy(n[0]);x['provenance']=[dict(round=2,doc='second')]
  nn,ee=merge(n+[x],e);self.assertEqual(len(nn),5);self.assertEqual(len(nn[0]['provenance']),2)
 def test_collision(self):
  n,e=fixture();x=dict(n[4],text='different')
  with self.assertRaises(ValueError):merge(n+[x],e)
 def test_project_scope_shared_source(self):
  from project import project_view
  n,e=fixture();p=n[0]['provenance'];a=n[0]['id'];
  for q in ('a','b'):
   pr='project:'+q;h='hypothesis:'+q;
   n.extend([dict(id=pr,type='project',label=q,source_ids=[a],evidence_status='metadata',provenance=p),dict(id=h,type='hypothesis',project_id=pr,text=q,source_ids=[a],evidence_status='hypothesis_not_validated',provenance=p)])
   e.extend([dict(id='edge:'+q,source=h,target=pr,relation='proposed_for',evidence_source_ids=[a],evidence_status='hypothesis_not_validated',provenance=p),dict(id='edge:'+q+'c',source=h,target='claim:c',relation='motivated_by',evidence_source_ids=[a],evidence_status='hypothesis_not_validated',provenance=p)])
  g,s=partitions(n,e);nn,ee,gg,ss=project_view('project:a',n,e,g,s)
  self.assertNotIn('project:b',{x['id'] for x in nn});self.assertNotIn('hypothesis:b',{x['id'] for x in nn})
  self.assertIn('claim:c',{x['id'] for x in nn})
 def test_scope_slug(self):
  self.assertEqual(project_id('CROMAVÉU'),'project:cromaveu')
  self.assertEqual(project_id('OFÍCIO'),'project:oficio-habilidades')
if __name__=='__main__':unittest.main()

