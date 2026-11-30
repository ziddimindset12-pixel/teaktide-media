import sys; sys.path.insert(0, "/home/claude/tk")
from common import *
P = "/buyer-toolkit/"
I = {
 "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
 "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18h2M12 18h2M16 15v3"/>',
 "box": '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5L12 12l9-4.5M12 12v9"/>',
 "fabric": '<path d="M4 6c3-2 5 2 8 0s5 2 8 0v12c-3 2-5-2-8 0s-5-2-8 0z"/>',
 "check": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 14l2 2 4-4"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "book": '<path d="M4 5c3-1 6-1 8 1 2-2 5-2 8-1v14c-3-1-6-1-8 1-2-2-5-2-8-1z"/><path d="M12 6v14"/>',
 "news": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 9h6M7 13h10M7 16h10"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-4.5"/>',
}
def card(icon, title, text, href, tag=None, cta="Open"):
    t = f'<span class="tk-tag">{tag}</span>' if tag else ""
    return f'<a class="tk-card" href="{href}"><span class="tk-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[icon]}</svg></span><span class="tk-t">{esc(title)}{t}</span><span class="tk-d">{esc(text)}</span><span class="tk-go">{cta} →</span></a>'
SEC = [
 ("Find and plan", "Work out where your product is made and what it will cost to land.", [
  card("search", "Product finder", "Search 190+ products to see which Indian states and clusters make them and who buys them.", "/product-finder/", "Popular"),
  card("calc", "Landed cost calculator", "Supplier price plus freight, insurance, duty, import tax and local charges: the real cost of one unit.", "/free-tools/"),
  card("box", "CBM and container calculator", "Carton volume, volumetric weight for air and courier, and roughly how many cartons fit in a container.", "/free-tools/"),
  card("fabric", "GSM calculator", "Fabric and towel weight in grams per square metre, worked out from a weighed sample.", "/free-tools/"),
 ]),
 ("Check suppliers", "Protect your deposit before you pay an Indian supplier.", [
  card("check", "Supplier verification checklist", "Two-page PDF: documents, factory checks, samples, safe payment terms and red flags.", "/supplier-verification-checklist/", "PDF", "Download"),
  card("flag", "Export promotion councils", "All 37 Indian councils and boards by product, and how to check a supplier's RCMC.", "/export-promotion-councils-india/", "New"),
  card("shield", "Supplier verification service", "Want it done for you? We check documents, the factory and samples on the ground.", "/supplier-verification-india/", None, "See service"),
 ]),
 ("Learn the basics", "Plain-English guides for buying from India.", [
  card("book", "Sourcing glossary", "FOB, CIF, DDP, MOQ, AQL, IEC, HS code and other terms you will meet when buying from India.", "/glossary/"),
  card("news", "Buyer guides", "Country import guides and product guides, from spices and rice to leather and textiles.", "/blog/", None, "Read guides"),
 ]),
]
STYLE = """<style>
.tk-sec{margin:34px 0 8px}.tk-sec h2{margin:0 0 4px}.tk-sec p{margin:0 0 14px;color:var(--muted)}
.tk-grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}
.tk-card{display:flex;flex-direction:column;gap:6px;padding:18px;border:1px solid var(--gold-line);border-radius:14px;background:#fff;text-decoration:none;color:var(--ink);transition:transform .2s,box-shadow .2s,border-color .2s}
.tk-card:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(12,51,38,.10);border-color:#c4924a}
.tk-ic{width:46px;height:46px;border-radius:12px;background:#0c3326;color:#f0cf8c;display:grid;place-items:center;margin-bottom:6px}.tk-ic svg{width:24px;height:24px}
.tk-t{font-weight:700;font-size:1.08rem;color:#0c3326;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.tk-tag{font-size:.7rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;background:#f6ecd7;color:#8a5a1c;border-radius:999px;padding:3px 8px}
.tk-d{font-size:.95rem;color:#56655e;line-height:1.5;flex:1}
.tk-go{font-weight:600;color:#a8742c;font-size:.92rem;margin-top:4px}
.tk-wrap{max-width:1120px}
</style>"""
secs = "".join(f'<div class="tk-sec"><h2>{esc(h)}</h2><p>{esc(d)}</p><div class="tk-grid">{"".join(c)}</div></div>' for h, d, c in SEC)
QS = [
 ("Are the Buyer Toolkit tools free?", "Yes. The calculators, product finder, directory and glossary are free to use with no sign-up. The checklist PDF only asks for your email."),
 ("Who is the toolkit for?", "Importers, retailers, brands and Amazon sellers who buy, or plan to buy, products from India."),
 ("Can Teak & Tide do the sourcing for me?", "Yes. We are a buying agent in Delhi NCR. Send us your product, quantity and destination and we reply within one business day."),
]
body = f"""{STYLE}
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Buyer Toolkit</div><span class="eyebrow">Free tools · No sign-up</span><h1>Buyer Toolkit: India Import Tools for Overseas Buyers</h1><p>Calculators, a product finder, a supplier checklist and a council directory, made for buyers sourcing from India.</p></div></section>
  <section class="block"><div class="wrap tk-wrap">
    {secs}
    <div class="article" style="margin-top:34px;max-width:none">{faq_html(QS)}</div>
  </div></section>"""
items = [("Product finder", "/product-finder/"), ("Import calculators", "/free-tools/"), ("Supplier verification checklist", "/supplier-verification-checklist/"), ("Export promotion councils", "/export-promotion-councils-india/"), ("Sourcing glossary", "/glossary/"), ("Buyer guides", "/blog/")]
ld = [crumbs("Buyer Toolkit", P), faq_ld(QS), {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Buyer Toolkit", "url": BASE + P, "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + u} for i, (n, u) in enumerate(items)]}}]
title = "Buyer Toolkit: Free India Import Tools | Teak & Tide"
desc = "Free tools for buyers sourcing from India: product finder, landed cost and CBM calculators, supplier checklist and export council directory."
assert len(title) <= 60 and len(desc) <= 155, (len(title), len(desc))
print(make_page(P, "buyer-toolkit", title, desc, body, ld))
