"""Batch 21 (1 Jan 2027): section D phase 1.
D1 product guides: chickpeas, dry ginger. D2 state: Rajasthan. D3 clusters: Khurja, Firozabad. D4 country: Denmark."""
from posts_v7 import faq, AGENT
from posts_v15 import table, sources as _s
NOTE = 'Facts checked on 1 January 2027.'
def sources(*items): return _s(*items, note=NOTE)
def rel(*links): return '<p style="margin-top:28px;font-size:15px"><strong>Related:</strong> ' + ' · '.join(f'<a href="{u}">{t}</a>' for u, t in links) + '</p>'
HUB = ('/sourcing-agent-in-india/', 'Sourcing agent in India')
X = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
CLUSTERS = ('<p>All Indian cluster guides: <a href="/sourcing-from-jaipur/">Jaipur</a> · <a href="/blog/brass-handicrafts-moradabad/">Moradabad</a> · '
            '<a href="/sourcing-from-panipat/">Panipat</a> · <a href="/sourcing-from-bhadohi/">Bhadohi</a> · <a href="/sourcing-from-tiruppur/">Tiruppur</a> · '
            '<a href="/sourcing-from-agra/">Agra</a> · <a href="/sourcing-from-kanpur/">Kanpur</a> · <a href="/sourcing-from-jodhpur/">Jodhpur</a> · '
            '<a href="/sourcing-from-saharanpur/">Saharanpur</a> · <a href="/sourcing-from-ludhiana/">Ludhiana</a> · <a href="/sourcing-from-surat/">Surat</a> · '
            '<a href="/sourcing-from-kannauj/">Kannauj</a> · <a href="/sourcing-from-khurja/">Khurja</a> · <a href="/sourcing-from-firozabad/">Firozabad</a>. '
            'State guide: <a href="/sourcing-from-rajasthan/">Rajasthan</a>.</p>')
FTA_HC = ('EU–India FTA tariff schedule, as read in our guide', '/blog/eu-india-fta-handicrafts/')
PAGES = []

# ============================================================== KHURJA
PAGES.append(dict(
slug="sourcing-from-khurja", view="lp-khurja",
seo_title="Sourcing from Khurja: Ceramic Tableware & Pottery Guide",
desc="Buyer's guide to Khurja, Uttar Pradesh: GI-tagged pottery, stoneware and bone china, cluster size, EU duty lines, lead and cadmium tests, packing checks.",
crumb="Sourcing from Khurja", eyebrow="Indian clusters · Uttar Pradesh",
h1="Sourcing from Khurja: a buyer's guide to India's ceramic town",
sub="What Khurja's potteries make, what the GI covers, how big the cluster is, and the tests and packing checks that matter for ceramic tableware and decor.",
wa_text="I want to source ceramic tableware or pottery from Khurja.",
rel=[('/handicrafts/', 'Handicrafts from India'), ('/sourcing-from-firozabad/', 'Sourcing from Firozabad'), ('/blog/eu-india-fta-handicrafts/', 'EU–India FTA: handicrafts'), ('/product-qc-checklists/', 'Product QC checklists'), ('/import-duty-checker/', 'Import duty checker'), HUB],
intro="<p>Khurja is a town in Bulandshahr district of western Uttar Pradesh, about 90 km south-east of Delhi by road. It is India's best-known pottery town for glazed, hand-painted ceramics, and ceramic products are Bulandshahr's product under Uttar Pradesh's One District One Product (ODOP) scheme. For a buyer of mugs, planters, tableware and decorative ceramics, it is one of the first places to look.</p>",
short="\"Khurja Pottery\" is a registered GI (application 178, filed in 2009 by the Khurja Pottery Manufacturers Association; certificate 219 dated 23 March 2015). A district profile from the MSME ministry puts the cluster at about 300 units, 25,000 workers and ₹450 crore turnover, with exports of about ₹30 crore. Ask every supplier for lead and cadmium test reports on food-contact ware.",
body='''
    <h2>What Khurja makes</h2>
    ''' + table([
        ('Tableware', 'Stoneware and bone china cups, mugs, plates, bowls, serving dishes', 'Check microwave and dishwasher claims; lead and cadmium tests for food contact'),
        ('Decorative pottery', 'Vases, planters, lamp bases, hand-painted and relief-glazed pieces', 'Colour match to approved sample; glaze defects'),
        ('Garden and planters', 'Glazed pots in sets, with or without drainage holes', 'Frost resistance if sold in cold climates; weight per carton'),
        ('Technical ceramics', 'HT and LT electrical insulators, chemical porcelain', 'Sold to industry against standards, not as craft'),
        ('Sanitary ware', 'Smaller units make basins and fittings', 'Usually domestic market; check export experience'),
    ], ('Product group', 'Typical items', 'What to watch')) + '''
    <p>The MSME ministry's district industrial profile for Bulandshahr lists stoneware and bone china crockery, insulators, sanitary ware, decorative ware and chemical porcelain as the cluster's products. Much export work is hand-painted or glazed stoneware in mid-size runs, which suits boutique retailers and homeware brands that want their own colours.</p>

    <h2>The GI tag and the size of the cluster</h2>
    <p>"Khurja Pottery" was filed as GI application no. 178 on 6 July 2009 by the Khurja Pottery Manufacturers Association, in class 21, and registered with certificate no. 219 dated 23 March 2015, according to the GI Registry. The GI is a mark of origin, not a quality certificate: it tells you the ware was made in the Khurja area in its traditional style, not that a given factory passes your tests.</p>
    <p>On size, the Bulandshahr district industrial profile of the MSME Development Institute gives about 300 units in the cluster, about 25,000 people employed, a turnover of about ₹450 crore and exports of about ₹30 crore. The same document lists a smaller number of registered units, and it does not date the cluster figures, so read them as an order of magnitude. The point for a buyer is clear: most output is sold in India, and only part of the cluster has regular export experience. Ask each supplier for recent shipping bills or export invoices.</p>

    <h2>How Khurja ware is made, and why it matters to you</h2>
    <p>Units buy quartz, feldspar and clays from other states, form pieces on wheels, by jiggering or in moulds, and glaze and fire them in kilns. Many units have moved from coal to gas-fired kilns; gas supply has long been one of the cluster's main issues, according to the district profile. The method affects what you get:</p>
    <ul>
      <li><strong>Firing temperature and body.</strong> Stoneware, earthenware and bone china behave differently in dishwashers, ovens and frost. Agree the body in writing; it also decides the HS code.</li>
      <li><strong>Hand painting.</strong> Each piece varies slightly. Agree an acceptable range with photos, not just "same as sample".</li>
      <li><strong>Kiln batches.</strong> Glaze colour can shift between firings. Ask for pieces from at least two firings before bulk, and check colour at inspection.</li>
    </ul>
    <p>CSIR's Central Glass and Ceramic Research Institute runs a Khurja centre, which is useful for testing and technical advice for local makers.</p>

    <h2>Duty: the EU lines for Khurja ceramics</h2>
    <p>Ceramic tableware is in HS chapter 69. The exact line depends on the body, which is why the body must be right on the invoice. Normal EU duty today, and the staging under the EU–India agreement signed on 16 December 2026 (not yet in force), per the EU tariff schedule as read in our handicrafts guide:</p>
    ''' + table([
        ('Porcelain tableware and kitchenware', '6911 10 00', '12%', 'A (0% when the deal applies)'),
        ('Stoneware tableware and household articles', '6912 00 23, 00 83', '5.5%', 'B5'),
        ('Earthenware or fine pottery tableware', '6912 00 25, 00 85', '9%', 'B7'),
        ('Common pottery (terracotta)', '6912 00 21, 00 81', '5%', 'B5'),
    ], ('Product', 'EU CN code', 'EU duty now', 'EU–India staging')) + '''
    <p>B5 and B7 mean the duty falls to zero in equal steps over five or seven years once the agreement is applied. For other markets, check your code with the <a href="/import-duty-checker/">import duty checker</a> and <a href="/hs-code-finder-india/">HS code finder</a>.</p>

    <h2>Tests and rules for food-contact ceramics</h2>
    <ul>
      <li><strong>Lead and cadmium release.</strong> The EU sets limits in ''' + X("https://eur-lex.europa.eu/eli/dir/1984/500/oj", "Directive 84/500/EEC") + ''' on ceramic articles that touch food; the US FDA sets lead action levels for ceramicware in its ''' + X("https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cpg-sec-545450-pottery-ceramics-including-glazed-ceramics-import-and-domestic-lead-contamination", "compliance policy guide on pottery") + '''. Bright glazes and hand-painted rims are the usual risk. Test a sample from the bulk glaze at an accredited lab before shipment.</li>
      <li><strong>Decorative only?</strong> If a piece is not safe for food, many markets expect a clear permanent mark such as "not for food use". Decide this at the design stage.</li>
      <li><strong>Function claims.</strong> Only say "microwave safe" or "dishwasher safe" if you have a test result for that body and glaze.</li>
      <li><strong>Wooden packing.</strong> Crates and pallets must be heat-treated and stamped under ISPM 15.</li>
    </ul>

    <h2>What to check when buying in Khurja</h2>
    <ul>
      <li><strong>Defects at inspection:</strong> chips, cracks, crazing, pinholes, glaze runs, warped bases, rocking plates, colour variation outside the agreed range. Our <a href="/product-qc-checklists/">product QC checklists</a> and <a href="/aql-calculator/">AQL calculator</a> help set limits.</li>
      <li><strong>Packing:</strong> ceramics break in transit more than most goods. Ask for inner boxes or dividers, a carton drop test, and photos of a packed carton before bulk packing starts.</li>
      <li><strong>Who makes it:</strong> some traders in Khurja buy from several small units. Ask where each item is fired, and visit that unit; use our <a href="/supplier-audit-checklist/">supplier audit checklist</a>.</li>
      <li><strong>MOQ:</strong> standard shapes in a new glaze colour are usually easier than new shapes, which need moulds. Many units quote a minimum per design and colour; agree it before sampling. See our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a>.</li>
    </ul>
    <p>Khurja is close to Delhi, so a visit can be combined with the Delhi region's export fairs. Sea freight usually moves by road or rail to the west-coast ports. If you also buy glassware, Firozabad is a few hours away; see our <a href="/sourcing-from-firozabad/">Firozabad guide</a>.</p>
    ''' + AGENT + CLUSTERS + faq(
("What is Khurja famous for?", "Glazed and hand-painted pottery: stoneware and bone china tableware, vases, planters and decor. \"Khurja Pottery\" is a registered GI, and ceramics are Bulandshahr district's One District One Product."),
("Is Khurja pottery safe for food?", "It can be, but only a lab test proves it. Ask for lead and cadmium release tests on the bulk glaze against your market's limits, such as EU Directive 84/500/EEC or the US FDA guidance for ceramicware."),
("What is the EU import duty on stoneware mugs from India?", "Stoneware tableware (CN 6912 00 23 or 00 83) pays 5.5% today. Under the EU–India agreement signed on 16 December 2026, it is in category B5, falling to zero over five years once the agreement is applied."),
("How do I avoid breakage when shipping ceramics from India?", "Agree the packing before bulk: inner boxes or dividers, strong export cartons, a drop test, and photos of a packed carton. Check packing at the pre-shipment inspection and at container loading.")) + sources(
("GI Registry: Khurja Pottery, application 178", "https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/178"),
("MSME-DI: District industrial profile of Bulandshahr", "https://dcmsme.gov.in/dips/14%20DIPS%20Bulandshahar1.pdf"),
("YourStory: Inside Bulandshahar's pottery cluster (Feb 2026)", "https://yourstory.com/2026/02/khurja-pottery-odop-ceramic-industry-artisan-legacy"),
("EUR-Lex: Directive 84/500/EEC on ceramic articles in contact with food", "https://eur-lex.europa.eu/eli/dir/1984/500/oj"),
("US FDA: CPG Sec. 545.450, pottery and lead", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cpg-sec-545450-pottery-ceramics-including-glazed-ceramics-import-and-domestic-lead-contamination"),
FTA_HC),
))

# ============================================================== FIROZABAD
PAGES.append(dict(
slug="sourcing-from-firozabad", view="lp-firozabad",
seo_title="Sourcing from Firozabad: Glassware, Bangles & Decor",
desc="Buyer's guide to Firozabad, India's glass city: GI-tagged glass, bangles, lamps and decor, industry size, gas supply risk, EU duty lines and checks.",
crumb="Sourcing from Firozabad", eyebrow="Indian clusters · Uttar Pradesh",
h1="Sourcing from Firozabad: a buyer's guide to India's glass city",
sub="What Firozabad's furnaces make, what the GI covers, the supply risks to plan for, and the checks that matter for glassware, bangles and glass decor.",
wa_text="I want to source glassware or glass decor from Firozabad.",
rel=[('/handicrafts/', 'Handicrafts from India'), ('/sourcing-from-khurja/', 'Sourcing from Khurja'), ('/sourcing-from-agra/', 'Sourcing from Agra'), ('/blog/eu-india-fta-handicrafts/', 'EU–India FTA: handicrafts'), ('/product-qc-checklists/', 'Product QC checklists'), HUB],
intro="<p>Firozabad, about 45 km east of Agra in Uttar Pradesh, has made glass for around two centuries and is known across India as the glass city. It began with bangles and now also makes decorative glassware, lamps and chandeliers, tableware, bottles and blown-glass ornaments. Glass is the district's product under Uttar Pradesh's One District One Product scheme, and \"Firozabad Glass\" is a registered GI.</p>",
short="\"Firozabad Glass\" is a registered GI (application 156, filed in 2009 by the Export Commissioner of Uttar Pradesh; certificate 202 dated 31 March 2014, valid to 8 February 2029). Press estimates put the whole industry's turnover at about ₹10,000 crore; it runs on natural gas, so gas supply is the main risk to plan around.",
body='''
    <h2>What Firozabad makes</h2>
    ''' + table([
        ('Bangles and glass jewellery', 'Plain, coloured and decorated glass bangles; glass beads', 'Colour lots, breakage, decoration durability'),
        ('Decorative glassware', 'Vases, bowls, candle holders, tealight holders, mouth-blown pieces', 'Bubbles and seeds, wall thickness, colour match'),
        ('Lighting', 'Glass lamp shades, chandeliers, hanging lights', 'Electrical parts must meet your market\'s safety rules'),
        ('Tableware', 'Drinking glasses, jugs, serving bowls', 'Food-contact tests for decorated rims; thermal shock'),
        ('Seasonal decor', 'Blown-glass Christmas baubles and ornaments', 'Book early; long lead time before the season'),
        ('Containers', 'Bottles and jars', 'Mostly machine-made; check closure fit and tolerances'),
    ], ('Product group', 'Typical items', 'What to watch')) + '''
    <p>The Uttar Pradesh ODOP portal describes the range as decorative glassware, bangles and utility glass items, with mouth-blown work still done by hand. Larger units run continuous furnaces; many small units buy glass from them and finish, decorate or assemble pieces.</p>

    <h2>The GI tag and the size of the industry</h2>
    <p>"Firozabad Glass" was filed as GI application no. 156 on 9 February 2009 by the Export Commissioner, Uttar Pradesh Government Export Promotion Bureau, in classes 9, 11 and 21, and later merged with application 155. Its certificate (no. 202) is dated 31 March 2014 and the registration is valid to 8 February 2029, according to the GI Registry.</p>
    <p>There is no single official count of units. A 2024 ThePrint report estimated the whole glass industry's turnover at about ₹10,000 crore, with bangles about ₹1,000 crore of that, and cited a 2019 MSME ministry report saying the city makes about 70% of India's unorganised-sector glass and exports nearly 35% of its products. In 2022 the Uttar Pradesh government put the district's glass exports at about ₹1,000 crore and set a target of ₹5,000 crore. The figures come from different sources and years and do not match, so use them as a rough guide only.</p>

    <h2>Gas, the Taj Trapezium Zone and supply risk</h2>
    <p>Firozabad lies inside the Taj Trapezium Zone, a protected area of about 10,400 sq km around the Taj Mahal. Court-ordered pollution controls moved its furnaces from coal to natural gas, so gas price and supply now drive costs and output. In 2026, press reports said output fell sharply when gas supply was disrupted during the West Asia crisis. For a buyer this means:</p>
    <ul>
      <li>Build time into delivery dates and ask how the supplier handled the 2026 gas shortage.</li>
      <li>Ask for price validity in writing; energy costs can move quotes.</li>
      <li>For seasonal goods such as Christmas decor, place orders early in the year.</li>
    </ul>

    <h2>Duty: the EU lines for Firozabad glass</h2>
    <p>Normal EU duty today and the staging under the EU–India agreement signed on 16 December 2026 (not yet in force), per the EU tariff schedule as read in our handicrafts guide:</p>
    ''' + table([
        ('Drinking glasses and stemware', '7013 22–37', '11%', 'B7'),
        ('Other table or kitchen glassware, hand-gathered', '7013 49 91', '11%', 'B7'),
        ('Other table or kitchen glassware, machine-gathered', '7013 49 99', '11%', 'A (0% when the deal applies)'),
        ('Other glassware (decorative, not lead crystal)', '7013 99 00', '11%', 'A'),
        ('Glass beads, not cut and polished', '7018 10 19', '7%', 'B7'),
    ], ('Product', 'EU CN code', 'EU duty now', 'EU–India staging')) + '''
    <p>Hand-gathered and machine-made pieces sit on different lines, so the invoice must say how the piece was made. Bangles, lamps and Christmas ornaments have their own codes; check them with the <a href="/hs-code-finder-india/">HS code finder</a> and <a href="/import-duty-checker/">import duty checker</a>.</p>

    <h2>What to check when buying in Firozabad</h2>
    <ul>
      <li><strong>Glass defects:</strong> bubbles and seeds, cords and stones, uneven walls, rough rims, colour variation between batches. Set limits in writing and inspect with the <a href="/aql-calculator/">AQL calculator</a>.</li>
      <li><strong>Annealing and thermal shock:</strong> poorly annealed glass cracks later. For tableware and candle holders, ask for a thermal shock test.</li>
      <li><strong>Decoration:</strong> painted, lustred or gold-rimmed pieces need a lead and cadmium test where they touch food or lips, and a rub or dishwasher test if you claim durability.</li>
      <li><strong>Lighting:</strong> wiring, lamp holders and plugs must meet your market's rules (for example CE marking in the EU, UKCA in Great Britain). Many buyers source the glass in Firozabad and fit certified electrical parts at home.</li>
      <li><strong>Packing:</strong> agree inner packing, dividers and carton strength, and check a drop test before bulk packing. Wooden crates must meet ISPM 15.</li>
      <li><strong>Testing locally:</strong> the MSME Technology Development Centre in Firozabad (formerly the Centre for the Development of Glass Industry) has an NABL-accredited chemical lab, according to the ODOP portal.</li>
    </ul>
    <p>Firozabad is close to Agra, so buyers of leather footwear, marble inlay or stone craft can combine visits; see our <a href="/sourcing-from-agra/">Agra guide</a>. For ceramics, see <a href="/sourcing-from-khurja/">Khurja</a>.</p>
    ''' + AGENT + CLUSTERS + faq(
("What is Firozabad famous for?", "Glass: bangles first, and today also decorative glassware, lamps and chandeliers, tableware, bottles and blown-glass ornaments. \"Firozabad Glass\" is a registered GI and glass is the district's One District One Product."),
("Why do Firozabad glass prices and lead times change?", "The furnaces run on natural gas, because the city lies in the Taj Trapezium Zone where coal firing was phased out. Gas price and supply therefore move costs and output, as the 2026 supply disruption showed."),
("What is the EU duty on decorative glassware from India?", "Most lines under heading 7013 pay 11% today. Under the EU–India agreement signed on 16 December 2026, machine-gathered kitchen glassware (7013 49 99) and other decorative glassware (7013 99 00) go to zero when the deal applies; hand-gathered glassware and drinking glasses are in category B7."),
("Can I buy glass lamps from Firozabad for the EU or UK?", "Yes, but the electrical parts must meet your market's safety rules and marking (CE or UKCA). Many buyers buy the glass shades in Firozabad and fit certified wiring in their own country.")) + sources(
("GI Registry: Firozabad Glass, application 156", "https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/156"),
("UP ODOP portal: Firozabad glass", "https://odopup.in/en/article/firozabad"),
("ThePrint: What ails Firozabad's 200-year-old glass bangle industry (May 2024)", "https://theprint.in/elections/declining-demand-rising-production-costs-what-ails-firozabads-200-yr-old-glass-bangle-industry/2071158"),
("ThePrint / PTI: UP plans to raise Firozabad glass exports to ₹5,000 crore (Nov 2022)", "https://theprint.in/india/up-govt-plans-to-quintuple-firozabads-glass-exports-to-rs-5000-crore-says-cm-adityanath/1235982"),
("Outlook Business: energy crunch and Firozabad glass output (2026)", "https://www.outlookbusiness.com/economy-and-policy/west-asia-crisis-energy-crunch-slams-firozabad-glass-industry-output-drops-40"),
FTA_HC),
))

# ============================================================== RAJASTHAN (state)
PAGES.append(dict(
slug="sourcing-from-rajasthan", view="lp-rajasthan",
seo_title="Sourcing from Rajasthan: Products, GI Tags & Clusters",
desc="Buyer's guide to sourcing from Rajasthan: what the state exports, its GI-tagged crafts, spice and guar belts, clusters, export data, ports and checks.",
crumb="Sourcing from Rajasthan", eyebrow="Indian states · Rajasthan",
h1="Sourcing from Rajasthan: a buyer's guide to the state",
sub="What Rajasthan makes and grows for export, where each product comes from, which crafts carry a GI tag, and how goods reach a port from a state with no coastline.",
wa_text="I want to source products from Rajasthan.",
rel=[('/sourcing-from-jaipur/', 'Sourcing from Jaipur'), ('/sourcing-from-jodhpur/', 'Sourcing from Jodhpur'), ('/handicrafts/', 'Handicrafts'), ('/spices/', 'Spices'), ('/blog/guar-gum-suppliers-india/', 'Guar gum suppliers'), HUB],
intro="<p>Rajasthan is India's largest state by area, in the north-west, bordering Gujarat, Madhya Pradesh, Uttar Pradesh, Haryana and Punjab. For overseas buyers it matters in three ways: crafts and home decor (Jaipur, Jodhpur and many smaller towns), dry-land crops (guar, seed spices, psyllium, henna) and stone, gems and jewellery. This page maps what comes from where and links to our detailed guides.</p>",
short="Rajasthan's merchandise exports were about US$11.18 billion in 2025-26, led by engineering goods, gems and jewellery and minerals, with the USA and UAE as top markets (IANS, Dec 2026). For buyers it is the home of Jaipur and Jodhpur crafts, most of India's guar, much of its coriander and fenugreek, and GI products such as Sanganeri and Bagru prints, Blue Pottery of Jaipur and Sojat mehndi.",
body='''
    <h2>What Rajasthan makes and grows for export</h2>
    ''' + table([
        ('Block-printed textiles, bedding, table linen', 'Jaipur, Sanganer, Bagru, Barmer', '<a href="/sourcing-from-jaipur/">Jaipur guide</a>'),
        ('Handicraft furniture in wood and iron', 'Jodhpur', '<a href="/sourcing-from-jodhpur/">Jodhpur guide</a>'),
        ('Rugs and dhurries', 'Jaipur region, Bikaner and other towns', '<a href="/blog/rug-dhurrie-manufacturers-india/">Rug and dhurrie guide</a>'),
        ('Gems, jewellery, silver', 'Jaipur', '<a href="/sourcing-from-jaipur/">Jaipur guide</a>'),
        ('Marble, sandstone, Kota stone', 'Makrana, Kishangarh, Kota and other quarry belts', 'Natural stone guide coming'),
        ('Guar seed, splits and gum', 'Western Rajasthan; processing around Jodhpur', '<a href="/blog/guar-gum-suppliers-india/">Guar gum guide</a>'),
        ('Coriander, fenugreek, cumin', 'Kota–Baran–Jhalawar (coriander), Nagaur (fenugreek), western districts (cumin)', '<a href="/blog/coriander-seed-suppliers-india/">Coriander</a> · <a href="/blog/fenugreek-seed-suppliers-india/">Fenugreek</a> · <a href="/blog/cumin-seed-suppliers-india/">Cumin</a>'),
        ('Psyllium (isabgol)', 'Western Rajasthan, processed mostly in Gujarat', '<a href="/blog/psyllium-husk-suppliers-india/">Psyllium guide</a>'),
        ('Henna', 'Sojat (Pali district)', '<a href="/blog/henna-powder-suppliers-india/">Henna guide</a>'),
        ('Chickpeas, mustard and other rabi crops', 'Across the state', '<a href="/blog/chickpea-suppliers-india/">Chickpea guide</a>'),
    ], ('Product', 'Where in Rajasthan', 'Our detailed guide')) + '''

    <h2>Rajasthan's exports in numbers</h2>
    <p>An IANS year-end report in December 2026 put Rajasthan's merchandise exports at US$11.18 billion in 2025-26, up from US$9.65 billion in 2021-22, or about 2.53% of India's total. The largest groups were engineering products (about US$3.55 billion), gems and jewellery (about US$1.93 billion), agricultural and allied products (about US$0.98 billion) and mica, coal and other minerals (about US$0.75 billion). The top markets were the USA (about US$1.74 billion), the UAE (about US$1.40 billion), China, the UK and Germany. In rupees, central government figures reported the same month put 2025-26 exports at ₹98,696 crore, a five-year high.</p>
    <p>Craft products such as textiles, rugs, furniture and decor are spread across several of these groups, and most of the exporters are small and medium firms. That is good for buyers who want their own designs in modest runs, and it is why checking each supplier matters.</p>

    <h2>GI-tagged products from Rajasthan</h2>
    <p>A Geographical Indication tells you where and how a product is traditionally made. It is not a quality certificate. Rajasthan products on the GI register include:</p>
    ''' + table([
        ('Sanganeri Hand Block Printing', 'Textiles', 'Fine floral prints on white or light grounds'),
        ('Bagru Hand Block Print', 'Textiles', 'Natural-dye and mud-resist prints'),
        ('Kota Doria', 'Textiles', 'Light chequered cotton and silk weave'),
        ('Blue Pottery of Jaipur', 'Handicraft', 'Quartz-based blue and white pottery'),
        ('Molela Clay Work and Pokaran Pottery', 'Handicraft', 'Terracotta plaques and clay ware'),
        ('Thewa Art Work', 'Handicraft', 'Gold work fused on glass'),
        ('Kathputlis of Rajasthan', 'Handicraft', 'String puppets'),
        ('Makrana Marble', 'Natural stone', 'White marble from Makrana'),
        ('Sojat Mehandi', 'Agricultural', 'Henna from the Sojat area'),
        ('Bikaneri Bhujia', 'Food', 'Gram-flour snack from Bikaner'),
    ], ('GI product', 'Type', 'What it is')) + '''
    <p>Check any claimed GI on the ''' + X("https://search.ipindia.gov.in/GIRPublicSearch/", "GI Registry") + '''. A supplier using a GI name should be able to say where the work is done; for block prints, ask whether the piece is hand-block printed or screen printed, because the price and the GI claim depend on it.</p>

    <h2>Seasons that affect orders</h2>
    <ul>
      <li><strong>Seed spices, psyllium and chickpeas</strong> are winter (rabi) crops, sown around October–November and harvested from about February to April. New-crop prices and quality show from March; see the <a href="/india-crop-calendar/">crop calendar</a>.</li>
      <li><strong>Guar</strong> is a monsoon crop harvested around October–November; a weak monsoon moves guar prices sharply.</li>
      <li><strong>Crafts:</strong> summer heat (May–June) and festival weeks slow production; natural-dye block printing also depends on dry weather. Plan with the <a href="/india-holiday-calendar/">India holiday calendar</a>.</li>
    </ul>

    <h2>How goods leave a state with no coastline</h2>
    <p>Rajasthan has no sea port. Containers usually go by road or rail to the Gujarat ports of Mundra and Kandla (Deendayal) or to Nhava Sheva near Mumbai. Inland container depots at Jaipur and Jodhpur let exporters clear customs and stuff containers locally, and the Western Dedicated Freight Corridor runs through the state towards the Gujarat and Mumbai ports. Air cargo for samples and urgent goods usually leaves from Jaipur or Delhi. Agree the Incoterm clearly: an FOB price should name the port, not the factory town. Our <a href="/incoterms-cost-comparison/">Incoterms comparison</a> shows the difference.</p>

    <h2>Checks that matter in Rajasthan</h2>
    <ul>
      <li><strong>Natural dyes and "hand-block" claims:</strong> ask for process photos or video, and a colour-fastness test for bedding and clothing.</li>
      <li><strong>Wood and iron furniture:</strong> timber moisture, species on the invoice, EUDR data for the EU and Lacey Act declarations for the US; see the <a href="/sourcing-from-jodhpur/">Jodhpur guide</a>.</li>
      <li><strong>Gemstones and jewellery:</strong> written disclosure of treatments, a lab report for high-value stones, and hallmarking for gold where your market expects it.</li>
      <li><strong>Seed spices and guar:</strong> lab tests for pesticide residues, aflatoxin and, for the EU, ethylene oxide; specify purity and moisture in the contract.</li>
      <li><strong>Every supplier:</strong> legal name on the ''' + X("https://services.gst.gov.in/services/searchtp", "GST portal") + ''', Import Export Code on the ''' + X("https://www.dgft.gov.in/", "DGFT site") + ''' and a bank account in the same name. Our <a href="/supplier-verification-checklist/">supplier checklist</a> lists the rest.</li>
    </ul>
    ''' + AGENT + CLUSTERS + faq(
("What are the main export products of Rajasthan?", "By value: engineering goods, gems and jewellery, agricultural products and minerals. For buyers of consumer goods, the state is best known for block-printed textiles, handicraft furniture, rugs and dhurries, jewellery, natural stone, guar gum, seed spices, psyllium and henna."),
("How much does Rajasthan export?", "About US$11.18 billion in 2025-26, or about 2.53% of India's merchandise exports, according to an IANS report in December 2026. The USA and UAE were the top markets."),
("Which port is used for goods from Rajasthan?", "Rajasthan has no sea port. Goods usually go by road or rail to Mundra or Kandla in Gujarat, or to Nhava Sheva near Mumbai. Exporters can clear customs at inland container depots in Jaipur and Jodhpur."),
("Which Rajasthan products have a GI tag?", "They include Sanganeri and Bagru hand block prints, Kota Doria, Blue Pottery of Jaipur, Molela clay work, Pokaran pottery, Thewa art, Kathputlis, Makrana marble, Sojat mehandi and Bikaneri bhujia. Check any claim on the GI Registry.")) + sources(
("The Hans India / IANS: Brand Rajasthan goes global in 2026, exports rise to $11.18 billion (28 Dec 2026)", "https://www.thehansindia.com/news/national/ians-year-ender-brand-rajasthan-goes-global-in-2026-exports-rise-to-1118-billion-us-tops-market-1156788"),
("Business News Week: Rajasthan exports reach ₹98,696 crore in 2025-26 (11 Dec 2026)", "https://businessnewsweek.in/business/rajasthan-exports-reach-rs-98696-crore-in-2025-26-centre-pushes-fta-benefits-and-industrial-growth/"),
("GI Registry: public search", "https://search.ipindia.gov.in/GIRPublicSearch/"),
("Invest India: Rajasthan state profile", "https://www.investindia.gov.in/state/rajasthan"),
("GST portal: search taxpayer", "https://services.gst.gov.in/services/searchtp")),
))

# ==============================================================  BLOG POSTS
POSTS = []
POSTS.append(dict(
slug="chickpea-suppliers-india", view="blog-chickpeas", tag="PULSES",
title="Chickpea Suppliers in India: Kabuli, Desi, Sizes and Specs",
seo_title="Chickpea Suppliers in India: Kabuli & Desi Buyer's Guide",
desc="Buying chickpeas from India: kabuli vs desi chana, sizes by mm and count, producing states, HS codes, season, quality tests and export documents.",
card="Kabuli and desi chana, sizes by mm and count per ounce, where they grow, HS codes, tests and documents.",
crumb="Chickpea suppliers in India", eyebrow="Pulses · Buyer guide", mins=7,
sub="India grows more chickpeas than any other country. How kabuli and desi differ, how sizes are quoted, when to buy, and what to check before you pay.",
cta_t="Need chickpeas from India?", cta_p="Tell us type, size, quantity and destination port. We reply within one business day.",
cat_href="/agricultural-products/", cat_label="Agricultural products", wa_text="I want to buy chickpeas (kabuli or desi chana) from India.",
short="India grew about 12.5 million tonnes of gram (chickpeas) in 2025-26 (third advance estimate), mainly in Madhya Pradesh, Maharashtra and Rajasthan, as a winter crop harvested from about February to April. Specify kabuli or desi, size (mm or count per ounce), moisture, foreign matter and damaged grains, and ask for a residue test and a phytosanitary certificate.",
body='''
    <p>Chickpeas, called chana in India, are the country's biggest pulse crop. India is the world's largest producer of pulses and also eats most of what it grows, so export supply and prices follow the Indian harvest and government policy. Buyers who know the types, sizes and season get better quotes and fewer surprises.</p>

    <h2>Kabuli and desi: the two types</h2>
    ''' + table([
        ('Kabuli chana', 'Large, cream-coloured, thin skin', 'Salads, canning, hummus, retail packs', 'Sold by size; bigger sizes cost more'),
        ('Desi chana (Bengal gram)', 'Small, dark brown, thick skin', 'Split into chana dal, ground into besan (gram flour), snacks', 'Most of India\'s crop is desi'),
        ('Chana dal', 'Split and dehusked desi', 'South Asian retail and food service', 'Check splits, polish and broken pieces'),
        ('Besan (gram flour)', 'Milled desi', 'Food makers, retail', 'Different HS code; microbiology tests matter'),
        ('Roasted chana', 'Roasted desi, with or without skin', 'Snacks', 'Processed food rules apply'),
    ], ('Type', 'What it looks like', 'Main uses', 'Notes')) + '''

    <h2>How kabuli sizes are quoted</h2>
    <p>Kabuli chickpeas are graded by size, in two ways. Indian exporters often quote by diameter in millimetres (for example 8, 9, 10, 11 or 12 mm and above). Many importers quote by count per ounce, such as 40/42, 42/44, 44/46 or 58/60, where a smaller count means bigger seeds. Use one system in your contract, state the tolerance for undersized seeds, and ask for a photo of the seeds on a mm scale with the sample.</p>
    <p>Desi chana is usually traded by quality rather than size: machine-cleaned or sortex-cleaned, with limits for foreign matter, damaged and weevilled grains and other pulses.</p>

    <h2>Where Indian chickpeas grow and when</h2>
    <p>Chickpea is a rabi (winter) crop, sown around October–November and harvested from about February to April. APEDA lists Madhya Pradesh, Maharashtra, Rajasthan, Uttar Pradesh, Gujarat, Andhra Pradesh and Karnataka among the main pulse-growing states, and Madhya Pradesh is the largest chickpea producer. Indore in Madhya Pradesh is a well-known trading centre for kabuli.</p>
    <p>Production moves a lot from year to year. Ministry of Agriculture estimates give gram output of 135.44 lakh tonnes in 2021-22, 110.39 lakh tonnes in 2023-24 and 125.14 lakh tonnes in 2025-26 (third advance estimate). In short-crop years India imports chickpeas and the government changes duties and stock rules, which can move export prices within weeks. New-crop quality and prices are clearest from March; see our <a href="/india-crop-calendar/">crop calendar</a>. For the state picture, read <a href="/sourcing-from-rajasthan/">sourcing from Rajasthan</a>.</p>

    <h2>Specifications to put in the contract</h2>
    ''' + table([
        ('Type and size', 'Kabuli, 12 mm and above (or 42/44 count); or desi, sortex-cleaned'),
        ('Moisture', 'A stated maximum, tested on arrival samples'),
        ('Foreign matter', 'A stated maximum, including stones and husk'),
        ('Damaged and weevilled grains', 'A stated maximum; insect damage is the commonest complaint'),
        ('Other pulses and discoloured grains', 'A stated maximum'),
        ('Undersize (kabuli)', 'Percentage allowed below the agreed size'),
        ('Crop year', 'New crop or old crop, in writing'),
        ('Residues', 'Pesticide residues within your market\'s limits (for example EU MRLs), tested by an accredited lab'),
        ('Packing', 'New PP or jute bags of 25 or 50 kg, or retail packs; marks and lot numbers'),
    ], ('Item', 'What to agree')) + '''
    <p>Agree the numbers with your supplier using your own market's standard or your customer's spec, and keep a sealed sample. Our <a href="/product-qc-checklists/">product QC checklists</a> include a pulses list.</p>

    <h2>HS codes and duty</h2>
    <p>Dried chickpeas fall under HS 0713 20. India's export codes split kabuli chana (0713 20 10) from Bengal gram (0713 20 20). Chickpea flour is in heading 1106, and roasted or seasoned chickpeas move into chapter 19 or 20 depending on processing. In the EU, dried chickpeas under CN 0713 20 00 pay no normal customs duty; import VAT still applies. For other markets use the <a href="/import-duty-checker/">import duty checker</a> and confirm the code with the <a href="/hs-code-finder-india/">HS code finder</a>. Indian export rules for pulses have changed several times, so ask your exporter to confirm the current DGFT export policy for the exact code before you sign.</p>

    <h2>Documents for a chickpea shipment</h2>
    <ul>
      <li>Commercial invoice, packing list and bill of lading</li>
      <li>Phytosanitary certificate issued by India's plant quarantine authority</li>
      <li>Fumigation certificate, if your country requires it or the contract says so</li>
      <li>Certificate of origin (needed to claim any trade-agreement preference)</li>
      <li>Lab report for residues and quality, from an accredited lab</li>
      <li>For the USA: the Indian facility's FDA food facility registration and prior notice for each shipment</li>
    </ul>
    <p>Our <a href="/import-documents-checklist/">import documents checklist</a> builds the list for your country.</p>

    <h2>Checking a chickpea supplier</h2>
    <ul>
      <li>Is it a processor with cleaning and sortex machines, or a trader? Both can be fine, but you should know which.</li>
      <li>Check the legal name on the GST portal and the Import Export Code on the DGFT site, and that the bank account is in the same name.</li>
      <li>Ask for the APEDA registration (RCMC) that agricultural exporters hold.</li>
      <li>Have a pre-shipment inspection draw samples from the actual bags, not from a sample bag kept aside.</li>
    </ul>
    ''' + AGENT + faq(
("What is the difference between kabuli and desi chickpeas?", "Kabuli chana is large and cream-coloured, sold by size for salads, canning and hummus. Desi chana (Bengal gram) is small and dark brown; it is mostly split into chana dal or milled into besan. Most of India's crop is desi."),
("When is the chickpea harvest in India?", "Chickpea is a winter (rabi) crop, sown around October–November and harvested from about February to April. New-crop quality and prices are clearest from March."),
("What is the HS code for chickpeas from India?", "Dried chickpeas fall under HS 0713 20. India's export codes are 0713 20 10 for kabuli chana and 0713 20 20 for Bengal gram (desi). Chickpea flour is in heading 1106."),
("Which Indian states grow the most chickpeas?", "Madhya Pradesh is the largest producer, followed by states such as Maharashtra and Rajasthan. Uttar Pradesh, Gujarat, Karnataka and Andhra Pradesh also grow large crops.")) + sources(
("APEDA: Pulses product profile", "https://apeda.gov.in/Pulses"),
("Ministry of Agriculture (DES): Time series, third advance estimates 2025-26", "https://desagri.gov.in/wp-content/uploads/2026/06/Time-Series-3rd-AE-2025-26-English.pdf"),
("EU Access2Markets: tariff lookup", "https://trade.ec.europa.eu/access-to-markets/en/home"),
("DGFT: export policy and notifications", "https://www.dgft.gov.in/CP/?opt=itchs-import-export"),
("US FDA: registration of food facilities", "https://www.fda.gov/food/guidance-regulation-food-and-dietary-supplements/registration-food-facilities-and-other-submissions")),
))

POSTS.append(dict(
slug="dry-ginger-suppliers-india", view="blog-dry-ginger", tag="SPICES",
title="Dry Ginger Suppliers in India: Cochin, Calicut and Grades",
seo_title="Dry Ginger Suppliers in India: Cochin, Calicut & Grades",
desc="Buying dry ginger from India: Cochin vs Calicut, bleached vs unbleached, the six BIS grades, powder specs, export data, HS codes and lab tests.",
card="Cochin and Calicut ginger, bleached vs unbleached, the six BIS grades, powder specs and tests.",
crumb="Dry ginger suppliers in India", eyebrow="Spices · Buyer guide", mins=7,
sub="How Indian dry ginger is made and graded, which grade to ask for, and the specification and tests that keep a shipment out of trouble.",
cta_t="Need dry ginger from India?", cta_p="Tell us grade, form (whole, slices or powder), quantity and destination. We reply within one business day.",
cat_href="/spices/", cat_label="Spices from India", wa_text="I want to buy dry ginger or ginger powder from India.",
short="Indian dry ginger is sold as Cochin or Calicut type, bleached or unbleached, garbled or ungarbled; BIS standard IS 1908 defines six grade designations and sets limits such as 12% moisture and 1.5% volatile oil minimum for ground ginger. India exported 146,257 tonnes of ginger worth US$143 million in 2025-26 (Spices Board, all forms).",
body='''
    <p>Dry ginger (sonth, saunth) is fresh ginger rhizome that has been peeled, or partly peeled, and dried until it keeps for months. It is sold whole, as slices or pieces, and as powder to spice grinders, tea and food makers and herbal product companies. India has traded dry ginger for centuries; "Cochin ginger" and "Calicut ginger" are still the names on international price lists.</p>

    <h2>How dry ginger is made</h2>
    <p>Mature rhizomes are harvested after the leaves die back, washed, and the skin is scraped off by hand or machine. They are then dried, traditionally in the sun for about a week, or in mechanical dryers, which give more hygienic and even product. Unbleached ginger is simply peeled and dried. Bleached ginger is soaked in a lime solution before drying, which gives a whiter look; Indian Standard IS 1908 requires pure lime for this and limits calcium in the product.</p>
    <p>The method matters for your market: many European and North American buyers prefer unbleached, machine-dried ginger with low microbial counts, while bleached ginger still sells in some Middle Eastern and South Asian markets.</p>

    <h2>Grades: what IS 1908 says</h2>
    <p>The Bureau of Indian Standards' IS 1908 (ginger, whole and ground) defines six grade designations for whole dry ginger:</p>
    ''' + table([
        ('NGK', 'Garbled, non-bleached Calicut ginger'),
        ('NUGK', 'Ungarbled, non-bleached Calicut ginger'),
        ('NGC', 'Garbled, non-bleached Cochin ginger'),
        ('NUGC', 'Ungarbled, non-bleached Cochin ginger'),
        ('BGC', 'Garbled, bleached Cochin ginger'),
        ('BUGC', 'Ungarbled, bleached Cochin ginger'),
    ], ('Grade designation', 'Meaning')) + '''
    <p>"Garbled" means cleaned and sorted, with no very light pieces allowed; ungarbled grades allow some. All grades limit extraneous matter to 1% by mass. Cochin and Calicut are trade types named after the old Kerala ports, not guarantees that every lot comes from those towns; ask the supplier where the ginger was grown and dried.</p>

    <h2>Specification for ginger powder</h2>
    <p>For ground ginger, IS 1908 sets, among other limits:</p>
    ''' + table([
        ('Moisture', '12.0% max'),
        ('Total ash', '7.0% max'),
        ('Acid-insoluble ash', '1.0% max'),
        ('Volatile oil', '1.5% min'),
        ('Calcium (as CaO)', '1.0% max'),
        ('Lead', '10 ppm max'),
        ('Salmonella', 'Absent in 25 g'),
        ('Fineness', 'All through a 500-micron sieve'),
    ], ('Parameter', 'IS 1908 limit (ground ginger)')) + '''
    <p>Your market's own limits can be stricter, especially for microbiology, pesticide residues and, for the EU, ethylene oxide. Write the stricter figure into the contract. Many buyers also specify mesh size, colour and, for extracts, gingerol content.</p>

    <h2>Where Indian ginger comes from, and the export numbers</h2>
    <p>Kerala is the traditional home of dry ginger, and Karnataka, the north-eastern states (including Assam, Meghalaya, Sikkim and Arunachal Pradesh) and other states grow large crops of fresh ginger. Harvest for drying usually runs through the winter months, when rhizomes are mature; see our <a href="/india-crop-calendar/">crop calendar</a>.</p>
    <p>Spices Board figures for ginger exports (all forms, fresh and dry together) show how much the trade swings: 50,885 tonnes in 2022-23, 131,360 tonnes in 2024-25 and 146,257 tonnes worth about US$143 million in 2025-26. Swings like this usually follow crop size and prices in India and in competing origins, so ask for price validity and crop year in writing.</p>

    <h2>HS codes and duty</h2>
    <p>Ginger that is neither crushed nor ground falls under HS 0910 11, and crushed or ground ginger under 0910 12. Whole ginger already enters the EU at 0% normal duty; see our <a href="/blog/eu-india-fta-spices-tea/">EU–India FTA spices guide</a> for the other spice lines. For your own market, check the <a href="/import-duty-checker/">import duty checker</a>.</p>

    <h2>Tests and documents</h2>
    <ul>
      <li><strong>Lab tests:</strong> moisture, volatile oil, ash, microbiology (total plate count, yeast and mould, Salmonella, E. coli), aflatoxin and ochratoxin, pesticide residues, lead; ethylene oxide for the EU. Use an accredited lab and test your own lot.</li>
      <li><strong>Spices Board:</strong> exporters of spices must be registered with the Spices Board, which also runs mandatory sampling and testing for some spices and destinations. Ask your exporter whether your shipment needs it.</li>
      <li><strong>Documents:</strong> commercial invoice, packing list, bill of lading, phytosanitary certificate, certificate of origin, lab report; for the USA, FDA food facility registration and prior notice.</li>
      <li><strong>Packing:</strong> whole ginger in jute or PP bags with liners, powder in lined bags or cartons; keep dry, because ginger picks up moisture and mould.</li>
    </ul>

    <h2>Checks before you order</h2>
    <ul>
      <li>Ask for the grade designation (for example NGC) and whether the ginger is bleached, in writing.</li>
      <li>Ask how it was dried: sun or mechanical dryer, and on what surface.</li>
      <li>Compare quotes on the same grade, form and crop year; a cheap ungarbled lot is not the same product as a garbled one. Our <a href="/supplier-quote-comparison/">quote comparison tool</a> helps.</li>
      <li>Check the exporter's GST, IEC and Spices Board registration, and have bags sampled at a pre-shipment inspection.</li>
    </ul>
    <p>Buying other Kerala spices too? See our guides to <a href="/blog/black-pepper-suppliers-india/">black pepper</a>, <a href="/blog/cardamom-suppliers-india/">cardamom</a> and <a href="/blog/turmeric-suppliers-india/">turmeric</a>.</p>
    ''' + AGENT + faq(
("What is the difference between Cochin and Calicut dry ginger?", "They are traditional trade types named after old Kerala ports, and both appear in the Indian standard IS 1908. Buyers treat them as different qualities; ask the supplier for the grade designation and where the lot was grown and dried."),
("What is bleached dry ginger?", "Ginger soaked in a lime solution before drying, which makes it whiter. IS 1908 requires pure lime and limits calcium. Many European and North American buyers prefer unbleached ginger."),
("What moisture should ginger powder have?", "IS 1908 sets a maximum of 12.0% moisture for ground ginger, with at least 1.5% volatile oil. Your market or customer may set stricter limits; write them into the contract."),
("What is the HS code for dry ginger?", "HS 0910 11 for ginger neither crushed nor ground (whole, slices) and 0910 12 for crushed or ground ginger.")) + sources(
("BIS: IS 1908:2008 Ginger, whole and ground (public copy)", "https://law.resource.org/pub/in/bis/S06/is.1908.2008.pdf"),
("Spices Board: major item-wise export of spices", "https://indianspices.com/indianspices/sites/default/files/major%20itemwise%20export%202025%20web.pdf"),
("Spices Board: circular on mandatory sampling and testing for exporters", "https://indianspices.com/hin/sites/default/files/CIRCULAR-Mandatory%20Sampling%20and%20Testing-%20for%20EXPORTERS%20II%20(H)set.pdf"),
("e-PG Pathshala: Ginger grading and curing", "https://ebooks.inflibnet.ac.in/ftp07/chapter/258"),
("US FDA: registration of food facilities", "https://www.fda.gov/food/guidance-regulation-food-and-dietary-supplements/registration-food-facilities-and-other-submissions")),
))

POSTS.append(dict(
slug="import-from-india-to-denmark", view="blog-denmark-import", tag="DENMARK IMPORT",
title="How to Import from India to Denmark: EORI, Duty, 25% VAT and Rules",
seo_title="Import from India to Denmark: Duty, 25% VAT & Rules",
desc="Importing from India to Denmark: EORI with the Danish Customs Agency, EU duty, 25% moms on all goods, the PFAS ban for clothing, food rules and shipping.",
card="EORI, EU duty, 25% VAT on everything, Denmark's PFAS ban for clothing and shoes, food rules and routes to Aarhus.",
crumb="Import from India to Denmark", eyebrow="Denmark buyers · Import guide", mins=7,
sub="What a Danish company needs, how import VAT is settled, the Danish rules that catch Indian goods, and how containers reach Denmark.",
cta_t="Buying from India for Denmark?", cta_p="Tell us the product, quantity and delivery point. We reply within one business day.",
cat_href="/sourcing-from-india-for-european-buyers/", cat_label="Sourcing for European buyers", wa_text="I want to import goods from India to Denmark.",
short="Get an EORI number, check the EU duty rate in TARIC, and budget 25% Danish VAT (moms) on almost everything, food included; VAT-registered businesses report import VAT on their VAT return. Since 1 July 2026 Denmark bans PFAS in most clothing, footwear and waterproofing sprays for consumers.",
body='''
    <p>Denmark buys a steady mix from India. Figures in India's Ministry of External Affairs brief (from Statistics Denmark) show India's exports to Denmark at about US$1.07 billion in 2025, led by textiles, apparel and yarn, vehicles and parts, metal goods, iron and steel, leather and footwear, and travel goods. The two countries have had a Green Strategic Partnership since September 2020. Denmark is in the EU, so duty and most product law are EU rules, but VAT, a few national chemical rules and the authorities you deal with are Danish.</p>

    <h2>1. EORI and customs</h2>
    <p>Any business importing from outside the EU needs an EORI number. In Denmark customs is run by the Danish Customs Agency (Toldstyrelsen), part of the Danish tax administration; a Danish company's EORI is normally based on its CVR number. Most importers use a customs broker or the forwarder to lodge the declaration, but the EORI must be in place before the first shipment leaves India.</p>

    <h2>2. EU duty, and where the EU–India deal stands</h2>
    <p>Duty is the same in every EU country and is found in the TARIC database by product code. The EU–India free trade agreement was signed on 16 December 2026 but still needs European Parliament consent, so the normal rate applies until it is in force. Our <a href="/blog/when-does-eu-india-fta-start/">start-date guide</a> tracks it. Typical normal rates for goods Danish buyers take from India:</p>
    ''' + table([
        ('Cotton towels and bed linen (6302)', 'Mostly 12%', 'Category A: 0% when the deal applies'),
        ('Knitted and woven clothing (ch. 61–62)', 'Mostly 12%', 'Category A'),
        ('Hand-knotted wool rugs (5701 10 90)', '8%, max €2.80/m²', 'Category A'),
        ('Whole spices such as pepper, cumin, turmeric', 'Mostly 0%', 'No change needed'),
        ('Porcelain tableware (6911 10 00)', '12%', 'Category A'),
        ('Machine-made kitchen glassware (7013 49 99)', '11%', 'Category A'),
    ], ('Product', 'EU duty now', 'Under the EU–India deal')) + '''
    <p>Check your exact code with the <a href="/import-duty-checker/">import duty checker</a>; the category guides for <a href="/blog/eu-india-fta-home-textiles/">home textiles</a>, <a href="/blog/eu-india-fta-apparel/">apparel</a> and <a href="/blog/eu-india-fta-handicrafts/">handicrafts</a> list each line.</p>

    <h2>3. Danish VAT (moms): 25% on almost everything</h2>
    <p>Denmark has one standard VAT rate of 25% and, unlike most EU countries, no reduced rate for food. A container of Indian rice or spices pays the same 25% as towels or rugs. Import VAT is worked out on the customs value plus duty and transport to the EU border.</p>
    <p>For cash flow, the Danish tax administration says VAT-registered businesses report import VAT from non-EU purchases in the VAT return field "Moms af varekøb i udlandet" and usually deduct it as input VAT in the same return. Non-registered importers pay it when the goods are cleared.</p>
    ''' + table([
        ('Customs value (goods + freight + insurance to the EU border)', '€10,000'),
        ('Duty at 12% (e.g. cotton towels)', '€1,200'),
        ('VAT base (value + duty)', '€11,200'),
        ('Danish import VAT at 25%', '€2,800'),
    ], ('Worked example: towels', 'Amount')) + '''
    <p>Costs after the border, such as Danish port charges and delivery, are added to the VAT base too. Use our <a href="/landed-cost-calculator/">landed cost calculator</a> for your own numbers.</p>

    <h2>4. Danish rules that catch Indian goods</h2>
    <ul>
      <li><strong>PFAS in clothing and footwear.</strong> Under Executive Order no. 464 of 2025, Denmark has banned the import and sale of consumer clothing, footwear and waterproofing agents with PFAS since 1 July 2026 (a total fluorine limit of 50 mg F/kg applies), with existing stock allowed on sale until 1 January 2027. Ask Indian garment, shoe and bag makers to confirm no PFAS-based water-repellent finishes, and test outerwear.</li>
      <li><strong>Food.</strong> The Danish Veterinary and Food Administration (Fødevarestyrelsen) enforces EU limits on pesticide residues, aflatoxins and ethylene oxide, and food importers must be registered with it. Plan Danish-language labels and test your own lot before shipment.</li>
      <li><strong>Textiles and leather.</strong> EU fibre-content labelling and REACH limits on azo dyes, nickel and chromium VI in leather apply. Danish retailers often ask for OEKO-TEX or GOTS certificates as well; verify any certificate with the issuing body.</li>
      <li><strong>Wood and furniture.</strong> The EU Deforestation Regulation applies to many wood products from 30 December 2026 for large and medium operators; see our <a href="/blog/eu-india-fta-eudr-leather-wood/">EUDR guide</a>.</li>
      <li><strong>Packaging.</strong> Denmark runs extended producer responsibility for packaging; if you place packed goods on the Danish market, check whether you must register and report.</li>
    </ul>

    <h2>5. Shipping from India to Denmark</h2>
    <p>Containers from Nhava Sheva, Mundra, Chennai or Tuticorin usually travel to a North European hub such as Rotterdam, Hamburg or Bremerhaven and then by feeder ship to Aarhus, Denmark's main container port, or to Copenhagen, or by truck. Transit times depend on the route; when ships go round the Cape of Good Hope instead of through the Red Sea, allow extra time. Ask your forwarder for the current schedule and cut-off dates, and plan the Indian side with the <a href="/order-timeline-planner/">order timeline planner</a>. Samples by air usually reach Copenhagen in a few days.</p>

    <h2>6. Check the supplier before paying</h2>
    <p>Check the Indian supplier's legal name on the GST portal, its Import Export Code on the DGFT site and that the bank account on the invoice is in the same name. In most orders you pay the supplier directly, on payment terms agreed in writing; keep the balance until after a pre-shipment inspection. Our <a href="/supplier-verification-checklist/">supplier verification checklist</a> and the guide to <a href="/blog/payment-terms-with-indian-suppliers/">payment terms</a> cover the details. Neighbouring guides: <a href="/blog/import-from-india-to-sweden/">Sweden</a> and <a href="/blog/import-from-india-to-germany/">Germany</a>.</p>
    ''' + AGENT + faq(
("What VAT do I pay when importing from India to Denmark?", "25% Danish VAT (moms) on almost all goods, including food, because Denmark has no reduced VAT rate for food. VAT-registered businesses report import VAT on their VAT return and usually deduct it there."),
("Is there a trade agreement between India and Denmark?", "Trade runs through the EU. The EU–India free trade agreement was signed on 16 December 2026 but is not in force yet, so normal EU duty still applies. Once it applies, many Indian textiles, clothing and rugs become duty-free."),
("Does Denmark's PFAS ban affect clothing from India?", "Yes. Since 1 July 2026 Denmark bans the import and sale of consumer clothing, footwear and waterproofing agents containing PFAS (total fluorine limit 50 mg F/kg), with existing stock allowed until 1 January 2027. Ask suppliers to confirm PFAS-free finishes and test outerwear."),
("Which Danish port do containers from India arrive at?", "Usually Aarhus, Denmark's main container port, or Copenhagen, by feeder ship from a North European hub such as Rotterdam, Hamburg or Bremerhaven. Some cargo finishes the trip by truck."),
("Who enforces food import rules in Denmark?", "The Danish Veterinary and Food Administration (Fødevarestyrelsen). It enforces EU limits on residues and contaminants and registers food businesses, including importers.")) + sources(
("Ministry of External Affairs: India–Denmark bilateral brief 2026", "https://www.mea.gov.in/Portal/ForeignRelation/India-Denmark-2026.pdf"),
("Skattestyrelsen: buying goods from countries outside the EU (VAT)", "https://skat.dk/en-us/businesses/vat/vat-on-international-trade/vat-on-sales-to-businesses/trading-with-non-eu-countries/buying-goods-and-services-in-countries-outside-the-eu"),
("Toldstyrelsen (Danish Customs Agency)", "https://toldst.dk/en-us/"),
("SGS SafeGuardS: Denmark introduces national ban on PFAS in clothing and footwear", "https://www.sgs.com/en-pt/news/2025/09/safeguards-14825-denmark-introduces-national-ban-on-pfas-in-clothing-and-footwear"),
("Fødevarestyrelsen (Danish Veterinary and Food Administration)", "https://foedevarestyrelsen.dk/english"),
("EU TARIC database", "https://ec.europa.eu/taxation_customs/dds2/taric/taric_consultation.jsp")),
))
