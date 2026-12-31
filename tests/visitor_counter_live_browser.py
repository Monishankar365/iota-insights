"""Read-only live smoke test. Never sends a production /visit request."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def main():
 with sync_playwright() as p:
  browser=p.chromium.launch(channel='chrome',headless=True,timeout=20000)
  context=browser.new_context()
  page=context.new_page();requests=[];errors=[]
  page.on('request',lambda r: requests.append((r.method,r.url)) if '.workers.dev/' in r.url else None)
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://127.0.0.1:8000/about/')
  counter=page.locator('[data-visitor-counter]');counter.wait_for(state='visible',timeout=30000)
  code=page.locator('[data-counter-code]').inner_text()
  assert code.startswith('A') and 'C' in code and code.endswith('G')
  assert page.evaluate('localStorage.getItem("iota-visit-session-v1")') is None
  assert counter.evaluate('e=>e.previousElementSibling.matches(".social-icons")')
  assert page.locator('.footer-bottom [data-visitor-counter]').count()==0
  assert 'Social links to be confirmed.' not in page.inner_text('footer')
  for width in [320,375,768,1440]:
   page.set_viewport_size({'width':width,'height':900})
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
  page.locator('.footer-grid > div').first.screenshot(path=str(ROOT/'test-results/counter-live-footer.png'))
  page.reload();counter.wait_for(state='visible',timeout=15000)
  assert page.locator('[data-counter-code]').inner_text()==code
  for path in ['', 'research/', 'publications/', 'people/', 'people/sanjana-labiba/']:
   page.goto('http://127.0.0.1:8000/'+path)
   assert page.locator('[data-visitor-counter]').count()==0
  assert requests and all(method=='GET' and url.endswith('/counts') for method,url in requests),requests
  assert not errors,errors
  page.goto('http://127.0.0.1:8000/about/');counter.wait_for(state='visible',timeout=15000)
  print(json.dumps({'status':'PASS','code':code,'preview':'http://127.0.0.1:8000/about/','checked':'live CORS/HTTPS, About-only visibility, read-only preview, no storage, mobile reflow, refresh, no page errors'}))
  browser.close()
if __name__=='__main__':main()
