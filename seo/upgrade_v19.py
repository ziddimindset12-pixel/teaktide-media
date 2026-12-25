"""Batch 19 upgrades (25 Dec 2026):
C(2) /buying-agent-in-india/ (buying office role): byline, updated date, short answer, ~1,800 words, tables, sources, 6 FAQ + schema.
B1 /blog/us-tariffs-on-indian-goods/: CTR title/description, status 25 Dec, GTRI coverage estimate, FAQ, source.
B1 /blog/eu-india-fta-duty-cuts/: CTR title/description."""
import re, json, html, sys, pathlib
sys.path.insert(0, '/home/claude/seo')
from posts_v15 import table
from posts_v7 import faq
_src = open('/home/claude/seo/upgrade_v18.py').read(); exec(_src[:_src.index('# ------------------------------------------------------------------ duty checker facts')])
TODAY = '2026-12-25'
def srcs(items): return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + '</ul><p><em>Facts checked on 25 December 2026.</em></p>'
X = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

# ------------------------------------------------------------------ C2 BUYING AGENT
f = SITE/'buying-agent-in-india/index.html'; t = f.read_text()
if 'id="ba-office"' not in t:
    m = re.search(r'<div data-view="lp-buying-agent" class="on">.*?<section class="block" id="guides-links">.*?</section></div>\n', t, re.S); old = m.group(0)
    video = re.search(r'<div class="yt-lite".*?</div>\n    <p style="font-size:.95rem[^\n]*</p>', old, re.S).group(0)
    tools = re.search(r'<!-- TOOLS -->.*?</div>(?=<h2>Frequently)', old, re.S).group(0)
    cta = re.search(r'<div class="cta-inline">.*?</div></div>', old, re.S).group(0)
    related = re.search(r'<p style="margin-top:28px;font-size:15px"><strong>Related:</strong>.*?</p>', old, re.S).group(0)
    related = related.replace('<strong>Related:</strong> <a href="/sourcing-agent-in-india/">Sourcing agent in India</a>', '<strong>Related:</strong> <a href="/sourcing-agent-in-india/">Sourcing agent in India</a> · <a href="/buying-house-in-india/">Buying house (apparel &amp; home textiles)</a> · <a href="/product-qc-checklists/">Product QC checklists</a> · <a href="/inspection-report-template/">Inspection report template</a>', 1)
    guides = re.search(r'<section class="block" id="guides-links">.*?</section>', old, re.S).group(0)
    BY = '<p class="post-meta" style="margin:12px 0 0;font-size:13px;text-transform:none;letter-spacing:0">By <a href="/about/">Ashu Kumar Dhakre, Founder, Teak &amp; Tide Sourcing</a> · Updated 25 Dec 2026</p>'
    STEPS = table([
        ('1. Brief and range', 'Day 0', 'You send the range: products, specs or reference samples, target prices, quantities, delivery windows and destination', 'A written confirmation of what we will source, open questions and the commitment fee note'),
        ('2. Supplier search and checks', 'Usually 7–10 days', 'We search suppliers for each product afresh and check GST, IEC, factory and export record', 'Named shortlist per product with check results, factory photos or video'),
        ('3. Costing and quotes', 'Same 7–10 days', 'Quotes put on one basis: price, Incoterm, MOQ, lead time, payment terms', 'Comparison sheet per product, with our comments on each supplier'),
        ('4. Samples', 'Often 1–3 weeks for existing designs; longer for new development', 'Factories make or pull samples; we check them before courier', 'Sample photos and measurements, then the samples by courier (at cost)'),
        ('5. Purchase order', 'After your approval', 'You issue the PO to the supplier; we check the PI, bank details and terms', 'Checked PO and proforma, sealed approved sample at the factory'),
        ('6. Production follow-up', 'Commonly 30–90 days, by product and order size', 'We track materials, production and packing against the agreed dates', 'Status updates with photos and videos; early warning on delays'),
        ('7. Inspection', 'When goods are finished and mostly packed', 'AQL pre-shipment inspection before you pay the balance', 'Inspection report with defects, measurements and photos'),
        ('8. Shipping', 'Booking 1–2 weeks before ready date', 'Documents and handover to your forwarder, or consolidation of several suppliers', 'Copies of invoice, packing list, BL or AWB and certificates'),
    ], ('Step', 'Typical time', 'What happens', 'What you receive'))
    PAYS = table([
        ('The goods', 'The supplier, directly, in its own name', 'Usually a deposit with the PO and the balance after inspection or against BL copy'),
        ('Samples and courier', 'At actual cost', 'Collected before samples are sent'),
        ('Third-party lab tests', 'At actual cost', 'Only when your market or product needs them'),
        ('Freight and insurance', 'Your forwarder, or the supplier on CIF/CFR terms', 'Depends on the Incoterm'),
        ('Import duty and taxes', 'In your country, at import', 'Use our duty checker for your HS code'),
        ('Our service fee', 'Teak & Tide', 'From 3% of order value, agreed in writing before you order'),
    ], ('Cost', 'Paid to', 'When'))
    FAQS = faq(
("What does a buying agent in India do?", "A buying agent acts as the buyer's office in India. We search and check suppliers for each product, put quotes on one basis, manage samples, follow production, inspect goods before you pay the balance and hand over shipments to your forwarder. We are paid only by the buyer."),
("Is a buying agent the same as a buying office?", "For a retailer or wholesaler, yes: a buying agent does the work a company's own buying office in India would do, without the cost of setting up an office and staff. You keep the supplier relationship and pay suppliers directly."),
("Does a buying agent take commission from suppliers?", "We do not. We are paid only by the buyer, so our interest is the same as yours. Ask any agent you consider to confirm this in writing."),
("How much does a buying agent in India charge?", "Our service fee starts from 3% of the order value and depends on the product, the services you need and the order size. Samples, courier and lab tests are charged at actual cost. A small commitment fee starts the project and is adjusted against the service fee."),
("How long does it take to get supplier quotes?", "Usually 7 to 10 days after we receive your full requirement. Samples, production and shipping take longer and depend on the product, the order size and the season."),
("Can you buy several products from different suppliers?", "Yes. Many retailers and wholesalers buy a range across categories. We manage each supplier separately and can consolidate goods from several suppliers into one shipment when the timing allows."))
    BODY = f'''<div data-view="lp-buying-agent" class="on">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Buying agent in India</div><span class="eyebrow">Buying agent · India</span><h1>A buying agent in India who sits on your side of the table</h1><p>Buying agents represent the buyer. Here is what that means and how we work for you.</p>{BY}</div></section>
  <section class="block"><div class="wrap article">

    <p>A buying agent acts for the buyer in dealings with manufacturers. The key word is <em>for</em>: a buying agent should negotiate in your interest, protect your quality standards and tell you the truth about suppliers, even when that is not what a factory wants to hear. For a retailer, wholesaler or importer, a buying agent in India works as your local buying office: the people on the ground who find suppliers, chase samples, watch production and check the goods before you pay.</p>
    {SA}Teak &amp; Tide works as an independent buying agent in India for overseas retailers, wholesalers and importers. We search suppliers afresh for each product, send named quotes on one basis usually within 7–10 days, follow samples and production, and inspect goods before you pay the balance. You pay suppliers directly, and our service fee starts from 3%.</div>
    {video}

    <h2 id="ba-office">A buying office without opening an office</h2>
    <p>Large retailers often run their own buying offices in India, with merchandisers, quality staff and an office lease. That only pays when the volume is large and steady. A buying agent gives smaller and mid-sized buyers the same functions on a per-order basis: one point of contact in India, suppliers checked before money moves, and reports you can forward to your own team.</p>
    <p>This page is about that role: buying a range of products for resale, season after season. If you are developing one new product from scratch, see <a href="/product-sourcing-india/">product sourcing</a>; for apparel and home-textile programmes run like a buying house, see <a href="/buying-house-in-india/">buying house in India</a>; for raw materials on contract, see <a href="/procurement-services-india/">procurement services</a>. The <a href="/sourcing-agent-in-india/">sourcing agent in India</a> page explains our overall approach.</p>

    <h2>Buying agent vs trader vs manufacturer</h2>
    <ul><li><strong>Manufacturer:</strong> makes the product and sells its own capacity.</li><li><strong>Trader:</strong> buys from manufacturers and resells at a margin. You often do not know who made your goods.</li><li><strong>Buying agent:</strong> finds and manages manufacturers for you, for a service fee. You know the supplier and pay them directly.</li></ul>
    <p>The difference shows up in the price and in control. With a trader, the factory price and the factory are hidden. With a buying agent, you see the supplier's own proforma invoice and you can visit the factory yourself.</p>

    <h2>How a buying cycle runs, step by step</h2>
    <p>Times below are typical ranges from our own process. They depend on the product, how complete your brief is, the season and how quickly you approve samples.</p>
    {STEPS}
    <p>The two places buyers lose most time are an incomplete brief (missing sizes, packing or target price) and slow sample approval. Our <a href="/rfq-template-indian-suppliers/">RFQ template</a> covers what suppliers need to quote properly, and the <a href="/order-timeline-planner/">order timeline planner</a> works back from your in-store date.</p>

    <h2>What you receive at each stage</h2>
    <ul>
      <li><strong>Supplier shortlist:</strong> the supplier's legal name, location, what we checked (GST status, IEC, company record where it is a company, factory video or visit) and anything we did not like.</li>
      <li><strong>Quote comparison:</strong> every quote on the same Incoterm, unit and packing, with MOQ, lead time and payment terms. You can also use our <a href="/supplier-quote-comparison/">quote comparison tool</a> yourself.</li>
      <li><strong>Sample report:</strong> photos and measurements before the samples leave India, so you do not pay courier for a sample that is clearly wrong.</li>
      <li><strong>Production updates:</strong> photos and short videos at agreed points, for example when materials arrive, when the first pieces are finished and when packing starts.</li>
      <li><strong>Inspection report:</strong> AQL result, defects by class, measurements and photos, in the format of our <a href="/inspection-report-template/">inspection report template</a>.</li>
      <li><strong>Shipping documents:</strong> copies of the commercial invoice, packing list, bill of lading or air waybill and any certificates, checked against each other before they go to your broker.</li>
    </ul>

    <h2>Who you pay, and for what</h2>
    <p>We keep the money flows simple and visible. You pay the supplier directly for the goods, so you always see the real factory price, and we take no commission from suppliers.</p>
    {PAYS}
    <p>A small commitment fee starts each project and is adjusted against the service fee. See <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a> for how deposits and balances usually work.</p>

    <h2>Checks you can do yourself</h2>
    <p>Even with an agent, check the basics on any supplier before you pay a deposit. It takes a few minutes and uses official sources:</p>
    <ul>
      <li>GST registration and legal name on the {X("https://services.gst.gov.in/services/searchtp", "GST portal")}.</li>
      <li>The Import Export Code on the {X("https://www.dgft.gov.in/", "DGFT website")}; every Indian exporter needs one.</li>
      <li>For companies, the company record on the {X("https://www.mca.gov.in/", "MCA portal")}.</li>
      <li>The bank account on the proforma invoice is in the supplier's legal name, and any change of bank details is confirmed by phone, not only by email.</li>
      <li>For food, the supplier's FSSAI licence and, for spices, registration with the {X("https://www.indianspices.com/", "Spices Board")}; for other products, membership of the relevant <a href="/export-promotion-councils-india/">export promotion council</a> is a useful extra sign.</li>
    </ul>
    <p>Our free <a href="/supplier-verification-checklist/">supplier verification checklist</a> lists every check, and <a href="/indiamart-supplier-verification/">IndiaMART supplier verification</a> covers suppliers found on online directories.</p>

    <h2>What we buy, and where in India</h2>
    {table([
        ('Spices and herbs', 'Gujarat and Rajasthan seed spices; Kerala and Karnataka pepper and cardamom; Andhra Pradesh and Telangana chillies and turmeric', '<a href="/spices/">Spices</a>, <a href="/herbs/">herbs</a>'),
        ('Agri products and dry fruits', 'Rice, pulses, oilseeds and processed foods from many states', '<a href="/agricultural-products/">Agri</a>, <a href="/dry-fruits/">dry fruits</a>'),
        ('Leather goods and footwear', 'Agra and Kanpur in Uttar Pradesh; Chennai, Ambur and Vaniyambadi in Tamil Nadu; Kolkata', '<a href="/sourcing-from-agra/">Agra</a>, <a href="/sourcing-from-kanpur/">Kanpur</a>'),
        ('Home textiles and rugs', 'Panipat, Bhadohi, Karur and Jaipur', '<a href="/sourcing-from-panipat/">Panipat</a>, <a href="/sourcing-from-bhadohi/">Bhadohi</a>'),
        ('Knitwear and apparel', 'Tiruppur, plus garment centres around Delhi, Bengaluru and Mumbai', '<a href="/sourcing-from-tiruppur/">Tiruppur</a>'),
        ('Handicrafts and home decor', 'Moradabad brass, Jaipur block print and pottery, Saharanpur wood, Agra stone inlay', '<a href="/blog/brass-handicrafts-moradabad/">Moradabad</a>, <a href="/sourcing-from-jaipur/">Jaipur</a>'),
    ], ('Category', 'Main production areas', 'Guides'))}
    <p>We are not limited to these categories: we source other products on request. Because we keep no fixed supplier list, each requirement starts with a fresh search in the right cluster.</p>

    <h2>Duty in your market matters as much as the price</h2>
    <p>A good factory price can disappear at your border. Summaries from our <a href="/import-duty-checker/">import duty checker</a> (check the duty checker for your HS code):</p>
    {table([
        ('USA', 'Normal duty plus an extra 10% under Section 301 on most Indian goods', 'Clothing and home textiles often 10–30% normal duty; an interim deal is announced but not in force'),
        ('United Kingdom', 'Most goods zero with proof of origin (India–UK CETA, in force since 15 July 2026)', 'Import VAT 20%'),
        ('European Union', 'Normal EU duty until the EU–India agreement (signed 16 Dec 2026) applies', 'Clothing often around 12%; leather footwear mostly 8%'),
        ('Canada', 'Normal (MFN) duty; CEPA concluded 12 Dec 2026, not in force', 'GST 5% or HST'),
        ('UAE', 'Mostly zero under the India–UAE CEPA', 'VAT 5%'),
    ], ('Market', 'Duty on most Indian goods', 'Notes'))}
    <p>Confirm the rate with your broker in the official tariff: {X("https://hts.usitc.gov/", "US HTS")}, {X("https://www.trade-tariff.service.gov.uk/", "UK Trade Tariff")}, {X("https://trade.ec.europa.eu/access-to-markets/en/home", "EU Access2Markets")} or the {X("https://www.cbsa-asfc.gc.ca/trade-commerce/tariff-tarif/menu-eng.html", "CBSA Customs Tariff")}.</p>

    <h2>Common mistakes buyers make without an agent</h2>
    <ul>
      <li>Paying a trader who presents himself as the manufacturer, and paying his margin without knowing it.</li>
      <li>Comparing quotes that are not like-for-like: different grade, size, packing or Incoterm.</li>
      <li>Approving a sample made by a different workshop from the one doing bulk.</li>
      <li>Paying 100% before anyone checks the goods.</li>
      <li>Ordering for a season without allowing for Indian festivals; Diwali in particular slows factories for one to two weeks (see the <a href="/india-holiday-calendar/">holiday calendar</a>).</li>
      <li>Missing labelling or lab-test rules of their own country until the goods reach customs. Our <a href="/product-qc-checklists/">product QC checklists</a> list the usual tests.</li>
    </ul>

    <h2>Buying agent or sourcing agent?</h2>
    <p>Buyers use both terms. A buying agent usually means someone who represents the buyer through the whole purchase, from supplier search to shipment. A sourcing agent sometimes only finds suppliers. We do the full job either way. If you are comparing agents, our checklist for a <a href="/trusted-sourcing-agent-india/">trusted sourcing agent</a> and the guide on <a href="/blog/how-to-choose-a-sourcing-agent-in-india/">how to choose an agent in India</a> list the questions to ask, and <a href="/purchasing-agent-in-india/">purchasing agent</a> covers corporate purchasing.</p>
    {tools}{FAQS}
    {srcs([
        ("GST portal: search taxpayer", "https://services.gst.gov.in/services/searchtp"),
        ("DGFT: Importer Exporter Code", "https://www.dgft.gov.in/"),
        ("Ministry of Corporate Affairs: company master data", "https://www.mca.gov.in/"),
        ("Spices Board India", "https://www.indianspices.com/"),
        ("US HTS (USITC)", "https://hts.usitc.gov/"),
        ("UK Trade Tariff", "https://www.trade-tariff.service.gov.uk/"),
        ("EU Access2Markets", "https://trade.ec.europa.eu/access-to-markets/en/home"),
    ])}

    {cta}
    {related}
  </div></section>
{guides}</div>
'''
    t = t.replace(old, BODY, 1)
    t = set_faq_schema(t, BODY)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": "Buying agent in India for overseas retailers, wholesalers and importers", "datePublished": "2026-11-16", "dateModified": TODAY, "mainEntityOfPage": BASE + "/buying-agent-in-india/", "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "logo": {"@type": "ImageObject", "url": BASE + "/logo.webp"}}}
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Buying agent in India", "serviceType": "Buying agent", "areaServed": "Worldwide", "url": BASE + "/buying-agent-in-india/", "provider": {"@type": "Organization", "name": "Teak & Tide Sourcing", "url": BASE + "/"}}
    t = t.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in (art, svc)) + '</head>', 1)
    assert t.count('short-answer') == 1 and t.count('"FAQPage"') == 1 and t.count('<h1') == 1
    f.write_text(t)

# ------------------------------------------------------------------ B1 US tariffs
f = SITE/'blog/us-tariffs-on-indian-goods/index.html'; t = f.read_text()
if 'Which goods the deal may cover' not in t:
    t = set_title(t, "US Tariff on Indian Goods: 10% Today, 17% Under the Deal",
                  "What US importers pay on Indian goods on 25 Dec 2026: normal duty plus 10% Section 301, the 17% deal rate and which goods may be exempt.", view=None)
    t = t.replace('On 15 December 2026 most Indian goods pay', 'On 25 December 2026 most Indian goods still pay', 1)
    t = t.replace('Here is where things stand on 15 December 2026, in plain English.', 'Here is where things stand on 25 December 2026, in plain English.', 1)
    COV = '''<h2 id="us-coverage">Which goods the deal may cover</h2>
    <p>The final text is not public, but early estimates give an idea of who gains. On 22 December 2026 the Global Trade Research Initiative (GTRI), a Delhi think tank, estimated that about 40% of India's exports to the US would be exempt from the additional tariff and pay only normal (MFN) duty, about 53% would pay the 17% Section 301 rate on top of MFN duty, and about 7% would stay under the separate Section 232 duties. In its estimate, the exempt group is mainly energy products, pharmaceuticals and generic medicines, some electronics such as smartphones and computers, and selected farm products. Textiles, garments, leather, gems and jewellery and most chemicals would pay the 17%.</p>
    <p>For buyers of the products we source, that means: plan on the 10% today, and model 17% for textiles, apparel, leather goods and footwear if the deal comes into force. Some agricultural items may do better, but wait for the published product list before you change prices. These are estimates, not law.</p>
    '''
    mk = re.search(r'<h2[^>]*>The layers that make up your duty</h2>', t)
    assert mk, 'layers h2'
    t = t[:mk.start()] + COV.replace('<h2 id="us-coverage">', '<h2>') + t[mk.start():]
    q = '<details><summary>Which Indian goods would be exempt under the India–US deal?</summary><div class="ans"><p>The final list is not published. A GTRI estimate of 22 December 2026 suggests about 40% of India\'s US exports (mainly energy, pharmaceuticals, some electronics and selected farm products) would pay only normal duty, while textiles, garments, leather and most chemicals would pay 17% on top.</p></div></details>'
    i = t.find('<details>', t.find('Frequently asked questions'))
    assert i > 0; t = t[:i] + q + t[i:]
    j = t.find('<ul class="sources">'); assert j > 0
    j = t.find('>', j) + 1
    t = t[:j] + '<li><a href="https://business-standard.com/amp/economy/news/40-of-india-s-exports-may-be-exempted-from-us-additional-tariffs-gtri-126122200613_1.html" target="_blank" rel="noopener">Business Standard: 40% of India\'s exports may be exempted from US additional tariffs, GTRI (22 Dec 2026)</a></li><li><a href="https://www.business-standard.com/economy/news/india-us-interim-trade-deals-comparison-between-february-and-december-126121500799_1.html" target="_blank" rel="noopener">Business Standard: India–US interim trade deals, February vs December (15 Dec 2026)</a></li>' + t[j:]
    t = re.sub(r'"dateModified": ?"[^"]*"', f'"dateModified": "{TODAY}"', t)
    t = set_faq_schema(t, t[t.find('<div class="wrap article">'):t.find('<footer')])
    t = retoc(t)
    f.write_text(t)

# ------------------------------------------------------------------ B1 EU–India FTA duty cuts
f = SITE/'blog/eu-india-fta-duty-cuts/index.html'; t = f.read_text()
NT = "EU Import Duty on Indian Goods After the FTA: By Product"
if NT not in t:
    t = set_title(t, NT, "Today's EU duty and the FTA rate for Indian spices, tea, rice, leather, shoes, textiles, rugs and crafts, line by line. Signed, not in force yet.")
    f.write_text(t)

# app.js TITLES for the two blogs
a = SITE/'assets/app.js'; s = a.read_text(); line = re.search(r'var TITLES = \{.*', s).group(0); new = line
for slug, title in (('us-tariffs-on-indian-goods', "US Tariff on Indian Goods: 10% Today, 17% Under the Deal"), ('eu-india-fta-duty-cuts', NT)):
    v = re.search(r'"([^"]+)": "/blog/%s/"' % slug, s).group(1)
    new = re.sub(r'"%s": "[^"]*"' % re.escape(v), f'"{v}": {json.dumps(title)}', new, count=1)
a.write_text(s.replace(line, new))

# tool count 19 -> 21 (inspection report template + QC checklists)
n = 0
for g in SITE.rglob('*.html'):
    x = g.read_text(); o = x
    x = x.replace('All 19 tools →', 'All 21 tools →').replace('See all 19 tools', 'See all 21 tools').replace('19 free tools for buyers', '21 free tools for buyers')
    if x != o: g.write_text(x); n += 1
print('upgrades done; tool-count files', n)
