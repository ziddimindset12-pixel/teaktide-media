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
 "leaf": '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19l7-7"/>',
 "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/>',
 "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
 "ticket": '<path d="M4 8V6h16v2a2 2 0 0 0 0 4v2H4v-2a2 2 0 0 0 0-4z"/><path d="M4 14v4h16v-4"/>',
 "globe": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.6 3.6 5.5 3.6 8.5S14.5 17.9 12 20.5C9.5 17.9 8.4 15 8.4 12S9.5 6.1 12 3.5z"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.3"/>',
 "swap": '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
 "scale": '<path d="M12 4v16M6 20h12M5 8h14M5 8l-2.5 6a3 3 0 0 0 5 0zM19 8l-2.5 6a3 3 0 0 0 5 0z"/>',
 "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
 "user": '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1-4 4-6 7-6s6 2 7 6"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-4.5"/>',
}
def card(icon, title, text, href, tag=None, cta="Open"):
    t = f'<span class="tk-tag">{tag}</span>' if tag else ""
    return f'<a class="tk-card" href="{href}"><span class="tk-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[icon]}</svg></span><span class="tk-t">{esc(title)}{t}</span><span class="tk-d">{esc(text)}</span><span class="tk-go">{cta} →</span></a>'
SEC = [
 ("Find products and plan", "Where it is made, when to buy and how long the order will take.", [
  card("search", "Product finder", "Search 190+ products to see which Indian states and clusters make them and who buys them.", "/product-finder/", "Popular"),
  card("leaf", "Crop and harvest calendar", "Harvest windows and the best months to buy Indian spices, rice, herbs, nuts and produce.", "/india-crop-calendar/"),
  card("clock", "Order timeline planner", "From first sample to goods at your port: estimated dates by product and destination.", "/order-timeline-planner/"),
  card("cal", "India holiday calendar 2027", "Festivals that slow Indian factories, with a checker for your planned ship date.", "/india-holiday-calendar/"),
  card("ticket", "Trade fair calendar 2027", "Sourcing fairs in India and abroad for food, textiles, leather and home decor buyers.", "/trade-fair-calendar-2027/"),
 ]),
 ("Costs, duty and customs", "Work out duty, compare terms and see the real cost of an order.", [
  card("globe", "Import duty checker", "Trade agreements, extra tariffs and import tax for goods from India, by country.", "/import-duty-checker/", "Popular"),
  card("tag", "HS code finder", "Search 1,700+ HS codes for food, spices, herbs, leather, textiles, clothing, rugs and handicrafts.", "/hs-code-finder-india/"),
  card("calc", "Landed cost calculator", "Supplier price plus freight, insurance, duty, import tax and local charges: the real cost of one unit.", "/free-tools/"),
  card("swap", "EXW vs FOB vs CIF vs DDP", "What each Incoterm includes, what you still pay, and the total landed cost.", "/incoterms-cost-comparison/"),
  card("scale", "Supplier quote comparison", "Put up to three quotes on the same basis and find the real cheapest supplier.", "/supplier-quote-comparison/"),
  card("box", "CBM and container calculator", "Carton volume, volumetric weight for air and courier, and roughly how many cartons fit in a container.", "/free-tools/"),
  card("fabric", "GSM calculator", "Fabric and towel weight in grams per square metre, worked out from a weighed sample.", "/free-tools/"),
 ]),
 ("Suppliers, quality and paperwork", "Protect your deposit and get the shipment through customs.", [
  card("check", "Supplier verification checklist", "Two-page PDF: documents, factory checks, samples, safe payment terms and red flags.", "/supplier-verification-checklist/", "PDF", "Download"),
  card("shield", "AQL sample size calculator", "How many pieces to inspect and how many defects to allow, using the ISO 2859-1 tables.", "/aql-calculator/"),
  card("doc", "Import documents checklist", "The paperwork to ask your Indian supplier for, and the registrations you need at home.", "/import-documents-checklist/"),
  card("flag", "Export promotion councils", "All 37 Indian councils and boards by product, and how to check a supplier's RCMC.", "/export-promotion-councils-india/"),
 ]),
 ("Learn the basics", "Plain-English guides for buying from India.", [
  card("book", "Sourcing glossary", "FOB, CIF, DDP, MOQ, AQL, IEC, HS code and other terms you will meet when buying from India.", "/glossary/"),
  card("news", "Buyer guides", "Country import guides and product guides, from spices and rice to leather and textiles.", "/blog/", None, "Read guides"),
  card("user", "Supplier verification service", "Want it done for you? We check documents, the factory and samples on the ground.", "/supplier-verification-india/", None, "See service"),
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
 ("Are the Buyer Toolkit tools free?", "Yes. All the calculators, calendars, finders and checklists are free to use with no sign-up. The checklist PDF only asks for your email."),
 ("Who is the toolkit for?", "Importers, retailers, brands and Amazon sellers who buy, or plan to buy, products from India."),
 ("Can Teak & Tide do the sourcing for me?", "Yes. We are a buying agent in Delhi NCR. Send us your product, quantity and destination and we reply within one business day."),
]
body = f"""{STYLE}
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Buyer Toolkit</div><span class="eyebrow">Free tools · No sign-up</span><h1>Buyer Toolkit: India Import Tools for Overseas Buyers</h1><p>16 free tools for buyers sourcing from India: plan the order, work out duty and cost, check suppliers and get the paperwork right.</p></div></section>
  <section class="block"><div class="wrap tk-wrap">
    {secs}
    <div class="article" style="margin-top:34px;max-width:none">{faq_html(QS)}</div>
  </div></section>"""
items = [(n, u) for n, u in [("Product finder","/product-finder/"),("Crop and harvest calendar","/india-crop-calendar/"),("Order timeline planner","/order-timeline-planner/"),("India holiday calendar 2027","/india-holiday-calendar/"),("Trade fair calendar 2027","/trade-fair-calendar-2027/"),("Import duty checker","/import-duty-checker/"),("HS code finder","/hs-code-finder-india/"),("Import calculators","/free-tools/"),("Incoterms cost comparison","/incoterms-cost-comparison/"),("Supplier quote comparison","/supplier-quote-comparison/"),("Supplier verification checklist","/supplier-verification-checklist/"),("AQL sample size calculator","/aql-calculator/"),("Import documents checklist","/import-documents-checklist/"),("Export promotion councils","/export-promotion-councils-india/"),("Sourcing glossary","/glossary/")]]
ld = [crumbs("Buyer Toolkit", P), faq_ld(QS), {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Buyer Toolkit", "url": BASE + P, "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + u} for i, (n, u) in enumerate(items)]}}]
title = "Buyer Toolkit: Free India Import Tools | Teak & Tide"
desc = "16 free tools for buyers sourcing from India: duty checker, HS codes, AQL, landed cost, crop and holiday calendars, quote comparison and more."
assert len(title) <= 60 and len(desc) <= 155, (len(title), len(desc))
print(make_page(P, "buyer-toolkit", title, desc, body, ld))
