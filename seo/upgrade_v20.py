"""Batch 20 upgrades (29 Dec 2026):
C(3) /product-sourcing-india/ (new product development & samples): byline, updated date, short answer,
   ~1,700 words, stage/cost/region tables, official links, 6 FAQ + Article/Service schema. Banner photo and video kept.
B1 /blog/import-from-india-to-malaysia/ and /blog/import-from-india-to-mexico/: CTR titles + descriptions."""
import re, json, html, sys, pathlib
sys.path.insert(0, '/home/claude/seo')
from posts_v15 import table
from posts_v7 import faq
_src = open('/home/claude/seo/upgrade_v18.py').read(); exec(_src[:_src.index('# ------------------------------------------------------------------ duty checker facts')])
TODAY = '2026-12-29'
def srcs(items): return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + '</ul><p><em>Facts checked on 29 December 2026.</em></p>'
X = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

# ------------------------------------------------------------------ C3 PRODUCT SOURCING
f = SITE/'product-sourcing-india/index.html'; t = f.read_text()
if 'id="ps-stages"' not in t:
    i = t.find('<div data-view="lp-product-sourcing" class="on">'); j = t.find('\n</div>\n', i)
    old = t[i:j + 7]
    assert old.count('<h1') == 1 and 'cta-inline' in old
    banner = re.search(r'<section class="block" data-ph-banner.*?</section>', old, re.S).group(0)
    video = re.search(r'<div class="yt-lite".*?</div>\n    <p style="font-size:.95rem[^\n]*</p>', old, re.S).group(0)
    tools = re.search(r'<!-- TOOLS -->.*?</div>(?=<h2>Frequently)', old, re.S).group(0)
    cta = re.search(r'<div class="cta-inline">.*?</div></div>', old, re.S).group(0)
    related = re.search(r'<p style="margin-top:28px;font-size:15px"><strong>Related:</strong>.*?</p>', old, re.S).group(0)
    related = related.replace('<strong>Related:</strong> <a href="/sourcing-agent-in-india/">Sourcing agent in India</a>', '<strong>Related:</strong> <a href="/sourcing-agent-in-india/">Sourcing agent in India</a> · <a href="/rfq-template-indian-suppliers/">RFQ template</a> · <a href="/product-qc-checklists/">Product QC checklists</a> · <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a>', 1)
    BY = '<p class="post-meta" style="margin:12px 0 0;font-size:13px;text-transform:none;letter-spacing:0">By <a href="/about/">Ashu Kumar Dhakre, Founder, Teak &amp; Tide Sourcing</a> · Updated 29 Dec 2026</p>'
    STAGES = table([
        ('1. Product brief', 'Day 0', 'You send the idea: reference photos or samples, materials, sizes, target retail and landed price, first-order quantity, market', 'Our questions back, so the brief is complete before any factory sees it'),
        ('2. Factory match', 'Usually 7–10 days', 'We look for makers who already work with the material and process, and ask whether they accept custom development at your quantity', 'Named shortlist with checks, factory photos or video, and each maker\'s sample charge and lead time'),
        ('3. First (proto) samples', 'Often 1–3 weeks for a change to an existing design; 3–6 weeks when new materials, dies or moulds are needed', 'Makers turn your brief into first samples', 'Photos and measurements against your brief before courier, then the samples'),
        ('4. Revisions', 'About 1–2 weeks per round', 'You comment; we translate comments into exact changes for the factory', 'A written change list per round, so nothing is lost on the phone'),
        ('5. Packaging and labels', 'Commonly 2–4 weeks, in parallel', 'Artwork checked against your market\'s label rules; printed boxes, labels and inserts sampled', 'Printed packaging sample or proof photos'),
        ('6. Pre-production (golden) sample', 'After final approval', 'One sample made from bulk materials, signed and sealed; one copy stays at the factory', 'Sealed reference for production and inspection'),
        ('7. First production run', 'Commonly 30–90 days by product and quantity', 'Bulk production, with checks during production', 'Progress photos and videos; pre-shipment inspection report'),
    ], ('Stage', 'Typical time', 'What happens', 'What you receive'))
    COSTS = table([
        ('Development samples', 'The maker, or at cost through us', 'Many makers charge for custom samples; some adjust the charge against the first order'),
        ('Courier for samples', 'At actual cost', 'Collected before samples are sent'),
        ('Dies, moulds, screens, printing plates', 'The maker or its sub-supplier', 'Needed for some leather, metal, ceramic and printed-packaging work; agree in writing who owns them'),
        ('Custom packaging', 'The packaging printer, usually via the maker', 'Printed boxes and labels often have their own minimum runs, separate from the product MOQ'),
        ('Lab tests', 'The lab, at actual cost', 'For example food, cosmetics, children\'s products or restricted substances in textiles'),
        ('The goods', 'The supplier, directly', 'Deposit with the PO, balance after inspection or against BL copy'),
        ('Our service fee', 'Teak & Tide', 'From 3% of order value, agreed in writing before work starts'),
    ], ('Cost', 'Paid to', 'Notes'))
    FITS = table([
        ('Leather bags, wallets, belts, footwear', 'Agra, Kanpur, Kolkata, Chennai and the Ambur–Vaniyambadi belt', 'Own patterns, hardware and embossed logo; dies and hardware moulds may be needed'),
        ('Home textiles and rugs', 'Panipat, Karur, Bhadohi, Jaipur', 'Own sizes, colours, labels and packaging; strike-offs for prints and rugs'),
        ('Knitwear and apparel', 'Tiruppur, Ludhiana, Delhi region garment units', 'Tech pack, grading, labels; fabric development takes longest'),
        ('Wood, metal and decor', 'Jodhpur, Saharanpur, Moradabad, Jaipur', 'Own designs and finishes; check timber rules early'),
        ('Spices, herbs and food in retail packs', 'Processors in Gujarat, Rajasthan, Kerala, Andhra Pradesh and elsewhere', 'Own blend or spec, pouch or jar, label for your market, lab tests'),
        ('Attars, oils and personal care', 'Kannauj and cosmetic makers in several states', 'Own formula or fragrance; cosmetic rules in your market apply'),
    ], ('Product type', 'Where in India', 'Typical development work'))
    FAQS = faq(
("What is product sourcing in India?", "For us it means taking a product idea from brief to a first production order: finding Indian makers that can develop it, managing samples and revisions, getting packaging and labels right for your market, and checking the first run before you pay the balance."),
("How long does it take to develop a new product in India?", "It depends on the product. Factory matching usually takes 7–10 days; first samples often 1–3 weeks for a change to an existing design and 3–6 weeks when new materials or tooling are needed; each revision round about 1–2 weeks; then commonly 30–90 days for the first production run."),
("Do I pay for samples?", "Usually yes. Many makers charge for custom development samples, and courier is charged at actual cost. Some makers adjust the sample charge against the first order; ask before you approve the sample."),
("How do I protect my design when working with an Indian manufacturer?", "Register your trademark in your own market before you share artwork, sign an NDA and a manufacturing agreement that says who owns the designs and tooling, and share technical files only with the maker you choose. Indian trademark or design registration through IP India is an extra option."),
("Can you develop a product with a low first order?", "Often, yes. Many Indian makers accept smaller first orders than large factories elsewhere, but custom materials, dies and printed packaging have their own minimums. We tell you the real minimum for each part before you commit."),
("Is product sourcing different from your buying agent service?", "Yes. Product sourcing is about developing a new product and getting the first run right. Our buying agent service is for retailers and wholesalers buying an existing range season after season. Many clients start with one and move to the other."))
    BODY = f'''<div data-view="lp-product-sourcing" class="on">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Product sourcing services</div><span class="eyebrow">Product sourcing · India</span><h1>Product sourcing services in India</h1><p>For brands, retailers and e-commerce sellers launching products made in India.</p>{BY}</div></section>
  {banner}
  <section class="block"><div class="wrap article">

    <p>Launching a product is different from buying a commodity. You need the right manufacturer, a sample that matches your idea, packaging with your brand, an MOQ you can afford and quality that stays the same from the first order to the tenth. This page explains how we take a new product from your brief to its first production run in India, what you receive at each stage, and what it costs you outside our fee.</p>
    {SA}We help brands and online sellers develop new products with Indian makers: we match your brief to makers who already work with the material, manage samples and revision rounds, check packaging and labels for your market, and inspect the first run. Factory matching usually takes 7–10 days; samples and production times depend on the product. You pay makers directly, and our service fee starts from 3%.</div>
    {video}

    <h2>What "product sourcing" means here</h2>
    <p>The work is development, not shopping. A buyer who wants 2,000 standard cotton towels needs good quotes and a solid inspection; that is our <a href="/buying-agent-in-india/">buying agent</a> work. A brand that wants its own leather tote, a spice blend in its own pouch, or a rug in its own colours needs a maker willing to develop it, two or three rounds of samples, packaging that meets the law where it will be sold, and a first run that matches the approved sample. That second job is what this page covers.</p>
    <p>If your main question is how low the first order can go, see <a href="/low-moq-sourcing-india/">low MOQ sourcing</a>; for selling under your brand on a maker's existing products, see <a href="/private-label-manufacturing-india/">private label and OEM</a>.</p>

    <h2 id="ps-stages">From brief to first order, stage by stage</h2>
    <p>The times below are typical ranges from our own process, not promises. The biggest factors are how complete your brief is, whether new materials or tooling are needed, how fast you comment on samples, and the season in India.</p>
    {STAGES}
    <p>Taken together, a first order for a new product commonly takes 8–14 weeks from a complete requirement to goods ready to ship, and longer for products that need new tooling or several sample rounds. The <a href="/order-timeline-planner/">order timeline planner</a> works back from your launch date.</p>

    <h2>A brief that makers can actually quote</h2>
    <p>Most delays start with a brief that leaves the factory guessing. Before we contact anyone, we make sure yours answers these questions:</p>
    <ul>
      <li><strong>What it is made of:</strong> material, grade and finish (for example full-grain or corrected-grain leather, GSM of a fabric, wood species).</li>
      <li><strong>Exact size and tolerances,</strong> with a drawing or a measured reference sample if you have one.</li>
      <li><strong>Where it will be sold</strong> and through which channel: retail, wholesale or a marketplace such as Amazon, which has its own packing rules (see <a href="/amazon-fba-prep-india/">Amazon FBA prep</a>).</li>
      <li><strong>Target landed price</strong> and first-order quantity, so makers do not develop something you cannot afford. Work it out with the <a href="/landed-cost-calculator/">landed cost calculator</a>.</li>
      <li><strong>Branding:</strong> logo method (print, emboss, woven label, hang tag) and packaging.</li>
    </ul>
    <p>Our free <a href="/rfq-template-indian-suppliers/">RFQ template for Indian suppliers</a> covers all of this in one page.</p>

    <h2>What you pay for outside our fee</h2>
    <p>New products have costs that a standard purchase does not. We list them up front so none of them comes as a surprise after you have approved a sample.</p>
    {COSTS}
    <p>Read <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a> for how deposits and balances usually work, and the <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a> for why packaging minimums often decide the real first-order size.</p>

    <h2>Getting the sample right</h2>
    <ul>
      <li><strong>Compare against the brief, not memory.</strong> We measure each sample against your written spec and photograph the differences before it is couriered, so you do not pay for a sample that is clearly off.</li>
      <li><strong>One change list per round.</strong> Comments by phone get lost. Each round ends with a written list of changes, agreed by the maker.</li>
      <li><strong>Make the final sample from bulk materials.</strong> A sample made from leftover stock can look better than production. The pre-production sample should use the leather, fabric, timber or ingredients bought for your order.</li>
      <li><strong>Seal it.</strong> Sign and seal two identical approved samples: one with you, one at the factory. That sample is what the inspector checks against; our <a href="/inspection-report-template/">inspection report template</a> has a line for it.</li>
    </ul>

    <h2>Rules your new product must meet</h2>
    <p>The law of the country where you sell decides labels, tests and registrations. A few that come up often:</p>
    <ul>
      <li><strong>Food for the US:</strong> the Indian facility must be registered with the FDA ({X("https://www.fda.gov/food/guidance-regulation-food-and-dietary-supplements/registration-food-facilities-and-other-submissions", "FDA food facility registration")}) and each shipment needs prior notice. In India, food processors need an {X("https://www.fssai.gov.in/", "FSSAI")} licence.</li>
      <li><strong>Cosmetics for the US:</strong> under {X("https://www.fda.gov/cosmetics/cosmetics-laws-regulations/modernization-cosmetics-regulation-act-2022-mocra", "MoCRA")}, cosmetic facilities register with the FDA and products are listed.</li>
      <li><strong>Children's products for the US</strong> need third-party testing and a Children's Product Certificate ({X("https://www.cpsc.gov/Business--Manufacturing/Business-Education/childrens-products", "CPSC guidance")}).</li>
      <li><strong>Consumer products for the EU</strong> fall under the {X("https://eur-lex.europa.eu/eli/reg/2023/988/oj", "General Product Safety Regulation (EU) 2023/988")}, which applies since 13 December 2024 and requires an EU-based economic operator for most products sold online.</li>
      <li><strong>Textiles</strong> need fibre-content labels in most markets, and dyed goods for the EU must meet REACH limits.</li>
    </ul>
    <p>Our <a href="/product-qc-checklists/">product QC checklists</a> list the usual tests by product, and the <a href="/import-duty-checker/">import duty checker</a> gives the duty for your HS code.</p>

    <h2>Protecting your design and brand</h2>
    <ul>
      <li>Register your trademark in your own market before you share artwork: {X("https://www.uspto.gov/trademarks", "USPTO")} in the US, {X("https://www.gov.uk/how-to-register-a-trade-mark", "UK IPO")} in the UK, {X("https://www.euipo.europa.eu/", "EUIPO")} in the EU. Registration in India through {X("https://ipindia.gov.in/", "IP India")} is an extra option if you plan to sell or produce there long term.</li>
      <li>Sign an NDA and a manufacturing agreement that says who owns the designs, patterns, dies and moulds, and that the maker may not sell your design to others.</li>
      <li>Share full technical files only with the maker you choose, not with every factory that quotes.</li>
    </ul>

    <h2>Which products and regions suit new development</h2>
    {FITS}
    <p>We are not limited to these: we develop other products on request. Because we keep no fixed supplier list, each project starts with a fresh search in the right cluster. Our cluster guides for <a href="/sourcing-from-agra/">Agra</a>, <a href="/sourcing-from-tiruppur/">Tiruppur</a>, <a href="/sourcing-from-jodhpur/">Jodhpur</a> and <a href="/sourcing-from-kannauj/">Kannauj</a> explain what each makes.</p>

    <h2>Checks you can do yourself on a new maker</h2>
    <p>Before you pay a development charge or a deposit, check the maker's legal name on the {X("https://services.gst.gov.in/services/searchtp", "GST portal")}, its Import Export Code on the {X("https://www.dgft.gov.in/", "DGFT website")} and, for companies, the record on the {X("https://www.mca.gov.in/", "MCA portal")}. The bank account on the invoice should be in that same legal name. For a closer look, use our <a href="/supplier-audit-checklist/">supplier audit checklist</a> on a factory visit, or the free <a href="/supplier-verification-checklist/">supplier verification checklist</a> from your desk.</p>

    <h2>Mistakes that cost new brands the most</h2>
    <ul>
      <li>Approving a sample from one workshop while bulk is made in another.</li>
      <li>Designing packaging last, then finding the printer's minimum run is larger than the product order.</li>
      <li>No written spec, so "same as sample" becomes an argument at inspection.</li>
      <li>Leaving lab tests and label rules until goods reach customs in your country.</li>
      <li>Developing with three makers at once and sharing every file with all of them.</li>
      <li>Planning a launch around Diwali or other festival weeks without checking the <a href="/india-holiday-calendar/">India holiday calendar</a>.</li>
    </ul>
    <p>Working with us on development also means one contact in India for every maker in the project, and we are paid only by you, not by the factories. For the bigger picture of how an agent works, see our hub page on finding a <a href="/sourcing-agent-in-india/">sourcing agent in India</a>.</p>
    {tools}{FAQS}
    {srcs([
        ("US FDA: Registration of food facilities", "https://www.fda.gov/food/guidance-regulation-food-and-dietary-supplements/registration-food-facilities-and-other-submissions"),
        ("US FDA: Modernization of Cosmetics Regulation Act of 2022", "https://www.fda.gov/cosmetics/cosmetics-laws-regulations/modernization-cosmetics-regulation-act-2022-mocra"),
        ("US CPSC: Children's products", "https://www.cpsc.gov/Business--Manufacturing/Business-Education/childrens-products"),
        ("EUR-Lex: General Product Safety Regulation (EU) 2023/988", "https://eur-lex.europa.eu/eli/reg/2023/988/oj"),
        ("FSSAI", "https://www.fssai.gov.in/"),
        ("IP India", "https://ipindia.gov.in/"),
        ("GST portal: search taxpayer", "https://services.gst.gov.in/services/searchtp"),
        ("DGFT: Importer Exporter Code", "https://www.dgft.gov.in/"),
    ])}

    {cta}
    {related}
  </div></section>
</div>
'''
    t = t.replace(old, BODY, 1)
    t = set_faq_schema(t, BODY)
    t = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"(Article|Service)".*?</script>', '', t, flags=re.S)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": "Product sourcing services in India: new product development and samples", "datePublished": "2026-11-16", "dateModified": TODAY, "mainEntityOfPage": BASE + "/product-sourcing-india/", "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "logo": {"@type": "ImageObject", "url": BASE + "/logo.webp"}}}
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Product sourcing in India", "serviceType": "Product sourcing and development", "areaServed": "Worldwide", "url": BASE + "/product-sourcing-india/", "provider": {"@type": "Organization", "name": "Teak & Tide Sourcing", "url": BASE + "/"}}
    t = t.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in (art, svc)) + '</head>', 1)
    assert t.count('short-answer') == 1 and t.count('"FAQPage"') == 1 and t.count('<h1') == 1 and 'cta-band' in t and 'data-ph-banner' in t
    f.write_text(t)

# ------------------------------------------------------------------ B1 CTR titles
for slug, view, title, desc in (
    ('import-from-india-to-malaysia', 'blog-malaysia-import', "Import from India to Malaysia: Duty, SST & Halal Rules",
     "Importing from India to Malaysia: duty under AIFTA vs MICECA, 5–10% sales tax, halal and MAQIS rules, and a worked landed-cost example."),
    ('import-from-india-to-mexico', 'blog-mexico-import', "Import from India to Mexico: 2026 Tariffs, IVA & Steps",
     "How to import from India to Mexico: the 2026 tariff rise for non-FTA countries, 16% IVA, Padrón de Importadores, pedimento, NOM labels and ports."),
):
    f = SITE/'blog'/slug/'index.html'; t = f.read_text()
    if f'<title>{html.escape(title)}</title>' in t: continue
    t = set_title(t, title, desc, view=view)
    f.write_text(t)
print('upgrades done')
