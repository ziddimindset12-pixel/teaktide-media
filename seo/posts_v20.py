"""Batch 20 (29 Dec 2026): A2 item 11 (supplier audit checklist), A2 item 12 cluster pages
(Jodhpur, Saharanpur, Ludhiana, Surat, Kannauj)."""
from posts_v7 import faq, AGENT
from posts_v15 import table, sources as _s
from posts_v19 import copybox
NOTE = 'Facts checked on 29 December 2026.'
def sources(*items): return _s(*items, note=NOTE)
def rel(*links): return '<p style="margin-top:28px;font-size:15px"><strong>Related:</strong> ' + ' · '.join(f'<a href="{u}">{t}</a>' for u, t in links) + '</p>'
HUB = ('/sourcing-agent-in-india/', 'Sourcing agent in India')
TEE = ("PIB, Ministry of Commerce: Towns of Export Excellence list", "https://pib.gov.in/PressReleasePage.aspx?PRID=1795643")
EUDR = '<a href="https://environment.ec.europa.eu/topics/forests/eu-deforestation-regulation-eudr_en" target="_blank" rel="noopener">EU Deforestation Regulation (EUDR)</a>'
LACEY = '<a href="https://www.aphis.usda.gov/plant-imports/lacey-act/submit-declaration" target="_blank" rel="noopener">US Lacey Act plant product declaration</a>'
WOOD_RULES = f'''<h2>Rules for wooden goods in your market</h2>
    <ul>
      <li><strong>EU:</strong> wooden furniture and many wood products are in the scope of the {EUDR}. It applies from 30 December 2026 for large and medium operators and from 30 June 2027 for micro and small ones. You will need the geolocation of where the timber was harvested, so ask the supplier early where its wood comes from and what paperwork it has.</li>
      <li><strong>USA:</strong> many wood products need a {LACEY} at entry, with the species and country of harvest. Ask the supplier to name the species on the invoice.</li>
      <li><strong>Wooden packing:</strong> pallets and crates must be heat-treated or fumigated and stamped under ISPM 15.</li>
    </ul>'''

PAGES = []

# ---------------------------------------------------------------- SUPPLIER AUDIT CHECKLIST
SA_TEXT = '''SUPPLIER AUDIT CHECKLIST (India)
Supplier legal name (as on GST):            Audit date:            Auditor:
Factory address visited:                     Product(s) audited:
Answer each line: Yes / No / Partly / Not seen. Write what you saw, not what you were told.

A. LEGAL AND REGISTRATION
[ ] GST registration active; legal name and address match the proforma invoice
[ ] Import Export Code (IEC) from DGFT in the same legal name
[ ] Udyam registration (MSME) or company record on the MCA portal, if a company
[ ] Factory licence / registration for the site visited (state labour department)
[ ] State Pollution Control Board consent to operate (CTO) valid on the audit date
[ ] Fire safety certificate (fire NOC) where the state requires it for this building
[ ] Export promotion council membership (RCMC), if the supplier claims it
[ ] Bank account on the invoice is in the supplier's legal name

B. PREMISES AND CAPACITY
[ ] The factory at this address is the one that will make your order
[ ] Number and type of machines / looms / lines seen working:
[ ] Shifts per day and workers present on the day:
[ ] Stated monthly capacity for your product:            Current order load:
[ ] Processes done in-house:            Processes sent out (subcontracted):
[ ] Names and addresses of subcontractors, if any:
[ ] Raw material store: dry, off the floor, labelled by lot

C. QUALITY SYSTEM
[ ] Incoming material checks (fabric, leather, timber moisture, spice lots) with records
[ ] In-line checks during production, with defect records
[ ] Final inspection before packing; who does it:
[ ] Measuring tools on the line (tape, GSM cutter, moisture meter, scale) and calibration dates
[ ] Approved sample / golden sample kept and used on the line
[ ] Lab tests used for export orders (which lab, accredited by NABL or similar):
[ ] ISO 9001 or other certificate shown: certificate number, body, valid to (verify with the body)
[ ] How complaints and returns from past buyers were handled (ask for an example)

D. PEOPLE AND WORKING CONDITIONS
[ ] Age records kept; no workers under 18 in hazardous work and no child labour seen
[ ] Wage records; wages at or above the state minimum wage for the category
[ ] Working hours and overtime records; overtime paid
[ ] EPF and ESIC registration where the law requires it
[ ] Drinking water, clean toilets, first-aid box, lighting and ventilation
[ ] Fire extinguishers charged, exits marked and not blocked, evacuation plan posted
[ ] Personal protective equipment used where needed (masks, gloves, guards on machines)
[ ] Workers can leave freely; no withheld ID documents or deposits

E. ENVIRONMENT
[ ] Effluent treatment (own ETP or connection to a common plant) for dyeing, tanning, washing
[ ] Chemical store labelled, with safety data sheets
[ ] Waste and scrap handling; no burning on site

F. EXPORT EXPERIENCE
[ ] Recent shipping bills or export invoices seen (buyer names can be covered)
[ ] Countries shipped to and products shipped:
[ ] Experience with your market's labelling and testing rules:
[ ] Packing area, carton quality and export marks seen

G. RESULT
Critical issues (stop):
Major issues (fix before order):
Minor issues (fix within agreed time):
Overall: [ ] Approved  [ ] Approved with corrective actions  [ ] Not approved
Photos attached: gate with signboard, production floor, store, QC area, fire exits, documents
'''

PAGES.append(dict(
slug="supplier-audit-checklist", view="lp-supplier-audit",
seo_title="Supplier Audit Checklist for Indian Factories (Free)",
desc="Supplier audit checklist for factories in India: legal registrations, capacity, quality system, working conditions, environment and export record.",
crumb="Supplier audit checklist", eyebrow="Free template · Factory audit",
h1="Supplier audit checklist for factories in India",
sub="A practical on-site checklist: what to see with your own eyes before you place an order with an Indian manufacturer, and how to score what you find.",
wa_text="I used your supplier audit checklist and need a factory audit in India.",
rel=[('/factory-audit-india/', 'Factory audit in India'), ('/supplier-verification-checklist/', 'Supplier verification checklist'), ('/inspection-report-template/', 'Inspection report template'), ('/product-qc-checklists/', 'Product QC checklists'), ('/indiamart-supplier-verification/', 'IndiaMART supplier verification'), HUB],
intro="<p>A desk check tells you whether a supplier exists on paper. An audit tells you whether the factory you are about to pay can make your order, at the quality you need, in conditions you can stand behind. This checklist is written for factories in India, so it names the Indian registrations and records an auditor should actually see, not only general audit headings.</p>",
short="A supplier audit in India should check seven things on site: legal registrations (GST, IEC, factory licence, pollution consent), whether the factory really has the capacity, its quality system, working conditions, environment, export record, and a written result. The template below covers all of them and can be copied for your own visit or an auditor.",
body='''
    <h2>The checklist</h2>
    <p>Copy it into a document, add your product-specific points, and send it to whoever visits the factory. Ask for a photo for every "Yes" that can be photographed.</p>
    ''' + copybox('sa', SA_TEXT, 'Copy checklist') + '''

    <h2>Desk check first, then the visit</h2>
    <p>Do the online checks before anyone travels. The legal name on the <a href="https://services.gst.gov.in/services/searchtp" target="_blank" rel="noopener">GST portal</a>, the Import Export Code on the <a href="https://www.dgft.gov.in/" target="_blank" rel="noopener">DGFT website</a> and, for companies, the record on the <a href="https://www.mca.gov.in/" target="_blank" rel="noopener">MCA portal</a> should all match the proforma invoice. Our free <a href="/supplier-verification-checklist/">supplier verification checklist</a> covers these desk checks in full. The audit then answers what paper cannot: is this the real factory, and does it work the way the supplier says?</p>

    <h2>What each section is for</h2>
    ''' + table([
        ('A. Legal and registration', 'The business and the site exist legally and the money goes to the right account', 'A factory that is not registered at the address you visit, or a bank account in another name'),
        ('B. Premises and capacity', 'Your order will be made here, on enough machines, without hidden subcontracting', 'Stated capacity far above what you see working; key processes sent out without telling you'),
        ('C. Quality system', 'Defects are caught during production, not only at your inspection', 'No records, no measuring tools on the line, no approved sample on the floor'),
        ('D. People and conditions', 'You can defend the factory to your customers and your own laws', 'Children at work, locked or blocked fire exits, unpaid overtime'),
        ('E. Environment', 'Wet processes such as dyeing and tanning treat their effluent', 'Coloured water draining into open land; no consent from the pollution control board'),
        ('F. Export experience', 'The supplier has shipped abroad before and knows export packing', 'No shipping bills at all for a supplier that claims years of exports'),
        ('G. Result', 'A clear decision with corrective actions and dates', 'A report that lists findings but never says approved or not'),
    ], ('Section', 'What it tells you', 'Red flag')) + '''

    <h2>Indian rules the auditor should know</h2>
    <ul>
      <li><strong>Labour law changed recently.</strong> India's four labour codes (wages, industrial relations, social security, and occupational safety and working conditions) came into effect on 21 November 2025, replacing 29 older labour laws, according to the <a href="https://pib.gov.in/PressReleasePage.aspx?PRID=2192463" target="_blank" rel="noopener">Ministry of Labour</a>. States are still notifying their own rules, so ask the factory which registrations and records it now keeps rather than relying on an old checklist.</li>
      <li><strong>Minimum wages are set by each state</strong> and differ by skill level and area. Check the rate for the state and category before the visit.</li>
      <li><strong>Pollution consent</strong> is issued by the State Pollution Control Board: a consent to establish before the factory is built and a consent to operate once it runs. Dyeing, tanning and electroplating units are closely watched.</li>
      <li><strong>Social security:</strong> EPF and ESIC registration depends on the number of workers; a factory with many workers and no registration is a warning sign.</li>
    </ul>

    <h2>Your own checklist or a recognised social audit?</h2>
    <p>This checklist is enough for most small and mid-sized buyers choosing a supplier. Large retailers often ask for a recognised social audit instead, such as <a href="https://www.sedex.com/" target="_blank" rel="noopener">Sedex SMETA</a> or <a href="https://www.amfori.org/" target="_blank" rel="noopener">amfori BSCI</a>, carried out by an approved audit company. If a supplier says it already has one, ask for the report, not only the certificate, and check the date and the open findings. For quality systems, check any ISO 9001 certificate with the certification body that issued it.</p>

    <h2>How to score the result</h2>
    <ul>
      <li><strong>Critical:</strong> child or forced labour, a fake address, payment to a third party, a serious fire risk. Stop here.</li>
      <li><strong>Major:</strong> undisclosed subcontracting, no quality records, wages below the minimum. Fix before the first order, with proof.</li>
      <li><strong>Minor:</strong> missing first-aid stock, unlabelled stores. Fix within an agreed time and check at the next visit.</li>
    </ul>
    <p>Then keep auditing the goods, not only the factory: plan a <a href="/quality-inspection-india/">pre-shipment inspection</a> with our <a href="/inspection-report-template/">inspection report template</a> and the <a href="/aql-calculator/">AQL calculator</a>.</p>
    ''' + AGENT + faq(
("What should a supplier audit in India check?", "Legal registrations (GST, IEC, factory licence, pollution consent), that the factory you visit is the one making your order, real capacity and subcontracting, the quality system, working conditions, environment and export experience, with a written approved or not approved result."),
("Is a supplier audit the same as a quality inspection?", "No. An audit checks the factory and how it works, usually before the first order. A quality inspection checks the finished goods of one order, usually before you pay the balance. Most new suppliers need both."),
("Do I need a SMETA or BSCI audit?", "Only if your customers or your own policy require a recognised social audit. For many small and mid-sized buyers, a careful audit with a checklist like this one is enough to choose a supplier.")) + sources(
("PIB, Ministry of Labour: four labour codes in effect from 21 November 2025", "https://pib.gov.in/PressReleasePage.aspx?PRID=2192463"),
("GST portal: search taxpayer", "https://services.gst.gov.in/services/searchtp"),
("DGFT: Importer Exporter Code", "https://www.dgft.gov.in/"),
("Ministry of Corporate Affairs: company master data", "https://www.mca.gov.in/"),
("Sedex (SMETA audits)", "https://www.sedex.com/"),
("amfori (amfori BSCI)", "https://www.amfori.org/")),
))

# ---------------------------------------------------------------- JODHPUR
PAGES.append(dict(
slug="sourcing-from-jodhpur", view="lp-jodhpur",
seo_title="Sourcing from Jodhpur: Wood & Iron Furniture, India",
desc="Buyer's guide to Jodhpur, India's handicraft furniture hub: what it makes, cluster size, the new rail link to Mundra port, EUDR and Lacey Act checks.",
crumb="Sourcing from Jodhpur", eyebrow="Indian clusters · Rajasthan",
h1="Sourcing from Jodhpur: a buyer's guide to India's handicraft furniture hub",
sub="What Jodhpur's furniture and handicraft units make, how big the cluster is, how goods now reach the port, and what to check before you order wooden or iron furniture.",
wa_text="I want to source furniture and handicrafts from Jodhpur.",
rel=[('/sourcing-from-saharanpur/', 'Sourcing from Saharanpur'), ('/sourcing-from-jaipur/', 'Sourcing from Jaipur'), ('/blog/wooden-handicraft-manufacturers-india/', 'Wooden handicraft makers'), ('/blog/eu-india-fta-handicrafts/', 'EU duty on Indian handicrafts'), ('/blog/guar-gum-suppliers-india/', 'Guar gum suppliers'), HUB],
intro="<p>Jodhpur, in western Rajasthan, is where much of India's export furniture in solid wood and wrought iron is made. The Ministry of Commerce recognised it as a Town of Export Excellence for handicrafts in 2004, and in May 2025 its handicraft wooden furniture was chosen as the district's product under the central government's One District One Product scheme. For buyers of rustic and industrial-style furniture, decor and home accessories, it is usually the first place to look.</p>",
short="Jodhpur has been a Town of Export Excellence for handicrafts since 2004, and its handicraft wooden furniture is the district's One District One Product. The MSME Ministry's district profile counted about 1,000 metal and wooden handicraft units with exports of about ₹2,000 crore a year. Since February 2026 a dedicated container train links Jodhpur's inland depot with Mundra port.",
body='''
    <h2>What Jodhpur makes</h2>
    ''' + table([
        ('Solid wood furniture', 'Tables, chairs, cabinets, almirahs, sideboards, beds and benches, often in rustic or hand-carved styles'),
        ('Iron and metal furniture', 'Wrought-iron and "industrial" furniture, and wood-and-iron combinations'),
        ('Decor and accessories', 'Boxes, frames, mirrors, trays, wall decor and small carved items'),
        ('Other export products of the district', 'Guar gum powder from the Phalodi cluster; stone from the Mandore stone park'),
    ], ('Product group', 'Typical items')) + '''
    <p>The MSME Ministry's industrial profile of Jodhpur lists "handicraft items" as the district's major export, with wooden furniture and iron artistic furniture among its medium-scale exports. The main units sit in industrial areas such as Basni (phases I and II), Boranada (with the Pal Shilp Gram craft area) and Mandore.</p>

    <h2>How big the cluster is</h2>
    <p>The same MSME profile counted about 1,000 units in the metal and wooden handicraft cluster at Pal Shilp Gram, Boranada, employing about 10,000 people, with an annual turnover of about ₹3,500 crore and exports of about ₹2,000 crore a year. These figures are from the 2016-17 district profile and are the latest official cluster figures we found; treat them as an order of magnitude, not this year's number. Jodhpur also has a Trade Facilitation Centre at Boranada, opened in April 2022 by the Export Promotion Council for Handicrafts (EPCH) and the Development Commissioner (Handicrafts), for buyer meets and exhibitions.</p>
    <p>The district profile also lists a guar gum cluster at Phalodi with about 60 units and exports of about ₹950 crore a year. If you buy guar gum, see our <a href="/blog/guar-gum-suppliers-india/">guar gum suppliers guide</a>.</p>

    <h2>Getting goods to the port</h2>
    <p>Jodhpur is about as far inland as the export furniture trade gets, so freight has always mattered. Since 28 February 2026, a "Furniture Express" container train run by RAJSICO with Doon Logistics links the RAJSICO inland container depot in Jodhpur with Mundra port. By September 2026 more than 2,100 containers had moved on 36 trains, with two to three trains a week, and empty containers from several shipping lines are available at the depot, according to India Shipping News. Ask your supplier whether it stuffs containers at its own unit or at the depot, because that changes who checks the loading.</p>
    <p>Furniture is bulky, so the packing method decides your freight cost. Knock-down (flat-pack) designs can fit far more pieces in a container than fully assembled ones. Work out the numbers with our <a href="/cbm-calculator/">CBM calculator</a> before you approve a carton size.</p>

    ''' + WOOD_RULES + '''

    <h2>What to check when buying in Jodhpur</h2>
    <ul>
      <li><strong>Timber moisture.</strong> Wood that is not dried properly cracks and moves after it reaches a heated home. Ask how the timber is seasoned or kiln-dried and have moisture checked at inspection.</li>
      <li><strong>Mould in transit.</strong> Long sea voyages are humid. Ask about finishing, desiccants and packing. Our <a href="/blog/wooden-handicraft-manufacturers-india/">wooden handicraft guide</a> covers cracks and mould in detail.</li>
      <li><strong>Iron finish.</strong> For iron furniture, agree the coating and whether pieces are for indoor use only; rust shows up quickly on bare or lightly lacquered iron.</li>
      <li><strong>Stability and load.</strong> Test tables and chairs for wobble and load before bulk, and check that fittings are included and counted.</li>
      <li><strong>Sample versus bulk.</strong> Handmade pieces vary. Agree how much variation in colour, grain and size is acceptable, and keep a sealed sample at the factory.</li>
    </ul>
    <p>For EU buyers: the EU–India agreement signed on 16 December 2026 is not yet in force; see <a href="/blog/eu-india-fta-handicrafts/">EU duty on Indian handicrafts</a> for the lines that change. UK buyers already pay zero duty on most goods with proof of origin.</p>
    ''' + AGENT + faq(
("What is Jodhpur famous for in exports?", "Handicraft furniture in solid wood and iron, and decor items. Jodhpur has been a Town of Export Excellence for handicrafts since 2004, and handicraft wooden furniture is its One District One Product."),
("How do goods from Jodhpur reach the port?", "By road or rail to Gujarat ports. Since 28 February 2026 a dedicated container train has linked the RAJSICO inland container depot in Jodhpur with Mundra port, running two to three times a week."),
("Does the EUDR apply to furniture from Jodhpur?", "Yes, wooden furniture is in the scope of the EU Deforestation Regulation, which applies from 30 December 2026 for large and medium operators and from 30 June 2027 for micro and small ones. You will need to know where the timber was harvested.")) + sources(
TEE,
("MSME-DI: Industrial profile of Jodhpur district (2016-17)", "https://www.dcmsme.gov.in/dips/2016-17/DIPR_Jodhpur.pdf"),
("IANS: Jodhpur's handicraft furniture selected under ODOP (16 May 2025)", "https://ianslive.in/jodhpurs-handicraft-furniture-selected-under-one-district-one-product-scheme--20250516220304"),
("EPCH Craftcil: Trade Facilitation Centre, Jodhpur", "https://epch.in/sites/default/files/ecraftcil/issue87/pdf/1_In-Focus_TFC-Jodhpur.pdf"),
("India Shipping News: Jodhpur's Furniture Express to Mundra (22 Sep 2026)", "https://indiashippingnews.com/export/jodhpurs-export-logistics-gains-speed-with-furniture-express/"),
("European Commission: EU Deforestation Regulation", "https://environment.ec.europa.eu/topics/forests/eu-deforestation-regulation-eudr_en")),
))

# ---------------------------------------------------------------- SAHARANPUR
PAGES.append(dict(
slug="sourcing-from-saharanpur", view="lp-saharanpur",
seo_title="Sourcing from Saharanpur: Wood Carving & Furniture",
desc="Buyer's guide to Saharanpur's GI-tagged wood craft: carved furniture, jaali screens, inlay boxes, woods used, what to check and timber rules for EU and US.",
crumb="Sourcing from Saharanpur", eyebrow="Indian clusters · Uttar Pradesh",
h1="Sourcing from Saharanpur: a buyer's guide to India's wood-carving town",
sub="What Saharanpur's carvers make, what the GI tag covers, which woods they use, and what to check before you order carved furniture, screens or boxes.",
wa_text="I want to source carved wooden products from Saharanpur.",
rel=[('/sourcing-from-jodhpur/', 'Sourcing from Jodhpur'), ('/blog/wooden-handicraft-manufacturers-india/', 'Wooden handicraft makers'), ('/blog/brass-handicrafts-moradabad/', 'Moradabad brass'), ('/blog/eu-india-fta-handicrafts/', 'EU duty on Indian handicrafts'), ('/product-qc-checklists/', 'Handicraft QC checklist'), HUB],
intro="<p>Saharanpur, in western Uttar Pradesh near the Shivalik foothills, is known across India for hand-carved woodwork. The Ministry of Commerce recognised it as a Town of Export Excellence for handicrafts in 2012, wood craft is its product under Uttar Pradesh's One District One Product scheme, and \"Saharanpur Wood Craft\" is a registered Geographical Indication. If your range includes carved furniture, jaali screens or inlaid boxes, this is where much of it is made.</p>",
short="Saharanpur has been a Town of Export Excellence for handicrafts since 2012, and \"Saharanpur Wood Craft\" is a registered GI (certificate dated 31 March 2014). Its carvers work mainly in sheesham and teak, making carved furniture, screens, panels, trays and boxes, often with jaali work and brass or copper inlay.",
body='''
    <h2>What Saharanpur makes</h2>
    ''' + table([
        ('Carved furniture', 'Tables, chairs, beds, cabinets and side tables with hand-carved panels'),
        ('Screens and panels', 'Jaali (lattice) screens, wall panels, room dividers and carved doors'),
        ('Small woodware', 'Jewellery boxes, trays, coasters, frames and other gift items, often with inlay'),
        ('Religious and decor pieces', 'Carved temple units (mandirs), figures and decorative carvings'),
    ], ('Product group', 'Typical items')) + '''
    <p>The Office of the Development Commissioner (Handicrafts) describes the craft as carving, engraving and lattice (jaali) work, embellished with brass and copper inlay, and finished by polishing, varnishing and sometimes staining or painting. It dates the craft to the 14th century, with Mughal, Persian and Indian motifs. The Uttar Pradesh ODOP portal lists furniture, screens, trays, boxes, panels and home accessories, in floral, foliate, geometric and jaali patterns.</p>

    <h2>The GI tag</h2>
    <p>"Saharanpur Wood Craft" was filed as GI application no. 184 in August 2009 by the Wood Craft Design and Development Society and registered in class 20 (handicraft), with a certificate dated 31 March 2014, according to the GI Registry. If you want to sell a product as "Saharanpur wood craft", make sure it really is hand-carved in Saharanpur, and ask whether the maker is a registered authorised user of the GI.</p>

    <h2>Woods and finishes</h2>
    <p>Sheesham (Indian rosewood) and teak are the preferred woods for their strength and fine grain, according to the Development Commissioner (Handicrafts). Some lighter and cheaper items use other timbers. Always ask the supplier to name the species on the proforma invoice: you need it for the timber rules below and it decides the price.</p>
    <p>For food-contact items such as trays and bowls, agree the finish in writing and ask for a food-contact test if your market needs one. Our <a href="/product-qc-checklists/">product QC checklists</a> include the handicraft checks.</p>

    ''' + WOOD_RULES + '''

    <h2>What to check when buying in Saharanpur</h2>
    <ul>
      <li><strong>Hand-carved or machine-cut.</strong> CNC routers are now common for repeat patterns. Both are fine if you know which you are paying for; look at the depth and evenness of the carving and ask to see the work in progress.</li>
      <li><strong>Moisture and cracks.</strong> Carved panels are thin in places and crack if the wood is not dried properly. Ask how the timber is seasoned and measure moisture at inspection.</li>
      <li><strong>Inlay.</strong> Check that brass or copper inlay is flush, without gaps or loose pieces, and that it is metal, not foil or paint, if you sell it as inlay.</li>
      <li><strong>Packing.</strong> Carved edges break in transit. Agree corner protection, inner cartons and a drop test for gift items.</li>
      <li><strong>Lead time.</strong> Hand carving is slow. Ask how many carvers will work on your order and whether parts are made by home-based artisans, then plan around festivals with the <a href="/india-holiday-calendar/">holiday calendar</a>.</li>
    </ul>

    <h2>Getting goods out of Saharanpur</h2>
    <p>Saharanpur is inland, north of Delhi near the Shivalik foothills, so export cargo moves by road or rail to west-coast ports such as Mundra and Nhava Sheva, and small shipments are often consolidated around Delhi. Furniture and screens are bulky; check your container plan with the <a href="/cbm-calculator/">CBM calculator</a>. For brass and metal decor to go in the same container, see our guide to <a href="/blog/brass-handicrafts-moradabad/">Moradabad brass</a>, another western Uttar Pradesh cluster.</p>
    ''' + AGENT + faq(
("What is Saharanpur famous for?", "Hand-carved woodwork: carved furniture, jaali screens, panels, trays and boxes, often with brass or copper inlay. \"Saharanpur Wood Craft\" is a registered GI, and the town has been a Town of Export Excellence for handicrafts since 2012."),
("Which wood is used in Saharanpur wood craft?", "Mainly sheesham (Indian rosewood) and teak, chosen for strength and fine grain, according to the Development Commissioner (Handicrafts). Ask the supplier to name the species on the invoice."),
("Is the Saharanpur Wood Craft GI registered?", "Yes. It was filed as GI application no. 184 in August 2009 by the Wood Craft Design and Development Society and registered in class 20, with a certificate dated 31 March 2014.")) + sources(
TEE,
("GI Registry: Saharanpur Wood Craft, application 184", "https://search.ipindia.gov.in/GIRPublic/Application/Details/184"),
("Development Commissioner (Handicrafts): Saharanpur wood craft", "https://handicrafts.nic.in/crafts/All_Crafts/Craft_Categories/Wood/Wooden_Artware/Saharanpur_Wood_Craft/SaharanpurWoodWebPage.html"),
("ODOP Uttar Pradesh: Saharanpur", "https://odopup.in/en/article/Saharanpur"),
("European Commission: EU Deforestation Regulation", "https://environment.ec.europa.eu/topics/forests/eu-deforestation-regulation-eudr_en"),
("USDA APHIS: Lacey Act declaration requirements", "https://www.aphis.usda.gov/plant-imports/lacey-act/submit-declaration")),
))

# ---------------------------------------------------------------- LUDHIANA
PAGES.append(dict(
slug="sourcing-from-ludhiana", view="lp-ludhiana",
seo_title="Sourcing from Ludhiana: Knitwear, Woollens & Bicycles",
desc="Buyer's guide to Ludhiana, India: woollen knitwear and hosiery, about 90% of India's bicycles, hand tools, cluster data, fibre-label rules and buying tips.",
crumb="Sourcing from Ludhiana", eyebrow="Indian clusters · Punjab",
h1="Sourcing from Ludhiana: a buyer's guide to India's knitwear and bicycle city",
sub="What Ludhiana's knitwear, bicycle and tool makers produce, how big the clusters are, and what to check before you order sweaters, hosiery or cycles.",
wa_text="I want to source knitwear or other products from Ludhiana.",
rel=[('/sourcing-from-tiruppur/', 'Sourcing from Tiruppur'), ('/blog/clothing-manufacturers-in-india/', 'Clothing manufacturers in India'), ('/blog/eu-india-fta-apparel/', 'EU duty on Indian apparel'), ('/gsm-calculator/', 'GSM calculator'), ('/product-qc-checklists/', 'Knitwear QC checklist'), HUB],
intro="<p>Ludhiana is Punjab's largest industrial city and one of India's oldest manufacturing clusters. The Ministry of Commerce made it a Town of Export Excellence for woollen knitwear in 2003, the same year as Tiruppur for cotton hosiery. Alongside sweaters, jackets and hosiery, Ludhiana makes most of India's bicycles and a long list of engineering goods. Where Tiruppur is the place for cotton T-shirts and basics, Ludhiana is the place for winter knitwear.</p>",
short="Ludhiana has been a Town of Export Excellence for woollen knitwear since 2003. The MSME Ministry counted about 14,000 knitwear and hosiery units there, and about 90% of India's bicycles are made in Ludhiana, whose cycle industry exports about ₹3,500 crore a year out of a ₹12,000 crore turnover. Buyers mainly source sweaters, cardigans, winter jackets, hosiery, bicycles and hand tools.",
body='''
    <h2>What Ludhiana makes</h2>
    ''' + table([
        ('Woollen and acrylic knitwear', 'Sweaters, cardigans, pullovers, shawls, mufflers, caps and gloves'),
        ('Hosiery and knitted garments', 'Thermals, track suits, sweatshirts, T-shirts, socks and innerwear'),
        ('Winter outerwear', 'Jackets and padded garments made alongside knitwear'),
        ('Bicycles and parts', 'Complete bicycles, frames, rims, chains, saddles and other components'),
        ('Engineering goods', 'Hand tools, auto parts, sewing machine parts, fasteners'),
    ], ('Product group', 'Typical items')) + '''

    <h2>How big the clusters are</h2>
    <p>The MSME Ministry's industrial profile of Ludhiana counted about 14,000 knitwear and hosiery units with a turnover of about ₹5,000 crore, exports of about ₹1,000 crore and about 400,000 jobs. Those figures are from 2010-11, the latest official cluster count we found, so read them as scale rather than today's number. The same profile listed a hand-tools cluster of about 106 units and around 200 auto-parts units.</p>
    <p>For bicycles, about 90% of India's production comes from Ludhiana, and its cycle industry has an annual turnover of about ₹12,000 crore with exports of about ₹3,500 crore, according to The Tribune (July 2025). India exports about 7.5 to 8 million bicycles a year, mainly to Bangladesh and African countries, a fraction of China's volume. Several Ludhiana makers are now targeting Europe and North America.</p>

    <h2>Ludhiana or Tiruppur?</h2>
    ''' + table([
        ('Main fibre', 'Wool, acrylic and blends; also cotton fleece', 'Cotton and cotton blends'),
        ('Strength', 'Flat-knit sweaters and winter wear', 'Circular-knit T-shirts, polos, basics, kidswear'),
        ('Season', 'Production builds through the year for winter', 'All year'),
        ('Town of Export Excellence', 'Woollen knitwear, 2003', 'Hosiery, 2003'),
    ], ('', 'Ludhiana', 'Tiruppur')) + '''
    <p>Many buyers use both: Tiruppur for cotton basics and Ludhiana for the winter range. See our <a href="/sourcing-from-tiruppur/">Tiruppur guide</a>.</p>

    <h2>What to check when buying knitwear in Ludhiana</h2>
    <ul>
      <li><strong>Fibre content.</strong> "Wool" on a sample can mean pure wool, a wool blend or mostly acrylic. Ask for the yarn composition in writing and test it. Labels must state fibre content: in the US under the <a href="https://www.ftc.gov/news-events/topics/tools-consumers/apparel-labeling/" target="_blank" rel="noopener">Wool Products Labeling Act</a>, in the EU under the <a href="https://eur-lex.europa.eu/eli/reg/2011/1007/oj" target="_blank" rel="noopener">Textile Labelling Regulation (EU) 1007/2011</a>.</li>
      <li><strong>Weight and gauge.</strong> Agree garment weight and knitting gauge, not only the look. Fabric weight for knitted fleece can be checked with our <a href="/gsm-calculator/">GSM calculator</a>.</li>
      <li><strong>Pilling and shrinkage.</strong> Ask for pilling and dimensional stability tests on the bulk yarn, not only on the sample.</li>
      <li><strong>Merino and "mulesing-free" claims</strong> need proof from the yarn supplier; do not print claims you cannot back with documents.</li>
      <li><strong>Timing.</strong> Winter knitwear capacity fills up during the year. For a northern-hemisphere winter, place orders early and leave time for samples. Use the <a href="/order-timeline-planner/">order timeline planner</a>.</li>
    </ul>
    <p>Bicycles for the EU must meet the harmonised safety standard for the bicycle type (for example EN ISO 4210 for city and trekking bikes), and for the US the CPSC bicycle rules in 16 CFR part 1512. Ask for test reports from an accredited lab.</p>

    <h2>Getting goods out of Ludhiana</h2>
    <p>Ludhiana is inland, about 300 km north-west of Delhi. It has inland container depots, and export containers go by rail to the west-coast ports such as Mundra and Nhava Sheva. Knitwear is light for its volume, so carton size matters for freight; check with the <a href="/cbm-calculator/">CBM calculator</a>. For EU buyers, the EU–India agreement signed on 16 December 2026 will remove EU duty on most knitted garments once it applies; see <a href="/blog/eu-india-fta-apparel/">EU duty on Indian apparel</a>.</p>
    ''' + AGENT + faq(
("What is Ludhiana famous for?", "Woollen knitwear and hosiery, bicycles and engineering goods. Ludhiana has been a Town of Export Excellence for woollen knitwear since 2003, and about 90% of India's bicycles are made there."),
("Is Ludhiana better than Tiruppur for knitwear?", "For different things. Ludhiana is strongest in woollen and acrylic sweaters and winter wear; Tiruppur in cotton T-shirts, polos and basics. Many buyers source winter ranges in Ludhiana and cotton basics in Tiruppur."),
("How do I check the wool content of sweaters from India?", "Ask for the yarn composition in writing, have the bulk tested at an accredited lab, and make sure your label meets your market's fibre-labelling rules, such as the US Wool Products Labeling Act or EU Regulation 1007/2011.")) + sources(
TEE,
("MSME-DI: Industrial profile of Ludhiana district", "https://dcmsme.gov.in/old/dips/Ludhiana.pdf"),
("The Tribune: Cycle industry seeks revival amid export challenges (8 Jul 2025)", "https://www.tribuneindia.com/news/ludhiana/cycle-industry-seeks-revival-amid-export-challenges"),
("FTC: Textile, wool and apparel labeling", "https://www.ftc.gov/news-events/topics/tools-consumers/apparel-labeling/"),
("EUR-Lex: Regulation (EU) No 1007/2011 on textile fibre names and labelling", "https://eur-lex.europa.eu/eli/reg/2011/1007/oj"),
("eCFR: 16 CFR Part 1512, requirements for bicycles", "https://www.ecfr.gov/current/title-16/chapter-II/subchapter-C/part-1512")),
))

# ---------------------------------------------------------------- SURAT
PAGES.append(dict(
slug="sourcing-from-surat", view="lp-surat",
seo_title="Sourcing from Surat: Polyester Fabrics, Diamonds & Zari",
desc="Buyer's guide to Surat, India: man-made fibre fabrics, sarees and dress materials, embroidery and zari, diamond cutting, official data and buying tips.",
crumb="Sourcing from Surat", eyebrow="Indian clusters · Gujarat",
h1="Sourcing from Surat: a buyer's guide to India's synthetic textile and diamond city",
sub="What Surat's mills, weavers, embroiderers and diamond units make, what the official figures say, and what to check before you order fabric or jewellery.",
wa_text="I want to source fabrics or other products from Surat.",
rel=[('/sourcing-from-tiruppur/', 'Sourcing from Tiruppur'), ('/sourcing-from-jaipur/', 'Sourcing from Jaipur'), ('/blog/clothing-manufacturers-in-india/', 'Clothing manufacturers in India'), ('/gsm-calculator/', 'GSM calculator'), ('/unit-price-converter/', 'Unit price converter'), HUB],
intro="<p>Surat, in south Gujarat on the Tapi river, is India's centre for man-made fibre textiles and for diamond cutting and polishing. The Ministry of Commerce named it a Town of Export Excellence for gems and jewellery in 2009. For textile buyers it is the place for polyester, viscose and nylon fabrics, printed and embroidered dress materials and sarees; for jewellery buyers it is where most of the world's diamonds are cut.</p>",
short="Surat is India's largest man-made fibre textile hub: NITI Aayog puts its share of India's MMF textiles at about 65%, with about 30,000 weaving units, and Surat Municipal Corporation says it makes about 40% of India's man-made fabric. It also cuts and polishes most of the world's natural diamonds and has been a Town of Export Excellence for gems and jewellery since 2009.",
body='''
    <h2>What Surat makes</h2>
    ''' + table([
        ('Man-made fibre fabrics', 'Polyester, viscose and nylon woven and knitted fabrics, georgette, chiffon, crepe and satin'),
        ('Printed and embroidered fabrics', 'Digital and rotary prints, embroidered dress materials, laces'),
        ('Sarees and ethnic wear', 'Synthetic and blended sarees, dress materials and ready ethnic wear'),
        ('Zari', 'Metallic thread and zari embroidery; Surat zari craft is a registered GI'),
        ('Technical textiles', 'A growing range of industrial and technical fabrics'),
        ('Diamonds and jewellery', 'Cut and polished natural and lab-grown diamonds, diamond jewellery'),
    ], ('Product group', 'Typical items')) + '''

    <h2>What the official figures say</h2>
    <p>NITI Aayog's economic master plan for the Surat region (September 2024) describes Surat as India's largest man-made fibre textile hub with a 65% share, producing about 90% of India's polyester and nylon yarn. It counts about 30,000 weaving units, more than 500 textile mills, over 1,000 dyeing and printing units, over 5,000 garment factories and about 1.6 million people employed in textiles, with about 95% of units being MSMEs.</p>
    <p>Surat Municipal Corporation gives different shares: about 40% of India's man-made fabric production, 28% of its man-made fibre production and 18% of man-made fibre exports. The two sources measure different things over different years, so quote the source with any figure you use.</p>
    <p>For diamonds, the NITI plan says the region processes about 90% of the world's natural diamonds and about 25% of lab-grown diamonds, and accounts for about 53% of India's diamond exports. Surat Municipal Corporation puts the city's share of India's rough diamond cutting and polishing at about 70%.</p>

    <h2>What to check when buying fabric in Surat</h2>
    <ul>
      <li><strong>Fibre content.</strong> Polyester, viscose and blends can look alike. Get the composition in writing and have bulk fabric tested; your label must state it correctly.</li>
      <li><strong>Width, weight and shrinkage.</strong> Quotes are usually per metre. Agree usable width, GSM and shrinkage, and convert quotes to the same basis with the <a href="/unit-price-converter/">unit price converter</a> and the <a href="/gsm-calculator/">GSM calculator</a>.</li>
      <li><strong>Colour fastness and print quality.</strong> Ask for wash, rub and light fastness results for each colourway, and approve a lab dip or strike-off before bulk.</li>
      <li><strong>MOQ per design and colour.</strong> Mills and traders often set minimums in metres per colour. Ask early, and read our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a>.</li>
      <li><strong>Mill or trader.</strong> Surat has a large wholesale trade. A trader can be useful for small mixed lots, but you should know whether you are buying from the weaver, the processor or a trading house, because quality control sits with the processor.</li>
      <li><strong>Restricted substances.</strong> Dyed and printed fabric for the EU must meet REACH limits (for example on azo dyes); ask for a test report from an accredited lab.</li>
    </ul>

    <h2>Buying diamonds or diamond jewellery</h2>
    <p>If you buy jewellery set with Surat-cut stones, insist on clear disclosure of natural versus lab-grown stones on every invoice and certificate. In the US, the <a href="https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23" target="_blank" rel="noopener">FTC Jewelry Guides (16 CFR part 23)</a> set how diamonds and lab-grown diamonds may be described. Natural rough diamonds trade under the Kimberley Process certification scheme. Ask for grading reports from an independent laboratory, and verify the report number on the laboratory's own website.</p>

    <h2>Getting goods out of Surat</h2>
    <p>Surat has its own port at Hazira on the coast nearby, and the big container ports of Nhava Sheva (Mumbai) and Mundra are within road and rail reach. Surat also has an international airport for samples and jewellery shipments. For textiles, fabric rolls can be consolidated with garments made elsewhere in India in one container.</p>
    ''' + AGENT + faq(
("What is Surat famous for in exports?", "Man-made fibre fabrics such as polyester and viscose, printed and embroidered dress materials, sarees, zari, and cut and polished diamonds. Surat has been a Town of Export Excellence for gems and jewellery since 2009."),
("What share of India's synthetic textiles comes from Surat?", "NITI Aayog put Surat's share of India's man-made fibre textiles at about 65% in September 2024; Surat Municipal Corporation says the city makes about 40% of India's man-made fabric. The figures measure different things, so quote the source."),
("Can I buy small quantities of fabric in Surat?", "Often yes, through wholesale traders, but mills set minimums in metres per design and colour. For quality control, find out who weaves and who dyes or prints your fabric.")) + sources(
TEE,
("NITI Aayog: Economic master plan for the Surat Economic Region (Sep 2024)", "https://www.niti.gov.in/sites/default/files/2024-12/Economic_Master_Plan_to_Develop_Surat_Economic_Region_as_a_Growth_Hub_by_2047_Dece.pdf"),
("Surat Municipal Corporation: Surat's contribution to the nation", "https://www.suratmunicipal.gov.in/TheCity/Contribution"),
("eCFR: 16 CFR Part 23, FTC Jewelry Guides", "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-23")),
))

# ---------------------------------------------------------------- KANNAUJ
PAGES.append(dict(
slug="sourcing-from-kannauj", view="lp-kannauj",
seo_title="Sourcing from Kannauj: Attar, Rose Water & Essential Oils",
desc="Buyer's guide to Kannauj, India's perfume town: GI-tagged attars, rose water and essential oils, cluster data, export markets and EU/US cosmetic rules.",
crumb="Sourcing from Kannauj", eyebrow="Indian clusters · Uttar Pradesh",
h1="Sourcing from Kannauj: a buyer's guide to India's attar town",
sub="What Kannauj distils, what the GI covers, how big the trade is, and what to check before you order attar, rose water or essential oils for your market.",
wa_text="I want to source attar, rose water or essential oils from Kannauj.",
rel=[('/sourcing-from-kanpur/', 'Sourcing from Kanpur'), ('/herbs/', 'Herbs and botanicals'), ('/blog/incense-stick-manufacturers-india/', 'Incense stick makers'), ('/blog/herbs-botanicals-from-india-2027/', 'Herbs from India 2027'), ('/import-duty-checker/', 'Import duty checker'), HUB],
intro="<p>Kannauj, on the Ganga in central Uttar Pradesh, north-west of Kanpur, has made attar (natural perfume oil) for centuries and is often called India's perfume capital. \"Kannauj Perfume\" is a registered Geographical Indication, and perfume is the district's product under Uttar Pradesh's One District One Product scheme. For buyers of attars, rose water, floral waters and essential oils, it is the traditional source.</p>",
short="\"Kannauj Perfume\" is a registered GI (application 157, certificate dated 31 March 2014). The Uttar Pradesh export portal counts about 250 attar units and 125 essential-oil units in Kannauj, with attar exported to over 71 countries; the UAE, Nigeria, Nepal, Somalia and the USA took about 72% of India's attar exports in April–November 2020-21.",
body='''
    <h2>What Kannauj makes</h2>
    ''' + table([
        ('Attars', 'Rose (gulab), jasmine, mitti (earth), hina, shamama and other traditional perfume oils'),
        ('Floral waters', 'Rose water and other hydrosols'),
        ('Essential oils (ruh)', 'Distilled oils such as rose and vetiver'),
        ('Related products', 'Gulkand (rose petal preserve), incense sticks and dhoop'),
    ], ('Product group', 'Typical items')) + '''
    <p>The Uttar Pradesh export portal lists attar, rose water, essential oils, hina and shamama attars, gulkand, agarbatti and dhoop among Kannauj's products.</p>

    <h2>How attar is made</h2>
    <p>Kannauj still uses the traditional deg and bhapka method: flowers are heated with water in sealed copper vessels (degs), and the vapour passes through a pipe to a receiver (bhapka) where it condenses into rose water or attar. One deg takes roughly 15 to 20 kg of flowers, and many distillers still heat with wood or dung cakes. Traditional attars are collected into a base oil, classically sandalwood oil; cheaper products may use other bases. Ask the supplier exactly what the base is, because it changes price, smell, labelling and the rules that apply.</p>
    <p>Rose is the main flower, and attars such as mitti are seasonal. Plan orders with the distiller's season in mind; our <a href="/india-crop-calendar/">crop calendar</a> helps with flower and herb timing.</p>

    <h2>The GI tag and the size of the trade</h2>
    <p>"Kannauj Perfume" was filed as GI application no. 157 in February 2009 by the Export Commissioner of Uttar Pradesh and registered in class 3, with a certificate dated 31 March 2014, according to the GI Registry. The Uttar Pradesh export portal counts about 250 MSME attar units and 125 essential-oil units in the district. It put the attar cluster's turnover at about ₹790 crore in 2017-18 and says attar is exported to over 71 countries. In April–November 2020-21, India's attar exports were about US$2.61 million, and the UAE, Nigeria, Nepal, Somalia and the USA took about 71.65% of them. These are older official figures; we found no newer ones.</p>

    <h2>Rules in your market</h2>
    <ul>
      <li><strong>EU:</strong> a perfume oil sold to consumers is a cosmetic under <a href="https://eur-lex.europa.eu/eli/reg/2009/1223/oj" target="_blank" rel="noopener">Regulation (EC) 1223/2009</a>. It needs an EU-based responsible person, a safety assessment, notification on the CPNP portal and labelling of listed fragrance allergens.</li>
      <li><strong>USA:</strong> under the <a href="https://www.fda.gov/cosmetics/cosmetics-laws-regulations/modernization-cosmetics-regulation-act-2022-mocra" target="_blank" rel="noopener">Modernization of Cosmetics Regulation Act (MoCRA)</a>, facilities that make cosmetics for the US market must register with the FDA and products must be listed. Ask whether the Kannauj unit is registered, or plan who will do it.</li>
      <li><strong>Many buyers also follow IFRA standards</strong> for fragrance ingredients; ask the supplier for an IFRA certificate if your customers expect one.</li>
      <li><strong>Shipping:</strong> many essential oils and perfume oils are flammable and travel as dangerous goods by air and sea. Ask for a safety data sheet (SDS) with the flash point before you book freight.</li>
    </ul>

    <h2>What to check when buying in Kannauj</h2>
    <ul>
      <li><strong>Natural or synthetic.</strong> The market has both, and blends. Ask for the composition in writing, and test a sample at a lab (GC-MS) before a large order.</li>
      <li><strong>Base oil and concentration.</strong> Agree the base oil and the concentration, and keep a sealed reference sample.</li>
      <li><strong>Batch consistency.</strong> Natural attars vary with the season and the flowers. Agree how close each batch must be to the approved sample.</li>
      <li><strong>Packing.</strong> Glass bottles need proper inner packing, and bulk oil needs suitable sealed containers.</li>
      <li><strong>HS codes.</strong> Essential oils usually fall under heading 3301 and perfumes under 3303. Check your rate with the <a href="/import-duty-checker/">import duty checker</a> and <a href="/hs-code-finder-india/">HS code finder</a>.</li>
    </ul>
    <p>Kannauj is close to Kanpur, India's leather and saddlery centre, so buyers sourcing both can combine visits; see our <a href="/sourcing-from-kanpur/">Kanpur guide</a>. Samples usually fly from Lucknow or Delhi, and sea freight moves by road or rail to the west-coast ports.</p>
    ''' + AGENT + faq(
("What is Kannauj famous for?", "Attar, the traditional Indian perfume oil, as well as rose water and essential oils. \"Kannauj Perfume\" is a registered GI, and perfume is the district's One District One Product."),
("How is Kannauj attar made?", "By the deg and bhapka method: flowers are heated with water in sealed copper vessels, and the vapour condenses in a receiver into rose water or attar. Traditional attars are collected into a base oil, classically sandalwood oil."),
("Can I import attar into the EU or USA as a perfume?", "Yes, but a perfume oil sold to consumers is a cosmetic. In the EU it needs a responsible person, a safety assessment and CPNP notification; in the US, MoCRA requires facility registration and product listing with the FDA.")) + sources(
("GI Registry: Kannauj Perfume, application 157", "https://search.ipindia.gov.in/GIRPublic/Application/Details/157"),
("Government of UP export portal: Kannauj district profile", "https://niryatapi.uplive.in/Home/HamaraPradeshDetails/6/Kannauj"),
("YourStory: Inside Kannauj's attar and rose water distillation trade (Mar 2026)", "https://yourstory.com/2026/03/kannauj-attar-rose-water-distillation-odop-fragrance-trade"),
("EUR-Lex: Regulation (EC) No 1223/2009 on cosmetic products", "https://eur-lex.europa.eu/eli/reg/2009/1223/oj"),
("US FDA: Modernization of Cosmetics Regulation Act of 2022", "https://www.fda.gov/cosmetics/cosmetics-laws-regulations/modernization-cosmetics-regulation-act-2022-mocra")),
))

POSTS = []
