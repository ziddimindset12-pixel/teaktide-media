from posts_v7 import faq, AGENT
from posts_v12 import table as _table

def table(rows, head):
    # long first-column labels must wrap on phones
    return _table(rows, head).replace('<tr><td>', '<tr><td style="white-space:normal;min-width:150px">')

def sources(*items, note='Figures checked on 11 December 2026.'):
    return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + f'</ul><p><em>{note}</em></p>'

FOUNDER = ('<h2>Who you will deal with</h2><p>Teak &amp; Tide is run by its founder, Ashu Kumar Dhakre, from Delhi NCR. '
           'He has done sourcing work for buyers through personal contacts since 2023 and started Teak &amp; Tide as an online agency in November 2026. '
           'You talk to him directly, not to a call centre. Buyers who have worked with us can leave a review on our '
           '<a href="https://www.provenexpert.com/en-us/teak-tide-sourcing/" target="_blank" rel="noopener">ProvenExpert profile</a>.</p>')

# =====================================================================
# SERVICE PAGES (competitor roadmap P2)
# =====================================================================
PAGES = []

PAGES.append(dict(
slug="alibaba-alternative-india", view="lp-alibaba-alt",
seo_title="Alibaba Alternative: Buy Direct from India | Teak & Tide",
desc="Looking past Alibaba? How to buy from Indian factories directly, what portal badges do and don't check, and how a buyer-side agent lowers the risk.",
crumb="Alibaba alternative: Indian suppliers", eyebrow="Alibaba alternative · India",
h1="An Alibaba alternative: buying directly from Indian suppliers",
sub="What B2B portals are good for, where they stop, and how to deal with Indian factories with someone on your side.",
wa_text="I want to buy from Indian suppliers instead of Alibaba.",
intro="<p>Most importers start on Alibaba. It is quick, the prices look clear and there is a badge on every listing. Many then come looking for an alternative because they want a second country besides China, they had a bad order, or they found that the seller was a trader and not the factory.</p>",
short="The usual alternative to Alibaba is to buy straight from Indian manufacturers, with a buyer-side agent who finds the factories, checks them and inspects the goods before you pay the balance. Portal badges check that a company exists; they do not check your order. Teak &amp; Tide searches new suppliers for each requirement and is paid only by the buyer, from 3% of order value.",
body='''
    <h2>Indian suppliers are already on the portals</h2>
    <p>Alibaba.com lists Indian sellers too, and launched its Trade Assurance payment protection in India in June 2025. Under Trade Assurance, Alibaba holds the buyer's payment until the buyer confirms the order arrived. India's own directories are bigger still: IndiaMART reported 8.7 million supplier storefronts and about 220,000 paying suppliers at the end of March 2026.</p>
    <p>So the question is rarely "where can I find Indian suppliers?". It is "which of these thousands is a real manufacturer that can make my product, at my quality, on time?". That is where a portal stops helping.</p>
    <h2>What a portal badge checks, and what it does not</h2>
    ''' + table([
        ('Company exists and is registered', 'Yes, basic business checks for every seller', 'Yes, we check GST and IEC too'),
        ('Factory seen on site', 'Only for "Verified" sellers, by firms such as SGS, TÜV Rheinland or Intertek', 'Video call or visit before you order'),
        ('Seller is the maker, not a trader', 'Not always clear from the listing', 'We confirm it and tell you'),
        ('Your sample matches your spec', 'No', 'We check samples before they are couriered'),
        ('Your bulk order matches the sample', 'No (Trade Assurance covers disputes after delivery)', 'Pre-shipment inspection before the balance is paid'),
        ('Someone negotiates for you', 'No', 'Yes, in Hindi with the factory'),
    ], ('Check', 'Portal listing', 'Teak &amp; Tide')) + '''
    <p>Badges are useful. Alibaba's own page says Verified Supplier checks include business documents, certificates and an on-site company and factory inspection by a third party. But all of that is about the company, done once. Problems usually come later: a different fabric in bulk, short weight, wrong cartons, or a delay nobody told you about.</p>
    <h2>How buying direct from India works with us</h2>
    <ol>
      <li><strong>You send the requirement:</strong> product, specification or sample photos, quantity, target price and destination.</li>
      <li><strong>We search:</strong> new suppliers for your product, not a fixed list. A shortlist with quotes usually takes 7–10 days.</li>
      <li><strong>We check them:</strong> registration, manufacturer or trader, capacity, past exports. See <a href="/supplier-verification-india/">supplier verification</a> and <a href="/factory-audit-india/">factory audits</a>.</li>
      <li><strong>We negotiate and handle samples:</strong> price, MOQ, payment terms and delivery date, and the approved sample is written into the order.</li>
      <li><strong>We inspect:</strong> a <a href="/quality-inspection-india/">pre-shipment inspection</a> with AQL sampling before you pay the balance.</li>
      <li><strong>Shipping:</strong> documents checked and handed to your forwarder, or door delivery through <a href="/ddp-shipping-from-india/">DDP shipping</a>.</li>
    </ol>
    <h2>Protect your payments</h2>
    <p>Whatever platform you use, the biggest single loss is usually a payment sent to the wrong account. The UK National Crime Agency warns about "payment diversion" fraud, where an email claims a supplier's bank details have changed. Always confirm new bank details by phone or video call with someone you already know, and pay only to an account in the supplier's registered company name. We confirm bank details with the factory for every order we manage.</p>
    <h2>When a portal is still fine</h2>
    <p>For a one-off small order of a standard product, buying on a portal with escrow-style protection can be enough. Buying direct with an agent makes more sense when the product is made to your design, the order is large, you plan to reorder, or quality problems would be costly. If you are still deciding between countries, read <a href="/blog/sourcing-from-india-vs-china/">sourcing from India vs China</a> and our page on <a href="/china-plus-one-sourcing-india/">China plus one sourcing from India</a>.</p>
    <h2>What it costs</h2>
    <p>Our service fee starts from 3% of the order value, depending on product and order size. To start a search we take a small commitment amount, which is adjusted against the fee, and refunded if we cannot find a suitable supplier. We do not take commission from suppliers. The full rate card is shared on request.</p>
    ''' + FOUNDER + faq(
("Is there an Indian alternative to Alibaba?", "India has its own B2B directories such as IndiaMART, and Indian sellers are also on Alibaba.com. They are directories, though. To be sure a supplier is a real manufacturer that can meet your spec, you still need checks, samples and inspection, which is what a buyer-side agent does."),
("Are Alibaba Verified Suppliers safe?", "The badge means a third-party firm checked the company's documents and site at some point. It does not check your specific order, so you should still approve samples and inspect bulk goods before paying the balance."),
("How long does it take to find Indian suppliers through Teak &amp; Tide?", "A shortlist of checked suppliers with quotes usually takes 7–10 days from a clear requirement. Samples and production time depend on the product.")) + sources(
("PR Newswire: Alibaba.com launches Trade Assurance in India (30 June 2025)", "https://www.prnewswire.com/in/news-releases/alibabacom-launches-trade-assurance-in-india-to-empower-smes-302494114.html"),
("Alibaba.com: How are Alibaba.com suppliers verified?", "https://reads.alibaba.com/how-are-alibaba-com-suppliers-verified"),
("IndiaMART InterMESH: Q4 FY26 and FY26 results (30 April 2026)", "https://corporate.indiamart.com/2026/04/30/indiamart-intermesh-limited-releases-q4fy26-and-fy26-results-reports-consolidated-revenue-of-rs-1569-crore-for-the-year-and-rs-404-crore-for-the-q4/"),
("UK National Crime Agency: businesses warned of payment diversion fraud", "https://www.nationalcrimeagency.gov.uk/news/house-buyers-and-businesses-warned-of-payment-diversion-fraud")),
))

PAGES.append(dict(
slug="china-plus-one-sourcing-india", view="lp-china-plus-one",
seo_title="China Plus One Sourcing from India | Teak & Tide",
desc="Adding India as your China plus one: 2026 US tariffs, India's trade deals, which products suit India, and how to move a first order safely.",
crumb="China plus one sourcing from India", eyebrow="China plus one · India",
h1="China plus one: adding India as your second sourcing country",
sub="Where India makes sense, where it does not yet, and how to test it with one product before you move more.",
wa_text="I want to add India as a China plus one sourcing country.",
intro="<p>\"China plus one\" means keeping your Chinese suppliers but adding a second country, so one tariff change, lockdown or port delay cannot stop your whole business. India is one of the countries buyers look at most, together with Vietnam, Bangladesh and Mexico.</p>",
short="China plus one means keeping Chinese suppliers while adding a second country to spread risk. India suits it best for products it already makes at scale, such as spices, agricultural goods, cotton home textiles, leather goods and handicrafts. As of 11 December 2026, Indian goods pay an extra 10% in the US against 12.5% plus older Section 301 duties for China, and India has trade deals in force with the UK, EFTA, Australia and the UAE.",
body='''
    <h2>Why buyers are adding India now</h2>
    <ul>
      <li><strong>Large companies have done it first.</strong> Bloomberg reported in March 2026 that about a quarter of iPhones were made in India in 2025, up from far fewer a few years earlier.</li>
      <li><strong>Government support.</strong> India's Production Linked Incentive (PLI) scheme covers 14 sectors with an approved outlay of ₹1.91 lakh crore, according to a government release of 13 November 2026.</li>
      <li><strong>Scale.</strong> India's merchandise exports were US$441.8 billion in FY2025-26 (April 2025 to March 2026).</li>
      <li><strong>Strength in your categories.</strong> India is the world's largest producer, consumer and exporter of spices, with spice exports of US$4.45 billion in FY2024-25.</li>
    </ul>
    <h2>Tariffs: China vs India (as of 11 December 2026)</h2>
    ''' + table([
        ('United States', 'Extra 10% (Section 301 forced-labour action, since 24 July 2026). USTR proposed 25%, or 17% with a trade deal, on 25 November 2026: not in force', 'Extra 12.5% plus the older Section 301 duties; a further increase was also proposed'),
        ('United Kingdom', 'India–UK CETA in force since 15 July 2026', 'No trade agreement'),
        ('EU', 'EU–India FTA concluded January 2026, signing set for 16 December 2026, not yet in force', 'No trade agreement'),
        ('Switzerland, Norway, Iceland, Liechtenstein', 'India–EFTA TEPA in force since 1 October 2025', 'Varies by country'),
        ('Australia', 'India–Australia ECTA in force since 29 December 2022', 'China–Australia FTA in force'),
        ('UAE', 'India–UAE CEPA in force since 1 May 2022', 'No bilateral agreement'),
    ], ('Market', 'Goods from India', 'Goods from China')) + '''
    <p>US rates are moving. Comments on the new USTR proposals close on 5 January 2027 and hearings start on 25 January 2027. Check the latest position in our <a href="/blog/us-tariffs-on-indian-goods/">US tariffs on Indian goods</a> guide and with the <a href="/import-duty-checker/">import duty checker</a> before you price an order.</p>
    <h2>Which products suit India, and which are harder</h2>
    ''' + table([
        ('Spices, herbs, seeds, rice, tea', 'Strong. India grows most of these itself', '<a href="/spices/">Spices</a>, <a href="/herbs/">herbs</a>, <a href="/agricultural-products/">agri</a>'),
        ('Cotton home textiles, rugs, made-ups', 'Strong. Panipat, Karur, Bhadohi and Jaipur are long-standing export clusters', '<a href="/textiles/">Home textiles</a>'),
        ('Leather bags, wallets, shoes', 'Strong for genuine leather; good for small brands', '<a href="/leather-goods/">Leather goods</a>'),
        ('Handicrafts, brass, wood, decor', 'Strong; much is handmade, so plan for longer lead times', '<a href="/handicrafts/">Handicrafts</a>'),
        ('Electronics, plastics, small appliances', 'Growing, but parts often still come from China; compare carefully', 'On request'),
    ], ('Product group', 'How India compares', 'Our pages')) + '''
    <p>India is not cheaper for everything. For many plastic and electronic goods China still has deeper supply chains and faster sampling. The best first move is usually a product where India already has a cluster and raw material at home.</p>
    <h2>How to test India with one product</h2>
    <ol>
      <li>Pick one product with steady demand and a clear specification.</li>
      <li>Share your current spec, target price and Chinese supplier's packing details with us (no supplier names needed).</li>
      <li>We shortlist Indian suppliers in 7–10 days, check them and get quotes on the same terms, so you can compare like for like with our <a href="/supplier-quote-comparison/">quote comparison tool</a>.</li>
      <li>Approve samples, place a trial order and inspect before shipment.</li>
      <li>Compare landed cost, quality and lead time with China, then decide how much to move.</li>
    </ol>
    <p>Indian lead times can be longer for handmade goods, and Indian festivals affect production. Our <a href="/india-holiday-calendar/">India holiday calendar</a> and <a href="/order-timeline-planner/">order timeline planner</a> help you plan around them. For a wider comparison of the two countries, read <a href="/blog/sourcing-from-india-vs-china/">sourcing from India vs China</a>; if you mainly bought through portals, see our <a href="/alibaba-alternative-india/">Alibaba alternative</a> page.</p>
    <h2>What we do for China plus one buyers</h2>
    <p>We find and check Indian factories, negotiate in Hindi, manage samples, follow production and inspect goods before you pay the balance. Our service fee starts from 3% of order value, paid only by the buyer. A small commitment amount starts the search and is adjusted against the fee, or refunded if we cannot find a suitable supplier.</p>
    ''' + FOUNDER + faq(
("What does China plus one mean?", "It means keeping your suppliers in China while adding at least one other country, so that a tariff change, shutdown or shipping problem in one country does not stop your supply."),
("Is India cheaper than China?", "Not for everything. India is often competitive for spices, agricultural goods, cotton textiles, leather goods and handicrafts, where it has its own raw materials and clusters. For many electronic and plastic goods China is still faster and cheaper, so compare landed cost product by product."),
("Do Indian goods pay lower US tariffs than Chinese goods?", "As of 11 December 2026, Indian goods pay an extra 10% in the US and Chinese goods pay an extra 12.5% plus older Section 301 duties. New rates were proposed in November 2026 and could change in early 2027, so check before ordering.")) + sources(
("Bloomberg Government: Apple now makes about 25% of iPhones in India (10 March 2026)", "https://news.bgov.com/international-trade/apple-now-makes-about-25-of-iphones-in-india-after-china-pivot"),
("PIB: Production Linked Incentive schemes update (13 November 2026)", "https://pib.gov.in/PressReleasePage.aspx?PRID=2335931"),
("PIB: India's exports in FY2025-26 (28 July 2026)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2290437"),
("PIB: India's spice sector (May 2025)", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/may/doc202551549001.pdf"),
("Polsinelli: forced-labour Section 301 tariffs, Section 122 surcharge expires", "https://www.polsinelli.com/executive-orders/publications/administration-imposes-forced-labor-section-301-tariffs-section-122-surcharge-expires"),
("Covington: USTR findings and proposed tariffs in the excess-capacity Section 301 investigation (2 December 2026)", "https://www.cov.com/news-and-insights/insights/2026/12/ustr-announces-findings-and-calls-for-comments-on-new-tariffs-in-section-301-investigation-on-excess-capacity"),
("All India Radio: India–UK CETA comes into force", "https://newsonair.gov.in/india-uk-comprehensive-economic-and-trade-agreement-comes-into-force-tomorrow/"),
("All India Radio: India–EU FTA to be signed on 16 December", "https://newsonair.gov.in/india-eu-free-trade-pact-to-be-signed-on-16th-next-month-says-eu-ambassador/"),
("EFTA: India TEPA enters into force", "https://www.efta.int/media-resources/news/efta-india-trade-and-economic-partnership-agreement-enters-force-joint"),
("DFAT: Australia–India ECTA", "https://dfat.gov.au/trade/agreements/in-force/australia-india-ecta")),
))

# =====================================================================
# BLOG GUIDES
# =====================================================================
POSTS = []
def P_(**k): POSTS.append({"mins": 7, **k})

P_(slug="import-from-india-to-brazil", view="blog-brazil-import",
title="How to Import from India to Brazil: Taxes, RADAR and the 2027 Tax Change",
seo_title="How to Import from India to Brazil (2026) | Teak & Tide",
desc="Importing from India to Brazil: India–Mercosur PTA, II, IPI, PIS/COFINS and ICMS, the 2027 CBS switch, RADAR, DUIMP, MAPA rules for spices and ports.",
crumb="Import from India to Brazil", eyebrow="Brazil buyers · Import guide",
sub="Brazil's import taxes stack on each other, and the system changes on 1 January 2027. Here is what to know before you price Indian goods.",
tag="BRAZIL IMPORT",
short="Goods from India to Brazil pay import duty under the Mercosur common tariff, unless they are on the small India–Mercosur preference list, plus IPI, PIS and COFINS, and state ICMS, each calculated on a base that includes the taxes before it. From 1 January 2027 the federal CBS replaces PIS and COFINS and IPI falls to zero for most products. The importer needs RADAR registration in Siscomex.",
cta_t="Buying from India for Brazil?", cta_p="We find and check Indian suppliers, approve samples, inspect goods before shipment and send complete documents to your despachante in Brazil.",
cat_href="/sourcing-agent-in-india/", cat_label="Our sourcing service", wa_text="I want to import from India to Brazil.",
card="Mercosur duty, IPI, PIS/COFINS, ICMS, the 2027 CBS switch, RADAR and MAPA rules, for goods from India to Brazil.",
body='''
    <p>Trade between India and Brazil reached about US$15.2 billion in 2025, up roughly a quarter on 2024, and India sold Brazil goods worth about US$8.35 billion. Most of that is fuel, agro-chemicals, pharmaceuticals, chemicals, yarn and engineering goods, but Brazilian buyers also bring in Indian spices, textiles and handicrafts. Portuguese readers can use our guide <a href="/pt/importar-da-india-para-o-brasil/">Importar da Índia para o Brasil</a>.</p>
    <h2>Is there a trade agreement?</h2>
    <p>Yes, but a small one. The India–Mercosur Preferential Trade Agreement has been in force since 1 June 2009. It gives partial duty cuts on a limited list of products; India's own offer list covers 452 products. Most consumer goods are not on the lists, so they pay the normal Mercosur tariff. Talks to expand the agreement were launched in September 2026, but nothing new applies yet. If your product is covered, you need a certificate of origin under the PTA to claim the cut.</p>
    <h2>The taxes, in the order they are added</h2>
    ''' + table([
        ('II (import duty)', 'Mercosur Common External Tariff (TEC), with national exceptions', 'Customs value (CIF)'),
        ('IPI', 'Federal tax on industrial products, generally 0–15%', 'CIF + II'),
        ('PIS and COFINS import', 'Federal contributions; abolished from 1 January 2027', 'Customs value'),
        ('ICMS', 'State tax; in most states 17–19% according to trade.gov, higher in some', 'CIF + II + IPI + PIS/COFINS, tax included in its own base'),
        ('AFRMM', '8% of ocean freight on long-haul shipments', 'Freight charge'),
    ], ('Charge', 'What it is', 'Charged on')) + '''
    <p>Because each tax is charged on a base that already includes earlier taxes, the total can be much higher than the duty rate suggests. Ask your <em>despachante aduaneiro</em> for a landed-cost calculation on the exact NCM code before you accept a quote. Our <a href="/hs-code-finder-india/">HS code finder</a> gives the first six digits; the NCM adds two more.</p>
    <h2>What changes on 1 January 2027</h2>
    <p>Brazil's tax reform moves from test year to real collection. In 2026 the new federal CBS (0.9%) and state-municipal IBS (0.1%) were only test rates. From 1 January 2027 CBS is collected, PIS and COFINS end, IPI drops to zero except for products linked to the Manaus Free Zone, and a new Selective Tax starts on certain goods. ICMS stays for now and is phased out between 2029 and 2032. If your order lands around the turn of the year, ask your broker which rules apply on the date of clearance.</p>
    <h2>Registration and systems</h2>
    <ul>
      <li><strong>RADAR:</strong> before importing, a company must be enabled in Siscomex (<em>habilitação</em>). There are three modalities, Expressa, Limitada and Ilimitada; Limitada caps imports at US$50,000 or US$150,000 per six months.</li>
      <li><strong>DUIMP:</strong> Brazil is replacing the old import declaration (DI) with the single declaration DUIMP, operation by operation, through 2026. Your broker will know which one your shipment uses.</li>
      <li><strong>Licences (LI / LPCO):</strong> some goods need an import licence before shipment, including plant products.</li>
    </ul>
    <h2>Spices, seeds and other plant products</h2>
    <p>Plant-origin imports must be registered with the Ministry of Agriculture (MAPA), need an import licence in Siscomex, and are checked by Vigiagro on arrival. Food products also fall under ANVISA rules. Ask the Indian supplier early for a phytosanitary certificate, lab report and Portuguese label details. Our guides to <a href="/blog/black-pepper-suppliers-india/">black pepper</a>, <a href="/blog/cumin-seed-suppliers-india/">cumin</a> and <a href="/blog/turmeric-suppliers-india/">turmeric</a> list the tests buyers usually ask for.</p>
    <h2>Shipping from India</h2>
    <p>Sea freight from Nhava Sheva (Mumbai) or Mundra usually goes to Santos, Brazil's largest port, which handled a record 186.4 million tonnes in 2025. Paranaguá and Itajaí are common for buyers in the south. Remember that AFRMM is charged on the ocean freight, so compare FOB and CIF offers with our <a href="/incoterms-cost-comparison/">Incoterms cost comparison</a>.</p>
    ''' + AGENT + faq(
("Does Brazil have a free trade agreement with India?", "There is the India–Mercosur Preferential Trade Agreement, in force since 2009, but it only gives partial duty cuts on a limited list of products. Most goods pay the normal Mercosur tariff. Talks to expand it started in September 2026."),
("What taxes do I pay to import from India to Brazil?", "Import duty (II), IPI, PIS and COFINS import contributions and state ICMS, plus AFRMM on sea freight. From 1 January 2027, CBS replaces PIS and COFINS and IPI falls to zero for most products."),
("What is RADAR and do I need it?", "RADAR is the company's enablement in Siscomex, Brazil's foreign trade system. A company must have it before importing. The modality (Expressa, Limitada or Ilimitada) sets how much it can import.")) + sources(
("Ministry of Commerce, India: India–Mercosur PTA", "https://commerce.gov.in/international-trade/trade-agreements/trade-agreements/india-mercosur-pta/"),
("Brazil MRE: negotiations to expand the Mercosur–India agreement", "https://www.gov.br/mre/en/contact-us/press-area/press-releases/negotiations-to-expand-the-mercosur-india-agreement"),
("US trade.gov: Brazil import tariffs (21 August 2025)", "https://trade.gov/country-commercial-guides/brazil-import-tariffs"),
("Agência Gov: tax reform rules from 2027 (26 November 2026)", "https://agenciagov.ebc.com.br/noticias/202611/reforma-tributaria-entenda-as-regras-que-passam-a-valer-a-partir-de-2027-1"),
("Agência Gov: decree regulating CBS (April 2026)", "https://agenciagov.ebc.com.br/noticias/202604/publicado-decreto-que-regulamenta-a-contribuicao-social-sobre-bens-e-servicos"),
("Lei 10.893/2004 (AFRMM), updated text", "https://www2.camara.leg.br/legin/fed/lei/2004/lei-10893-13-julho-2004-533017-normaatualizada-pl.pdf"),
("gov.br: importing plant-origin products (MAPA)", "https://www.gov.br/pt-br/servicos/importar-produtos-de-origem-vegetal"),
("Agência Gov: Port of Santos handled 186.4 million tonnes in 2025", "https://agenciagov.ebc.com.br/noticias/202601/porto-de-santos-movimenta-186-4-milhoes-de-toneladas-em-2025-e-avanca-para-ampliar-sua-capacidade"),
("MEA: India–Brazil bilateral brief (January 2026)", "https://meacms.mea.gov.in/Portal/ForeignRelation/India-Brazil-Jan-2026.pdf")),
)

P_(slug="import-from-india-to-poland", view="blog-poland-import",
title="How to Import from India to Poland: Duty, VAT, EORI and EU Rules",
seo_title="How to Import from India to Poland (2026) | Teak & Tide",
desc="Importing from India to Poland: EU duty via TARIC, 23/8/5% VAT, EORI on PUESC, AIS/IMPORT PLUS, India's GSP status 2026–28, EU–India FTA, EUDR and ports.",
crumb="Import from India to Poland", eyebrow="Poland buyers · Import guide",
sub="Poland applies EU duty and its own VAT. Here is what a Polish importer needs, and which EU changes matter for Indian goods.",
tag="POLAND IMPORT",
short="Goods from India to Poland pay the EU customs duty for their TARIC code, then Polish VAT of 23%, or 8% or 5% for some foods. The importer needs an EORI number from the PUESC portal, and the declaration is filed electronically in AIS/IMPORT PLUS. Some Indian goods still get lower EU duty under GSP in 2026–2028, but textiles, chemicals, metals and machinery lost it.",
cta_t="Buying from India for Poland?", cta_p="We find and check Indian suppliers, approve samples, inspect goods before shipment and prepare documents for your customs agency in Poland.",
cat_href="/sourcing-from-india-for-european-buyers/", cat_label="Sourcing for European buyers", wa_text="I want to import from India to Poland.",
card="EU duty, Polish VAT, EORI on PUESC, India's GSP status for 2026–2028, the EU–India FTA, EUDR and Baltic ports.",
body='''
    <p>India–Poland trade was about US$6.4 billion in 2025, and India sold Poland goods worth about US$4.8 billion: textiles and clothing, chemicals and medicines, electrical machinery, leather goods, metals and vehicles among them. There is also a direct LOT flight between Warsaw and Delhi. Polish readers can use our page in Polish, <a href="/pl/import-z-indii-do-polski/">Import z Indii do Polski</a>.</p>
    <h2>Duty: the EU tariff applies</h2>
    <p>Poland is in the EU customs union, so the duty on goods from India is the EU rate for the product's TARIC code, the same as in Germany or the Netherlands. Look it up in TARIC or the EU's Access2Markets site before asking for quotes. Our <a href="/hs-code-finder-india/">HS code finder</a> gives the first six digits.</p>
    <h2>India's GSP status in 2026–2028</h2>
    <p>Under the EU's GSP scheme, many Indian goods pay a reduced duty. For 1 January 2026 to 31 December 2028, India lost GSP in twelve product sections, including mineral products, chemicals, plastics and rubber, textiles (yarns and fabrics), stone and glass, jewellery, iron and steel, other base metals, machinery and vehicles. Clothing, leather goods and food products keep GSP. Check your exact code, because this decides whether you pay the reduced or the full duty, and ask the supplier for a REX statement on origin when you claim GSP.</p>
    <h2>EU–India FTA</h2>
    <p>The EU and India concluded a free trade agreement on 27 January 2026. It will remove or cut tariffs on about 90% of goods, with sensitive farm products such as rice, sugar, beef and milk powders left out. Signing is set for 16 December 2026, but it still needs the European Parliament's consent and ratification, so it is not in force yet. Until it is, normal EU duty or GSP applies.</p>
    <h2>Polish VAT</h2>
    ''' + table([
        ('23%', 'Standard rate: most goods, including textiles, leather goods and handicrafts', 'Paid at import, usually recoverable for VAT-registered firms'),
        ('8%', 'Some processed foods and some other listed goods', 'Check the product on podatki.gov.pl'),
        ('5%', 'Some basic foods such as certain fruit, vegetables, flour and groats', 'Check the product on podatki.gov.pl'),
    ], ('Rate', 'Applies to', 'Note')) + '''
    <h2>Registration and customs</h2>
    <ul>
      <li><strong>EORI:</strong> register the company on the PUESC portal of the National Revenue Administration (KAS) to get an EORI number.</li>
      <li><strong>Declaration:</strong> import declarations are filed electronically in AIS/IMPORT PLUS, usually by a customs agency (<em>agencja celna</em>).</li>
      <li><strong>Food checks:</strong> border checks for food and plant products can be requested through the PUESC Single Window.</li>
    </ul>
    <h2>EU rules to watch</h2>
    <ul>
      <li><strong>EUDR:</strong> the deforestation regulation applies from 30 December 2026 for large and medium operators and 30 June 2027 for micro and small ones. It covers wood, coffee, rubber, cattle, cocoa, soy, palm oil and listed products made from them, so <a href="/blog/wooden-handicraft-manufacturers-india/">wooden handicrafts</a> need due diligence.</li>
      <li><strong>CBAM:</strong> the carbon border charge has been in its definitive phase since 1 January 2026 for iron and steel, aluminium, cement, fertilisers, electricity and hydrogen. Importers of more than 50 tonnes a year need authorised declarant status.</li>
      <li><strong>Food safety:</strong> spices and other foods must meet EU limits for pesticide residues, aflatoxin and other contaminants. See our <a href="/blog/indian-spices-wholesale-bulk/">bulk spices guide</a>.</li>
    </ul>
    <h2>Shipping from India</h2>
    <p>Containers from Nhava Sheva or Mundra usually reach Poland through Gdańsk, whose Baltic Hub terminal is Poland's largest container terminal, or through Gdynia and Szczecin–Świnoujście. Some buyers land goods in Hamburg or Rotterdam and truck them to Poland; compare both with your forwarder and our <a href="/incoterms-cost-comparison/">Incoterms cost comparison</a>.</p>
    ''' + AGENT + faq(
("What import duty does Poland charge on goods from India?", "Poland applies the EU customs tariff, so duty depends on the TARIC code. Some Indian goods pay a reduced GSP rate in 2026–2028, but textiles (yarns and fabrics), chemicals, metals and machinery lost GSP for that period."),
("What VAT do I pay on imports into Poland?", "The standard rate is 23%. Some foods pay 8% or 5%. VAT is paid at import and VAT-registered businesses can usually recover it."),
("Is the EU–India free trade agreement in force?", "No. It was concluded on 27 January 2026 and signing is set for 16 December 2026, but it still needs approval by the European Parliament and ratification before it applies.")) + sources(
("European Commission Access2Markets: GSP updates for 2026–2028 (1 December 2025)", "https://trade.ec.europa.eu/access-to-markets/en/news/gsp-system-updates-period-2026-2028"),
("European Commission: EU–India trade agreement", "https://commission.europa.eu/topics/trade/eu-india-trade-agreement_en"),
("All India Radio: India–EU FTA to be signed on 16 December", "https://newsonair.gov.in/india-eu-free-trade-pact-to-be-signed-on-16th-next-month-says-eu-ambassador/"),
("podatki.gov.pl: VAT rates", "https://www.podatki.gov.pl/vat/stawki-podatkowe"),
("PUESC: register a company and get an EORI number", "https://puesc.gov.pl/en/uslugi/zarejestruj-firme-uzyskaj-numer-eori"),
("European Commission: EUDR scope and tools update (13 July 2026)", "https://environment.ec.europa.eu/news/commission-updates-product-scope-and-tools-support-eudr-2026-07-13_en"),
("European Commission: CBAM definitive regime", "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism/cbam-definitive-regime_en"),
("MEA: India–Poland bilateral brief (October 2026)", "https://www.mea.gov.in/Portal/ForeignRelation/India-Poland-Relation1026.pdf"),
("Notes from Poland: Baltic ports handled record cargo in 2025", "https://notesfrompoland.com/2026/01/27/polands-baltic-sea-ports-handled-record-cargo-volumes-in-2025/")),
)

P_(slug="raisin-suppliers-india", view="blog-raisins",
title="Raisin Suppliers in India: Nashik, Sangli Grades and Export Checks",
seo_title="Raisin Suppliers in India (Kishmish) | Teak & Tide",
desc="Buying raisins (kishmish) from India: Sangli, Nashik and Vijayapura, green, golden and black types, drying season, EU ochratoxin limit, packing, exports.",
crumb="Raisin suppliers in India", eyebrow="Dry fruits · Supplier guide",
sub="Where Indian raisins come from, how green and golden raisins are made, and what to check before you book a container.",
tag="DRY FRUITS", mins=6,
short="Most Indian raisins come from Sangli, Solapur and Nashik in Maharashtra and from Vijayapura and Bagalkot in Karnataka, dried in shade between mid-February and mid-April. The main export types are green, golden (sulphur-treated) and black raisins. India exported about 46,700 tonnes in 2024-25, with Morocco as the largest market; EU buyers should check ochratoxin A against the 8 µg/kg limit.",
cta_t="Buying raisins from India?", cta_p="We find raisin packers in Sangli and Nashik, get samples of the new crop, arrange lab tests and inspect the lot before it is loaded.",
cat_href="/dry-fruits/", cat_label="Dry fruits we source", wa_text="I want to buy raisins from India.",
card="Sangli and Nashik raisins: green, golden and black types, drying season, EU limits, packing and export markets.",
body='''
    <p>Indian raisins (<em>kishmish</em>) are made mostly from Thompson Seedless and similar grapes and are dried in shade, not in the sun. That gives the light green colour Indian raisins are known for, and it is why buyers in the Middle East, Africa, South-East Asia and Eastern Europe buy them.</p>
    <h2>Where Indian raisins come from</h2>
    <ul>
      <li><strong>Sangli and Tasgaon (Maharashtra):</strong> the best-known trading centre. "Sangli Raisins" have had a GI tag since 2016.</li>
      <li><strong>Solapur and Nashik (Maharashtra):</strong> large grape districts; Nashik is better known for fresh table grapes but also dries a share.</li>
      <li><strong>Vijayapura (Bijapur) and Bagalkot (Karnataka):</strong> the second big raisin belt.</li>
    </ul>
    <p>Maharashtra makes most of India's raisins; a 2026 study put its share above 75% of production and most of the exports.</p>
    <h2>Season</h2>
    <p>Grapes for raisins are harvested when sugar is above 22 °Brix and dried in open-sided shade sheds from mid-February to mid-April; drying takes about 10–14 days. New-crop raisins reach cold stores from April, so that is the time to sample. Weather matters: late rains in September and October 2025 hurt quality in Nashik and Sangli, and traders expected firmer prices. See our <a href="/india-crop-calendar/">India crop calendar</a> for other crops.</p>
    <h2>Types you will be offered</h2>
    ''' + table([
        ('Green raisins', 'Dried in shade; natural green to light brown', 'Most common Indian export type'),
        ('Golden raisins', 'Fumigated with sulphur during drying for a bright yellow colour', 'Ask for the sulphur dioxide level'),
        ('Black raisins (Munakka type)', 'Dark, from coloured grapes; used a lot in Ayurveda', 'Usually not sulphured'),
    ], ('Type', 'How it is made', 'Note')) + '''
    <p>Before drying, bunches are usually dipped in a solution of ethyl oleate and potassium carbonate, which helps them dry faster. Grades are then sorted by size, colour, berry uniformity and moisture. Ask suppliers for their own grade sheet and a photo of the actual lot, because grade names are not standardised across packers.</p>
    <h2>Checks for export orders</h2>
    <ul>
      <li><strong>Ochratoxin A:</strong> the EU limit for dried vine fruit is 8 µg/kg (Regulation (EU) 2023/915). Ask for a recent lab report on the lot.</li>
      <li><strong>Sulphur dioxide:</strong> ICAR-NRC for Grapes cites a limit of 2,000 ppm for bleached raisins under EU/OIV rules. Check your own country's limit.</li>
      <li><strong>Pesticide residues:</strong> must be within the importing country's MRLs. Good packers keep spray records.</li>
      <li><strong>Moisture, foreign matter and stems:</strong> check during the <a href="/quality-inspection-india/">pre-shipment inspection</a>.</li>
    </ul>
    <h2>Packing and shipping</h2>
    <p>The usual export pack is a food-grade polythene liner inside a corrugated carton of 5–15 kg; vacuum packs are available. Raisins are stored cold, so ask whether the container will be reefer or dry and book accordingly. The HS code is 0806.20 (dried grapes).</p>
    <h2>Export markets</h2>
    <p>India exported about 46,739 tonnes of raisins worth ₹607.83 crore in 2024-25. Morocco was the largest buyer, followed by markets including Saudi Arabia, Vietnam, Sri Lanka, Malaysia, Romania, the UAE and Russia. Buyers in these countries should also read our guides on <a href="/blog/import-from-india-to-saudi-arabia/">importing to Saudi Arabia</a> and <a href="/blog/import-from-india-to-vietnam/">Vietnam</a>. Other Indian dry fruits worth comparing are <a href="/blog/cashew-grades-w180-w240-w320/">cashews</a> and <a href="/blog/how-to-import-makhana-from-india/">makhana</a>.</p>
    ''' + AGENT + faq(
("Where are raisins made in India?", "Mainly in Sangli, Solapur and Nashik districts of Maharashtra and Vijayapura and Bagalkot in Karnataka. Maharashtra makes most of India's raisins."),
("When is the new raisin crop available in India?", "Grapes are dried from mid-February to mid-April, so new-crop raisins are available from around April. That is the best time to ask for samples."),
("What is the difference between green and golden Indian raisins?", "Green raisins are dried in shade without sulphur. Golden raisins are fumigated with sulphur during drying to get a bright yellow colour, so buyers should check the sulphur dioxide level against their country's limit.")) + sources(
("ICAR-NRC for Grapes: Quality and safe dried grapes (extension folder)", "https://nrcgrapes.icar.gov.in/sites/default/files/publications/NRCG-QualityandSafeDriedGrapes.pdf"),
("International Journal of Agriculture Extension: raisin production and exports study (2026)", "https://www.extensionjournal.com/archives/2026.v9.i10.A.4348"),
("AgroSpectrum: weather disruptions and Maharashtra's raisin trade (22 December 2025)", "https://agrospectrumindia.com/index.php/news/24/33125/from-vineyards-to-vessels-weather-disruptions-ripple-through-maharashtras-raisin-trade.html"),
("EUR-Lex: Regulation (EU) 2023/915 on contaminants in food", "https://eur-lex.europa.eu/eli/reg/2023/915/oj/eng"),
("IP India: registered geographical indications list", "https://www.ipindia.gov.in/storage/uploads/docs-operator/aa9ef4c8-ae0e-4717-9181-52b6a9479b82.pdf"),
note='Figures checked on 11 December 2026. Export figures are DGCIS/APEDA data as cited in the 2026 study above.'),
)

P_(slug="cushion-cover-manufacturers-india", view="blog-cushion-covers",
title="Cushion Cover Manufacturers in India: Clusters, Fabrics and Checks",
seo_title="Cushion Cover Manufacturers in India | Teak & Tide",
desc="Sourcing cushion covers from India: Panipat, Karur, Kannur and Jaipur block print, fabrics, HS 6304, EU REACH limits, US duty in 2026 and how to order.",
crumb="Cushion cover manufacturers in India", eyebrow="Home textiles · Supplier guide",
sub="Which Indian cluster to use for which kind of cushion cover, and what to check before bulk production.",
tag="HOME TEXTILES", mins=6,
short="India's main cushion cover clusters are Panipat in Haryana and Karur in Tamil Nadu for woven cotton and mass-market ranges, Kannur in Kerala for handloom furnishings, and Jaipur, with Sanganer and Bagru, for hand block prints. Covers without filling are classed under HS 6304. EU buyers should check azo dyes against the REACH limit of 30 mg/kg, and US buyers should note the extra 10% duty on Indian goods in force since July 2026.",
cta_t="Looking for cushion cover makers in India?", cta_p="We match your design to the right cluster, get strike-offs and samples, check colour fastness and inspect before shipment.",
cat_href="/textiles/", cat_label="Home textiles we source", wa_text="I want to buy cushion covers from India.",
card="Panipat, Karur, Kannur and Jaipur: which cluster makes which cushion covers, plus HS codes, REACH and US duty.",
body='''
    <p>Cushion covers are one of the easiest home textile products to start with from India: small, light to ship, and made in almost every fabric and technique. The trick is choosing the right cluster, because a Panipat jacquard mill and a Bagru block printer work in completely different ways.</p>
    <h2>The main clusters</h2>
    ''' + table([
        ('Panipat, Haryana', 'Woven and handloom-look cotton, jacquards, chenille, sets for big retailers', 'Supplies chains such as Walmart, Target and Costco'),
        ('Karur, Tamil Nadu', 'Cotton made-ups: table linen, kitchen textiles, mats and sofa and cushion covers', 'Exports about ₹6,000 crore a year, mainly to the US and EU'),
        ('Kannur (Cannanore), Kerala', 'Handloom furnishings woven on pit, dobby and jacquard looms with vat dyes', 'GI tag: Cannanore Home Furnishings'),
        ('Jaipur, Sanganer and Bagru, Rajasthan', 'Hand block printed cotton covers', 'GI tags: Sanganeri and Bagru hand block printing'),
    ], ('Cluster', 'What it makes', 'Note')) + '''
    <p>Embroidered, kantha and jute covers are made in other regions too, and Bhadohi and Panipat are also big for <a href="/blog/rug-dhurrie-manufacturers-india/">rugs and dhurries</a>, so many buyers combine a cushion order with rugs or <a href="/blog/towel-bedsheet-manufacturers-india/">bed linen</a> from the same area.</p>
    <h2>Choosing fabric and finish</h2>
    <ul>
      <li><strong>Cotton canvas or duck:</strong> durable, prints well, most common for printed covers.</li>
      <li><strong>Handloom cotton and slub:</strong> textured look; small irregularities are part of the product, so agree on them in the sample.</li>
      <li><strong>Jute and cotton-jute blends:</strong> natural look, popular for eco ranges; see our <a href="/blog/jute-bag-manufacturers-india/">jute guide</a>.</li>
      <li><strong>Velvet, chenille and polyester blends:</strong> for softer, richer ranges.</li>
      <li><strong>Closure:</strong> zip, envelope or buttons. Ask for concealed zips and check them in inspection; broken zips are a common defect.</li>
    </ul>
    <h2>HS codes</h2>
    <p>Cushion <em>covers</em> fall under heading 6304 (other furnishing articles): 6304.92 for cotton, not knitted; 6304.93 for synthetic fibres; 6304.99 for other materials such as jute; 6304.91 for knitted. A filled cushion is classed under 9404 instead, often at a different duty, so decide early whether you import covers only or filled cushions. Check with our <a href="/hs-code-finder-india/">HS code finder</a>.</p>
    <h2>Compliance checks</h2>
    <ul>
      <li><strong>EU REACH:</strong> textiles must not contain azo dyes that release listed aromatic amines above 30 mg/kg, and nonylphenol ethoxylates are limited to 0.01% in washable textiles.</li>
      <li><strong>Certificates:</strong> buyers often ask for OEKO-TEX testing or GOTS for organic cotton. Ask for the certificate number and check it on the issuer's website.</li>
      <li><strong>Colour fastness and shrinkage:</strong> test washing and rubbing fastness on the bulk fabric, not just the sample, especially for block prints with natural dyes.</li>
      <li><strong>Labels:</strong> fibre content and care labels must follow the rules of your market.</li>
    </ul>
    <h2>Duty in your market</h2>
    <p>Most Indian home textiles go to the US: TEXPROCIL figures show cotton made-ups exports of US$4.62 billion in 2024-25, with the US taking about 56%. Since 24 July 2026 Indian goods pay an extra 10% in the US on top of normal duty, and a higher rate has been proposed (see our <a href="/blog/us-tariffs-on-indian-goods/">US tariffs guide</a>). UK buyers can use the India–UK CETA, in force since July 2026. Check your rate with the <a href="/import-duty-checker/">import duty checker</a>.</p>
    <h2>How an order usually runs</h2>
    <ol>
      <li>Send artwork or reference photos, size, fabric and quantity per design.</li>
      <li>Approve fabric swatches, strike-offs for prints and a sewn sample.</li>
      <li>Bulk production, with photos at cutting and stitching.</li>
      <li>Inspection: measurements, print alignment, zips, stitching, colour against the approved sample, packing and carton marks.</li>
    </ol>
    ''' + AGENT + faq(
("Where are cushion covers made in India?", "Mainly in Panipat (Haryana) and Karur (Tamil Nadu) for woven cotton and retail ranges, Kannur (Kerala) for handloom furnishings, and Jaipur with Sanganer and Bagru (Rajasthan) for hand block prints."),
("What is the HS code for cushion covers?", "Covers without filling are under heading 6304, for example 6304.92 for cotton that is not knitted. Filled cushions are classed under 9404."),
("What should EU buyers test in Indian cushion covers?", "Azo dyes against the REACH limit of 30 mg/kg, nonylphenol ethoxylates, colour fastness and shrinkage. Many buyers also ask for OEKO-TEX test certificates.")) + sources(
("TEXPROCIL: export statistics April 2024 – March 2025", "https://texprocil.org/statistics/1749032920-Export_Statistics_Apr_2024_-March_2025.pdf"),
("The Tribune: tariffs and Panipat's textile exports (16 September 2025)", "https://www.tribuneindia.com/news/haryana/trumps-50-tariffs-shrink-textile-city-panipats-exports"),
("Apparel Resources: Karur textile exporters (7 January 2026)", "https://apparelresources.com/business-news/manufacturing/us-tariffs-force-karur-textile-exporters-cut-working-days-hitting-production-jobs"),
("IP India GI registry: Cannanore Home Furnishings", "https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/144"),
("Development Commissioner (Handicrafts): Bagru hand block print", "https://handicrafts.nic.in/crafts/All_Crafts/Craft_Categories/Textile/Hand_Block_Printing/Bagru_Hand_Block_Print/Bagru_Hand_Block_Printwebpage.html"),
("UN Statistics Division: HS 630499", "https://unstats.un.org/unsd/classifications/Econ/Structure/Detail/EN/2089/630499"),
("WKO: REACH Annex XVII and textiles", "https://www.wko.at/oe/news/reach-a-xvii-echa-exposure-of-consumers-to-chemicals-in-text.pdf"),
("Business Standard: India–US tariff timeline (26 November 2026)", "https://www.business-standard.com/economy/news/india-us-trade-tariffs-trump-trade-deal-sanctions-goods-timeline-duties-126112600186_1.html")),
)
