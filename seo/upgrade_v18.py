"""Batch 18 upgrades (22 Dec 2026):
C(1) home page: byline + updated date, short answer, duty table, role map, documents table, mistakes, FAQ + schema.
B1/B2 USA 2027 products guide: CTR title/description, US rules table, 2 FAQs, sources.
B1 South Africa import guide: CTR title (drop 2026), trade data, SARS detail, duty table, FAQ, sources.
B1 crop calendar title. Duty checker facts (EU signed 16 Dec, Canada CEPA concluded). Tool count 16 -> 19."""
import re, json, html, sys, pathlib
sys.path.insert(0, '/home/claude/seo')
from posts_v15 import table
from posts_v7 import faq
SITE = pathlib.Path('/home/claude/site3'); BASE = 'https://teakandtidesourcing.com'
TODAY = '2026-12-22'
SA = '<div class="short-answer" style="margin:18px 0 26px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> '
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s)).strip()
AUTHOR = {"@type": "Person", "name": "Ashu Kumar Dhakre", "url": BASE + "/about/"}
def srcs(items): return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + '</ul><p><em>Facts checked on 22 December 2026.</em></p>'
def faq_schema(h):
    qs = re.findall(r'<details><summary>(.*?)</summary><div class="ans"><p>(.*?)</p></div></details>', h, re.S)
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qs]}
def set_faq_schema(t, scope):
    t = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?</script>', '', t, flags=re.S)
    return t.replace('</head>', '<script type="application/ld+json">' + json.dumps(faq_schema(scope), ensure_ascii=False, separators=(',', ':')) + '</script></head>', 1)
def set_title(t, title, desc, view=None):
    assert len(title) <= 60 and len(desc) <= 155, (title, len(title), len(desc))
    t = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)}</title>', t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(title)}">', t, count=1)
    for k in ('name="description"', 'property="og:description"'):
        t = re.sub(r'<meta ' + k + r' content="[^"]*">', f'<meta {k} content="{html.escape(desc)}">', t, count=1)
    t = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{html.escape(title)}">', t, count=1)
    t = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{html.escape(desc)}">', t, count=1)
    if view:
        a = SITE/'assets/app.js'; s = a.read_text()
        line = re.search(r'var TITLES = \{.*', s).group(0)
        new = re.sub(r'"%s": "[^"]*"' % view, f'"{view}": {json.dumps(title)}', line, count=1)
        assert new != line or json.dumps(title) in line, view
        a.write_text(s.replace(line, new))
    return t
def retoc(t):
    """Drop the TOC and h2 ids inside the article so add_toc.py rebuilds them with the new sections."""
    t = re.sub(r'\n    <nav class="toc-box".*?</nav>', '', t, count=1, flags=re.S)
    a = t.find('<div class="wrap article">'); b = t.find('</section>', a)
    return t[:a] + re.sub(r'<h2 id="[^"]*">', '<h2>', t[a:b]) + t[b:]

# ------------------------------------------------------------------ duty checker facts
f = SITE/'assets/duty-checker.js'; s = f.read_text()
s = s.replace('"EU–India agreement concluded in January 2026, signing set for 16 December 2026 in Brussels. It still needs approval after signing and is not yet in force, so normal EU duty applies."',
              '"EU–India agreement signed on 16 December 2026 in Brussels. It still needs European Parliament consent and is not yet in force, so normal EU duty applies."')
s = s.replace('"No trade agreement with India. Indian goods pay the normal (MFN) rate."',
              '"No trade agreement in force. India and Canada concluded CEPA negotiations on 12 December 2026, but it is not yet signed or in force, so Indian goods pay the normal (MFN) rate."')
s = s.replace('UPDATED="15 December 2026"', 'UPDATED="22 December 2026"')
assert 'signed on 16 December 2026' in s and 'concluded CEPA negotiations' in s and '22 December 2026' in s
f.write_text(s)

# ------------------------------------------------------------------ HOME (section C1)
f = SITE/'index.html'; t = f.read_text()
if 'id="home-guide"' not in t:
    BY = '<p class="post-meta" style="margin:10px 0 0;font-size:13px;opacity:.9;text-transform:none;letter-spacing:0">By <a href="/about/">Ashu Kumar Dhakre, Founder, Teak &amp; Tide Sourcing</a> · Updated 22 Dec 2026</p>'
    k = '<p class="tagline">Sourcing risk, handled.</p>'
    assert t.count(k) == 1; t = t.replace(k, k + '\n        ' + BY, 1)
    SHORT = ('<section class="block" style="padding-block:34px 0"><div class="wrap article">' + SA +
             'Teak &amp; Tide Sourcing is an independent sourcing agent based in India for overseas buyers. For each requirement we search suppliers afresh, check their registration and factory, compare quotes, get samples, follow production and inspect goods before you pay the balance. You pay the supplier directly, our service fee starts from 3%, and we usually send quotes within 7–10 days of a full requirement.</div></div></section>')
    k = '<section class="ck-top">'
    assert t.count(k) == 1; t = t.replace(k, SHORT + '\n  ' + k, 1)
    DUTY = table([
        ('USA', 'No agreement in force; interim deal announced 14 Dec 2026', 'Normal duty plus an extra 10% (Section 301)', 'Clothing and home textiles often 10–30% plus 10%'),
        ('United Kingdom', 'India–UK CETA in force since 15 July 2026', 'Most goods zero with proof of origin', 'Textiles, leather mostly zero with origin proof; VAT 20%'),
        ('European Union', 'Agreement signed 16 Dec 2026, not yet in force', 'Normal EU duty for now', 'Clothing often around 12%; import VAT by country'),
        ('Canada', 'CEPA concluded 12 Dec 2026, not yet in force', 'Normal (MFN) duty', 'Clothing and footwear often up to about 18%; GST 5% or HST'),
        ('Australia', 'India–Australia ECTA in force since 29 Dec 2022', 'Mostly zero with a certificate of origin', 'GST 10%; strict biosecurity for food and wood'),
        ('UAE', 'India–UAE CEPA in force since 1 May 2022', 'Mostly zero under CEPA (5% without it)', 'VAT 5%'),
    ], ('Market', 'Trade agreement with India', 'Duty on most Indian goods', 'Examples'))
    ROLES = table([
        ('Find and manage suppliers for a product', '<a href="/sourcing-agent-in-india/">Sourcing agent in India</a>'),
        ('A buying office for a retailer or wholesaler', '<a href="/buying-agent-in-india/">Buying agent in India</a>'),
        ('Apparel and home textiles, season after season', '<a href="/buying-house-in-india/">Buying house in India</a>'),
        ('A new product, samples and private label', '<a href="/product-sourcing-india/">Product sourcing</a> and <a href="/private-label-manufacturing-india/">private label</a>'),
        ('Raw materials on repeat contracts', '<a href="/procurement-services-india/">Procurement services</a>'),
        ('Check goods before you pay the balance', '<a href="/quality-inspection-india/">Quality inspection</a>'),
        ('Check a supplier you found yourself', '<a href="/supplier-verification-india/">Supplier verification</a> and <a href="/indiamart-supplier-verification/">IndiaMART supplier checks</a>'),
        ('Export documents, consolidation and shipping', '<a href="/export-sourcing-agent-india/">Export sourcing agent</a> and <a href="/ddp-shipping-from-india/">DDP shipping</a>'),
    ], ('What you need', 'Where to start'))
    DOCS = table([
        ('Commercial invoice and packing list', 'Supplier', 'Your broker declares the goods from these; the two must match exactly'),
        ('Shipping bill', 'Indian customs (filed on ICEGATE)', 'Export clearance in India; proof the goods left legally'),
        ('Bill of lading or air waybill', 'Shipping line, airline or forwarder', 'Title to the goods and release at your port'),
        ('Certificate of origin', 'Issued through DGFT or an authorised agency', 'Needed to claim zero or lower duty under a trade agreement'),
        ('Phytosanitary certificate', 'Plant quarantine authority in India', 'Spices, seeds, grains and many plant products'),
        ('Lab test report', 'Accredited laboratory', 'Food safety, textile chemicals or product safety in your market'),
    ], ('Document', 'Who issues it', 'Why it matters'))
    FAQ = faq(
("What does Teak & Tide Sourcing do?", "We are an independent sourcing agent based in India. We find and check suppliers for your requirement, compare quotes, get samples, follow production, inspect goods before shipment and coordinate export documents and freight."),
("Where is Teak & Tide based?", "We are based in India and work with suppliers across the country's main production clusters, for buyers in any country."),
("How much does a sourcing agent in India cost?", "Our service fee starts from 3% of the order value and is agreed in writing before you order. You pay the supplier directly for the goods; samples, courier and third-party tests are charged at cost."),
("What products can you source from India?", "Our main categories are spices, herbs, agricultural products, dry fruits and nuts, leather goods, handicrafts and home textiles, and we also source other products on request."),
("How long does it take to get quotes?", "Usually 7–10 days after we have a full requirement: product, specification, quantity, packing and destination. Samples and production take longer and depend on the product."),
("Do I need an import licence to buy from India?", "That depends on your country and product, not on India. Most countries need an importer registration (for example CARM in Canada or a SARS customs number in South Africa) and some products need a food, cosmetic or plant licence. Check our country guides or ask your customs broker."))
    EXTRA = f'''
  <section class="block" id="home-guide">
    <div class="wrap article">
      <h2>Buying from India in 2027: duty in your market</h2>
      <p>Duty can decide whether an Indian product works for you. 2026 changed a lot: the India–UK agreement came into force, the EU and India signed theirs, Canada and India concluded talks, and the US added a 10% tariff on most Indian goods. This is where things stand for our main buyer markets.</p>
      {DUTY}
      <p>These are summaries from our <a href="/import-duty-checker/">import duty checker</a>, last checked 22 December 2026. Check the duty checker for your HS code, then confirm the rate with your broker in the official tariff: <a href="https://hts.usitc.gov/" target="_blank" rel="noopener">US HTS</a>, <a href="https://www.trade-tariff.service.gov.uk/" target="_blank" rel="noopener">UK Trade Tariff</a>, <a href="https://trade.ec.europa.eu/access-to-markets/en/home" target="_blank" rel="noopener">EU Access2Markets</a>, <a href="https://www.cbsa-asfc.gc.ca/trade-commerce/tariff-tarif/menu-eng.html" target="_blank" rel="noopener">CBSA Customs Tariff</a> or the <a href="https://www.abf.gov.au/importing-exporting-and-manufacturing/tariff-classification" target="_blank" rel="noopener">Australian tariff</a>. Country detail: <a href="/sourcing-from-india-for-usa-buyers/">USA</a>, <a href="/sourcing-from-india-for-uk-buyers/">UK</a>, <a href="/sourcing-from-india-for-european-buyers/">Europe</a>, <a href="/sourcing-from-india-for-canadian-buyers/">Canada</a>, <a href="/sourcing-from-india-for-australian-buyers/">Australia</a>, <a href="/sourcing-from-india-for-uae-buyers/">UAE and Gulf</a>.</p>

      <h2>Which service fits what you need</h2>
      <p>Buyers come to us with very different jobs. Pick the one closest to yours; each page explains how that kind of work runs, what you receive and what it costs you.</p>
      {ROLES}

      <h2>What we check before you send money to a supplier</h2>
      <p>Most losses in India trade happen before the goods are made: a deposit paid to a trader posing as a factory, or to a company that is not registered to export. Before we recommend any supplier, we check what you can also check yourself in a few minutes:</p>
      <ul>
        <li>The GST registration on the <a href="https://services.gst.gov.in/services/searchtp" target="_blank" rel="noopener">GST portal</a>: legal name, status and principal place of business.</li>
        <li>The Import Export Code (IEC) issued by the <a href="https://www.dgft.gov.in/" target="_blank" rel="noopener">DGFT</a>, which every Indian exporter needs.</li>
        <li>For companies, the company master data on the <a href="https://www.mca.gov.in/" target="_blank" rel="noopener">MCA portal</a>.</li>
        <li>That the bank account on the proforma invoice is in the supplier's own legal name.</li>
        <li>A live video walk-through of the factory floor, not only the office, and a production sample before bulk.</li>
      </ul>
      <p>Our free <a href="/supplier-verification-checklist/">supplier verification checklist</a> walks through all of it, and the <a href="/rfq-template-indian-suppliers/">RFQ template</a> gets suppliers to quote on the same basis.</p>

      <h2>Documents every shipment from India should have</h2>
      {DOCS}
      <p>Our <a href="/import-documents-checklist/">import documents checklist</a> lists them by product and country. Indian export filings go through the customs portal <a href="https://www.icegate.gov.in/" target="_blank" rel="noopener">ICEGATE</a>, so a supplier should be able to share the shipping bill number once the goods are cleared.</p>

      <h2>Five mistakes first-time importers make</h2>
      <ol>
        <li><strong>Comparing quotes on different terms.</strong> An EXW price and a CIF price are not the same thing. Put them on one basis with the <a href="/incoterms-cost-comparison/">Incoterms comparison</a> and the <a href="/unit-price-converter/">unit price converter</a>.</li>
        <li><strong>Approving a sample but not writing down the spec.</strong> If GSM, purity, moisture or leather thickness is not in the order, it is not enforceable.</li>
        <li><strong>Paying the balance before inspection.</strong> Keep the balance until a pre-shipment check against an <a href="/aql-calculator/">AQL sample size</a>.</li>
        <li><strong>Forgetting Indian holidays and harvest seasons.</strong> Diwali slows factories, and new-crop spices arrive in set months. See the <a href="/india-holiday-calendar/">holiday calendar</a> and <a href="/india-crop-calendar/">crop calendar</a>.</li>
        <li><strong>Pricing without landed cost.</strong> Freight, duty, tax and broker fees can add a lot per unit. Run the numbers in the <a href="/landed-cost-calculator/">landed cost calculator</a> first.</li>
      </ol>
      {FAQ}
      <p>New to buying from India? Start with our guide to the <a href="/sourcing-agent-in-india/">sourcing agent in India</a> role, or browse the <a href="/blog/">buyer guides</a>.</p>
    </div>
  </section>
'''
    k = '<section class="block" style="padding-block:0 76px">'
    assert t.count(k) == 1; t = t.replace(k, EXTRA + '  ' + k, 1)
    t = t.replace('<b data-count="16">16</b><span>free buyer tools</span>', '<b data-count="19">19</b><span>free buyer tools</span>')
    t = set_faq_schema(t, EXTRA)
    wp = {"@context": "https://schema.org", "@type": "WebPage", "name": "Sourcing Agent in India for Overseas Buyers", "url": BASE + "/", "dateModified": TODAY, "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "url": BASE + "/"}}
    t = t.replace('</head>', '<script type="application/ld+json">' + json.dumps(wp, ensure_ascii=False) + '</script></head>', 1)
    assert t.count('"FAQPage"') == 1 and t.count('short-answer') == 1 and t.count('id="quote"') == t.count('id="quote"')
    f.write_text(t)

# ------------------------------------------------------------------ USA 2027 (B1 + B2)
f = SITE/'blog/products-to-import-from-india-to-usa-2027/index.html'; t = f.read_text()
if 'US rules to check by category' not in t:
    t = set_title(t, 'Import from India to USA 2027: Best Products & Tariffs',
                  'Which Indian products still pay off for US importers in 2027: the extra 10% tariff, the trade deal status, FDA and CBP rules, and how to protect margins.', 'blog-usa-2027')
    t = retoc(t)
    US = '''<h2>US rules to check by category</h2>
    <p>Duty is only half of the landed cost question. Each category also has US agency rules, and a shipment held at the port costs more than any tariff.</p>
    ''' + table([
        ('Spices, herbs, tea, nuts, rice', 'FDA', 'The Indian facility must be registered with FDA, and prior notice must be filed before the food arrives. US importers also need a Foreign Supplier Verification Program (FSVP).'),
        ('Clothing and home textiles', 'FTC, CBP', 'Fibre content, country of origin ("Made in India") and the maker or dealer identity on the label.'),
        ('Rugs', 'CPSC', 'Carpet and rug flammability standards (16 CFR 1630 and 1631).'),
        ('Children\'s products and toys', 'CPSC', 'Third-party testing and a Children\'s Product Certificate before sale.'),
        ('Wood and plant-based handicrafts', 'USDA APHIS', 'Lacey Act declaration for many wood and plant products; some need fumigation.'),
        ('All commercial shipments', 'CBP', 'Correct HTS code, a customs bond and an ISF filing for sea cargo before loading.'),
    ], ('Category', 'Agency', 'What to check')) + '''
    <p>Sea transit from India to US ports is roughly 30 to 45 days to either coast, depending on route and transshipment, so book orders for spring sales before Diwali production slowdowns. Our <a href="/blog/how-to-import-from-india-to-usa/">step-by-step US import guide</a> covers registration and clearance in more detail, and the <a href="/sourcing-from-india-for-usa-buyers/">US buyers page</a> explains how we work for American importers.</p>
    '''
    k = '<h2>Frequently asked questions</h2>'
    assert t.count(k) == 1; t = t.replace(k, US + k, 1)
    NEWQ = ('<details><summary>Do I need FDA approval to import spices from India?</summary><div class="ans"><p>FDA does not approve individual spice shipments, but the Indian facility must be registered with FDA, prior notice must be filed before arrival, and the US importer needs a Foreign Supplier Verification Program. Shipments can be sampled and refused at the port.</p></div></details>'
            '<details><summary>How long does shipping from India to the USA take?</summary><div class="ans"><p>Sea freight usually takes about 30 to 45 days port to port to either coast, plus time for customs and trucking. Air freight takes days and suits samples and urgent, light orders.</p></div></details>')
    i = t.find('<div class="faq">'); j = t.find('</div></details></div>', i) + len('</div></details>')
    t = t[:j] + NEWQ + t[j:]
    t = t.replace('<h2>Sources</h2><ul class="sources">', '<h2>Sources</h2><ul class="sources"><li><a href="https://www.fda.gov/industry/fda-import-process/prior-notice-imported-foods" target="_blank" rel="noopener">FDA: prior notice of imported foods</a></li><li><a href="https://www.fda.gov/industry/importing-fda-regulated-products/importing-human-foods" target="_blank" rel="noopener">FDA: importing human foods</a></li>', 1)
    assert 'prior-notice-imported-foods' in t
    s0 = t.find('<div class="faq">'); s1 = t.find('<h2>Sources</h2>')
    t = set_faq_schema(t, t[s0:s1])
    t = re.sub(r'"dateModified": ?"[^"]*"', f'"dateModified": "{TODAY}"', t)
    f.write_text(t)

# ------------------------------------------------------------------ SOUTH AFRICA (B1)
f = SITE/'blog/import-from-india-to-south-africa/index.html'; t = f.read_text()
if 'India–South Africa trade at a glance' not in t:
    t = set_title(t, 'Import from India to South Africa: Duty, VAT & Shipping',
                  'How South African businesses import from India: SARS importer registration, duty, 15% VAT on the uplifted value, ITAC permits, Durban shipping, checks.', 'blog-south-africa-import')
    t = retoc(t)
    TR = '''<h2>India–South Africa trade at a glance</h2>
    <p>According to India's High Commission in Pretoria, citing India's commerce ministry, India exported goods worth about US$5.84 billion to South Africa between April 2025 and January 2026, and total two-way trade in that period was about US$13.0 billion. Vehicles and components, pharmaceuticals, engineering goods, footwear, chemicals, textiles, rice and gems and jewellery are among the main Indian exports.</p>
    ''' + table([
        ('Agreement with India', 'None in force; SACU–India talks ongoing', 'Normal South African tariff applies'),
        ('Import VAT', '15%', 'On customs value + 10% uplift + duty'),
        ('Food and raw materials', 'Many raw materials duty-free', 'Check the tariff heading'),
        ('Clothing and textiles', 'Some of the highest rates in the tariff book', 'Price with the duty included'),
        ('Footwear and leather', 'Varies; footwear can be high', 'Check the exact heading'),
    ], ('Item', 'What applies', 'Note')) + '''
    <p>Summary from our <a href="/import-duty-checker/">import duty checker</a>; check the duty checker and the SARS tariff book for your HS code.</p>
    '''
    k = '<h2>1. Register with SARS as an importer</h2>'
    assert t.count(k) == 1; t = t.replace(k, TR + k, 1)
    k = '<h2>2. Understand duty and import VAT</h2>'
    ADD = '<p>SARS says any person, local or foreign, who imports goods into South Africa must register as an importer, and a foreign importer must nominate a South African registered agent first. Registration is done on SARS eFiling through the Registration, Licensing and Accreditation (RLA) system, where you link your organisation, assign the RLA roles and submit the application.</p>\n    '
    assert t.count(k) == 1; t = t.replace(k, ADD + k, 1)
    FQ = faq(
("Is there a free trade agreement between India and South Africa?", "No. A SACU–India preferential trade agreement has been under negotiation for years, but nothing is in force, so Indian goods pay the normal rates in the South African tariff book."),
("How is import VAT calculated in South Africa?", "SARS charges 15% VAT on the customs value plus a 10% uplift plus any duty. For goods worth R10,000 with R500 duty, VAT is charged on R11,500, which is R1,725."),
("Which port do goods from India arrive at?", "Most sea freight from India arrives at Durban, with some cargo going to Cape Town. Small and urgent orders often come by air to Johannesburg.")) + srcs([
("SARS: who must register as an importer", "https://www.sars.gov.za/customs-and-excise/registration-licensing-and-accreditation/importers/"),
("High Commission of India, Pretoria: India–South Africa relations (trade data)", "https://www.hcipretoria.gov.in/page/india-south-africa-relations/")])
    k = '<!-- TOOLS -->'
    assert t.count(k) == 1; t = t.replace(k, FQ + '\n    ' + k, 1)
    t = set_faq_schema(t, FQ)
    t = re.sub(r'"dateModified": ?"[^"]*"', f'"dateModified": "{TODAY}"', t)
    f.write_text(t)

# ------------------------------------------------------------------ crop calendar title (B1)
f = SITE/'india-crop-calendar/index.html'; t = f.read_text()
t = set_title(t, 'India Crop Calendar: Harvest Months for Spices & Rice',
              'When Indian spices, rice, herbs, nuts and fresh produce are harvested, and the best months to buy new crop. Free calendar for importers.')
f.write_text(t)

# ------------------------------------------------------------------ tool count 16 -> 19
n = 0
for p in SITE.rglob('*.html'):
    t = p.read_text(); o = t
    t = t.replace('All 16 tools →', 'All 19 tools →').replace('See all 16 tools', 'See all 19 tools').replace('16 free tools for buyers', '19 free tools for buyers')
    if t != o: p.write_text(t); n += 1
print('tool count updated in', n, 'files')
