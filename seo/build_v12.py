import re, json, html, sys, pathlib
sys.path.insert(0, '/home/claude/seo')
import posts_v12 as P
import build_posts_v2 as BP
SITE = pathlib.Path('/home/claude/site3')
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s)).strip()
AUTH = {"@type":"Person","name":"Ashu Kumar Dhakre","alternateName":["Ashu Dhakre","Ashu Kumar"],"jobTitle":"Founder, Teak & Tide Sourcing","url":"https://about.me/ashudhakre","sameAs":["https://www.linkedin.com/in/ashu-kumar-36b432451","https://about.me/ashudhakre","https://www.quora.com/profile/Ashu-Dhakre","https://www.youtube.com/@teaktidesourcingagency"]}
OLD = '"author": {"@type": "Person", "name": "Ashu Kumar Dhakre", "alternateName": ["Ashu Dhakre", "Ashu Kumar"], "jobTitle": "Founder, Teak & Tide Sourcing"}'
SA = '<div class="short-answer" style="margin:18px 0 26px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> '

for b in P.POSTS:
    assert len(b['seo_title']) <= 60 and len(b['desc']) <= 155, b['slug']
    assert not (SITE/'blog'/b['slug']).exists(), 'exists: ' + b['slug']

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
BP.add_sitemap([f'/blog/{b["slug"]}/' for b in P.POSTS])

a = SITE/'assets/app.js'; s = a.read_text()
for b in P.POSTS:
    v = b["view"]
    if f'"{v}"' in s: continue
    s = s.replace('var PATHS = {', f'var PATHS = {{"{v}": "/blog/{b["slug"]}/", ', 1).replace('var VIEWS = [', f'var VIEWS = ["{v}", ', 1)
    s = s.replace('var NAV = {', f'var NAV = {{ "{v}": "blog", ', 1).replace('var TITLES = {', f'var TITLES = {{ "{v}": {json.dumps(b["seo_title"])}, ', 1)
    s = s.replace('var POSTS = [\n', f'var POSTS = [\n  {{ id: "{v}", tag: "{b["tag"]}", title: {json.dumps(b["title"])}, text: {json.dumps(b["card"])}, mins: {b["mins"]} }},\n', 1)

# ---- hub: best products page becomes the 2027 hub ----
HUB_T = "Best Products to Import from India in 2027 (15 Picks)"
s = s.replace('"blog-best-products-india": "What to Import from India: 15 Best Products + Where Made"', '"blog-best-products-india": ' + json.dumps(HUB_T + " | Teak & Tide"), 1)
a.write_text(s)

GUIDES = [(b['slug'], b['crumb'].replace(' in 2027', '')) for b in P.POSTS]
f = SITE/'blog/best-products-to-import-from-india/index.html'; t = f.read_text()
if 'id="by-category-2027"' not in t:
    t = re.sub(r'<title>.*?</title>', f'<title>{html.escape(HUB_T)} | Teak &amp; Tide</title>', t, 1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(HUB_T)} | Teak &amp; Tide">', t, 1)
    D = "The 15 products buyers import most from India, the regions that make them, and 2027 category guides with the latest export data and trade deals."
    t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{D}">', t, 1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{D}">', t, 1)
    H1 = "Best Products to Import from India in 2027: 15 Picks and Where They're Made"
    t = re.sub(r'<h1>.*?</h1>', f'<h1>{html.escape(H1, quote=False)}</h1>', t, 1)
    t = t.replace('"headline": "What Does the US Import from India? 15 Products Worth Sourcing in 2026"', '"headline": ' + json.dumps(H1))
    t = re.sub(r'"dateModified": *"[^"]*"', '"dateModified": "2026-12-07"', t)
    links = ''.join(f'<li><a href="/blog/{sl}/">{html.escape(n)} from India in 2027</a></li>' for sl, n in GUIDES)
    block = ('\n    <section id="by-category-2027"><h2>2027 guides by category</h2>'
             '<p>For each category we pulled the latest official export figures (Spices Board, APEDA, Tea and Coffee Boards, the Council for Leather Exports, EPCH and the Ministry of Textiles), the products where demand is rising, and the trade rules that change your landed cost in 2027:</p>'
             f'<ul>{links}</ul>'
             '<p>One honest note: not every Indian product is a better buy in 2027. APEDA expects Indian cashew kernel exports to stay under pressure because of strong domestic demand and higher raw-nut costs, so cashew buyers should compare Vietnamese and African origins too.</p></section>')
    k = re.search(r'<div class="short-answer"[^>]*>.*?</div>', t)
    t = t[:k.end()] + block + t[k.end():]
    f.write_text(t)

# products page + homepage: link the 2027 hub/guides
f = SITE/'products/index.html'; t = f.read_text()
if 'by-2027' not in t:
    links = ' · '.join(f'<a href="/blog/{sl}/">{html.escape(n)}</a>' for sl, n in GUIDES)
    k = '</main>'; assert k in t
    t = t.replace(k, f'<section class="block" id="by-2027"><div class="wrap"><h2>What to buy from India in 2027</h2><p><a href="/blog/best-products-to-import-from-india/">Best products to import from India in 2027</a> · {links}</p></div></section>' + k, 1)
    f.write_text(t)

n = 0
for f in SITE.rglob('*.html'):
    t = f.read_text(); o = t
    t = re.sub(r'\?v=2026\d{4}[a-z]', '?v=20261207a', t)
    if t != o: f.write_text(t); n += 1
print('built', [b['slug'] for b in P.POSTS], 'cache-bust', n)
