#!/usr/bin/env python3
import copy,hashlib,http.client,json,re,subprocess,tempfile,threading,time,unittest
from pathlib import Path
from local_render import RenderQueue,create_server,fixture,Cancelled
from unittest.mock import patch
ROOT=Path(__file__).resolve().parent
class TestRender(unittest.TestCase):
    def test_real_http(self):
        plans=json.loads(subprocess.check_output(['node','ui_plans.cjs'],cwd=ROOT))
        assert plans['p']['plan']['fase']=='R1-UI'
        first_gate=threading.Event();running_gate=threading.Event();release=threading.Event();failed=set()
        def test_fixture(path,cfg,check,progress):
            if cfg['fixture']=='prism' and cfg['seconds']==1 and cfg['crf']==21 and not first_gate.is_set():
                first_gate.set()
                while not release.wait(.02):check()
            if cfg['fixture']=='prism' and cfg['crf']==32 and 'missing' not in failed:
                failed.add('missing');return # Actual FFmpeg fails to open absent frames; fixture only in test.
            if cfg['seconds']==3:
                running_gate.set()
                while True:check();time.sleep(.02)
            fixture(path,cfg,check,progress)
        with tempfile.TemporaryDirectory(prefix='prisma-r3-test-',dir=ROOT) as tmp:
            renders=RenderQueue(Path(tmp)/'jobs',test_fixture)
            server,token=create_server(renders)
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            def req(method,path,body=None,headers=None):
                conn=http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=12)
                h={'X-Prisma-Token':token}
                if body is not None:h['Content-Type']='application/json'
                if headers:h.update(headers)
                conn.request(method,path,json.dumps(body).encode() if body is not None else None,headers=h)
                r=conn.getresponse();data=r.read();kind=r.getheader('Content-Type');conn.close()
                return r.status,(json.loads(data) if kind=='application/json' else data)
            def submit(key,p):return req('POST','/api/jobs',{'idempotency_key':key,'request':p})
            def get(j):return req('GET','/api/jobs/'+j)[1]
            def wait(j,deadline=30):
                trace=[];t=time.monotonic()
                while time.monotonic()-t<deadline:
                    o=get(j);val=(o['state'],o['progress'],o['attempt'])
                    if not trace or trace[-1]!=val:trace.append(val)
                    if o['state'] in ('done','cancelled','error'):return o,trace
                    time.sleep(.04)
                raise RuntimeError('job timeout')
            report={'security':{},'receipts':{},'tests':{},'traces':{}}
            try:
                status,html=req('GET','/');self.assertEqual(status,200);self.assertIn(b'/bridge.js',html);self.assertIn(token.encode(),html)
                for path in ('/app.js','/style.css','/prisma.svg','/bridge.js'):self.assertEqual(req('GET',path)[0],200)
                for label,headers in [('no_token',{'X-Prisma-Token':''}),('cross_origin',{'Origin':'https://example.com'}),('bad_host',{'Host':'evil.example'})]:
                    self.assertEqual(req('GET','/api/jobs',headers=headers)[0],403);report['security'][label]=True
                self.assertEqual(req('GET','/../local_render.py')[0],404);report['security']['path_restricted']=True
                for field,value in [('duration',100),('fixture','/etc/passwd'),('schema','different')]:
                    bad=copy.deepcopy(plans['p']);bad[field]=value
                    self.assertEqual(submit('invalid-0000000000-'+field,bad)[0],409)
                for field,value in [('format','AVI'),('resolution','3840 × 2160'),('fps','120'),('engine','GPU'),('cache','C:/Users/Douglas'),('quality','101'),('command','whoami')]:
                    bad=copy.deepcopy(plans['p']);bad['plan']['draft'][field]=value
                    self.assertEqual(submit('invalid-0000000000-'+field,bad)[0],409)
                self.assertEqual(req('GET','/api/jobs')[1]['jobs'],[]);report['security']['ten_bad_requests_no_jobs']=True
                st,a=submit('prism-job-000000001',plans['p']);self.assertEqual(st,201);self.assertTrue(first_gate.wait(3));aid=a['id']
                st,dup=submit('prism-job-000000001',plans['p']);self.assertEqual((st,dup['id']),(200,aid))
                self.assertEqual(submit('prism-job-000000001',plans['q'])[0],409);report['tests']['idempotent_submit_conflict']=True
                st,b=submit('orbit-job-000000001',plans['q']);self.assertEqual(st,201);bid=b['id'];self.assertEqual(b['state'],'queued')
                self.assertEqual(req('POST','/api/jobs/'+bid+'/cancel',{})[1]['state'],'cancelled')
                self.assertEqual(req('GET','/api/jobs/'+bid+'/output')[0],409)
                st,rb=req('POST','/api/jobs/'+bid+'/retry',{'attempt':1});self.assertEqual((st,rb['id'],rb['attempt']),(200,bid,2))
                self.assertEqual(req('POST','/api/jobs/'+bid+'/retry',{'attempt':1})[0],409)
                release.set()
                a,ta=wait(aid);b,tb=wait(bid);self.assertEqual(a['state'],'done',a);self.assertEqual(b['state'],'done',b)
                self.assertEqual([z['state'] for z in b['history']],['cancelled','done'])
                report['tests']['queued_cancel_retry_same_id']=True
                for label,j,t in [('A',a,ta),('B',b,tb)]:
                    self.assertEqual(j['progress'],100);r=j['receipt'];status,mp4=req('GET','/api/jobs/'+j['id']+'/output')
                    self.assertEqual(status,200);self.assertEqual(hashlib.sha256(mp4).hexdigest(),r['sha256']);self.assertEqual(len(mp4),r['size_bytes'])
                    self.assertTrue(r['decode_verified']);self.assertEqual(r['duration_seconds'],j['config']['seconds'])
                    self.assertEqual(r['frames'],j['config']['seconds']*j['config']['fps'])
                    report['receipts'][label]=r;report['traces'][label]=t
                d=copy.deepcopy(plans['p']);d['plan']['draft']['quality']='0'
                st,c=submit('failure-job-0000001',d);self.assertEqual(st,201);cid=c['id'];c,tc=wait(cid)
                self.assertEqual(c['state'],'error',c);self.assertIn('FFmpeg failed',c['error']);self.assertEqual(req('GET','/api/jobs/'+cid+'/output')[0],409)
                self.assertEqual(req('POST','/api/jobs/'+cid+'/retry',{'attempt':1})[1]['attempt'],2)
                c2,tc2=wait(cid);self.assertEqual(c2['state'],'done',c2)
                self.assertEqual([z['state'] for z in c2['history']],['error','done'])
                report['tests']['real_ffmpeg_error_retry']=True;report['error_receipt']=c['error'];report['receipts']['C_retry']=c2['receipt'];report['traces']['C_error']=tc;report['traces']['C_retry']=tc2
                d=copy.deepcopy(plans['q']);d['duration']=3;st,j=submit('running-cancel-0001',d);self.assertEqual(st,201);jid=j['id']
                self.assertTrue(running_gate.wait(5));self.assertIn(req('POST','/api/jobs/'+jid+'/cancel',{})[1]['state'],('cancelling','cancelled'))
                j,tj=wait(jid);self.assertEqual(j['state'],'cancelled');self.assertEqual(req('GET','/api/jobs/'+jid+'/output')[0],409)
                report['tests']['running_cancel_fixture_phase']=True;report['traces']['D']=tj
                self.assertEqual(len(req('GET','/api/jobs')[1]['jobs']),4);report['tests']['logical_jobs_4_no_duplicates']=True
                report['tests']['actual_r1_state_plan']=True
                report['tests']['output_integrity_decode']=True
                # Preserve only machine-readable proof; temp rendered media gets removed.
                (ROOT/'http-proof.json').write_text(json.dumps(report,indent=2),encoding='utf8')
                print(json.dumps(report,indent=2))
            finally:
                release.set();server.shutdown();server.server_close();thread.join(5);renders.close()
    def test_ffmpeg_child_cancel(self):
        with tempfile.TemporaryDirectory(prefix='prisma-child-test-',dir=ROOT) as tmp:
            r=RenderQueue(Path(tmp)/'jobs')
            pids=[];launched=threading.Event();done=[];original=subprocess.Popen
            def spy(*args,**kwargs):
                p=original(*args,**kwargs);pids.append(p);launched.set();return p
            j={'cancel':threading.Event(),'state':'running','progress':0,'config':{'seconds':3}}
            def work():
                try:r._process(j,[r.ff,'-hide_banner','-nostdin','-loglevel','error','-re','-f','lavfi','-i','color=size=64x64:rate=10','-threads','1','-filter_threads','1','-t','3','-progress','pipe:1','-f','null','-'])
                except Cancelled:done.append('cancelled')
                except Exception as e:done.append(str(e))
            try:
                with patch('local_render.subprocess.Popen',side_effect=spy):
                    t=threading.Thread(target=work);t.start();self.assertTrue(launched.wait(5));time.sleep(.2);j['cancel'].set();t.join(5)
                    self.assertFalse(t.is_alive());self.assertEqual(done,['cancelled']);self.assertEqual(len(pids),1);self.assertIsNotNone(pids[0].poll())
                (ROOT/'child-cancel-proof.json').write_text(json.dumps({'real_ffmpeg_process':True,'scope':'separate 64x64 lavfi test of same subprocess cancellation handler, not render pipeline','cancelled':True,'reaped':True,'returncode':pids[0].returncode},indent=2))
            finally:j['cancel'].set();r.close()
if __name__=='__main__':unittest.main()

