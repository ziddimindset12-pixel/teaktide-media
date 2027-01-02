#!/usr/bin/env python3
"""Build product detail pages + category photo grid + spec PDFs.
Usage: python3 build_products.py spices"""
import json, re, sys, os, html, datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

SITE = "/home/claude/site"
DOMAIN = "https://teakandtidesourcing.com"
TODAY = datetime.date.today().isoformat()
TODAY_H = datetime.date.today().strftime("%-d %B %Y")
WA = "https://wa.me/917042367845?text="
E = lambda s: html.escape(str(s), quote=True)
EXCL = {"Bangladesh", "Pakistan", "Turkey", "Türkiye"}

GOODS_NOTE = '"Agreed" means the value is set on the approved sample, tech pack or drawing and written into the contract. Test standards shown (ISO, EN, ASTM, REACH, CPSIA, 16 CFR) are the ones most buyers use; the exact tests depend on your market and product, and are done at an accredited third-party lab when required. We check every order before shipment.'
CATS = {
 "spices": dict(mod="spice_data", var="SPICES", path="/spices/", label="Spices", vprefix="sp-", fcat="Spices",
   note="FSSAI = India's Food Safety and Standards (Food Products Standards) Regulations, sub-regulation 2.9. EU = Regulation (EU) 2023/915 on contaminants. \"Agreed\" means the value is set on the approved sample and in the contract. Stricter buyer specifications (for example ASTA cleanliness, steam sterilisation or organic) can be sourced on request.",
   pdfnote="FSSAI = Food Safety and Standards (Food Products Standards) Regulations, 2.9; EU = Regulation (EU) 2023/915.",
   see='See also <a href="/blog/how-to-import-spices-from-india/">how to import spices from India</a>, the <a href="/india-crop-calendar/">India crop calendar</a> and the <a href="/hs-code-finder-india/">HS code finder</a>.'),
 "agri": dict(mod="agri_data", var="AGRI", path="/agricultural-products/", label="Agricultural products", vprefix="ag-", fcat="Agricultural products",
   note="FSSAI = India's Food Safety and Standards (Food Products Standards) Regulations (chapter 2.4 cereals and pulses, 2.8 sweeteners and honey, 2.9 dehydrated onion). EU = Regulation (EU) 2023/915 (contaminants), Directive 2001/110 (honey) and Directive 2002/32 (feed). ISO 3720 = black tea; ICO = International Coffee Organization. \"Agreed\" means the value is set on the approved sample and in the contract. Export policy for some items (for example rice) can change; we check the current DGFT rules with every quote.",
   pdfnote="FSSAI = Food Safety and Standards (Food Products Standards) Regulations; EU = Regulation (EU) 2023/915 and related directives; ISO 3720 (tea); ICO Resolution 420 (coffee). Export policy checked with every quote.",
   see='See also <a href="/blog/rice-grains-seeds-from-india-2027/">rice, grains and seeds from India</a>, the <a href="/india-crop-calendar/">India crop calendar</a> and the <a href="/hs-code-finder-india/">HS code finder</a>.'),
 "dryfruits": dict(mod="goods_data", var="DRY", path="/dry-fruits/", label="Dry fruits & nuts", vprefix="df-", fcat="Dry fruits & nuts",
   note="EU = Regulation (EU) 2023/915 on contaminants; AFI = Association of Food Industries (US) cashew specification. \"Agreed\" means the value is set on the approved sample and in the contract.",
   pdfnote="EU = Regulation (EU) 2023/915; AFI = Association of Food Industries cashew specification.",
   see='See also <a href="/blog/cashew-grades-w180-w240-w320/">cashew grades explained</a>, the <a href="/india-crop-calendar/">India crop calendar</a> and the <a href="/hs-code-finder-india/">HS code finder</a>.'),
 "textiles": dict(mod="goods_data", var="TEX", path="/textiles/", label="Textiles", vprefix="tx-", fcat="Textiles & apparel", goods=True,
   note=GOODS_NOTE, pdfnote="Tests per ISO / EN / ASTM / REACH / CPSIA as required by the destination market.",
   see='See also <a href="/blog/clothing-manufacturers-in-india/">clothing manufacturers in India</a>, the <a href="/gsm-calculator/">GSM calculator</a>, the <a href="/aql-calculator/">AQL calculator</a> and <a href="/product-qc-checklists/">product QC checklists</a>.'),
 "handicrafts": dict(mod="goods_data", var="HANDICRAFTS", path="/handicrafts/", label="Handicrafts", vprefix="hc-", fcat="Handicrafts", goods=True,
   note=GOODS_NOTE, pdfnote="Tests per ISO / EN / ASTM / REACH / CPSIA / FDA as required by the destination market.",
   see='See also <a href="/blog/handicrafts-home-decor-from-india-2027/">handicrafts and home decor from India</a>, the <a href="/cbm-calculator/">CBM calculator</a>, the <a href="/aql-calculator/">AQL calculator</a> and <a href="/product-qc-checklists/">product QC checklists</a>.'),
 "herbs": dict(mod="herb_data", var="HERBS", path="/herbs/", label="Herbs", vprefix="hb-", fcat="Herbs",
   note="USP = United States Pharmacopeia; Ph. Eur. = European Pharmacopoeia; API = Ayurvedic Pharmacopoeia of India; heavy-metal limits are the WHO limits used by India's Ministry of AYUSH for herbal material. \"Agreed\" means the value is set on the approved sample and in the contract. Herbs are sold as botanical raw materials; we make no health claims, and buyers check how a product may be sold in their market.",
   pdfnote="USP = United States Pharmacopeia; Ph. Eur. = European Pharmacopoeia; API = Ayurvedic Pharmacopoeia of India; heavy metals per WHO / AYUSH. Sold as a botanical raw material; no health claims.",
   see='See also <a href="/blog/herbs-botanicals-from-india-2027/">herbs and botanicals from India</a>, the <a href="/pharmaceuticals/">pharma and nutraceutical sourcing page</a> and the <a href="/hs-code-finder-india/">HS code finder</a>.'),
}

def load(cat):
    c = CATS[cat]
    m = __import__(c["mod"])
    from vspec_data import VSPEC
    items = getattr(m, c["var"]); extra = getattr(m, "EXTRA_PAGES", []) if c["var"] in ("SPICES",) else []
    for x in items + extra:
        if x["slug"] in VSPEC: x["vspec"] = VSPEC[x["slug"]]
    return c, items, extra

def finder():
    return json.load(open(f"{SITE}/assets/finder.json"))

def img_of(p, fmap, w=1200):
    u = p.get("img")
    if not u:
        f = fmap.get(p["finder"]) or {}
        u = f.get("i", "")
        u = re.sub(r"[?&]w=\d+", "", u)
        if u and "?" not in u: u += "?auto=compress&cs=tinysrgb"
    if not u: return ""
    return u + f"&w={w}"

def buyers(s):
    parts = [x.strip() for x in (s or "").split(",") if x.strip() and x.strip() not in EXCL]
    return ", ".join(parts)

def title_for(p):
    for t in (f"{p['short']} from India: Specification, Grades & Packing",
              f"{p['short']}: Export Specification & Grades (India)",
              f"{p['short']} Specification & Grades"):
        if len(t) <= 60: return t
    return t[:60]

def desc_for(p, f):
    d = f"{p['short']} from India: varieties and grades, physical and chemical specification (FSSAI, EU limits), HS code, packing and lab tests. Request a quote."
    if len(d) > 155:
        d = f"{p['short']} from India: grades, specification, HS code, packing and tests. Request a quote or the spec sheet."
    return d[:155]

CSS = """<style>
.pd-top{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:28px;align-items:start;margin-bottom:10px}
.pd-fig{margin:0}.pd-fig img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:14px;display:block;background:#efe7da}
.pd-fig figcaption{font-size:.82rem;color:#6b756f;margin-top:6px}
.pd-facts dl{margin:0 0 16px;display:grid;gap:10px}.pd-facts .r{display:grid;grid-template-columns:130px 1fr;gap:10px;border-bottom:1px solid #eee4d2;padding-bottom:8px}
.pd-facts dt{font-size:.86rem;color:#6b756f}.pd-facts dd{margin:0;font-size:.95rem;color:#14231c}
.pd-btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}.pd-btns .btn{margin:0}
.spec{width:100%;border-collapse:collapse;margin:10px 0 6px;font-size:.93rem}
.spec th{background:#0c3326;color:#f3e3bf;text-align:left;padding:10px 12px;font-weight:600}
.spec td{padding:9px 12px;border-bottom:1px solid #eadfca;vertical-align:top}.spec tr:nth-child(even) td{background:#faf6ee}
.spec td:last-child{color:#6b756f;font-size:.84rem;white-space:nowrap}
.vs td:first-child{font-weight:600}.vs td:last-child{color:#14231c;font-size:.9rem;white-space:normal}.vs{min-width:560px}
.spec-note{font-size:.86rem;color:#6b756f;margin:4px 0 18px}
.vt td:first-child{font-weight:600;width:38%}.vt td:last-child{color:#14231c;font-size:.93rem;white-space:normal}.pd-top:has(> :only-child){grid-template-columns:1fr}
.rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:14px;margin:12px 0 8px}
.rel a{display:block;text-decoration:none;color:#14231c;border:1px solid #e3d5bb;border-radius:12px;overflow:hidden;background:#fff}
.rel img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;background:#efe7da}.rel span{display:block;padding:9px 11px;font-weight:600;font-size:.93rem}
@media(max-width:760px){.pd-top{grid-template-columns:1fr}.pd-facts .r{grid-template-columns:110px 1fr}.spec td:last-child{white-space:normal}}
</style>"""

GRID_CSS = """<style>
.pg-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px}
.pg-card{background:#fff;border:1px solid #e3d5bb;border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
.pg-card a.pg-img{display:block;aspect-ratio:4/3;background:#efe7da}.pg-card img{width:100%;height:100%;object-fit:cover;display:block}
.pg-body{padding:12px 14px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.pg-body h4{margin:0;font:600 1.05rem/1.3 var(--font-body,Jost,sans-serif);color:#14231c}
.pg-body p{margin:0;font-size:.86rem;color:#6b756f;line-height:1.45}
.pg-more{margin-top:auto;padding-top:6px;font-weight:600;font-size:.9rem;color:#0c3326;text-decoration:none}
.pg-more:after{content:" →"}
</style>"""

def spec_table(rows, head=("Parameter", "Specification", "Reference")):
    t = f'<table class="spec"><thead><tr><th>{head[0]}</th><th>{head[1]}</th><th>{head[2]}</th></tr></thead><tbody>'
    for a, b, c in rows:
        t += f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>"
    return t + "</tbody></table>"

def faqs_for(p, c):
    q = [
     ("Are these the exact specifications I will receive?",
      (f"They are typical export specifications for {p['short'].lower()} from India. The final specification is written into your contract, matched to the approved sample and tech pack, and checked at inspection before shipment." if c.get("goods") else f"They are typical export specifications for {p['short'].lower()} from India, with the legal limits that apply. The final specification is written into your contract, matched to the approved sample and checked on a lab report for each lot.")),
     ("Can I get a sample before ordering?",
      ("Yes. We arrange samples or proto samples from the shortlisted makers. The buyer pays the sample and courier cost, and photos or videos of production are shared before dispatch." if c.get("goods") else "Yes. We arrange samples from the shortlisted suppliers. The buyer pays the sample and courier cost, and photos or videos of the actual lot are shared before dispatch.")),
     ("What is the minimum order?",
      ("It depends on the supplier, design and fabric or material. Many makers accept small first orders per design; repeat orders get better prices. We confirm the MOQ with every quote." if c.get("goods") else "It depends on the supplier and the form. Trial orders can ship by LCL or air; a full container gives the best price. We confirm the MOQ with every quote.")),
    ]
    return list(p.get("faq") or []) + q

DOCS = ["Commercial invoice and packing list", "Certificate of origin (preferential origin where a trade deal applies)",
        "Phytosanitary certificate where the destination requires it", "Certificate of analysis / lab report for the lot",
        "Fumigation certificate if required by the buyer or country", "Bill of lading or airway bill"]

GDOCS = ["Commercial invoice and packing list", "Certificate of origin (preferential origin where a trade deal applies)", "Third-party test reports where your market requires them", "Pre-shipment inspection report with photos", "Bill of lading or airway bill"]

def page_html(p, c, items, fmap, tpl):
    f = fmap.get(p["finder"]) or {}
    url = f"{c['path']}{p['slug']}/"
    view = c["vprefix"] + p["slug"]
    img = img_of(p, fmap, 1200)
    title = title_for(p); desc = desc_for(p, f)
    forms = f.get("f") if f.get("f") not in (None, "None", "") else ", ".join(v[0] for v in p["varieties"][:4])
    facts = [("Material" if c.get("goods") else ("Botanical name" if c["mod"]!="goods_data" else "Botanical name"), p["bot"]), ("Available as", forms)]
    if f.get("e"): facts.append(("India's exports", f["e"]))
    if buyers(f.get("b")): facts.append(("Main buyers", buyers(f["b"])))
    if f.get("s"): facts.append(("Grown / made in", f["s"]))
    facts.append(("HS code", p["hs"]))
    pdfname = f"{p['slug']}-specification.pdf"
    wa = WA + E(f"Hello Teak & Tide, I would like a quote for {p['short']} from India.").replace(" ", "%20")
    short = (f"{p['intro'].split('. ')[0]}. We source {p['short'].lower()} from verified Indian suppliers to your specification, "
             f"arrange samples and lab tests, and check the goods before shipment.")
    cap = "Representative photo. Photos and videos of the actual lot are shared with every quote." if p.get("img_rep") else "Photos and videos of the actual lot are shared with every quote."
    rel = [x for x in items if not x.get("nopage") and x["slug"] != p["slug"] and x["group"] == p["group"]][:4]
    if len(rel) < 4: rel += [x for x in items if not x.get("nopage") and x["slug"] != p["slug"] and x not in rel][:4 - len(rel)]
    faqs = faqs_for(p, c)
    b = []
    b.append(f'<div data-view="{view}" class="on">')
    b.append(f'<section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/products/">Products</a> / <a href="{c["path"]}">{c["label"]}</a> / {E(p["short"])}</div><span class="eyebrow">{c["label"]} · Bulk &amp; private label</span><h1>{E(p["name"])}</h1><p>Specification, grades, packing and tests for buyers sourcing from India.</p></div></section>')
    b.append('<section class="block"><div class="wrap">' + CSS)
    b.append('<div class="pd-top">')
    if img:
        b.append(f'<figure class="pd-fig"><img src="{E(img)}" alt="{E(p["short"])} from India" width="1200" height="900" decoding="async" fetchpriority="high" onerror="this.parentNode.remove()"><figcaption>{cap}</figcaption></figure>')
    b.append('<div class="pd-facts">')
    b.append(f'<div class="short-answer" style="margin:0 0 18px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> {E(short)}</div>')
    b.append("<dl>" + "".join(f'<div class="r"><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in facts) + "</dl>")
    b.append(f'<div class="pd-btns"><a class="btn btn-green" href="/contact/?product={E(p["short"])}">Inquiry now</a><a class="btn btn-ghost" href="{wa}" target="_blank" rel="noopener">WhatsApp</a><a class="btn btn-ghost" href="{url}{pdfname}" download>Download specification (PDF)</a></div>')
    b.append("</div></div>")
    b.append('<div class="article" style="max-width:none">')
    b.append(f"<p>{E(p['intro'])}</p>")
    b.append(f"<h2>Varieties and grades</h2>" + '<table class="spec vt"><thead><tr><th>Variety / grade</th><th colspan="2">What buyers should know</th></tr></thead><tbody>' +
             "".join(f"<tr><td>{E(a)}</td><td colspan=\"2\">{E(d)}</td></tr>" for a, d in p["varieties"]) + "</tbody></table>")
    if p.get("vspec"):
        v = p["vspec"]
        b.append(f'<h2>{E(v["title"])}</h2><div style="overflow-x:auto"><table class="spec vs"><thead><tr>' + "".join(f"<th>{E(h)}</th>" for h in v["cols"]) + "</tr></thead><tbody>" +
                 "".join("<tr>" + "".join(f"<td>{E(x)}</td>" for x in r) + "</tr>" for r in v["rows"]) + f'</tbody></table></div><p class="spec-note">{E(v["note"])}</p>')
    b.append(("<h2>Product specification</h2>" if c.get("goods") else "<h2>Physical specification</h2>") + spec_table(p["phys"]))
    b.append(("<h2>Quality tests and compliance</h2>" if c.get("goods") else "<h2>Chemical and safety specification</h2>") + spec_table(p["chem"]))
    b.append(f'<p class="spec-note">{E(c["note"])}</p>')
    b.append("<h2>Packing and shipping</h2><ul>" +
             f"<li><strong>Packing:</strong> {E(p['pack'])}.</li>"
             + ("<li><strong>Container load:</strong> worked out from carton size and weight (see our <a href=\"/cbm-calculator/\">CBM calculator</a>) and confirmed in the quote.</li>" if c.get("goods") else "<li><strong>Container load:</strong> depends on the form and bag size, and is confirmed in the quote (powders and dense seeds load more per container than bulky whole products).</li>") +
             "<li><strong>Labels:</strong> bulk marks or your own private label, with the details required in your market.</li>"
             "<li><strong>Shipping:</strong> FOB or CIF from the nearest Indian port; LCL and air for trial orders.</li></ul>")
    b.append("<h2>Documents</h2><ul>" + "".join(f"<li>{E(d)}</li>" for d in (GDOCS if c.get("goods") else DOCS)) + "</ul>")
    b.append("<h2>How buying through us works</h2><p>We shortlist verified suppliers, get comparable quotes and samples, arrange lab tests at an accredited laboratory, follow production and check the goods before they are loaded. In most orders you pay the supplier directly, and our service fee is agreed in writing. Supplier details and factory visits are available on request.</p>")
    if p.get("guide"):
        b.append(f'<p>Full buyer guide: <a href="{p["guide"]}">{E(p["short"])} – sourcing guide</a>. {c["see"]}</p>')
    else:
        b.append(f'<p>{c["see"]}</p>')
    b.append("<h2>Frequently asked questions</h2>" + "".join(f'<details><summary>{E(q)}</summary><div class="ans"><p>{E(a)}</p></div></details>' for q, a in faqs))
    b.append(f'<h2>Related {c["label"].lower()}</h2><div class="rel">' + "".join(
        f'<a href="{c["path"]}{x["slug"]}/"><img src="{E(img_of(x, fmap, 400))}" alt="{E(x["short"])}" loading="lazy" decoding="async" width="400" height="300" onerror="this.remove()"><span>{E(x["short"])}</span></a>' for x in rel) + "</div>")
    b.append(f'<p class="muted">Specification page updated {TODAY_H}.</p>')
    b.append(f'<div class="cta-inline"><strong>Need {E(p["short"].lower())} from India?</strong><p>Tell us the grade, quantity and destination. We reply within one working day.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/?product={E(p["short"])}">Get a quote</a><a class="btn btn-ghost" href="{wa}" target="_blank" rel="noopener">WhatsApp us</a></div></div>')
    b.append("</div></div></section>\n</div>")
    body = "\n".join(b)

    ld = [
     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Products", "item": DOMAIN + "/products/"},
        {"@type": "ListItem", "position": 3, "name": c["label"], "item": DOMAIN + c["path"]},
        {"@type": "ListItem", "position": 4, "name": p["short"], "item": DOMAIN + url}]},
     {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
     {"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": DOMAIN + url,
      "dateModified": TODAY, "primaryImageOfPage": img or None,
      "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "url": DOMAIN + "/"}},
    ]
    if not img: del ld[2]["primaryImageOfPage"]
    line26 = (f'<meta property="og:url" content="{DOMAIN}{url}"><meta property="og:image" content="{E(img)}">'
              f'<link rel="canonical" href="{DOMAIN}{url}"><script>window.PAGE_VIEW="{view}";</script>' +
              "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + "</head>")
    h = tpl
    h = re.sub(r"<title>.*?</title>", f"<title>{E(title)}</title>", h, count=1)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(desc)}">', h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(title)}">', h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(desc)}">', h, count=1)
    h = re.sub(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{E(img)}">', h, count=1)
    h = re.sub(r'<meta property="og:url".*?</head>', lambda m: line26, h, count=1, flags=re.S)
    s = h.index('<div data-view="lp-cookie-policy" class="on">'); e = h.index('<section class="cta-band"')
    h = h[:s] + body + "\n\n" + h[e:]
    return url, view, title, desc, h

def pdf(p, c, fmap, path):
    f = fmap.get(p["finder"]) or {}
    ss = getSampleStyleSheet()
    H = ParagraphStyle("h", parent=ss["Heading1"], fontSize=17, textColor=colors.HexColor("#0c3326"), spaceAfter=4)
    H2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=12, textColor=colors.HexColor("#0c3326"), spaceBefore=8, spaceAfter=4)
    N = ParagraphStyle("n", parent=ss["Normal"], fontSize=8.8, leading=11.5)
    S = ParagraphStyle("s", parent=N, fontSize=7.8, textColor=colors.HexColor("#555555"))
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=16*mm, rightMargin=16*mm, topMargin=14*mm, bottomMargin=14*mm,
                            title=f"{p['name']} – specification", author="Teak & Tide Sourcing")
    def T(rows, widths, head):
        data = [[Paragraph(f"<b>{E(x)}</b>", N) for x in head]] + [[Paragraph(E(x), N) for x in r] for r in rows]
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#efe3c8")),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cbb98f")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
        return t
    st = [Paragraph("TEAK &amp; TIDE SOURCING · Sourcing agent in India", S),
          Paragraph(E(p["name"]) + " — product specification", H),
          Paragraph(("Material: " if c.get("goods") else "Botanical name: ") + f"{E(p['bot'])} · HS code: {E(p['hs'])}", N), Spacer(1, 4),
          Paragraph(E(p["intro"]), N),
          Paragraph("Varieties and grades", H2), T(p["varieties"], [60*mm, 118*mm], ("Variety / grade", "Notes")),
          *( [Paragraph(E(p["vspec"]["title"]), H2), T(p["vspec"]["rows"], [178*mm/len(p["vspec"]["cols"])]*len(p["vspec"]["cols"]), p["vspec"]["cols"]), Paragraph(E(p["vspec"]["note"]), S)] if p.get("vspec") else [] ),
          Paragraph("Product specification" if c.get("goods") else "Physical specification", H2), T(p["phys"], [62*mm, 76*mm, 40*mm], ("Parameter", "Specification", "Reference")),
          Paragraph("Quality tests and compliance" if c.get("goods") else "Chemical and safety specification", H2), T(p["chem"], [62*mm, 76*mm, 40*mm], ("Parameter", "Specification", "Reference")),
          Paragraph("Packing", H2), Paragraph(E(p["pack"]) + ". Container load confirmed in the quote.", N), Spacer(1, 6),
          Paragraph("Typical export specification. The final specification is agreed in the contract, matched to the approved sample and "
                    "confirmed by a lab report for each lot. " + E(c["pdfnote"]) + " In most orders the buyer pays the supplier directly; our service fee is agreed in writing.", S),
          Spacer(1, 6),
          Paragraph(f"hello@teakandtidesourcing.com · WhatsApp +91 70423 67845 · {DOMAIN}{c['path']}{p['slug']}/ · Issued {TODAY_H}", S)]
    doc.build(st)

def grid_section(c, items, extra, fmap, old):
    groups = []
    for x in items + extra:
        if x["group"] not in groups: groups.append(x["group"])
    m = re.search(r'<div class="sec-head">.*?</div>', old, re.S)
    head = m.group(0) if m else ""
    head = head.replace("Tap a product name to see its photo.", "Tap a product to see its full specification, grades and packing.").replace("Tap a product to see its photo.", "Tap a product to see its full specification and quality tests.")
    out = [f'<!-- CATALOG --><section class="block catalog" data-cat="{ {"/agricultural-products/":"agriculture","/dry-fruits/":"dryfruits"}.get(c["path"], c["path"].strip("/")) }" id="catalogue"><div class="wrap">{GRID_CSS}{head}']
    for g in groups:
        gi = [x for x in items + extra if x["group"] == g]
        out.append(f'<h3 class="pc-group">{E(g)} <span>{len(gi)}</span></h3><ul class="pg-grid">')
        for x in gi:
            f = fmap.get(x.get("finder", "")) or {}
            forms = f.get("f") if f.get("f") not in (None, "None", "") else ", ".join(v[0] for v in x["varieties"][:3])
            u = f'{c["path"]}{x["slug"]}/'
            more = "View details"
            if x.get("nopage"):
                u = x.get("link") or ("/contact/?product=" + E(x["short"])); more = "Read guide" if x.get("link") else "Send enquiry"
                if not forms or forms == "None": forms = f.get("e") or "On request"
            im = img_of(x, fmap, 600)
            out.append(f'<li class="pg-card"><a class="pg-img" href="{u}" tabindex="-1" aria-hidden="true"><img src="{E(im)}" alt="{E(x["short"])} from India" loading="lazy" decoding="async" width="600" height="450" onerror="this.remove()"></a>'
                       f'<div class="pg-body"><h4><a href="{u}" style="color:inherit;text-decoration:none">{E(x["short"])}</a></h4><p>{E(forms)}</p><a class="pg-more" href="{u}">{more}</a></div></li>')
        out.append("</ul>")
    out.append('<p class="pc-foot">Export figures on each product page are India\'s national totals for the year shown. Need a product that is not listed? Send us the product, grade and quantity, and we will source it.</p></div></section>\n<!-- CATALOG -->')
    return "".join(out)

def main(cat):
    c, items, extra = load(cat)
    fl = finder(); fmap = {x["n"]: x for x in fl}
    tpl = open(f"{SITE}/cookie-policy/index.html").read()
    items = [x for x in items if not x.get("nopage")] + [x for x in items if x.get("nopage")]
    allp = [x for x in items + extra if not x.get("nopage")]
    reg = []
    for p in allp:
        url, view, title, desc, h = page_html(p, c, items, fmap, tpl)
        d = SITE + url; os.makedirs(d, exist_ok=True)
        open(d + "index.html", "w").write(h)
        pdf(p, c, fmap, d + f"{p['slug']}-specification.pdf")
        reg.append((view, url, title, desc, p))
    # category grid
    cp = f"{SITE}{c['path']}index.html"; ch = open(cp).read()
    s = ch.index("<!-- CATALOG -->"); e = ch.index("<!-- CATALOG -->", s + 10) + len("<!-- CATALOG -->")
    ch = ch[:s] + grid_section(c, items, extra, fmap, ch[s:e]) + ch[e:]
    open(cp, "w").write(ch)
    # app.js
    a = open(f"{SITE}/assets/app.js").read()
    def add_obj(name, k, v):
        nonlocal a
        mm = re.search(r"var %s = \{" % name, a)
        if f'"{k}":' in a[mm.end():mm.end() + 400000].split("};")[0]: return
        a = a[:mm.end()] + f'"{k}": {json.dumps(v, ensure_ascii=False)}, ' + a[mm.end():]
    for view, url, title, desc, p in reg:
        add_obj("PATHS", view, url); add_obj("NAV", view, "products"); add_obj("TITLES", view, title)
        mm = re.search(r"var VIEWS = \[", a)
        if f'"{view}"' not in a[mm.end():a.index("];", mm.end())]:
            a = a[:mm.end()] + f'"{view}", ' + a[mm.end():]
    open(f"{SITE}/assets/app.js", "w").write(a)
    # finder links
    for x in fl:
        for p in allp:
            if x["n"] == p.get("finder"): x["u"] = f"{c['path']}{p['slug']}/"
    json.dump(fl, open(f"{SITE}/assets/finder.json", "w"), ensure_ascii=False)
    # sitemap
    sm = open(f"{SITE}/sitemap.xml").read()
    for view, url, title, desc, p in reg:
        loc = f"<loc>{DOMAIN}{url}</loc>"
        if loc not in sm:
            sm = sm.replace("</urlset>", f"<url>{loc}<lastmod>{TODAY}</lastmod></url>\n</urlset>")
    sm = re.sub(r"(<loc>%s%s</loc>\s*<lastmod>)[^<]*" % (re.escape(DOMAIN), re.escape(c["path"])), r"\g<1>" + TODAY, sm)
    open(f"{SITE}/sitemap.xml", "w").write(sm)
    # llms.txt
    ll = open(f"{SITE}/llms.txt").read()
    add = [f"- [{t}]({DOMAIN}{u}): {d}" for v, u, t, d, p in reg if f"{DOMAIN}{u})" not in ll]
    if add:
        ll = ll.rstrip("\n") + f"\n\n## {c['label']} product specifications\n" + "\n".join(add) + "\n"
        open(f"{SITE}/llms.txt", "w").write(ll)
    print(len(reg), "pages")

if __name__ == "__main__":
    main(sys.argv[1])
