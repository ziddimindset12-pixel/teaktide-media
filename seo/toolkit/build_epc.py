import sys; sys.path.insert(0, "/home/claude/tk")
from common import *
P = "/export-promotion-councils-india/"
G = [
 ("Food, spices and agricultural products", [
  ("APEDA", "Agricultural and Processed Food Products Export Development Authority", "New Delhi", "Fruits, vegetables, cereals and rice, processed food, dairy, meat and poultry, confectionery, beverages, pickles, floriculture, herbal plants and cashew products"),
  ("Spices Board", "Spices Board India", "Kochi", "Spices: whole, ground and value-added (exporters register with the Board)"),
  ("IOPEPC", "Indian Oil Seeds and Produce Export Promotion Council", "Mumbai", "Sesame, niger seed, groundnut and other oilseeds, vegetable oils and related products"),
  ("Tea Board", "Tea Board India", "Kolkata", "Tea"),
  ("Coffee Board", "Coffee Board of India", "Bengaluru", "Coffee"),
  ("CDB", "Coconut Development Board", "Kochi", "Coconut products (except those made from husk and fibre)"),
  ("MPEDA", "Marine Products Export Development Authority", "Kochi", "Seafood: shrimp, prawn, fish, crab, lobster and shellfish"),
  ("Tobacco Board", "Tobacco Board", "Guntur", "Unmanufactured and manufactured tobacco"),
 ]),
 ("Herbs, botanicals, chemicals and pharma", [
  ("SHEFEXIL", "Shellac and Forest Products Export Promotion Council", "Kolkata", "Shellac and lac, guar gum, herbs and plant extracts, oil cakes, minor forest produce, nutraceuticals"),
  ("Pharmexcil", "Pharmaceuticals Export Promotion Council", "Hyderabad", "Medicines and formulations, herbal and AYUSH products, nutraceuticals, diagnostics, surgicals"),
  ("CHEMEXCIL", "Basic Chemicals, Pharmaceuticals and Cosmetics Export Promotion Council", "Mumbai", "Basic chemicals, dyes, cosmetics, essential oils, castor oil and its derivatives"),
 ]),
 ("Textiles, apparel and home furnishings", [
  ("AEPC", "Apparel Export Promotion Council", "Gurugram", "Ready-made garments"),
  ("TEXPROCIL", "Cotton Textiles Export Promotion Council", "Mumbai", "Cotton yarn, fabrics, made-ups such as towels and bed linen, raw cotton"),
  ("HEPC", "Handloom Export Promotion Council", "Chennai", "Handloom fabrics, home furnishings, handloom carpets and floor coverings"),
  ("PDEXCIL", "Powerloom Development and Export Promotion Council", "Mumbai", "Powerloom fabrics and products"),
  ("ISEPC", "Indian Silk Export Promotion Council", "Mumbai", "Natural silk and silk blends, silk garments and carpets"),
  ("SRTEPC", "Synthetic and Rayon Textiles Export Promotion Council", "Mumbai", "Synthetic and rayon (man-made fibre) yarns and fabrics"),
  ("WOOLTEXPRO", "Wool Industry Export Promotion Council", "Mumbai", "Wool textiles"),
  ("W&WEPC", "Wool and Woollens Export Promotion Council", "New Delhi", "Woollen products"),
  ("JPDEPC", "Jute Products Development and Export Promotion Council", "Kolkata", "Jute and jute-blend products, including bags"),
 ]),
 ("Leather, handicrafts, carpets and jewellery", [
  ("CLE", "Council for Leather Exports", "Chennai", "Finished leather, leather goods, footwear, garments and saddlery"),
  ("EPCH", "Export Promotion Council for Handicrafts", "New Delhi", "Metalware, woodware, hand-printed and embroidered textiles, stoneware, jute crafts, papier-mâché, incense sticks and attars"),
  ("CEPC", "Carpet Export Promotion Council", "New Delhi", "Hand-knotted, tufted and other carpets, rugs and dhurries"),
  ("GJEPC", "Gem and Jewellery Export Promotion Council", "Mumbai", "Diamonds, gemstones, gold and silver jewellery, costume jewellery"),
  ("Coir Board", "Coir Board", "Kochi", "Coir fibre, mats, rugs and coir products"),
 ]),
 ("Engineering, materials and other products", [
  ("EEPC India", "EEPC India (Engineering Export Promotion Council)", "Kolkata", "Machinery, auto components, tools, pumps, metal products, medical instruments"),
  ("CAPEXIL", "CAPEXIL", "Kolkata", "Minerals, granite and stone, ceramics, glass, cement, paper, plywood, rubber goods, animal by-products"),
  ("PLEXCONCIL", "Plastics Export Promotion Council", "Mumbai", "Plastic raw materials, packaging, films and plastic products"),
  ("SGEPC", "Sports Goods Export Promotion Council", "New Delhi", "Sports goods"),
  ("Rubber Board", "Rubber Board", "Kottayam", "Natural rubber"),
  ("ESC", "Electronics and Computer Software Export Promotion Council", "New Delhi", "Electronics hardware, components, software and IT services"),
  ("TEPC", "Telecom Equipment and Services Export Promotion Council", "New Delhi", "Telecom equipment and services"),
  ("MEDEPC", "Mobile and Electronic Devices Export Promotion Council", "New Delhi", "Mobile phones, devices and electronic parts"),
 ]),
 ("Councils for all sectors", [
  ("FIEO", "Federation of Indian Export Organisations", "New Delhi", "Apex body for exporters in every sector, including merchant exporters"),
  ("EPCES", "Export Promotion Council for EOUs and SEZ Units", "New Delhi", "Export-oriented units and SEZ units"),
  ("SEPC", "Services Export Promotion Council", "Gurugram", "Service exports"),
  ("PEPC", "Project Exports Promotion Council of India", "New Delhi", "Project exports"),
 ]),
]
n = sum(len(r) for _, r in G)
rows = ""
for gname, items in G:
    rows += f'<h3 class="epc-g">{esc(gname)}</h3><div class="epc-tw"><table class="epc"><thead><tr><th>Council</th><th>Head office</th><th>Products covered</th></tr></thead><tbody>'
    for ab, full, city, prod in items:
        nm = f"<strong>{esc(ab)}</strong><span>{esc(full)}</span>" if ab != full else f"<strong>{esc(full)}</strong>"
        rows += f"<tr><td>{nm}</td><td>{esc(city)}</td><td>{esc(prod)}</td></tr>"
    rows += "</tbody></table></div>"
QS = [
 ("What is an export promotion council in India?", "It is a body set up under India's Foreign Trade Policy to promote exports of a product group. Exporters register with the council for their product and receive a Registration-cum-Membership Certificate (RCMC)."),
 ("What is an RCMC?", "RCMC stands for Registration-cum-Membership Certificate. Indian exporters need it from the council that covers their main product to claim export benefits under the Foreign Trade Policy."),
 ("Should I ask my Indian supplier for an RCMC?", "Yes. A valid RCMC from the right council, together with the GST registration and Import Export Code, is a quick way to confirm that a supplier is a registered exporter."),
 ("Does membership of a council prove product quality?", "No. Membership shows the business is registered as an exporter. Quality still has to be checked through samples, a factory check and an inspection before shipment."),
 ("Which council covers spices and which covers rice?", "Spices exporters register with the Spices Board. Rice, fruits, vegetables and most processed food come under APEDA."),
]
STYLE = """<style>
.epc-g{margin:30px 0 10px;font-size:1.25rem}
.epc-tw{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--gold-line);border-radius:10px;background:#fff}
table.epc{border-collapse:collapse;width:100%;min-width:620px;font-size:.95rem}
table.epc th{background:#0c3326;color:#f0cf8c;text-align:left;padding:10px 12px;font-weight:600;font-size:.85rem;letter-spacing:.02em}
table.epc td{padding:11px 12px;border-top:1px solid #eee4d1;vertical-align:top}
table.epc td:first-child{width:34%}table.epc td:nth-child(2){width:16%;white-space:nowrap}
table.epc td strong{display:block;color:#0c3326}table.epc td span{display:block;font-size:.85rem;color:#56655e;margin-top:2px}
.epc-cat{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));margin:14px 0}
.epc-cat div{border:1px solid var(--gold-line);border-radius:10px;padding:12px 14px;background:#faf7f0;font-size:.95rem}
.epc-cat b{display:block;color:#0c3326;margin-bottom:2px}
</style>"""
body = f"""{STYLE}
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/buyer-toolkit/">Buyer Toolkit</a> / Export promotion councils</div><span class="eyebrow">Buyer Toolkit · Directory</span><h1>Export Promotion Councils in India: Full List by Product</h1><p>Which council or board covers the product you are buying, and how to use it to check an Indian supplier.</p></div></section>
  <section class="block"><div class="wrap article">
    <p>The official DGFT list names {n} export promotion councils, commodity boards and export development authorities. Each one looks after a group of products. Every Indian exporter registers with the council that covers its main product and receives a membership certificate called an <strong>RCMC</strong> (Registration-cum-Membership Certificate).</p>
    <p>For a buyer, this is useful in two ways. You can ask a supplier for its RCMC as part of your checks, and you can see which council organises the trade fairs and buyer-seller meets for your product.</p>
    <h2>Quick guide: which council for your product</h2>
    <div class="epc-cat">
      <div><b>Spices</b>Spices Board</div>
      <div><b>Rice, fruits, vegetables, processed food</b>APEDA</div>
      <div><b>Dry fruits and nuts</b>APEDA, which also lists cashew products</div>
      <div><b>Sesame and oilseeds</b>IOPEPC</div>
      <div><b>Herbs, guar gum, plant extracts</b>SHEFEXIL; herbal medicines and supplements: Pharmexcil</div>
      <div><b>Essential oils and cosmetics</b>CHEMEXCIL</div>
      <div><b>Garments</b>AEPC</div>
      <div><b>Towels, bed linen, cotton fabrics</b>TEXPROCIL; handloom products: HEPC</div>
      <div><b>Leather goods and footwear</b>CLE</div>
      <div><b>Handicrafts, brass, wood, incense</b>EPCH</div>
      <div><b>Rugs and carpets</b>CEPC</div>
      <div><b>Jute bags</b>JPDEPC</div>
    </div>
    <h2>Full list of councils and boards</h2>
    {rows}
    <p style="font-size:.9rem;color:#56655e;margin-top:14px">Source: Directorate General of Foreign Trade, <a href="https://content.dgft.gov.in/Website/dgftprod/3020e31a-d8b5-480d-b099-809d219b9020/APPENDIX%202T%20as%20on%2006.02.2023.pdf" target="_blank" rel="noopener">Appendix 2T of the Foreign Trade Policy</a> (list as on 6 February 2023). Product descriptions are shortened.</p>
    <h2>How to use this when checking a supplier</h2>
    <ol>
      <li>Find your product in the list above and note the council that covers it.</li>
      <li>Ask the supplier for a copy of its RCMC, GST registration and Import Export Code (IEC).</li>
      <li>Check that the RCMC is from the right council, is still valid, and is in the same company name as the invoice and bank account.</li>
      <li>For food, also ask for FSSAI and, for spices, the Spices Board exporter registration.</li>
    </ol>
    <p>Want the full set of checks? Download our <a href="/supplier-verification-checklist/">free supplier verification checklist</a>, or let us <a href="/supplier-verification-india/">verify a supplier for you</a>.</p>
    {faq_html(QS)}
    <p style="margin-top:28px;font-size:15px"><strong>More in the Buyer Toolkit:</strong> <a href="/product-finder/">Product finder</a> · <a href="/free-tools/">Import calculators</a> · <a href="/glossary/">Sourcing glossary</a> · <a href="/buyer-toolkit/">All tools</a></p>
  </div></section>"""
ld = [crumbs("Export promotion councils", P, TK), faq_ld(QS),
      {"@context": "https://schema.org", "@type": "Article", "headline": "Export Promotion Councils in India: Full List by Product", "datePublished": "2026-12-01", "dateModified": "2026-12-01", "mainEntityOfPage": BASE + P, "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "logo": {"@type": "ImageObject", "url": BASE + "/logo.webp"}}}]
title = "Export Promotion Councils in India: List by Product"
desc = "The 37 Indian export promotion councils and commodity boards, the products each covers, and how buyers use the RCMC to check a supplier."
assert len(title) <= 60 and len(desc) <= 155, (len(title), len(desc))
print(make_page(P, "export-councils", title, desc, body, ld), n)
