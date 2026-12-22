import re, json, html, sys, pathlib, datetime, urllib.parse
sys.path.insert(0, '/home/claude/seo')
import posts_v18 as P
import build_posts_v2 as BP
SITE = pathlib.Path('/home/claude/site3'); BASE = 'https://teakandtidesourcing.com'
TODAY = datetime.date.today().isoformat()
e = lambda s: html.escape(s, quote=True)
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s)).strip()
def wa(t): return 'https://wa.me/917042367845?text=' + urllib.parse.quote('Hello Teak & Tide, ' + t)
AUTH = {"@type":"Person","name":"Ashu Kumar Dhakre","alternateName":["Ashu Dhakre","Ashu Kumar"],"jobTitle":"Founder, Teak & Tide Sourcing","url":"https://about.me/ashudhakre","sameAs":["https://www.linkedin.com/in/ashu-kumar-36b432451","https://about.me/ashudhakre","https://www.quora.com/profile/Ashu-Dhakre","https://www.youtube.com/@teaktidesourcingagency"]}
OLD = '"author": {"@type": "Person", "name": "Ashu Kumar Dhakre", "alternateName": ["Ashu Dhakre", "Ashu Kumar"], "jobTitle": "Founder, Teak & Tide Sourcing"}'
SA = '<div class="short-answer" style="margin:18px 0 26px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> '
QI = SITE/'quality-inspection-india/index.html'
TPL = QI.read_text()
NEWSVC = []

for p in P.PAGES:
    assert len(p['seo_title']) <= 60 and len(p['desc']) <= 155, p['slug']
    assert not (SITE/p['slug']).exists(), 'exists ' + p['slug']
for b in P.POSTS:
    assert len(b['seo_title']) <= 60 and len(b['desc']) <= 155, b['slug']
    assert not (SITE/'blog'/b['slug']).exists(), 'exists ' + b['slug']

rel_m = re.search(r'<p style="margin-top:28px;font-size:15px"><strong>Related:</strong>.*?</p>', TPL)
FA = '<a href="/factory-audit-india/">Factory audit in India</a>'
assert FA in rel_m.group(0)
REL = '<p style="margin-top:28px;font-size:15px"><strong>Related:</strong> <a href="/cbm-calculator/">CBM calculator</a> · <a href="/landed-cost-calculator/">Landed cost calculator</a> · <a href="/free-tools/">All free calculators</a> · <a href="/buyer-toolkit/">Buyer Toolkit</a> · <a href="/import-duty-checker/">Import duty checker</a> · <a href="/sourcing-agent-in-india/">Sourcing agent in India</a></p>'

def build_page(p):
    url = f'{BASE}/{p["slug"]}/'
    h = TPL
    h = re.sub(r'<title>.*?</title>', f'<title>{e(p["seo_title"])}</title>', h, count=1)
    for k in ('name="description"', 'property="og:description"'):
        h = re.sub(r'<meta ' + k + r' content="[^"]*">', f'<meta {k} content="{e(p["desc"])}">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(p["seo_title"])}">', h, count=1)
    h = h.replace(f'{BASE}/quality-inspection-india/', url).replace('window.PAGE_VIEW="lp-inspection"', f'window.PAGE_VIEW="{p["view"]}"')
    h = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "VideoObject".*?</script>', '', h, flags=re.S)
    h = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"(Article|Service)".*?</script>', '', h, flags=re.S)
    qs = re.findall(r'<details><summary>(.*?)</summary><div class="ans"><p>(.*?)</p></div></details>', p["body"], re.S)
    faq = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in qs]}, ensure_ascii=False, separators=(',',':')) + '</script>'
    h = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?</script>', '', h, flags=re.S)
    art = {"@context":"https://schema.org","@type":"Article","headline":p["h1"],"description":p["desc"],"datePublished":TODAY,"dateModified":TODAY,"mainEntityOfPage":url,"author":AUTH,"publisher":{"@type":"Organization","name":"Teak & Tide Sourcing","logo":{"@type":"ImageObject","url":f"{BASE}/logo.webp"}}}
    svc = {"@context":"https://schema.org","@type":"Service","name":p["crumb"],"serviceType":p["crumb"],"areaServed":"Worldwide","url":url,"provider":{"@type":"Organization","name":"Teak & Tide Sourcing","url":BASE+"/"}}
    h = h.replace('</head>', faq + ''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in (art, svc)) + '</head>', 1)
    block = f'''<div data-view="{p["view"]}" class="on">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / {e(p["crumb"])}</div><span class="eyebrow">{e(p["eyebrow"])}</span><h1>{e(p["h1"])}</h1><p>{e(p["sub"])}</p></div></section>
  <section class="block"><div class="wrap article">
    {p["intro"]}
    {SA}{p["short"]}</div>
{p["body"]}
    <div class="cta-inline"><strong>Send us your requirement</strong><p>Tell us the product, quantity and destination. We reply within one business day.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">Get a quote</a><a class="btn btn-ghost" href="{wa(p["wa_text"])}" target="_blank" rel="noopener">WhatsApp us</a></div></div>
    {P.rel(*p['rel'])}
  </div></section>
</div>'''
    h = re.sub(r'<div data-view="lp-inspection" class="on">.*?\n</div>\n', lambda m: block + '\n', h, count=1, flags=re.S)
    assert 'lp-inspection' not in h and 'VideoObject' not in h and h.count('<h1') == 1 and h.count('"FAQPage"') == 1 and h.count('short-answer') == 1, p["slug"]
    if p.get('tool'): h = h.replace('</body>', '<script src="/assets/tools.js?v=20261222b" defer></script></body>', 1)
    d = SITE/p["slug"]; d.mkdir(exist_ok=True); (d/'index.html').write_text(h)

for p in P.PAGES: build_page(p)

for b in P.POSTS:
    BP.build(b)
    f = SITE/'blog'/b['slug']/'index.html'; s = f.read_text()
    s = s.replace(OLD, '"author": ' + json.dumps(AUTH, ensure_ascii=False))
    qs = re.findall(r'<details><summary>(.*?)</summary><div class="ans"><p>(.*?)</p></div></details>', b['body'], re.S)
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in qs]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?</script>', '', s, flags=re.S)
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False, separators=(',',':')) + '</script></head>', 1)
    m = re.search(r'<p class="post-meta">.*?</p>', s)
    s = s[:m.end()] + '\n    ' + SA + html.escape(b['short'], quote=False) + '</div>' + s[m.end():]
    assert s.count('"FAQPage"') == 1 and s.count('<h1') == 1 and s.count('short-answer') == 1, b['slug']
    f.write_text(s)
BP.add_cards(P.POSTS)
BP.add_sitemap([f'/{p["slug"]}/' for p in P.PAGES] + [f'/blog/{b["slug"]}/' for b in P.POSTS])

# ---- app.js ----
a = SITE/'assets/app.js'; s = a.read_text()
for p in P.PAGES:
    v = p["view"]
    if f'"{v}"' in s: continue
    s = s.replace('var PATHS = {', f'var PATHS = {{"{v}": "/{p["slug"]}/", ', 1).replace('var VIEWS = [', f'var VIEWS = ["{v}", ', 1)
    s = s.replace('var NAV = {', f'var NAV = {{ "{v}": "", ', 1).replace('var TITLES = {', f'var TITLES = {{ "{v}": {json.dumps(p["seo_title"])}, ', 1)
for b in P.POSTS:
    v = b["view"]
    if f'"{v}"' in s: continue
    s = s.replace('var PATHS = {', f'var PATHS = {{"{v}": "/blog/{b["slug"]}/", ', 1).replace('var VIEWS = [', f'var VIEWS = ["{v}", ', 1)
    s = s.replace('var NAV = {', f'var NAV = {{ "{v}": "blog", ', 1).replace('var TITLES = {', f'var TITLES = {{ "{v}": {json.dumps(b["seo_title"])}, ', 1)
    s = s.replace('var POSTS = [\n', f'var POSTS = [\n  {{ id: "{v}", tag: "{b["tag"]}", title: {json.dumps(b["title"])}, text: {json.dumps(b["card"])}, mins: {b["mins"]} }},\n', 1)
a.write_text(s)

# ---- links from hubs and related pages ----
def edit(rel, k, new, mark):
    f = SITE/rel/'index.html'; t = f.read_text()
    if mark in t.split('<footer')[0]: return
    assert k in t, (rel, k); t = t.replace(k, new, 1); f.write_text(t)
CB = '<div class="cta-inline">'
def before_cta(rel, html_, mark): edit(rel, CB, html_ + '\n    ' + CB, mark)
CMP = '<p>More country comparisons: <a href="/blog/india-vs-bangladesh-apparel/">India vs Bangladesh for apparel</a> and <a href="/blog/india-vs-turkey-rugs-apparel/">India vs Turkey for rugs and apparel</a>.</p>'
for rel in ['blog/india-vs-vietnam-home-textiles','china-plus-one-sourcing-india','blog/clothing-manufacturers-in-india','blog/clothing-apparel-from-india-2027','blog/sourcing-from-india-vs-china','buying-house-in-india']:
    before_cta(rel, CMP, '/blog/india-vs-bangladesh-apparel/')
for rel in ['blog/rug-dhurrie-manufacturers-india','blog/home-textiles-rugs-from-india-2027']:
    before_cta(rel, '<p>Comparing countries for rugs? Read <a href="/blog/india-vs-turkey-rugs-apparel/">India vs Turkey: handmade vs machine-made rugs</a>.</p>', '/blog/india-vs-turkey-rugs-apparel/')
for rel in ['blog/moq-indian-suppliers-guide','blog/payment-terms-with-indian-suppliers','ddp-shipping-from-india','incoterms-cost-comparison','supplier-quote-comparison','import-duty-checker']:
    before_cta(rel, '<p>Work out your shipment with the <a href="/cbm-calculator/">CBM calculator</a> and the <a href="/landed-cost-calculator/">landed cost calculator</a>.</p>', '/landed-cost-calculator/')
# free-tools hub: GSM gets its own page
f = SITE/'free-tools/index.html'; t = f.read_text()
if '/gsm-calculator/' not in t:
    t = t.replace('<h2>GSM calculator (fabric and towel weight)</h2>', '<h2>GSM calculator (fabric and towel weight)</h2>\n      <p class="tool-note"><a href="/gsm-calculator/">Open the full GSM calculator page</a> with typical ranges, oz/yd² and how to write a GSM spec. Also new: the <a href="/unit-price-converter/">unit price converter</a>.</p>', 1)
    assert t.count('/gsm-calculator/') == 1; f.write_text(t)
# buyer toolkit hub cards (clone existing cards)
f = SITE/'buyer-toolkit/index.html'; t = f.read_text()
def card(after_href, href, title, desc):
    global t
    if f'href="{href}"' in t: return
    m = re.search(r'<a class="tk-card" href="%s">.*?</a>' % re.escape(after_href), t, re.S)
    c = m.group(0)
    c2 = c.replace(f'href="{after_href}"', f'href="{href}"')
    c2 = re.sub(r'<span class="tk-t">.*?</span>(?=<span class="tk-d">)', f'<span class="tk-t">{title}</span>', c2, 1, flags=re.S)
    c2 = re.sub(r'<span class="tk-d">.*?</span>', f'<span class="tk-d">{desc}</span>', c2, 1, flags=re.S)
    t = t[:m.end()] + c2 + t[m.end():]
card('/cbm-calculator/', '/gsm-calculator/', 'GSM calculator', 'Check fabric and towel weight from a sample, convert GSM to oz/yd² and write a GSM spec.')
card('/landed-cost-calculator/', '/unit-price-converter/', 'Unit price converter', 'Put quotes per kg, lb, tonne, quintal, metre, yard, sq ft or dozen on the same unit, and convert rupee prices.')
card('/supplier-verification-checklist/', '/rfq-template-indian-suppliers/', 'RFQ template', 'A copy-and-paste request for quotation that gets Indian suppliers to quote on the same basis.')
assert all(f'href="{u}"' in t for u in ('/gsm-calculator/','/unit-price-converter/','/rfq-template-indian-suppliers/'))
f.write_text(t)
CMP_C = '<p>Buying for Canada? See <a href="/sourcing-from-india-for-canadian-buyers/">sourcing from India for Canadian buyers</a>: CARM, duty by category and what the CEPA changes.</p>'
for rel in ['blog/import-from-india-to-canada','blog/products-to-import-from-india-to-canada-2027','sourcing-from-india-for-usa-buyers']:
    before_cta(rel, CMP_C, '/sourcing-from-india-for-canadian-buyers/')
CL = '<p>Cluster guides: <a href="/sourcing-from-jaipur/">sourcing from Jaipur</a> (block print, blue pottery, gemstones) and <a href="/sourcing-from-panipat/">sourcing from Panipat</a> (rugs, blankets, recycled textiles).</p>'
for rel in ['blog/rug-dhurrie-manufacturers-india','blog/cushion-cover-manufacturers-india','blog/towel-bedsheet-manufacturers-india','blog/wooden-handicraft-manufacturers-india','blog/brass-handicrafts-moradabad','blog/home-textiles-rugs-from-india-2027','blog/handicrafts-home-decor-from-india-2027']:
    before_cta(rel, CL, '/sourcing-from-panipat/')
RQ = '<p>Getting quotes? Use our <a href="/rfq-template-indian-suppliers/">RFQ template for Indian suppliers</a> and put every quote on one unit with the <a href="/unit-price-converter/">unit price converter</a>.</p>'
for rel in ['supplier-quote-comparison','blog/moq-indian-suppliers-guide','blog/payment-terms-with-indian-suppliers','blog/how-to-find-suppliers-in-india','supplier-verification-checklist']:
    before_cta(rel, RQ, '/rfq-template-indian-suppliers/')
n = 0
for f in SITE.rglob('*.html'):
    t = f.read_text(); o = t
    t = re.sub(r'\?v=2026\d{4}[a-z]', '?v=20261222b', t)
    if t != o: f.write_text(t); n += 1
print('pages', [p['slug'] for p in P.PAGES], 'posts', [b['slug'] for b in P.POSTS], 'files touched', n)
