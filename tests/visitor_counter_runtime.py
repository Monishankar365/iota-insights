"""Native Cloudflare runtime smoke test; all counts stay in a temporary local D1."""
import json, os, signal, subprocess, tempfile, time, urllib.request, urllib.error
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NODE=ROOT/'.venv/lib/python3.9/site-packages/playwright/driver/node'
CLI=ROOT/'backend/visitor-counter/node_modules/wrangler/bin/wrangler.js'

def main():
 with tempfile.TemporaryDirectory(prefix='iota-native-counter-') as folder:
  folder=Path(folder)
  # Wrangler's shared sample cf metadata can carry the CLI's low bot score.
  # Override only that synthetic edge signal in this test entry, never production.
  (folder/'entry.js').write_text('import worker from '+json.dumps(str(ROOT/'backend/visitor-counter/entry.js'))+';\nexport default {fetch(request,env){return worker.fetch(new Request(request,{cf:{botManagement:{score:99,verifiedBot:false}}}),env);}};')
  config={'name':'iota-counter-test','main':'entry.js','compatibility_date':'2026-12-01',
   'vars':{'ENABLED':'true','ALLOWED_ORIGINS':'https://iotainsights.org','PREVIEW_ORIGINS':'http://127.0.0.1:8000','COUNTER_TIMEZONE':'America/Chicago'},
   'd1_databases':[{'binding':'DB','database_name':'iota-counter-test','database_id':'00000000-0000-0000-0000-000000000001','migrations_dir':str(ROOT/'backend/visitor-counter/migrations')}],
   'ratelimits':[{'name':'RATE_LIMITER','namespace_id':'101502','simple':{'limit':60,'period':60}}]}
  (folder/'wrangler.json').write_text(json.dumps(config))
  env={**os.environ,'WRANGLER_SEND_METRICS':'false','WRANGLER_HIDE_BANNER':'true'}
  command=[str(NODE),str(CLI),'--config',str(folder/'wrangler.json')]
  subprocess.run(command+['d1','migrations','apply','iota-counter-test','--local','--persist-to',str(folder/'state')],env=env,check=True,stdout=subprocess.DEVNULL)
  proc=None
  def start():
   nonlocal proc
   proc=subprocess.Popen(command+['dev','--local','--port','8789','--persist-to',str(folder/'state')],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
   for _ in range(100):
    if proc.poll() is not None:raise RuntimeError('Local runtime exited')
    try:
     request('/counts');return
    except (urllib.error.URLError,ConnectionError):time.sleep(.1)
   raise RuntimeError('Runtime startup timeout')
  def stop():
   if proc and proc.poll() is None:
    os.killpg(proc.pid,signal.SIGTERM);proc.wait(timeout=10)
  def request(path,method='GET',origin='https://iotainsights.org',ua='Mozilla/5.0'):
   data=json.dumps({'token':'a'*64}).encode() if method=='POST' else None
   r=urllib.request.Request('http://127.0.0.1:8789'+path,method=method,data=data,headers={'Origin':origin,'User-Agent':ua,'Content-Type':'application/json'})
   try:response=urllib.request.urlopen(r,timeout=10)
   except urllib.error.HTTPError as e:response=e
   body=response.read()
   return response.status,json.loads(body) if body else None,response.headers
  try:
   start()
   assert request('/visit','OPTIONS')[0]==204
   assert request('/visit','POST')[1]['currentCount']==1
   assert request('/visit','POST')[1]['currentCount']==1
   assert request('/visit','POST',ua='Googlebot')[0]==204
   assert request('/visit','POST',origin='http://127.0.0.1:8000')[0]==403
   assert request('/counts',origin='http://127.0.0.1:8000')[1]['currentCount']==1
   assert request('/counts',origin='https://invalid.example')[0]==403
   stop();start()
   assert request('/counts')[1]['currentCount']==1
   print('PASS native Cloudflare runtime: D1 persistence after restart, migrations, deduplication, bots, CORS and read-only preview.')
  finally:stop()
if __name__=='__main__':main()
