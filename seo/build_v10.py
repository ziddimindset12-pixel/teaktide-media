import re, json, html, sys, pathlib
sys.path.insert(0, '/home/claude/seo')
import posts_v10 as P
import build_posts_v2 as BP
SITE = pathlib.Path('/home/claude/site3')
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s)).strip()
AUTH = {"@type":"Person","name":"Ashu Kumar Dhakre", "alternateName": ["Ashu Dhakre", "Ashu Kumar"],"jobTitle":"Founder, Teak & Tide Sourcing","url":"https://about.me/ashudhakre","sameAs":["https://about.me/ashudhakre","https://www.quora.com/profile/Ashu-Dhakre","https://www.youtube.com/@teaktidesourcingagency"]}
OLD = '"author": {"@type": "Person", "name": "Ashu Kumar Dhakre", "alternateName": ["Ashu Dhakre", "Ashu Kumar"], "jobTitle": "Founder, Teak & Tide Sourcing"}'

for b in P.POSTS:
    assert len(b['seo_title']) <= 60, (b['slug'], len(b['seo_title']))
    assert len(b['desc']) <= 155, (b['slug'], len(b['desc']))
    assert not (SITE/'blog'/b['slug']).exists(), 'exists: ' + b['slug']

for b in P.POSTS:
    BP.build(b)
    f = SITE/'blog'/b['slug']/'index.html'; s = f.read_text()
    s = s.replace(OLD, '"author": ' + json.dumps(AUTH, ensure_ascii=False))
    qs = re.findall(r'<details><summary>(.*?)</summary><div class="ans"><p>(.*?)</p></div></details>', b['body'], re.S)
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in qs]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?</script>', '', s, flags=re.S)
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False, separators=(',',':')) + '</script></head>', 1)
    assert s.count('"FAQPage"') == 1 and s.count('<h1') == 1, b['slug']
    f.write_text(s)
BP.add_cards(P.POSTS)
BP.add_sitemap([f'/blog/{b["slug"]}/' for b in P.POSTS])

a = SITE/'assets/app.js'; s = a.read_text()
for b in P.POSTS:
    v = b["view"]
    if f'"{v}"' in s: continue
    s = s.replace('var PATHS = {', f'var PATHS = {{"{v}": "/blog/{b["slug"]}/", ', 1).replace('var VIEWS = [', f'var VIEWS = ["{v}", ', 1)
    s = s.replace('var NAV = {', f'var NAV = {{ "{v}": "blog", ', 1).replace('var TITLES = {', f'var TITLES = {{ "{v}": {json.dumps(b["seo_title"])}, ', 1)
    s = s.replace('var POSTS = [\n', f'var POSTS = [\n  {{ id: "{v}", tag: "{b["tag"]}", title: {json.dumps(b["title"])}, text: {json.dumps(b["card"])}, mins: {b["mins"]} }},\n', 1)

# category "Buyer guides" links (JS map + pre-rendered pages)
NEWG = {
 'spices': [("red-chilli-suppliers-india","Red chilli suppliers")],
 'herbs': [("psyllium-husk-suppliers-india","Psyllium husk suppliers"),("henna-powder-suppliers-india","Henna powder suppliers")],
}
for cat, items in NEWG.items():
    add = ''.join(',' + json.dumps([sl, t]) for sl, t in items if f'"{sl}"' not in s)
    s = re.sub(r'(\n  %s: \[\[.*?\]\])' % cat, lambda m: m.group(1)[:-1] + add + ']', s, 1)
for cat, items in NEWG.items():
    for sl, _ in items: assert f'"{sl}"' in s, sl
a.write_text(s)
for page, cat in [('spices', 'spices'), ('herbs', 'herbs')]:
    f = SITE/page/'index.html'; t = f.read_text()
    links = ''.join(f' · <a href="/blog/{sl}/">{tt}</a>' for sl, tt in NEWG[cat] if f'/blog/{sl}/' not in t)
    t2 = re.sub(r'(<section class="block" id="guides-links"><div class="wrap"><h2>Buyer guides</h2><p>.*?)(</p>)', lambda m: m.group(1) + links + m.group(2), t, 1)
    assert t2 != t or not links, page
    f.write_text(t2)

# homepage: product tiles + country links
f = SITE/'index.html'; t = f.read_text()
tiles = [("red-chilli-suppliers-india","SPICES","Red chilli"),("psyllium-husk-suppliers-india","HERBS","Psyllium husk"),("henna-powder-suppliers-india","HERBS","Henna powder")]
tt = ''.join(f'<a class="guide-tile" href="/blog/{sl}/"><span>{c}</span><strong>{n}</strong><em>Supplier guide →</em></a>' for sl, c, n in tiles if f'/blog/{sl}/' not in t)
t = t.replace('<div class="guide-grid">', '<div class="guide-grid">' + tt, 1)
k = '<a href="/blog/import-from-india-to-italy/">Italy</a>'
if 'import-from-india-to-belgium/' not in t: t = t.replace(k, k + ' <a href="/blog/import-from-india-to-belgium/">Belgium</a> <a href="/blog/import-from-india-to-ireland/">Ireland</a>', 1)
k = '<a href="/blog/import-from-india-to-malaysia/">Malaysia</a>'
if 'import-from-india-to-japan/' not in t: t = t.replace(k, k + ' <a href="/blog/import-from-india-to-japan/">Japan</a>', 1)
for sl in ['belgium','ireland','japan']: assert f'import-from-india-to-{sl}/' in t, sl
for sl,_,_ in tiles: assert f'/blog/{sl}/' in t
f.write_text(t)

# sourcing / buying agent pages: country guide list
ctry = ''.join(f' · <a href="/blog/import-from-india-to-{sl}/">Importing to {n}</a>' for sl, n in [('belgium','Belgium'),('ireland','Ireland'),('japan','Japan')])
for page in ['sourcing-agent-in-india', 'buying-agent-in-india']:
    f = SITE/page/'index.html'; t = f.read_text()
    if 'import-from-india-to-belgium' in t: continue
    k = '<a href="/blog/import-from-india-to-malaysia/">Importing to Malaysia</a>'
    assert k in t, page
    f.write_text(t.replace(k, k + ctry, 1))

n = 0
for f in SITE.rglob('*.html'):
    t = f.read_text(); o = t
    t = t.replace('?v=20261201e', '?v=20261201f')
    if t != o: f.write_text(t); n += 1
print('built', [b['slug'] for b in P.POSTS], 'cache-bust', n)
