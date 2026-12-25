"""Batch 19 (25 Dec 2026): A2 item 11 (inspection report template, product QC checklists),
A2 item 12 cluster pages (Bhadohi, Tiruppur, Agra, Kanpur)."""
from posts_v7 import faq, AGENT
from posts_v15 import table, sources as _s
NOTE = 'Facts checked on 25 December 2026.'
def sources(*items): return _s(*items, note=NOTE)
def rel(*links): return '<p style="margin-top:28px;font-size:15px"><strong>Related:</strong> ' + ' · '.join(f'<a href="{u}">{t}</a>' for u, t in links) + '</p>'
HUB = ('/sourcing-agent-in-india/', 'Sourcing agent in India')
TEE = ("PIB, Ministry of Commerce: Towns of Export Excellence list", "https://pib.gov.in/PressReleasePage.aspx?PRID=1795643")

def copybox(idn, text, label='Copy template'):
    return f'''
    <div style="position:relative;margin:18px 0 8px"><button type="button" id="{idn}-copy" class="btn btn-green" style="margin-bottom:10px">{label}</button>
    <pre id="{idn}-text" style="white-space:pre-wrap;background:#fbfaf6;border:1px solid rgba(12,51,38,.18);border-radius:12px;padding:16px;font-size:14px;line-height:1.55;overflow-x:auto">{text}</pre></div>
    <script>(function(){{var b=document.getElementById("{idn}-copy");b.addEventListener("click",function(){{var t=document.getElementById("{idn}-text").innerText;function done(){{b.textContent="Copied";setTimeout(function(){{b.textContent="{label}"}},2000)}}if(navigator.clipboard){{navigator.clipboard.writeText(t).then(done,function(){{}})}}else{{var r=document.createRange();r.selectNodeContents(document.getElementById("{idn}-text"));var s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand("copy");done()}}}})}})();</script>'''

PAGES = []

# ---------------------------------------------------------------- INSPECTION REPORT TEMPLATE
IR_TEXT = '''INSPECTION REPORT
Inspection type: [ ] Pre-production  [ ] During production  [ ] Pre-shipment (final random)  [ ] Container loading

1. ORDER DETAILS
Buyer / brand:
Supplier (legal name as on GST registration):
Factory address where goods were made:
PO number(s) and style / item numbers:
Product description:
Order quantity (pieces / cartons):
Quantity presented for inspection (pieces / cartons):
Percentage of order packed at time of inspection:
Inspection date and inspector name:

2. SAMPLING
Standard: ISO 2859-1 / ANSI Z1.4, general inspection level: [ II ]
Lot size:            Sample size code:            Sample size:
AQL agreed: Critical [ 0 ]   Major [ 2.5 ]   Minor [ 4.0 ]
Accept / reject numbers: Major ___ / ___   Minor ___ / ___
Cartons opened (carton numbers):

3. RESULTS SUMMARY
Quantity check:            [ ] Pass  [ ] Fail  [ ] Pending
Workmanship (AQL):         [ ] Pass  [ ] Fail  [ ] Pending
Measurements / weight:     [ ] Pass  [ ] Fail  [ ] Pending
Packing and labelling:     [ ] Pass  [ ] Fail  [ ] Pending
Product-specific tests:    [ ] Pass  [ ] Fail  [ ] Pending
OVERALL RESULT:            [ ] PASS  [ ] FAIL  [ ] PENDING (buyer to decide)

4. DEFECTS FOUND
| No. | Defect description | Critical | Major | Minor | Photo ref |
|  1  |                    |          |       |       |           |
Total defects found:       Critical ___   Major ___   Minor ___

5. MEASUREMENTS / WEIGHT (against approved spec)
| Point of measure | Spec | Tolerance | Sample 1 | Sample 2 | Sample 3 | Sample 4 | Sample 5 |

6. PACKING AND LABELLING
Carton size (cm) and gross weight (kg), checked on 3 cartons:
Units per carton / inner pack:
Carton marks, barcodes, country of origin marking:
Care labels, fibre content, warning labels as approved:
Drop test (if agreed): result:

7. PRODUCT-SPECIFIC CHECKS
(e.g. colour fastness rub test, GSM, moisture reading, function test, odour, assembly)

8. COMPARISON WITH APPROVED SAMPLE
Approved sample reference and date:
Colour / material / finish matches: [ ] Yes  [ ] No - details:

9. PHOTOS ATTACHED
Factory gate with date, carton stack, opened cartons, each defect, measurements, labels, sealed sample.

10. INSPECTOR COMMENTS AND FACTORY'S CORRECTIVE ACTION

Inspector signature:            Factory representative signature:'''

PAGES.append(dict(
slug="inspection-report-template", view="lp-ir-template",
seo_title="Inspection Report Template for Goods Made in India",
desc="Free inspection report template: order details, AQL sampling, defect table, measurements, packing and photo checklist. Copy it for any inspector.",
crumb="Inspection report template", eyebrow="Free template · Quality control",
h1="Inspection report template for orders made in India",
sub="A copy-and-paste report layout for pre-production, during-production, pre-shipment and container loading checks, so every inspection you pay for answers the same questions.",
wa_text="I used your inspection report template and need an inspection in India.",
rel=[('/aql-calculator/', 'AQL calculator'), ('/product-qc-checklists/', 'Product QC checklists'), ('/quality-inspection-india/', 'Quality inspection in India'), ('/factory-audit-india/', 'Factory audit'), ('/supplier-verification-checklist/', 'Supplier verification checklist'), HUB],
intro="<p>An inspection is only as useful as its report. If one inspector writes \"some stitching issues\" and another lists 7 major defects with photos and carton numbers, you cannot compare them, and you cannot hold a supplier to either. This template gives every inspection the same structure, whether you use our team, a third-party inspection company or your own staff visiting the factory.</p>",
short="A good inspection report states the order and quantity presented, the sampling plan and AQL used, every defect found sorted into critical, major and minor, measurements against your spec, packing and label checks, and photos. The template below covers all of these and can be copied for any product made in India.",
body='''
    <h2>The template</h2>
    <p>Copy it into a document or spreadsheet, fill in the agreed AQL and your product's measurement points before the inspection, and send it to the inspector with the approved sample photos and your specification.</p>
    ''' + copybox('ir', IR_TEXT) + '''

    <h2>How to use each section</h2>
    <ul>
      <li><strong>Order details.</strong> Write the supplier's legal name exactly as it appears on its GST registration and the address where the goods were actually made. Many problems start when goods are made in a different workshop from the one that was checked.</li>
      <li><strong>Quantity presented and percentage packed.</strong> A final random inspection is normally done when all goods are finished and at least 80% are packed, so the sample reflects the real shipment. If less is packed, the report should say so.</li>
      <li><strong>Sampling.</strong> Sample size depends on lot size and inspection level. Use our <a href="/aql-calculator/">AQL calculator</a> to get the sample size and the accept and reject numbers before the inspector arrives, and agree them with the supplier in writing.</li>
      <li><strong>Defects.</strong> Critical defects make the product unsafe or illegal to sell (a sharp edge, a missing warning label, mould); major defects make it unsellable or likely to be returned; minor defects are cosmetic. Agree a defect list per product in advance, so the inspector is not deciding the category on the day.</li>
      <li><strong>Measurements and weight.</strong> List the points that matter for your product: finished size and GSM for towels, length, width and pile height for rugs, net weight for spices. Each needs a tolerance.</li>
      <li><strong>Packing and labelling.</strong> Check carton size and weight (they decide your freight bill), barcodes, country of origin marking and care labels. Labelling mistakes are expensive to fix after goods reach your country.</li>
      <li><strong>Photos.</strong> A report without photos is an opinion. Ask for date-stamped photos of the factory gate, the carton stack, every defect and the sealed reference sample.</li>
    </ul>

    <h2>Which inspection, when</h2>
    ''' + table([
        ('Pre-production check', 'Before bulk starts', 'Raw materials, trims and colours match the approved sample; production plan is realistic'),
        ('During production', 'About 20–60% of goods made', 'Early defects while they can still be corrected; first finished pieces against spec'),
        ('Pre-shipment (final random)', 'All goods made, at least 80% packed', 'AQL sampling of finished, packed goods; decides whether you release the balance payment'),
        ('Container loading', 'While the container is loaded', 'Right goods and quantity loaded, carton condition, container condition, seal number'),
    ], ('Inspection', 'When', 'What it answers')) + '''
    <p>For most first orders from a new supplier, a pre-shipment inspection is the minimum, and paying the balance only after a pass is the main protection you have. See our guide to <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a>.</p>

    <h2>Pass, fail or pending</h2>
    <p>If the defects found are at or below the accept number for each class, the lot passes. Above the reject number it fails. Many buyers also use "pending" for cases the inspector cannot decide alone, such as a slight colour difference from the approved sample. The decision then sits with you, not with the factory. If a lot fails, the usual options are: the factory sorts and reworks the whole lot and you pay for a re-inspection, you accept with a discount, or you refuse the goods. Agree in the purchase order who pays for a re-inspection.</p>

    <h2>Common mistakes with inspection reports</h2>
    <ul>
      <li>No agreed AQL before the visit, so the factory argues about the result afterwards.</li>
      <li>The inspector picks samples from cartons the factory hands over. Cartons should be chosen at random by the inspector across the whole stack.</li>
      <li>Measurements recorded without the spec and tolerance next to them.</li>
      <li>No check of carton count and gross weight, so short shipments are found only at your warehouse.</li>
      <li>The approved sample is not at the inspection. Ask the factory to keep a sealed counter-sample for every order.</li>
    </ul>
    <p>For product-by-product checks to add under section 7, see our <a href="/product-qc-checklists/">product QC checklists</a>.</p>
    ''' + AGENT + faq(
("What should an inspection report include?", "Order details and quantity presented, the sampling plan and AQL used, every defect found sorted into critical, major and minor, measurements against your specification, packing and labelling checks, a pass, fail or pending result, and date-stamped photos."),
("When is a pre-shipment inspection done?", "When all goods are finished and at least 80% are packed, so the inspector samples goods that represent the real shipment. It is usually the step before you pay the balance to the supplier."),
("Can I use this template with any inspection company?", "Yes. It follows the usual AQL sampling structure (ISO 2859-1 / ANSI Z1.4), so you can send it to any inspector, a third-party inspection company or your own staff and get reports you can compare.")) + sources(
("ASQ: Acceptance sampling and ANSI/ASQ Z1.4", "https://asq.org/quality-resources/acceptance-sampling"),
("GST portal: search taxpayer (supplier legal name)", "https://services.gst.gov.in/services/searchtp")),
))

# ---------------------------------------------------------------- PRODUCT QC CHECKLISTS
PAGES.append(dict(
slug="product-qc-checklists", view="lp-qc-checklists",
seo_title="Product QC Checklists: Textiles, Leather, Spices, Crafts",
desc="Quality control checklists for products made in India: towels, bed linen, rugs, leather bags, shoes, spices, dry fruits and handicrafts, with lab tests.",
crumb="Product QC checklists", eyebrow="Free checklists · Quality control",
h1="Product QC checklists for goods made in India",
sub="What to check, measure and test for the products buyers most often order from India, from towels and rugs to leather bags and spices.",
wa_text="I need a quality check for an order in India.",
rel=[('/inspection-report-template/', 'Inspection report template'), ('/aql-calculator/', 'AQL calculator'), ('/gsm-calculator/', 'GSM calculator'), ('/quality-inspection-india/', 'Quality inspection in India'), ('/spices/', 'Spices we source'), HUB],
intro="<p>A general inspection checks quantity, workmanship and packing. What catches the expensive problems is the product-specific part: the towel that loses 8% of its size in the first wash, the leather bag that smells of chemicals, the chilli lot that fails a pesticide test at the EU border. These checklists are what we add to an inspection for each product group. Use them in section 7 of our <a href=\"/inspection-report-template/\">inspection report template</a>.</p>",
short="Every product needs its own checks on top of an AQL inspection: GSM, shrinkage and colour fastness for home textiles; size, pile and backing for rugs; leather type, stitching, hardware and odour for leather goods; moisture, cleanliness and accredited lab tests for spices and dry fruits; finish and drop-tested packing for handicrafts. Agree each check and its limit with the supplier before production.",
body='''
    <h2>Before any product: what to agree in writing</h2>
    <ul>
      <li>An approved sample, signed and sealed, with a copy kept at the factory.</li>
      <li>A specification sheet with tolerances: sizes, weights, materials, colours (with a reference such as a Pantone number or a physical swatch), labelling and packing.</li>
      <li>The AQL levels for critical, major and minor defects. Our <a href="/aql-calculator/">AQL calculator</a> gives the sample size for your lot.</li>
      <li>Which lab tests are needed for your market, who pays for them, and that the samples are drawn by the inspector, not handed over by the factory.</li>
    </ul>

    <h2>Towels and bath textiles</h2>
    <ul>
      <li><strong>Weight and GSM</strong> of the whole towel against the spec, on several pieces (<a href="/gsm-calculator/">GSM calculator</a>).</li>
      <li><strong>Finished size</strong> before and after one home wash; agree the shrinkage limit.</li>
      <li><strong>Absorbency</strong>: a quick drop test on samples, and a lab test if you advertise it.</li>
      <li><strong>Colour fastness</strong> to washing and rubbing, especially for dark colours.</li>
      <li><strong>Loops and selvedge</strong>: pulled loops, broken pile, open hems, uneven borders.</li>
      <li><strong>Labels</strong>: fibre content, care instructions and country of origin as your market requires.</li>
    </ul>

    <h2>Bed linen, curtains and cushions</h2>
    <ul>
      <li>Fabric construction (thread count, yarn type, weave) against the spec; ask the mill for a test report rather than relying on the label.</li>
      <li>Finished size, including pocket depth for fitted sheets and drop for curtains.</li>
      <li>Dimensional change after washing and colour fastness to washing, rubbing and light for curtains.</li>
      <li>Seams, zips and closures on cushion and duvet covers; print registration on printed fabric.</li>
      <li>Filling weight and material for filled cushions; some markets have flammability rules for filled furnishings.</li>
    </ul>

    <h2>Rugs and carpets</h2>
    <ul>
      <li>Size against spec with an agreed tolerance; rugs are measured flat, edge to edge, excluding fringes unless agreed.</li>
      <li>For hand-knotted rugs: knot density on the back, pile height, and whether the design matches the approved strike-off.</li>
      <li>For tufted rugs: backing cloth and latex coverage, smell of the latex, and edge binding.</li>
      <li>Colour matching between pieces of the same design, and colour bleed with a damp white cloth.</li>
      <li>Shedding, curling corners and waviness when laid flat.</li>
      <li>US buyers: rugs must meet the federal flammability standards in 16 CFR parts 1630 and 1631. See also <a href="/sourcing-from-bhadohi/">Bhadohi</a> and <a href="/sourcing-from-panipat/">Panipat</a>.</li>
    </ul>

    <h2>Leather bags, wallets and belts</h2>
    <ul>
      <li>Leather type and finish as ordered: full-grain, top-grain or split; vegetable or chrome tanned. Ask for the tannery's details.</li>
      <li>Stitching: even stitch length, no skipped stitches, ends locked and burnt or back-stitched.</li>
      <li>Edges: painted or burnished edges smooth, no cracking when bent.</li>
      <li>Hardware: zips run smoothly, buckles and rings have no sharp edges, plating does not flake.</li>
      <li>Colour rub: rub with a dry and a damp white cloth; check lining colour transfer.</li>
      <li>Smell and mould: a strong chemical smell or white spots are warning signs. Ask for silica gel or other moisture control in cartons for monsoon shipments.</li>
      <li>EU buyers: chromium VI in leather articles is restricted under REACH; ask for a test from an accredited lab.</li>
    </ul>

    <h2>Leather footwear</h2>
    <ul>
      <li>Size marking and actual length against the size chart; pairs matched in colour and size.</li>
      <li>Sole bonding: try to peel the sole at the toe and heel; check for glue marks.</li>
      <li>Lasting: no wrinkles at the toe, straight heel counters, symmetrical pairs.</li>
      <li>Inside: no nails, staples or rough seams that touch the foot.</li>
      <li>Box and tissue packing, and the shoe's material labelling as your market requires. See <a href="/sourcing-from-agra/">Agra</a> and <a href="/sourcing-from-kanpur/">Kanpur</a>.</li>
    </ul>

    <h2>Spices, herbs and dry fruits</h2>
    <ul>
      <li>Moisture content against the spec, measured on samples drawn by the inspector from several bags.</li>
      <li>Physical cleanliness: foreign matter, stones, insects, mould and extraneous matter against your spec or a buyer standard such as the ASTA cleanliness specifications for the US.</li>
      <li>Grade: size, colour and broken percentage for whole spices, nuts and raisins.</li>
      <li>Lab tests from an accredited lab on a sealed sample: pesticide residues against your market's limits, aflatoxin for chillies, nuts and some spices, microbiology (Salmonella) and, where relevant, Sudan dyes and ethylene oxide.</li>
      <li>Packing: food-grade bags, correct net weight, lot number and dates printed, clean dry container.</li>
    </ul>
    <p>EU limits for aflatoxins and other contaminants are in Regulation (EU) 2023/915. Our <a href="/import-documents-checklist/">import documents checklist</a> shows which certificates usually travel with food shipments.</p>

    <h2>Handicrafts and home decor</h2>
    <ul>
      <li>Finish against the approved sample: colour, polish, plating, painted details. Handmade pieces vary, so agree a range with photos.</li>
      <li>Wood: moisture content (dry wood cracks less in your climate), no live insect holes, treated or fumigated as your country requires; ISPM 15 marking on wooden pallets and crates.</li>
      <li>Metal: no rust under plating, stable bases, no sharp edges. Food-contact items need a test to your market's limits.</li>
      <li>Ceramics and glass: cracks, chips, glaze runs; lead and cadmium release test for food-contact pieces.</li>
      <li>Packing: individual wrapping, dividers, and a carton drop test. Breakage is the most common claim on handicrafts. See <a href="/blog/brass-handicrafts-moradabad/">Moradabad brass</a> and <a href="/sourcing-from-jaipur/">Jaipur</a>.</li>
    </ul>

    <h2>Apparel and knitwear</h2>
    <ul>
      <li>Measurements against the size chart at the agreed points of measure, on several pieces per size.</li>
      <li>Fabric GSM, shrinkage and spirality (twisting of knit garments after washing).</li>
      <li>Colour shading between panels and between pieces; colour fastness to washing and rubbing.</li>
      <li>Stitching, seam strength, trims, buttons and prints; needle-detection for kidswear if your buyer requires it.</li>
      <li>Care, fibre and size labels as approved. See <a href="/sourcing-from-tiruppur/">Tiruppur</a> for knitwear.</li>
    </ul>
    ''' + AGENT + faq(
("What is a QC checklist?", "A list of the checks, measurements and tests that a specific product must pass, agreed with the supplier before production and used by the inspector. It is added to a general AQL inspection, which covers quantity, workmanship and packing."),
("Which lab tests do spices from India need?", "That depends on your market, but buyers commonly ask for pesticide residues, aflatoxin, Salmonella and, for some products, Sudan dyes and ethylene oxide, tested by an accredited lab on a sample drawn by the inspector."),
("Who pays for lab tests and inspections?", "Usually the buyer pays for the inspection and agreed tests, and the supplier pays for re-inspection and re-testing if a lot fails. Write this into the purchase order before production starts.")) + sources(
("eCFR: 16 CFR Part 1630, Standard for the surface flammability of carpets and rugs", "https://www.ecfr.gov/current/title-16/chapter-II/subchapter-D/part-1630"),
("EUR-Lex: Regulation (EU) 2023/915 on maximum levels for certain contaminants in food", "https://eur-lex.europa.eu/eli/reg/2023/915/oj"),
("American Spice Trade Association (ASTA): cleanliness specifications", "https://www.astaspice.org/"),
("IPPC: ISPM 15, regulation of wood packaging material", "https://www.ippc.int/en/core-activities/standards-setting/ispms/")),
))

# ---------------------------------------------------------------- BHADOHI
PAGES.append(dict(
slug="sourcing-from-bhadohi", view="lp-bhadohi",
seo_title="Sourcing from Bhadohi: Handmade Carpets & Rugs, India",
desc="Buyer's guide to Bhadohi, India's carpet city: GI-tagged hand-knotted carpets, tufted rugs and dhurries, export data, what to check and how goods ship.",
crumb="Sourcing from Bhadohi", eyebrow="Indian clusters · Uttar Pradesh",
h1="Sourcing from Bhadohi: a buyer's guide to India's carpet city",
sub="What the Bhadohi–Mirzapur belt makes, what the GI tag covers, how big the trade is, and what to check before you order hand-knotted or tufted rugs.",
wa_text="I want to source carpets and rugs from Bhadohi.",
rel=[('/sourcing-from-panipat/', 'Sourcing from Panipat'), ('/blog/rug-dhurrie-manufacturers-india/', 'Rug and dhurrie makers'), ('/blog/eu-india-fta-rugs-carpets/', 'EU duty on Indian rugs'), ('/blog/india-vs-turkey-rugs-apparel/', 'India vs Turkey for rugs'), ('/product-qc-checklists/', 'Rug QC checklist'), HUB],
intro="<p>Bhadohi, in eastern Uttar Pradesh between Prayagraj and Varanasi, is the centre of India's handmade carpet trade. The Ministry of Commerce lists it as a Town of Export Excellence for carpets and other textile floor coverings, the Carpet Export Promotion Council (CEPC) has an office there, and the Indian Institute of Carpet Technology, set up by the Ministry of Textiles, is in the town. Together with neighbouring Mirzapur it forms the largest carpet-making belt in the country.</p>",
short="Bhadohi is a Town of Export Excellence for carpets, and \"Hand made Carpet of Bhadohi\" has been a registered GI since 2010, covering hand-knotted carpets from the Bhadohi–Mirzapur–Varanasi belt. India's handmade carpet exports were about US$374 million in April–June 2026 alone, and the USA took about 60% of them. Bhadohi makes hand-knotted, hand-tufted, flat-woven and dhurrie rugs.",
body='''
    <h2>What Bhadohi makes</h2>
    ''' + table([
        ('Hand-knotted carpets', 'Wool, wool and silk, viscose; traditional Persian-style and modern designs'),
        ('Hand-tufted rugs', 'Wool and blended yarns on a cotton backing, latex-finished; the main volume product'),
        ('Flat-woven rugs and dhurries', 'Cotton and wool dhurries, kilims, chindi and jute blends'),
        ('Gabbeh and loom-knotted rugs', 'Thick-pile, simpler-design rugs, often in natural wool'),
        ('Silk and art silk rugs', 'Smaller volumes; silk carpets are a separate export category'),
    ], ('Type', 'Typical materials and styles')) + '''
    <p>The UP government's export portal lists the cluster's products as hand-knotted, tufted woollen, woollen drugget, gabbeh, silk and synthetic carpets, cotton dhurries and loribaft, among others. In the One District One Product scheme, carpets are Bhadohi's product, with about 2,500 registered units and around 72,000 people employed in them.</p>

    <h2>The GI tag</h2>
    <p>"Hand made Carpet of Bhadohi" was registered as a Geographical Indication in 2010. The application came from the All India Carpet Manufacturers Association in Bhadohi and a local handicraft society. The GI describes hand-knotted carpets made on vertical wooden looms, with cotton or woollen warp and woollen weft, in floral, animal, garden, tree and trellis designs. According to the UP export portal, the GI area covers the carpet districts around Bhadohi, including Mirzapur, Varanasi, Ghazipur, Sonbhadra, Prayagraj, Jaunpur and Chandauli.</p>
    <p>For buyers, the GI matters if you want to market a rug as a "Bhadohi carpet". It applies to hand-knotted carpets from that area. A hand-tufted rug made in Bhadohi is a genuine Indian handmade product, but it is not what the GI describes, so be careful with your wording.</p>

    <h2>How big the trade is</h2>
    <p>India is the world's largest producer and exporter of handmade carpets by value and volume, according to IBEF. In April–June 2026, India exported handmade carpets worth US$374.12 million: US$362.10 million of non-silk carpets and US$12.02 million of silk carpets. The USA took 60.2% of that, followed by the UK (4.7%), Germany (4.2%), Australia (4.1%) and Sweden (3.3%). The Bhadohi–Mirzapur belt makes a large share of India's carpet exports; the UP export portal put the belt's carpet and dhurrie exports at about ₹5,308 crore in 2018-19.</p>
    <p>That dependence on the US is why Bhadohi exporters were hit hard by US tariffs in 2025 and 2026, and why many are now looking for buyers in Europe, the UK, Australia and the Gulf. For a European buyer this is a good moment to negotiate: the EU–India agreement signed on 16 December 2026 removes EU duty on chapter 57 carpets from the day it applies (see <a href="/blog/eu-india-fta-rugs-carpets/">EU duty on Indian rugs</a>), and UK buyers already pay zero duty with proof of origin.</p>

    <h2>Hand-knotted or hand-tufted: what you are paying for</h2>
    <ul>
      <li><strong>Hand-knotted</strong> rugs are tied knot by knot on a loom. A large rug can take a weaving family several months, depending on knot density and size. Look at the back: the design shows clearly, and there is no glued backing cloth.</li>
      <li><strong>Hand-tufted</strong> rugs are made with a tufting gun through a cloth stretched on a frame, then latexed and backed. They are much faster to make and cost less. The back is covered with a cloth.</li>
      <li><strong>Flat-woven</strong> rugs and dhurries have no pile and are reversible or nearly so.</li>
    </ul>
    <p>Quotes are usually per square foot or square metre and depend on knots per square inch (for knotted rugs), pile height, yarn quality and dyeing. Use our <a href="/unit-price-converter/">unit price converter</a> to put quotes on the same unit.</p>

    <h2>What to check when buying in Bhadohi</h2>
    <ul>
      <li><strong>Strike-off first.</strong> For a custom design, ask for a small strike-off (a sample section) to approve colour, pile and quality before the full rug is woven.</li>
      <li><strong>Lead time.</strong> Hand-knotted orders take months, not weeks. Ask the supplier how many looms will work on your order and plan around Indian festivals with the <a href="/india-holiday-calendar/">holiday calendar</a>.</li>
      <li><strong>Size tolerance and colour.</strong> Agree how size is measured and how much variation between pieces is acceptable. Wool dyed in different lots can differ.</li>
      <li><strong>Latex and smell</strong> on tufted rugs: ask about the latex used and air the samples.</li>
      <li><strong>Labour standards.</strong> Child labour in carpet weaving has been a known problem in the past. Ask how the supplier controls subcontracted looms, and if you need certification, ask for a programme such as GoodWeave and verify the licence directly with the programme.</li>
      <li><strong>Flammability.</strong> Rugs for the US must meet 16 CFR parts 1630 and 1631. Our <a href="/product-qc-checklists/">product QC checklists</a> list the rug checks in full.</li>
    </ul>

    <h2>Getting goods out of Bhadohi</h2>
    <p>Bhadohi is inland, so export containers move by road or rail to west-coast ports such as Mundra and Nhava Sheva; Varanasi airport is close for samples and air cargo. Rugs are bulky for their weight, so roll packing and carton size change your freight cost a lot: check with the <a href="/cbm-calculator/">CBM calculator</a>. The cluster's showcase is the India Carpet Expo, held by CEPC; dates are on our <a href="/trade-fair-calendar-2027/">trade fair calendar 2027</a> when announced.</p>
    ''' + AGENT + faq(
("What is Bhadohi famous for?", "Handmade carpets and rugs. Bhadohi is a Town of Export Excellence for carpets, and \"Hand made Carpet of Bhadohi\" has been a registered Geographical Indication since 2010."),
("Which countries buy most Indian handmade carpets?", "The USA, by far: about 60% of India's handmade carpet exports in April–June 2026, followed by the UK, Germany, Australia and Sweden, according to IBEF."),
("What is the difference between hand-knotted and hand-tufted rugs?", "Hand-knotted rugs are tied knot by knot on a loom, take months and have no glued backing. Hand-tufted rugs are made with a tufting gun, latexed and backed with cloth, so they are faster to make and cheaper.")) + sources(
TEE,
("IBEF: Carpet industry and exports in India", "https://www.ibef.org/exports/carpet-industry-in-india.aspx"),
("District Varanasi (NIC): Hand made Carpet of Bhadohi, GI details", "https://varanasi.nic.in/district-produce/hand-made-carpet-of-bhadohi/"),
("Government of UP export portal: Bhadohi district profile", "https://niryatapi.uplive.in/Home/HamaraPradeshDetails/35/Bhadohi"),
("eCFR: 16 CFR Part 1630, flammability of carpets and rugs", "https://www.ecfr.gov/current/title-16/chapter-II/subchapter-D/part-1630")),
))

# ---------------------------------------------------------------- TIRUPPUR
PAGES.append(dict(
slug="sourcing-from-tiruppur", view="lp-tiruppur",
seo_title="Sourcing from Tiruppur: Knitwear, T-shirts & Kidswear",
desc="Buyer's guide to Tiruppur, India's knitwear capital: T-shirts, innerwear, sportswear and kidswear, export figures, ZLD dyeing, checks and shipping.",
crumb="Sourcing from Tiruppur", eyebrow="Indian clusters · Tamil Nadu",
h1="Sourcing from Tiruppur: a buyer's guide to India's knitwear capital",
sub="What Tiruppur makes, how big its export trade is, how its knit-dye-stitch chain works, and what to check when you order T-shirts, innerwear or kidswear there.",
wa_text="I want to source knitwear from Tiruppur.",
rel=[('/blog/clothing-manufacturers-in-india/', 'Clothing manufacturers in India'), ('/blog/india-vs-bangladesh-apparel/', 'India vs Bangladesh for apparel'), ('/blog/eu-india-fta-apparel/', 'EU duty on Indian apparel'), ('/buying-house-in-india/', 'Buying house in India'), ('/gsm-calculator/', 'GSM calculator'), HUB],
intro="<p>Tiruppur in western Tamil Nadu is India's knitwear capital. It was one of the first towns the Ministry of Commerce recognised as a Town of Export Excellence, for hosiery, and today it is the place most foreign brands mean when they talk about sourcing cotton T-shirts, innerwear and kidswear from India. The whole chain sits in and around the city: knitting, dyeing and processing, printing, embroidery, stitching and packing.</p>",
short="Tiruppur is India's main knitwear export cluster and a Town of Export Excellence for hosiery. Its exports were about ₹42,544 crore (US$4.46 billion) in 2025-26, mostly T-shirts, innerwear, sportswear, kidswear and fashion knitwear for the US, Europe, the UK, Canada and Australia. Its dyeing units are known for zero liquid discharge (ZLD) water treatment.",
body='''
    <h2>What Tiruppur makes</h2>
    ''' + table([
        ('T-shirts and polos', 'Single jersey, pique, slub and organic cotton; basics and printed fashion'),
        ('Innerwear and loungewear', 'Briefs, vests, pyjamas, nightwear, sleepwear sets'),
        ('Kidswear and babywear', 'Rompers, bodysuits, sets, often in organic cotton'),
        ('Sportswear and activewear', 'Cotton and polyester-blend knits, track pants, joggers'),
        ('Fleece and sweatshirts', 'Hoodies, sweatshirts, brushed fleece'),
    ], ('Category', 'Typical products')) + '''

    <h2>How big the trade is</h2>
    <p>Industry figures reported by Apparel Resources put Tiruppur's exports at ₹42,544.40 crore (about US$4.46 billion) in 2025-26, down 4.9% from ₹44,747 crore in 2024-25, a fall the industry linked to US tariffs and weaker demand. A June 2026 report estimated that Tiruppur accounts for around two-thirds of India's knitwear exports and that the cluster employs more than six lakh people directly. Main markets are the United States, the EU, the UK, Canada and Australia.</p>
    <p>The drop in US orders means many Tiruppur exporters have spare capacity and are actively looking for buyers elsewhere. For EU buyers the timing is useful: knitted garments in chapter 61 go from mostly 12% to zero when the EU–India agreement applies, as long as the fabric is knitted in India (see <a href="/blog/eu-india-fta-apparel/">EU duty on Indian apparel</a>). UK buyers already import at zero duty with proof of origin.</p>

    <h2>How the Tiruppur chain works</h2>
    <p>Few Tiruppur exporters do everything under one roof. A typical order moves through several specialist units: yarn comes from spinning mills in the region (Coimbatore and Erode are close), fabric is knitted in knitting units, dyed and finished in processing houses, then printed or embroidered, cut, stitched, checked and packed by the garment exporter. This is why Tiruppur can be fast and flexible, and also why quality depends on how well the exporter controls its job-work partners.</p>
    <ul>
      <li>Ask which steps are done in-house and which are outsourced, and include the dyeing unit in your social and environmental checks.</li>
      <li>If you need GOTS or OEKO-TEX certified products, check that the certificate covers every unit in the chain that handles your goods, and verify it on the certifier's database.</li>
    </ul>

    <h2>Dyeing and zero liquid discharge</h2>
    <p>After court orders over river pollution, Tiruppur's dyeing units moved to zero liquid discharge (ZLD) treatment, recycling their water instead of discharging effluent. The cluster is described as a pioneer of ZLD in textile processing. For brands with environmental reporting, this is a real advantage, but still ask your supplier which dyeing unit is used and for its current consent and ZLD status from the Tamil Nadu Pollution Control Board.</p>

    <h2>What to check when buying in Tiruppur</h2>
    <ul>
      <li><strong>Fabric GSM and composition</strong> on the bulk fabric, not just the sample. Use our <a href="/gsm-calculator/">GSM calculator</a> on samples.</li>
      <li><strong>Shrinkage and spirality</strong> after washing: knit garments twist if the fabric is not properly compacted.</li>
      <li><strong>Shade between lots.</strong> Approve a lab dip, then check that pieces from different dye lots are not packed together.</li>
      <li><strong>Print durability</strong>: wash test on printed garments, cracking and fading.</li>
      <li><strong>Measurements</strong> on several pieces per size against your size chart. Our <a href="/product-qc-checklists/">apparel QC checklist</a> has the full list.</li>
      <li><strong>MOQ.</strong> Minimums are usually per style and colour, because fabric is knitted and dyed in batches. See our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a>.</li>
    </ul>

    <h2>Getting goods out of Tiruppur</h2>
    <p>Tiruppur is inland. Export containers usually go by road to V.O. Chidambaranar port (Tuticorin) or Kochi, or to Chennai, and urgent orders fly out of Coimbatore or Chennai. The cluster's own trade show is the India International Knit Fair (IKF) in Tiruppur. If you visit, you can see knitting, processing and garmenting units in a few days.</p>
    ''' + AGENT + faq(
("What is Tiruppur famous for?", "Cotton knitwear: T-shirts, polos, innerwear, sleepwear, kidswear and sportswear. It is a Town of Export Excellence for hosiery and India's biggest knitwear export cluster."),
("How much does Tiruppur export?", "About ₹42,544 crore (US$4.46 billion) in 2025-26, according to industry figures reported by Apparel Resources, down 4.9% from 2024-25."),
("Which port do Tiruppur exporters use?", "Mostly V.O. Chidambaranar (Tuticorin), Kochi and Chennai, reached by road. Urgent shipments fly from Coimbatore or Chennai.")) + sources(
TEE,
("Apparel Resources: Tirupur garment exports surpass US$4.45 billion (June 2026)", "https://apparelresources.com/business-news/trade-business-news/tirupur-garment-exports-surpass-us-4-45-billion-despite-global-headwinds/"),
("Hindusthan Samachar: Tiruppur, the knitwear capital (June 2026)", "https://english.hindusthansamachar.in//Encyc/2026/6/15/Tiruppur-knitwear-capital-Indi.php"),
("Global Organic Textile Standard: certified suppliers database", "https://global-standard.org/find-suppliers-shops-and-inputs/certified-suppliers/database/search")),
))

# ---------------------------------------------------------------- AGRA
PAGES.append(dict(
slug="sourcing-from-agra", view="lp-agra",
seo_title="Sourcing from Agra: Leather Shoes, Marble Inlay, Durries",
desc="Buyer's guide to Agra: GI-tagged leather footwear, marble and stone inlay, Agra durries. Cluster facts, export figures, quality checks and shipping.",
crumb="Sourcing from Agra", eyebrow="Indian clusters · Uttar Pradesh",
h1="Sourcing from Agra: a buyer's guide",
sub="Agra is India's biggest footwear cluster and a centre for marble and stone inlay. What it makes, what the GI tags cover, and what to check before you order.",
wa_text="I want to source products from Agra.",
rel=[('/sourcing-from-kanpur/', 'Sourcing from Kanpur'), ('/blog/leather-shoe-manufacturers-india/', 'Leather shoe manufacturers'), ('/blog/eu-india-fta-leather-footwear/', 'EU duty on Indian leather and shoes'), ('/leather-goods/', 'Leather goods we source'), ('/product-qc-checklists/', 'Footwear QC checklist'), HUB],
intro="<p>Most people know Agra for the Taj Mahal. Buyers know it for shoes. The Ministry of Commerce lists Agra as a Town of Export Excellence for leather products, Invest India calls it the largest footwear cluster in India, and \"Agra leather footwear\" became a registered Geographical Indication in 2023. The city is also the main centre for marble and stone inlay work, and Agra durries carry their own GI tag.</p>",
short="Agra is a Town of Export Excellence for leather products and, according to Invest India, India's largest footwear cluster; Agra leather footwear received a GI tag in 2023. The UP export portal counts about 7,000 leather units in the district, plus around 1,150 marble and stone craft units. Agra district exported about ₹7,555 crore of goods in 2024-25.",
body='''
    <h2>What Agra makes</h2>
    ''' + table([
        ('Leather footwear', 'Men\'s formal and casual shoes, boots, sandals, ladies\' footwear, made for export brands and the Indian market'),
        ('Footwear components', 'Soles, uppers, lasts, insoles; many small units supply the shoemakers'),
        ('Marble and stone inlay', 'Inlaid tabletops, boxes, plates, coasters, decor in marble and soapstone'),
        ('Durries', 'Cotton flat-woven durries (GI: Agra Durrie)'),
        ('Other leather goods', 'Bags, belts and small leather goods in smaller volumes'),
    ], ('Category', 'Typical products')) + '''
    <p>The UP government's export portal lists about 7,000 leather units employing around 2 lakh people, and 1,158 marble and stone units with about 75,000 workers, including some 8,000 inlay and carving artisans. Footwear makers' chamber AFMEC says more than five lakh people are directly involved in Agra's shoemaking.</p>

    <h2>Leather footwear</h2>
    <p>Agra makes footwear for both export and India's large domestic market, so the cluster ranges from small workshops making hand-lasted shoes to export factories with modern lines. Invest India names Agra as the country's largest footwear cluster and notes that international brands manufacture there. The GI application for Agra leather footwear was filed by the Agra Footwear Manufacturers and Exporters Chamber (AFMEC) in 2020 and granted in 2023 (GI application 721).</p>
    <p>What to check when ordering shoes in Agra:</p>
    <ul>
      <li><strong>Leather and tannery.</strong> Agra makers buy finished leather, often from Kanpur and Chennai tanneries. Ask which tannery supplies your leather and for its test reports, especially chromium VI for the EU.</li>
      <li><strong>Construction.</strong> Cemented, stitched (Blake or Goodyear welted) or moccasin: say which you are paying for. Welted shoes cost more and take longer.</li>
      <li><strong>Last and size grading.</strong> Approve a fitting sample in two or three sizes before bulk; size charts differ between India, the UK, the EU and the US.</li>
      <li><strong>Sole bonding and finishing</strong> on the bulk, not just the sample. Our <a href="/product-qc-checklists/">footwear QC checklist</a> lists the checks.</li>
      <li><strong>MOQ.</strong> Export factories usually set minimums per style and colour; small workshops are more flexible but need closer quality checks.</li>
    </ul>

    <h2>Marble and stone inlay</h2>
    <p>Agra's inlay craft (often called pietra dura) sets cut semi-precious stones into marble, the same technique used in the Taj Mahal. The UP export portal recorded stone handicraft exports of about ₹428 crore from the district in 2020-21. For buyers, the questions are: is it real marble or soapstone, are the stones natural or resin, and how is it packed? Marble is heavy and breaks at the corners, so ask for wooden crating or foam-lined cartons and a drop test. Food-contact plates need a test to your market's limits.</p>

    <h2>Durries</h2>
    <p>"Agra Durries" is a registered GI for cotton flat-woven floor coverings. Volumes are much smaller than in Bhadohi or Panipat, but Agra durries are an option for buyers who want a GI-backed flat-weave. See also our guide to <a href="/blog/rug-dhurrie-manufacturers-india/">rug and dhurrie makers</a>.</p>

    <h2>Duty notes</h2>
    <p>Leather footwear falls under HS heading 6403. In the EU most leather-upper shoe lines pay 8% today (a few 3–7%) and goes to zero when the EU–India agreement applies (see <a href="/blog/eu-india-fta-leather-footwear/">EU duty on Indian leather and footwear</a>). UK buyers pay zero with proof of origin under the India–UK agreement. US buyers pay the normal duty plus the extra tariff on Indian goods; see <a href="/blog/us-tariffs-on-indian-goods/">US tariffs on Indian goods</a>. Check your HS code in the <a href="/import-duty-checker/">import duty checker</a>.</p>

    <h2>Getting goods out of Agra</h2>
    <p>Agra is inland, about 200 km south-east of Delhi. Containers move by road or rail from inland container depots to west-coast ports such as Mundra and Nhava Sheva, and samples go by courier from Agra or Delhi. AFMEC runs the Meet at Agra footwear components and technology fair. Many buyers combine Agra with Delhi, Kanpur or the IHGF Delhi Fair in one trip.</p>
    ''' + AGENT + faq(
("What is Agra famous for in exports?", "Leather footwear above all, plus marble and stone inlay handicrafts and durries. Agra is a Town of Export Excellence for leather products, and Agra leather footwear has a GI tag."),
("Does Agra leather footwear have a GI tag?", "Yes. The GI application was filed by the Agra Footwear Manufacturers and Exporters Chamber in 2020, and the tag was granted in 2023 (GI application 721)."),
("Is Agra a good place to source shoes in small quantities?", "It can be, because the cluster has many small workshops as well as export factories. Smaller units need closer quality control, so approve a fitting sample and inspect before you pay the balance.")) + sources(
TEE,
("Invest India: Footwear supply chain footprint in India", "https://www.investindia.gov.in/team-india-blogs/footwear-supply-chain-footprint-india"),
("KNN India: Agra's footwear industry gets GI tag (August 2023)", "https://knnindia.co.in/news/newsdetails/state/uttar-pradesh/agras-footwear-industry-gets-gi-tag-enters-list-of-53-products-from-up"),
("Government of UP export portal: Agra district profile", "https://niryatapi.uplive.in/Home/HamaraPradeshDetails/41/Agra"),
("Daily Jagran: UP district exports 2024-25 (Kanpur, Agra; FIEO data)", "https://www.thedailyjagran.com/uttar-pradesh/kanpur-tops-up-in-export-growth-at-1568-in-fy-202425-leather-products-lead-surge-10258234")),
))

# ---------------------------------------------------------------- KANPUR
PAGES.append(dict(
slug="sourcing-from-kanpur", view="lp-kanpur",
seo_title="Sourcing from Kanpur: Leather, Saddlery & Footwear",
desc="Buyer's guide to Kanpur, India's leather city: GI-tagged saddlery and harness, finished leather, footwear and leather goods. Export data, checks, shipping.",
crumb="Sourcing from Kanpur", eyebrow="Indian clusters · Uttar Pradesh",
h1="Sourcing from Kanpur: a buyer's guide to India's leather city",
sub="Kanpur and Unnao tan leather and make saddlery, harness, footwear and leather goods. What the cluster is best at, what the saddlery GI covers and what to check.",
wa_text="I want to source leather products from Kanpur.",
rel=[('/sourcing-from-agra/', 'Sourcing from Agra'), ('/blog/leather-wallet-belt-manufacturers-india/', 'Leather wallets and belts'), ('/blog/leather-shoe-manufacturers-india/', 'Leather shoe manufacturers'), ('/blog/eu-india-fta-leather-footwear/', 'EU duty on Indian leather'), ('/leather-goods/', 'Leather goods we source'), HUB],
intro="<p>Kanpur, on the Ganga in central Uttar Pradesh, has been a leather city since colonial times, when the government harness and saddlery factory supplied the army. Today the Kanpur–Unnao belt is one of India's main tanning centres, with a strong specialisation in buffalo leather, saddlery and harness, industrial and safety leather, footwear and leather goods. The Ministry of Commerce lists Kanpur as a Town of Export Excellence for leather products, and Kanpur Saddlery is a registered Geographical Indication.</p>",
short="Kanpur is a Town of Export Excellence for leather products, and Kanpur Saddlery has been a registered GI since 2014. The Kanpur–Unnao cluster tans mainly buffalo leather and makes saddlery and harness, footwear, safety and industrial leather and leather goods. Kanpur district exported about ₹10,401 crore in 2024-25, with leather products the largest share.",
body='''
    <h2>What Kanpur makes</h2>
    ''' + table([
        ('Finished leather', 'Mostly buffalo and cow leather: sole leather, harness leather, upholstery and shoe upper leather'),
        ('Saddlery and harness', 'English and western saddles, bridles, halters, girths, horse rugs and tack'),
        ('Footwear', 'Leather shoes, boots, safety and industrial footwear'),
        ('Leather goods', 'Bags, belts, wallets, gloves and garments'),
        ('Industrial leather', 'Safety gloves, aprons, technical leather'),
    ], ('Category', 'Typical products')) + '''
    <p>A district export plan for Unnao, prepared under the government's District as Export Hub scheme, describes the Kanpur–Unnao cluster's tanneries as specialising in heavy sole leather, harness and industrial leather, and lists about 1,400 footwear units, about 40 organised saddlery units plus some 185 household and small units, and around 100 leather goods and garment units. It notes that about half the finished leather made there is exported.</p>

    <h2>How big the trade is</h2>
    <p>According to FIEO figures reported in August 2025, Kanpur district exported goods worth ₹10,401 crore in 2024-25, up 15.7% from the year before, the fastest growth of any UP district, with leather products worth more than ₹6,000 crore leading. India as a whole exported about US$5.6 billion of leather, leather products and footwear in 2024-25, according to the Council for Leather Exports.</p>

    <h2>Kanpur saddlery</h2>
    <p>Kanpur Saddlery was registered as a GI in 2014 (certificate 204), on an application by the UP government's Export Promotion Bureau. The craft goes back to the 19th century, when the government harness and saddlery factory and firms such as Cooper Allen made boots, saddles and harness for the British army. Part of the world's saddlery work moved to Kanpur when costs rose in traditional centres such as Walsall in England.</p>
    <p>For saddlery buyers, the checks are specific:</p>
    <ul>
      <li>Leather grade and tannage for each part: vegetable-tanned harness leather for straps, softer leathers for seats and panels.</li>
      <li>Tree type (wood, synthetic or adjustable), gullet size and seat size against your spec; fit samples on a horse before bulk.</li>
      <li>Stitching, stitch density and thread type on load-bearing straps; rivets and buckles in stainless steel or brass as ordered.</li>
      <li>Strength of stirrup leathers, girths and reins; ask for a pull test on samples.</li>
      <li>Moisture and mould protection for sea shipments.</li>
    </ul>

    <h2>Tanneries and environmental checks</h2>
    <p>Kanpur's tanneries sit close to the Ganga, and pollution rules mean the state has at times closed or restricted tanneries, for example around major river festivals. Some units have moved to the Leather Technology Park at Banthara near Unnao. For buyers this means two checks: ask which tannery makes your leather and whether it has current consent from the UP Pollution Control Board, and if you need it, ask for an environmental certification such as a Leather Working Group (LWG) audit and verify it on the LWG website. EU buyers should also ask for a chromium VI test under REACH.</p>

    <h2>What to check when buying in Kanpur</h2>
    <ul>
      <li>The leather type and source, and whether the maker tans in-house or buys finished leather.</li>
      <li>Colour and finish consistency between hides; agree a range on a leather swatch card.</li>
      <li>Stitching, edges and hardware on finished goods. Our <a href="/product-qc-checklists/">leather QC checklist</a> has the full list.</li>
      <li>Smell and moisture; ask for silica gel and breathable packing for monsoon shipments.</li>
      <li>Who you are dealing with: many Kanpur exporters use job-work units, so check the GST registration and visit or video-call the unit that actually makes your goods. Our <a href="/supplier-verification-checklist/">supplier verification checklist</a> shows how.</li>
    </ul>

    <h2>Getting goods out of Kanpur</h2>
    <p>The Kanpur–Unnao cluster is landlocked, more than 1,000 km from the main container ports at Nhava Sheva and Mundra. Kanpur has inland container depots, so containers are usually stuffed and cleared there and moved by rail to the west coast. Samples go by courier, and Lucknow and Kanpur airports are close for air cargo. Many buyers visit Kanpur and <a href="/sourcing-from-agra/">Agra</a> on the same trip.</p>
    ''' + AGENT + faq(
("What is Kanpur famous for?", "Leather: tanning (mainly buffalo leather), saddlery and harness, footwear, safety and industrial leather, and leather goods. Kanpur is a Town of Export Excellence for leather products."),
("Does Kanpur saddlery have a GI tag?", "Yes. Kanpur Saddlery was registered as a Geographical Indication in 2014, on an application by the Uttar Pradesh Export Promotion Bureau."),
("Which port do Kanpur exporters use?", "Containers are usually cleared at Kanpur's inland container depots and moved by rail to west-coast ports such as Nhava Sheva and Mundra, more than 1,000 km away.")) + sources(
TEE,
("IP India GI registry: Kanpur Saddlery (application 160, certificate 204)", "https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/160"),
("District as Export Hub: Unnao district export plan (Kanpur–Unnao leather cluster)", "https://www.exporthubs.gov.in/resources/docs/DEPC-fbb424d0-f92f-45cc-bb8b-8ee82538e1e2-UNNAO-DEPC-DRAFT-PROFILE.pdf"),
("Daily Jagran: Kanpur tops UP export growth in FY 2024-25 (FIEO data)", "https://www.thedailyjagran.com/uttar-pradesh/kanpur-tops-up-in-export-growth-at-1568-in-fy-202425-leather-products-lead-surge-10258234"),
("Council for Leather Exports: Indian leather industry", "https://leatherindia.org/wp-content/uploads/2026/04/INDIAN-LEATHER-INDUSTRY.pdf"),
("Incredible India: Kanpur saddlery", "https://www.incredibleindia.gov.in/en/uttar-pradesh/kanpur-saddlery"),
("Knocksense: Kanpur's saddlery tradition and GI tag", "https://www.knocksense.com/kanpur/kanpur-gi-tag-horse-saddle"),
("Business Standard: UP allows conditional reopening of Kanpur tanneries (2019)", "https://business-standard.com/article/economy-policy/relief-for-kanpur-leather-industry-up-govt-allows-conditional-re-opening-119071400450_1.html"),
("Leather Working Group: certified suppliers", "https://www.leatherworkinggroup.com/")),
))

POSTS = []
