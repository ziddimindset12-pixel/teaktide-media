"""Batch 21 upgrades (1 Jan 2027):
C(4) /quality-inspection-india/: byline, updated date, short answer, ~1,800 words, stage and product-check tables,
   official links, 6 FAQ + Article/Service schema; banner + video kept; inspection agency names removed.
B1 CTR: /blog/import-from-india-to-ireland/ (title, description, FTA status fixed, FAQ, Denmark link) and
   /indiamart-supplier-verification/ (title, description)."""
import re, json, html, sys, pathlib
sys.path.insert(0, '/home/claude/seo')
from posts_v15 import table
from posts_v7 import faq
_src = open('/home/claude/seo/upgrade_v18.py').read(); exec(_src[:_src.index('# ------------------------------------------------------------------ duty checker facts')])
TODAY = '2027-01-01'
def srcs(items): return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + '</ul><p><em>Facts checked on 1 January 2027.</em></p>'
X = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

# ------------------------------------------------------------------ C4 QUALITY INSPECTION
f = SITE/'quality-inspection-india/index.html'; t = f.read_text()
if 'id="qi-stages"' not in t:
    i = t.find('<div data-view="lp-inspection" class="on">'); j = t.find('\n</div>\n', i)
    old = t[i:j + 7]
    assert old.count('<h1') == 1 and 'cta-inline' in old
    banner = re.search(r'<section class="block" data-ph-banner.*?</section>', old, re.S).group(0)
    video = re.search(r'<div class="yt-lite".*?</div>\n    <p style="font-size:.95rem[^\n]*</p>', old, re.S).group(0)
    vschema = re.search(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "VideoObject".*?</script>', old, re.S).group(0)
    term_tbl = re.search(r'<h2 id="which-inspection">.*?</table></div>', old, re.S).group(0)
    aql_tbl = re.search(r'<h2 id="sample-size">.*?Try your own quantity in the <a href="/aql-calculator/">AQL calculator</a>.</p>', old, re.S).group(0)
    report = re.search(r'<h2 id="inspection-report">.*?</ul>', old, re.S).group(0)
    tools = re.search(r'<!-- TOOLS -->.*?</div>(?=<h2>Frequently)', old, re.S).group(0)
    cta = re.search(r'<div class="cta-inline">.*?</div></div>', old, re.S).group(0)
    related = re.search(r'<p style="margin-top:28px;font-size:15px"><strong>Related:</strong>.*?</p>', old, re.S).group(0)
    related = related.replace('<strong>Related:</strong> ', '<strong>Related:</strong> <a href="/inspection-report-template/">Inspection report template</a> · <a href="/product-qc-checklists/">Product QC checklists</a> · <a href="/supplier-audit-checklist/">Supplier audit checklist</a> · ', 1)
    term_tbl = re.sub(r'<h2 id="[^"]*">', '<h2>', term_tbl); aql_tbl = re.sub(r'<h2 id="[^"]*">', '<h2>', aql_tbl); report = re.sub(r'<h2 id="[^"]*">', '<h2>', report)
    BY = '<p class="post-meta" style="margin:12px 0 0;font-size:13px;text-transform:none;letter-spacing:0">By <a href="/about/">Ashu Kumar Dhakre, Founder, Teak &amp; Tide Sourcing</a> · Updated 1 Jan 2027</p>'
    STAGES = table([
        ('1. Pre-production check (PPC)', 'Before bulk cutting, weaving, tanning or processing starts', 'Bulk materials, trims and packaging against the approved sample; the factory\'s plan and capacity', 'Report with photos; list of anything to fix before production', 'Usually a few days after bulk material arrives at the factory'),
        ('2. During-production inspection (DUPRO)', 'When roughly 20–50% of the order is made', 'Early pieces off the line: workmanship, size, colour, function; defect trends', 'Report with defect counts and photos; corrective actions agreed with the factory', 'Timed to the factory\'s schedule; earlier is better for new suppliers'),
        ('3. Pre-shipment inspection (PSI / FRI)', 'When the goods are finished and at least about 80% packed', 'Random AQL sample against sample and spec; measurements; packing, labels, carton marks and quantity', 'Pass, fail or hold report with photos; your decision to ship, rework or re-inspect', 'Book it about a week ahead; the report usually follows within one to two working days'),
        ('4. Container loading check (CLC)', 'On loading day', 'Carton count and condition, container condition, loading, seal number', 'Loading photos and seal number', 'Same day as loading'),
        ('5. Re-inspection', 'After rework, if the PSI failed', 'The same sample size, focused on the failed points', 'New report', 'Once the factory confirms rework is done'),
    ], ('Stage', 'When it is done', 'What is checked', 'What you receive', 'Typical timing'))
    PRODUCTS = table([
        ('Towels, bed linen, cushion covers', 'GSM, size, stitching, colour shade against the approved lot, labels', 'Colour fastness, shrinkage; restricted dyes for the EU', '<a href="/gsm-calculator/">GSM calculator</a>'),
        ('Clothing and knitwear', 'Measurements against the size chart, seams, prints, trims, labels, folding', 'Fibre content, colour fastness, restricted substances', '<a href="/sourcing-from-tiruppur/">Tiruppur guide</a>'),
        ('Rugs and dhurries', 'Size, knot or pick count, colour, edges, backing, smell, moisture', 'Fibre content; moth treatment where used', '<a href="/blog/rug-dhurrie-manufacturers-india/">Rug guide</a>'),
        ('Leather bags, wallets, shoes', 'Leather grade, stitching, edges, hardware, lining, smell, mould', 'Chromium VI, azo dyes; for shoes, sole bond', '<a href="/sourcing-from-agra/">Agra guide</a>'),
        ('Spices, herbs, pulses, dry fruits', 'Bag count and weights, visual purity, moisture, insects, labels, lot numbers; sealed samples drawn for the lab', 'Pesticide residues, aflatoxin, microbiology; ethylene oxide for the EU', '<a href="/blog/how-to-import-spices-from-india/">Spice import guide</a>'),
        ('Ceramics and glass', 'Chips, cracks, glaze or glass defects, colour, packing and drop test', 'Lead and cadmium release for food-contact ware', '<a href="/sourcing-from-khurja/">Khurja</a> · <a href="/sourcing-from-firozabad/">Firozabad</a>'),
        ('Wood and iron furniture', 'Dimensions, joints, finish, wobble, moisture content, assembly, packing', 'Timber species and moisture; ISPM 15 for wooden packing', '<a href="/sourcing-from-jodhpur/">Jodhpur guide</a>'),
    ], ('Product', 'What the inspector checks on site', 'Usually sent to a lab', 'More detail'))
    FAQS = faq(
("What is AQL?", "Acceptance Quality Limit: an international sampling method (ISO 2859-1) that decides how many units to check and how many defects are acceptable for your order size. Most buyers use General Level II with 2.5 for major and 4.0 for minor defects."),
("When should I book a pre-shipment inspection?", "When the goods are finished and at least about 80% packed, so the inspector can pick cartons at random. Book it about a week ahead; the report usually follows within one to two working days."),
("Can you inspect orders I placed myself?", "Yes, if the supplier is in India and agrees to the inspection. Send us the purchase order, specification and approved sample photos, and tell the supplier the inspection date in writing."),
("Is pre-shipment inspection the same as third-party inspection?", "No. Pre-shipment says when the goods are checked. Third-party says who checks them. A pre-shipment inspection can be done by an accredited independent agency, by your own agent or by your staff."),
("What happens if the order fails?", "You decide: the supplier reworks or replaces the defective goods and we re-inspect before shipment, or you accept with a written deduction. Agree in the purchase order who pays for a second visit."),
("Does an inspection replace lab testing?", "No. An inspector checks what can be seen, measured and counted on site and can draw sealed samples. Chemical and food-safety limits need a test at an accredited lab, and some Indian exports also need certificates from the Export Inspection Council or a commodity board."))
    BODY = f'''<div data-view="lp-inspection" class="on">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Pre-shipment inspection India</div><span class="eyebrow">Inspection · India</span><h1>Pre-shipment and third-party inspection in India</h1><p>Check your goods before they leave the factory, and before you pay the balance.</p>{BY}</div></section>
  {banner}
  <section class="block"><div class="wrap article">

    <p>Problems found after goods arrive are expensive: you pay freight and duty on defects, and the supplier is thousands of kilometres away. Problems found before shipment can still be fixed by the factory. That is why we recommend an inspection on every order before the balance is paid. This page explains the types of inspection, how each one runs, what you receive, what it checks for different products, and how it fits with lab tests and payment.</p>
    {SA}A pre-shipment inspection in India checks a random sample of your finished, packed goods against the approved sample and specification, using AQL sampling (ISO 2859-1), before you pay the balance. We also do pre-production, during-production and container loading checks, and you get a written report with photos, usually within one to two working days. If an order fails, the supplier reworks or replaces the goods and we inspect again.</div>
    {video}
    {vschema}

    <h2 id="qi-stages">The five inspection stages, and what you receive</h2>
    <p>Most orders need only a pre-shipment inspection. New suppliers, new products and large or seasonal orders benefit from an earlier check as well, because a problem found during production costs days, while one found at the end can cost the whole delivery date. The timings below are typical ranges, not promises; they depend on the factory's schedule and on how quickly the supplier confirms the goods are ready.</p>
    {STAGES}

    {term_tbl}

    <h2>What we need from you before the inspection</h2>
    <ul>
      <li>The purchase order: quantities by style, size and colour, and the agreed AQL levels</li>
      <li>The specification or tech pack, and photos of the approved (golden) sample; the factory keeps a sealed copy</li>
      <li>Label, barcode and carton-mark artwork, and any marketplace packing rules (for example <a href="/amazon-fba-prep-india/">Amazon FBA prep</a>)</li>
      <li>Anything that went wrong on a past order with this supplier</li>
    </ul>
    <p>The supplier should confirm in writing when the goods are ready. If the inspector arrives and less than about 80% is packed, the visit usually has to be repeated, so this confirmation saves time and cost.</p>

    {aql_tbl}

    <h2>What the inspector checks, by product</h2>
    <p>The general checks are the same for every order: workmanship against the sample, measurements and weights, function, labels, packing and quantity. Each product also has its own weak points:</p>
    {PRODUCTS}
    <p>Our free <a href="/product-qc-checklists/">product QC checklists</a> list these points line by line, and the <a href="/inspection-report-template/">inspection report template</a> shows the layout of a good report.</p>

    <h2>Inspection and lab tests are different jobs</h2>
    <p>An inspector checks what can be seen, measured and counted in the factory. Limits on chemicals, heavy metals, pesticide residues, aflatoxin or microbes can only be proved by a laboratory. In India, test labs are accredited by {X("https://nabl-india.org/", "NABL")}; ask for the lab's accreditation certificate and scope, and have the inspector draw and seal the samples so they come from your goods.</p>
    <p>Some Indian exports also need official certificates that a buyer-side inspection does not replace. The {X("https://eic.gov.in/", "Export Inspection Council")} certifies certain food products for particular markets, and commodity boards such as the {X("https://www.indianspices.com/", "Spices Board")} run mandatory sampling for some spices and destinations. Ask your exporter which apply to your shipment.</p>

    <h2>Third-party inspection in India</h2>
    <p>A true third-party inspector has no stake in the sale. The international standard for inspection bodies is ISO/IEC 17020, and its third edition came out in March 2026. It separates fully independent bodies, called Type A, from all others. In India, accreditation of inspection bodies is handled by {X("https://nabcb.qci.org.in/", "NABCB")}, part of the Quality Council of India.</p>
    <p>If your customer, your bank or your market requires an independent certificate, we can arrange an accredited international inspection agency at the buyer's cost. We book the date, brief the inspector on your approved sample and follow up on anything they find.</p>
    <p>To be clear about our own role: Teak &amp; Tide inspects as your buying agent. We work for you and not for the factory, but we are not an accredited inspection body and our report is not a third-party certificate. Where a letter of credit asks for one, use an accredited agency.</p>

    {report}

    <h2>How inspection fits with payment</h2>
    <p>In most orders you pay the supplier directly, on payment terms agreed in writing for each order. A common pattern is a deposit with the purchase order and the balance after a passed pre-shipment inspection, or against a copy of the bill of lading. Write three things into the purchase order: your right to inspect at any stage, the AQL levels, and who pays for a second visit if the first one fails. Our guide to <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a> has wording you can copy. Before the first payment to a new supplier, check its legal name on the {X("https://services.gst.gov.in/services/searchtp", "GST portal")} and its Import Export Code on the {X("https://www.dgft.gov.in/", "DGFT website")}; see <a href="/supplier-verification-india/">supplier verification</a>.</p>

    <h2>Common inspection mistakes</h2>
    <ul>
      <li>Booking the inspection before the goods are packed, so cartons cannot be picked at random.</li>
      <li>No signed approved sample, so "same as sample" becomes an argument.</li>
      <li>Paying the balance before the report, which leaves the supplier little reason to fix a failure.</li>
      <li>Letting the factory choose the cartons or the units to be checked.</li>
      <li>Treating an inspection as a lab test for chemical or food-safety limits.</li>
      <li>Skipping the loading check on mixed or high-value containers, where short shipment is the main risk.</li>
    </ul>
    <p>For new suppliers, check the factory before the order too: see <a href="/factory-audit-india/">factory audits in India</a> and our <a href="/supplier-audit-checklist/">supplier audit checklist</a>. For the full picture of what an agent does beyond inspection, see our guide to hiring a <a href="/sourcing-agent-in-india/">sourcing agent in India</a>.</p>

    {tools}{FAQS}

    {srcs([
        ("ISO 2859-1:2026, sampling procedures for inspection by attributes", "https://www.iso.org/standard/2859-1"),
        ("ISO/IEC 17020:2026, requirements for inspection bodies", "https://www.iso.org/standard/17020"),
        ("NABCB, Quality Council of India: inspection bodies", "https://nabcb.qci.org.in/?p=5260"),
        ("NABL: National Accreditation Board for Testing and Calibration Laboratories", "https://nabl-india.org/"),
        ("Export Inspection Council of India", "https://eic.gov.in/"),
        ("Spices Board India", "https://www.indianspices.com/"),
        ("GST portal: search taxpayer", "https://services.gst.gov.in/services/searchtp"),
    ])}
    <p>Visiting a factory? Use our <a href="/supplier-audit-checklist/">supplier audit checklist</a> for Indian factories: registrations, capacity, quality system, working conditions and export record.</p>
    {cta}
    {related}
  </div></section>
</div>
'''
    t = t.replace(old, BODY, 1)
    t = set_faq_schema(t, BODY)
    t = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"(Article|Service)".*?</script>', '', t, flags=re.S)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": "Pre-shipment and third-party inspection in India", "datePublished": "2026-11-16", "dateModified": TODAY, "mainEntityOfPage": BASE + "/quality-inspection-india/", "author": AUTHOR, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "logo": {"@type": "ImageObject", "url": BASE + "/logo.webp"}}}
    svc = {"@context": "https://schema.org", "@type": "Service", "name": "Quality inspection in India", "serviceType": "Pre-shipment inspection", "areaServed": "Worldwide", "url": BASE + "/quality-inspection-india/", "provider": {"@type": "Organization", "name": "Teak & Tide Sourcing", "url": BASE + "/"}}
    t = t.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in (art, svc)) + '</head>', 1)
    t = retoc(t)
    assert t.count('short-answer') == 1 and t.count('"FAQPage"') == 1 and t.count('<h1') == 1 and 'cta-band' in t and 'data-ph-banner' in t and 'VideoObject' in t
    for n_ in ('SGS', 'Bureau Veritas', 'Intertek', 'QIMA', 'TÜV'):
        assert n_ not in t.split('<footer')[0].split('</head>')[1], n_
    f.write_text(t)

# ------------------------------------------------------------------ B1 CTR: Ireland
f = SITE/'blog/import-from-india-to-ireland/index.html'; t = f.read_text()
if 'signed on 16 December 2026' not in t:
    t = set_title(t, "Import from India to Ireland: EORI, Duty & 23% VAT",
        "Importing from India to Ireland: Revenue EORI, EU duty and the new EU–India deal, 23% or 0% Irish VAT, postponed accounting and routes to Dublin and Cork.", view='blog-ireland-import')
    o = t
    t = re.sub(r'The EU and India concluded talks on a free trade agreement in January 2026\. It still has to be signed and ratified, and until it enters into force the normal TARIC rate applies on your import date\.',
               'The EU and India signed their free trade agreement on 16 December 2026. It still needs the European Parliament\'s consent, so until it is applied the normal TARIC rate is due on your import date; our <a href="/blog/when-does-eu-india-fta-start/">start-date guide</a> tracks it.', t, count=1)
    assert t != o, 'ireland fta sentence'
    QA = ('<details><summary>Has the EU–India trade deal cut duty for Irish importers yet?</summary><div class="ans"><p>Not yet. The agreement was signed on 16 December 2026 but still needs European Parliament consent, so normal EU duty applies until it is in force. Many Indian textiles, clothing and rugs are then duty-free from the first day.</p></div></details>')
    t = t.replace('</div></details></div>', '</div></details>' + QA + '</div>', 1) if '</div></details></div>' in t else t
    assert QA in t, 'ireland faq'
    t = t.replace('<div class="cta-inline">', '<p>Also importing into other EU markets? See our guides for <a href="/blog/import-from-india-to-denmark/">Denmark</a>, <a href="/blog/import-from-india-to-netherlands/">the Netherlands</a> and <a href="/blog/eu-india-fta-duty-cuts/">EU–India FTA duty cuts</a>.</p>\n    <div class="cta-inline">', 1)
    t = set_faq_schema(t, t[t.find('<div data-view'):t.find('<footer')])
    t = re.sub(r'("@type": "BlogPosting".*?"dateModified": ")[0-9-]+', lambda m: m.group(1) + TODAY, t, count=1, flags=re.S)
    f.write_text(t)

# ------------------------------------------------------------------ B1 CTR: IndiaMART
f = SITE/'indiamart-supplier-verification/index.html'; t = f.read_text()
T = "Is an IndiaMART Supplier Real? 8 Checks Before You Pay"
if f'<title>{html.escape(T)}</title>' not in t:
    t = set_title(t, T, "Found a supplier on IndiaMART? What TrustSEAL does and doesn't check, why its payment protection is not for foreign buyers, and 8 checks before a deposit.", view='lp-indiamart-check')
    t = re.sub(r'("dateModified": ")[0-9-]+', lambda m: m.group(1) + TODAY, t, count=1)
    f.write_text(t)
print('upgrades done')
