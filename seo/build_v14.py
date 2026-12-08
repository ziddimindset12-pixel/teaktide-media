import re, json, html, sys, pathlib, datetime, urllib.parse
sys.path.insert(0, '/home/claude/seo')
import posts_v14 as P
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
NEWSVC = [("buying-house-in-india","Buying house in India"),("sourcing-company-in-india","Sourcing company in India"),("factory-audit-india","Factory audit in India")]

for p in P.PAGES:
    assert len(p['seo_title']) <= 60 and len(p['desc']) <= 155, p['slug']
    assert not (SITE/p['slug']).exists(), 'exists ' + p['slug']
for b in P.POSTS:
    assert len(b['seo_title']) <= 60 and len(b['desc']) <= 155, b['slug']
    assert not (SITE/'blog'/b['slug']).exists(), 'exists ' + b['slug']

rel_m = re.search(r'<p style="margin-top:28px;font-size:15px"><strong>Related:</strong>.*?</p>', TPL)
REL = rel_m.group(0).replace('<a href="/supplier-verification-india/">Supplier verification India</a>',
      '<a href="/supplier-verification-india/">Supplier verification India</a> · <a href="/quality-inspection-india/">Pre-shipment inspection</a> · ' + ' · '.join(f'<a href="/{s}/">{n}</a>' for s, n in NEWSVC))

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
    {REL.replace(f'<a href="/{p["slug"]}/">', '<a href="/' + p["slug"] + '/" aria-current="page">')}
  </div></section>
</div>'''
    h = re.sub(r'<div data-view="lp-inspection" class="on">.*?\n</div>\n', lambda m: block + '\n', h, count=1, flags=re.S)
    assert 'lp-inspection' not in h and 'VideoObject' not in h and h.count('<h1') == 1 and h.count('"FAQPage"') == 1 and h.count('short-answer') == 1, p["slug"]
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
NEWG = {'spices': [("fenugreek-seed-suppliers-india","Fenugreek seed suppliers"),("coriander-seed-suppliers-india","Coriander seed suppliers")]}
for cat, items in NEWG.items():
    add = ''.join(',' + json.dumps([sl, t]) for sl, t in items if f'"{sl}"' not in s)
    s = re.sub(r'(\n  %s: \[\[.*?\]\])' % cat, lambda m: m.group(1)[:-1] + add + ']', s, 1)
    for sl, _ in items: assert f'"{sl}"' in s, sl
# quality inspection page title refresh in TITLES
a.write_text(s)

# ---- homepage: tiles + country link ----
f = SITE/'index.html'; t = f.read_text()
tiles = [("fenugreek-seed-suppliers-india","SPICES","Fenugreek seeds"),("coriander-seed-suppliers-india","SPICES","Coriander seeds")]
tt = ''.join(f'<a class="guide-tile" href="/blog/{sl}/"><span>{c}</span><strong>{n}</strong><em>Supplier guide →</em></a>' for sl, c, n in tiles if f'/blog/{sl}/' not in t)
t = t.replace('<div class="guide-grid">', '<div class="guide-grid">' + tt, 1)
k = '<a href="/blog/import-from-india-to-israel/">Israel</a>'; assert k in t
if 'import-from-india-to-mexico/' not in t: t = t.replace(k, k + ' <a href="/blog/import-from-india-to-mexico/">Mexico</a>', 1)
f.write_text(t)

# ---- sourcing/buying agent pages: country + new service links ----
for page in ['sourcing-agent-in-india', 'buying-agent-in-india']:
    f = SITE/page/'index.html'; t = f.read_text()
    k = '<a href="/blog/import-from-india-to-israel/">Importing to Israel</a>'; assert k in t, page
    if 'import-from-india-to-mexico' not in t:
        t = t.replace(k, k + ' · <a href="/blog/import-from-india-to-mexico/">Importing to Mexico</a> · <a href="/blog/fenugreek-seed-suppliers-india/">Fenugreek seed suppliers</a> · <a href="/blog/coriander-seed-suppliers-india/">Coriander seed suppliers</a>', 1)
    f.write_text(t)

# ---- services page: service pages block ----
f = SITE/'services/index.html'; t = f.read_text()
if 'id="svc-pages"' not in t:
    i = t.index('data-view="services"'); k = t.index('<section class="block alt">', i)
    links = ' · '.join(f'<a href="/{s}/">{n}</a>' for s, n in [("buying-house-in-india","Buying house in India"),("sourcing-company-in-india","Sourcing company in India"),("supplier-verification-india","Supplier verification"),("factory-audit-india","Factory audit"),("quality-inspection-india","Pre-shipment inspection"),("private-label-manufacturing-india","Private label & OEM"),("ddp-shipping-from-india","DDP shipping")])
    t = t[:k] + f'<section class="block" id="svc-pages"><div class="wrap"><h2>Each service in detail</h2><p>{links}</p></div></section>\n  ' + t[k:]
    f.write_text(t)

# ---- quality inspection page: improve for "pre-shipment inspection" intent ----
t = QI.read_text()
if 'id="psi-steps"' not in t:
    t = t.replace('<h1>Quality inspection in India</h1>', '<h1>Pre-shipment and quality inspection in India</h1>', 1)
    t = t.replace('<div class="crumb"><a href="/">Home</a> / Quality inspection India</div>', '<div class="crumb"><a href="/">Home</a> / Pre-shipment inspection India</div>', 1)
    intro = 'That is why we recommend inspecting every order before you pay the balance.</p>'
    assert intro in t
    t = t.replace(intro, intro + '\n    ' + SA + 'A pre-shipment inspection in India checks a random sample of your finished, packed goods against the approved sample and specification, using AQL sampling, before you pay the balance. Teak &amp; Tide also does pre-production and during-production checks and container loading checks, and sends a written report with photos. If an order fails, the supplier reworks or replaces the goods and we inspect again.</div>', 1)
    steps = ('<h2 id="psi-steps">How a pre-shipment inspection works</h2><ol>'
             '<li>We book the inspection when at least most of the order is finished and packed.</li>'
             '<li>The inspector picks cartons at random, using the AQL sample size for your order quantity (try our <a href="/aql-calculator/">AQL calculator</a>).</li>'
             '<li>Units are checked against the approved sample: workmanship, size, weight, colour, function, labels and carton marks.</li>'
             '<li>Defects are counted as critical, major or minor and compared with your AQL limits.</li>'
             '<li>You get the report with photos and decide: ship, rework or re-inspect. Only then do you pay the balance.</li></ol>'
             '<p>For a new supplier, check the factory before the order too: see <a href="/supplier-verification-india/">supplier verification</a> and <a href="/factory-audit-india/">factory audits in India</a>.</p>\n    ')
    t = t.replace('<h2>Third-party inspection</h2>', steps + '<h2>Third-party inspection</h2>', 1)
    t = t.replace('<a href="/supplier-verification-india/">Supplier verification India</a> · <a href="/low-moq', '<a href="/supplier-verification-india/">Supplier verification India</a> · ' + ' · '.join(f'<a href="/{s}/">{n}</a>' for s, n in NEWSVC) + ' · <a href="/low-moq', 1)
    t = re.sub(r'"dateModified": *"[^"]*"', f'"dateModified": "{TODAY}"', t)
    assert t.count('short-answer') == 1
    QI.write_text(t)

# ---- footer "SOURCING IN INDIA" list on every page ----
FK = '<li><a href="/supplier-verification-india/">Supplier verification India</a></li>'
FN = FK + ''.join(f'<li><a href="/{s}/">{n}</a></li>' for s, n in NEWSVC)
n = 0
for f in SITE.rglob('*.html'):
    t = f.read_text(); o = t
    if '/factory-audit-india/">Factory audit in India</a></li>' not in t: t = t.replace(FK, FN, 1)
    t = re.sub(r'\?v=2026\d{4}[a-z]', '?v=20261208a', t)
    if t != o: f.write_text(t); n += 1
print('pages', [p['slug'] for p in P.PAGES], 'posts', [b['slug'] for b in P.POSTS], 'files touched', n)
