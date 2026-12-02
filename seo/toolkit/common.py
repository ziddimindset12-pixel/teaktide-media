import re, json, pathlib
ROOT = pathlib.Path("/home/claude/site3")
BASE = "https://teakandtidesourcing.com"
AUTHOR = {"@type": "Person", "name": "Ashu Kumar Dhakre", "alternateName": ["Ashu Dhakre", "Ashu Kumar"], "jobTitle": "Founder, Teak & Tide Sourcing", "url": "https://about.me/ashudhakre"}
def esc(s): return s.replace("&", "&amp;")
def make_page(path, view, title, desc, body_html, extra_ld=None, robots=None, extra_js="", cta=None):
    src = (ROOT/"supplier-verification-checklist/index.html").read_text()
    url = f"{BASE}{path}"
    he = src.index("</head>"); head = src[:he]
    t = esc(title)
    head = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", head)
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', head)
    head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', head)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', head)
    head = re.sub(r'<meta name="keywords" content="[^"]*">\n', '', head)
    tail = re.search(r'<meta property="og:url".*$', head, re.S).group(0)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (extra_ld or []))
    rb = f'<meta name="robots" content="{robots}">' if robots else ""
    head = head.replace(tail, f'<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/og-image.png"><link rel="canonical" href="{url}">{rb}<script>window.PAGE_VIEW="{view}";window.PAGE_TITLE={json.dumps(title)};</script>{ld}')
    body = src[he:]
    body = body.replace('<details class="nav-dd tk-on">','<details class="nav-dd">').replace('/supplier-verification-checklist/" aria-current="page"','/supplier-verification-checklist/"')
    s = body.index('<div data-view="lp-checklist"'); e = body.index('<section class="cta-band"')
    body = body[:s] + f'<div data-view="{view}" class="on">\n{body_html}\n</div>\n\n' + body[e:]
    if cta:
        cb = body.index('<section class="cta-band" id="cta">'); ce = body.index('</section>', cb) + 10
        body = body[:cb] + cta + body[ce:]
    cs = body.index('<script>\n(function(){var f=document.getElementById("ck-form")'); ce = body.index('</script>', cs) + 9
    body = body[:cs] + extra_js + body[ce:]
    out = ROOT/path.strip("/"); out.mkdir(parents=True, exist_ok=True)
    (out/"index.html").write_text(head + body)
    return out/"index.html"
def crumbs(name, path, parent=None):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}]
    if parent: items.append({"@type": "ListItem", "position": 2, "name": parent[0], "item": BASE + parent[1]})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": name, "item": BASE + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}
def faq_ld(qs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
def faq_html(qs):
    return '<h2>Frequently asked questions</h2><div class="faq">' + "".join(f'<details><summary>{esc(q)}</summary><div class="ans"><p>{esc(a)}</p></div></details>' for q, a in qs) + '</div>'
TK = ("Buyer Toolkit", "/buyer-toolkit/")
