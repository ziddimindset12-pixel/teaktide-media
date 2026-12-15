"""python3 formtest.py <site dir>: each form must POST exactly once. Runs on a local server; POSTs are intercepted, nothing reaches the live site."""
import sys, threading, functools, http.server, urllib.parse
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=sys.argv[1]))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B = f'http://127.0.0.1:{srv.server_port}'
T = [('/contact/', '#quote', 'quote'), ('/supplier-verification-checklist/', '#ck-form', 'checklist'), ('/supplier-registration/', '#sr-form', 'supplier')]
ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    for path, sel, name in T:
        pg = b.new_page(); posts = []
        def h(r):
            q = r.request
            if q.method == 'POST' and q.url.startswith(B): posts.append(urllib.parse.parse_qs(q.post_data or '')); return r.fulfill(status=200, body='OK')
            if not q.url.startswith(B): return r.abort()
            r.continue_()
        pg.route('**/*', h); pg.goto(B + path); pg.wait_for_timeout(500)
        pg.evaluate('''(sel)=>{const f=document.querySelector(sel);f.querySelectorAll('input,select,textarea').forEach(x=>{if(/bot/.test(x.name+x.id)||x.type==='hidden')return;
          if(x.type==='checkbox'){x.checked=true}else if(x.type==='radio'){x.checked=true}else if(x.tagName==='SELECT'){x.selectedIndex=Math.min(1,x.options.length-1)}
          else if(x.type==='email')x.value='test@example.com';else if(x.type==='tel')x.value='+911234567890';else if(x.type==='url')x.value='https://example.com';else if(x.type==='date')x.value='2027-03-01';else if(x.type==='number')x.value='100';else if(/gst/.test(x.id))x.value='07ABCDE1234F1Z5';else if(x.type!=='file')x.value='Test';
          x.dispatchEvent(new Event('input',{bubbles:true}));x.dispatchEvent(new Event('change',{bubbles:true}))})}''', sel)
        pg.locator(sel + ' button[type=submit], ' + sel + ' button:not([type])').first.click(); pg.wait_for_timeout(1500)
        n = [x for x in posts if x.get('form-name') == [name]]
        good = len(posts) == 1 and len(n) == 1; ok &= good
        print('PASS' if good else 'FAIL', sel, 'posts:', len(posts), [x.get('form-name') for x in posts]); pg.close()
    b.close()
sys.exit(0 if ok else 1)
