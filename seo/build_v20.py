import re, json, html, sys, pathlib, datetime, urllib.parse
sys.path.insert(0, '/home/claude/seo')
import posts_v20 as P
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
    if p.get('tool'): h = h.replace('</body>', '<script src="/assets/tools.js?v=20261229b" defer></script></body>', 1)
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

f = SITE/'buyer-toolkit/index.html'; t = f.read_text()
def card(after_href, href, title, desc):
    global t
    if f'tk-card" href="{href}"' in t: return
    m = re.search(r'<a class="tk-card" href="%s">.*?</a>' % re.escape(after_href), t, re.S)
    c = m.group(0)
    c2 = c.replace(f'href="{after_href}"', f'href="{href}"')
    c2 = re.sub(r'<span class="tk-t">.*?</span>(?=<span class="tk-d">)', f'<span class="tk-t">{title}</span>', c2, 1, flags=re.S)
    c2 = re.sub(r'<span class="tk-d">.*?</span>', f'<span class="tk-d">{desc}</span>', c2, 1, flags=re.S)
    t = t[:m.end()] + c2 + t[m.end():]
card('/aql-calculator/', '/inspection-report-template/', 'Inspection report template', 'A copy-and-paste report layout: AQL sampling, defect table, measurements, packing and photos.')
card('/inspection-report-template/', '/product-qc-checklists/', 'Product QC checklists', 'What to check and test for towels, rugs, leather goods, shoes, spices, dry fruits, handicrafts and knitwear.')
card('/product-qc-checklists/', '/supplier-audit-checklist/', 'Supplier audit checklist', 'An on-site checklist for Indian factories: registrations, capacity, quality system, working conditions, environment and export record.')
assert 'tk-card" href="/supplier-audit-checklist/"' in t
f.write_text(t)
AU = '<p>Visiting a factory? Use our <a href="/supplier-audit-checklist/">supplier audit checklist</a> for Indian factories: registrations, capacity, quality system, working conditions and export record.</p>'
for rel in ['factory-audit-india','supplier-verification-india','supplier-verification-checklist','quality-inspection-india','indiamart-supplier-verification','inspection-report-template','ethical-sourcing-india']:
    before_cta(rel, AU, '/supplier-audit-checklist/')
WD = '<p>Wood and furniture cluster guides: <a href="/sourcing-from-jodhpur/">sourcing from Jodhpur</a> (solid wood and iron furniture) and <a href="/sourcing-from-saharanpur/">sourcing from Saharanpur</a> (GI-tagged wood carving).</p>'
for rel in ['blog/wooden-handicraft-manufacturers-india','blog/handicrafts-home-decor-from-india-2027','blog/eu-india-fta-handicrafts','blog/brass-handicrafts-moradabad','sourcing-from-jaipur']:
    before_cta(rel, WD, '/sourcing-from-saharanpur/')
TX = '<p>Textile cluster guides: <a href="/sourcing-from-ludhiana/">Ludhiana</a> (woollen knitwear), <a href="/sourcing-from-tiruppur/">Tiruppur</a> (cotton knitwear) and <a href="/sourcing-from-surat/">Surat</a> (polyester and viscose fabrics, embroidery).</p>'
for rel in ['blog/clothing-manufacturers-in-india','blog/clothing-apparel-from-india-2027','blog/india-vs-bangladesh-apparel','buying-house-in-india','blog/eu-india-fta-apparel','sourcing-from-tiruppur']:
    before_cta(rel, TX, '/sourcing-from-ludhiana/')
KJ = '<p>Buying attar, rose water or essential oils? Read our cluster guide to <a href="/sourcing-from-kannauj/">sourcing from Kannauj</a>, India\'s perfume town.</p>'
for rel in ['blog/incense-stick-manufacturers-india','blog/herbs-botanicals-from-india-2027','sourcing-from-kanpur','blog/henna-powder-suppliers-india']:
    before_cta(rel, KJ, '/sourcing-from-kannauj/')
CL3 = '<p>All Indian cluster guides: <a href="/sourcing-from-jaipur/">Jaipur</a> · <a href="/blog/brass-handicrafts-moradabad/">Moradabad</a> · <a href="/sourcing-from-panipat/">Panipat</a> · <a href="/sourcing-from-bhadohi/">Bhadohi</a> · <a href="/sourcing-from-tiruppur/">Tiruppur</a> · <a href="/sourcing-from-agra/">Agra</a> · <a href="/sourcing-from-kanpur/">Kanpur</a> · <a href="/sourcing-from-jodhpur/">Jodhpur</a> · <a href="/sourcing-from-saharanpur/">Saharanpur</a> · <a href="/sourcing-from-ludhiana/">Ludhiana</a> · <a href="/sourcing-from-surat/">Surat</a> · <a href="/sourcing-from-kannauj/">Kannauj</a>.</p>'
for rel in ['sourcing-from-jaipur','sourcing-from-panipat','sourcing-from-bhadohi','sourcing-from-tiruppur','sourcing-from-agra','sourcing-from-kanpur','sourcing-from-jodhpur','sourcing-from-saharanpur','sourcing-from-ludhiana','sourcing-from-surat','sourcing-from-kannauj','buying-agent-in-india']:
    before_cta(rel, CL3, 'All Indian cluster guides')
n = 0
for f in SITE.rglob('*.html'):
    t = f.read_text(); o = t
    t = re.sub(r'\?v=2026\d{4}[a-z]', '?v=20261229b', t)
    t = t.replace('All 21 tools →', 'All 22 tools →').replace('See all 21 tools', 'See all 22 tools').replace('21 free tools for buyers', '22 free tools for buyers')
    if t != o: f.write_text(t); n += 1
print('pages', [p['slug'] for p in P.PAGES], 'files touched', n)
