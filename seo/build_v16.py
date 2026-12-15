import re, json, html, sys, pathlib, datetime, urllib.parse
sys.path.insert(0, '/home/claude/seo')
import posts_v16 as P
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
NEWSVC = [("indiamart-supplier-verification","IndiaMART supplier check")]

for p in P.PAGES:
    assert len(p['seo_title']) <= 60 and len(p['desc']) <= 155, p['slug']
    assert not (SITE/p['slug']).exists(), 'exists ' + p['slug']
for b in P.POSTS:
    assert len(b['seo_title']) <= 60 and len(b['desc']) <= 155, b['slug']
    assert not (SITE/'blog'/b['slug']).exists(), 'exists ' + b['slug']

rel_m = re.search(r'<p style="margin-top:28px;font-size:15px"><strong>Related:</strong>.*?</p>', TPL)
FA = '<a href="/factory-audit-india/">Factory audit in India</a>'
assert FA in rel_m.group(0)
REL = rel_m.group(0).replace(FA, FA + ' · <a href="/quality-inspection-india/">Pre-shipment inspection</a> · ' + ' · '.join(f'<a href="/{s}/">{n}</a>' for s, n in NEWSVC), 1)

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
NEWG = {'textiles': [("india-vs-vietnam-home-textiles","India vs Vietnam: home textiles")]}
for cat, items in NEWG.items():
    add = ''.join(',' + json.dumps([sl, t]) for sl, t in items if not re.search(r'\["%s"' % sl, s))
    s = re.sub(r'(\n  %s: \[\[.*?\]\])' % cat, lambda m: m.group(1)[:-1] + add + ']', s, 1)
    for sl, _ in items: assert re.search(r'\["%s"' % sl, s), sl
a.write_text(s)

# ---- links from hubs and related pages ----
G = [("moq-indian-suppliers-guide","MOQ guide"),("payment-terms-with-indian-suppliers","Payment terms with Indian suppliers"),("india-vs-vietnam-home-textiles","India vs Vietnam: home textiles")]
def edit(rel, k, new, mark):
    f = SITE/rel/'index.html'; t = f.read_text()
    if mark in t.split('<footer')[0]: return
    assert k in t, (rel, k); t = t.replace(k, new, 1); f.write_text(t)
for page in ['sourcing-agent-in-india', 'buying-agent-in-india']:
    k = '<a href="/china-plus-one-sourcing-india/">China plus one</a>'
    edit(page, k, k + ' · <a href="/indiamart-supplier-verification/">IndiaMART supplier check</a>' + ''.join(f' · <a href="/blog/{a}/">{b}</a>' for a, b in G), '/indiamart-supplier-verification/')
f = SITE/'services/index.html'; t = f.read_text(); i = t.index('id="svc-pages"')
k = '<a href="/china-plus-one-sourcing-india/">China plus one sourcing</a></p>'; assert k in t[i:]
if 'indiamart-supplier-verification' not in t:
    t = t.replace(k, k[:-4] + ' · <a href="/indiamart-supplier-verification/">IndiaMART supplier check</a></p>', 1); f.write_text(t)
f = SITE/'index.html'; t = f.read_text()
tt = ''.join(f'<a class="guide-tile" href="/blog/{sl}/"><span>{c}</span><strong>{n}</strong><em>Read the guide →</em></a>' for sl, c, n in [("payment-terms-with-indian-suppliers","PAYMENTS","Payment terms"),("moq-indian-suppliers-guide","ORDER SIZE","MOQ guide")] if f'/blog/{sl}/' not in t)
t = t.replace('<div class="guide-grid">', '<div class="guide-grid">' + tt, 1); f.write_text(t)
CB = '<div class="cta-inline">'
def before_cta(rel, html_, mark): edit(rel, CB, html_ + '\n    ' + CB, mark)
before_cta('supplier-verification-india', '<p>Found the supplier on a B2B portal? Read <a href="/indiamart-supplier-verification/">how to verify an IndiaMART supplier</a> and our guide to <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a>.</p>', '/indiamart-supplier-verification/')
before_cta('low-moq-sourcing-india', '<p>Want to see where minimums come from? Our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide for Indian suppliers</a> has worked examples and a calculator.</p>', '/blog/moq-indian-suppliers-guide/')
before_cta('blog/how-to-find-suppliers-in-india', '<p>Next steps: <a href="/indiamart-supplier-verification/">verify an IndiaMART supplier</a>, understand the <a href="/blog/moq-indian-suppliers-guide/">MOQ</a> and agree safe <a href="/blog/payment-terms-with-indian-suppliers/">payment terms</a>.</p>', '/indiamart-supplier-verification/')
before_cta('blog/low-moq-suppliers-india-amazon-sellers', '<p>See also the <a href="/blog/moq-indian-suppliers-guide/">MOQ guide and calculator</a> and <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a>.</p>', '/blog/moq-indian-suppliers-guide/')
before_cta('blog/import-from-india-small-budget', '<p>See also the <a href="/blog/moq-indian-suppliers-guide/">MOQ guide and calculator</a> and <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a>.</p>', '/blog/moq-indian-suppliers-guide/')
before_cta('blog/towel-bedsheet-manufacturers-india', '<p>Comparing countries? Read <a href="/blog/india-vs-vietnam-home-textiles/">India vs Vietnam for home textiles</a>.</p>', '/blog/india-vs-vietnam-home-textiles/')
before_cta('blog/home-textiles-rugs-from-india-2027', '<p>Comparing countries? Read <a href="/blog/india-vs-vietnam-home-textiles/">India vs Vietnam for home textiles</a>.</p>', '/blog/india-vs-vietnam-home-textiles/')
before_cta('alibaba-alternative-india', '<p>Using an Indian portal? Read <a href="/indiamart-supplier-verification/">how to verify an IndiaMART supplier</a>.</p>', '/indiamart-supplier-verification/')
before_cta('supplier-quote-comparison', '<p>More on deposits and balances: <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a>. On minimums: <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a>.</p>', '/blog/payment-terms-with-indian-suppliers/')
before_cta('china-plus-one-sourcing-india', '<p>Choosing between India and Vietnam? See our <a href="/blog/india-vs-vietnam-home-textiles/">India vs Vietnam comparison for home textiles</a>.</p>', '/blog/india-vs-vietnam-home-textiles/')

# ---- footer "SOURCING IN INDIA" list on every page ----
FK = '<li><a href="/china-plus-one-sourcing-india/">China plus one sourcing</a></li>'
FN = FK + ''.join(f'<li><a href="/{s}/">{n}</a></li>' for s, n in NEWSVC)
n = 0
for f in SITE.rglob('*.html'):
    t = f.read_text(); o = t
    if FN not in t: t = t.replace(FK, FN, 1)
    t = re.sub(r'\?v=2026\d{4}[a-z]', '?v=20261215a', t)
    if t != o: f.write_text(t); n += 1
print('pages', [p['slug'] for p in P.PAGES], 'posts', [b['slug'] for b in P.POSTS], 'files touched', n)
