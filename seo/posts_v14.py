from posts_v7 import faq, AGENT
from posts_v12 import table

def sources(*items, note='Figures checked on 8 December 2026.'):
    return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + f'</ul><p><em>{note}</em></p>'

FOUNDER = ('<h2>Who you will deal with</h2><p>Teak &amp; Tide is run by its founder, Ashu Kumar Dhakre, from Delhi NCR. '
           'He has done sourcing work for buyers through personal contacts since 2023 and started Teak &amp; Tide as an online agency in November 2026. '
           'You talk to him directly, not to a call centre. Buyers who have worked with us can leave a review on our '
           '<a href="https://www.provenexpert.com/en-us/teak-tide-sourcing/" target="_blank" rel="noopener">ProvenExpert profile</a>.</p>')

# =====================================================================
# SERVICE PAGES (competitor roadmap P1)
# =====================================================================
PAGES = []

PAGES.append(dict(
slug="buying-house-in-india", view="lp-buying-house",
seo_title="Buying House in India for Overseas Buyers | Teak & Tide",
desc="What a buying house in India does, how it differs from a trader or a buying agent, and how Teak & Tide works as an independent buying office for importers.",
crumb="Buying house in India", eyebrow="Buying house · India",
h1="Buying house in India: an independent buying office for importers",
sub="Supplier search, price negotiation, samples, production follow-up and inspection, handled on the buyer's side.",
wa_text="I am looking for a buying house in India.",
intro="<p>In the Indian export trade, a <em>buying house</em> is the local office that places and manages orders with factories on behalf of overseas buyers. Big retailers have their own. Smaller importers usually hire an independent one, which is what Teak &amp; Tide is.</p>",
short="A buying house in India is a local team that finds factories, negotiates prices, approves samples, follows production and inspects goods for an overseas buyer. Teak &amp; Tide works as an independent buying house from Delhi NCR: we are not tied to any supplier, we search new suppliers for each requirement, and our service fee starts from 3% of the order value.",
body='''
    <h2>Where the term comes from</h2>
    <p>The term grew up in India's garment and home-textile trade. Clusters such as Delhi NCR, Tiruppur, Bengaluru and Jaipur have many buying houses, because foreign brands needed people on the ground who could deal with dozens of factories, check every stage of production and keep shipments on time. Today the same model is used for spices, herbs, leather goods and handicrafts.</p>
    <h2>Buying house, buying agent or trader?</h2>
    ''' + table([
        ('Buying house', 'Works for the buyer; places orders with factories and supervises them', 'Commission or service fee paid by the buyer'),
        ('Buying agent', 'Usually one person or small team doing the same job on a smaller scale', 'Commission or service fee'),
        ('Trader / exporter', 'Buys from factories and resells to you; works for its own margin', 'Margin hidden in the price'),
        ('Manufacturer', 'Makes the goods; sells its own range', 'Factory price'),
    ], ('Who', 'Who they work for', 'How they are paid')) + '''
    <p>The real difference is whose side they are on. A trader earns more when you pay more. A buying house is paid by you, so it is meant to push the price down and the quality up. Ask any buying house you speak to how it is paid, and whether it also takes money from factories. We do not take commission from suppliers.</p>
    <h2>What our buying house service covers</h2>
    <ul>
      <li><strong>Supplier search:</strong> we look for new suppliers for your exact product instead of pushing a fixed list. A shortlist with quotes usually takes 7–10 days.</li>
      <li><strong>Checks:</strong> GST and IEC, factory video calls or visits, manufacturer or trader. See <a href="/supplier-verification-india/">supplier verification</a> and <a href="/factory-audit-india/">factory audits</a>.</li>
      <li><strong>Negotiation:</strong> price, MOQ, payment terms and delivery dates, in Hindi with the factory and in English with you.</li>
      <li><strong>Samples:</strong> we collect, check and courier samples, and write down the approved specification.</li>
      <li><strong>Production follow-up:</strong> regular updates and photos, so delays are known early.</li>
      <li><strong>Inspection:</strong> <a href="/quality-inspection-india/">pre-shipment inspection</a> using AQL sampling before you pay the balance.</li>
      <li><strong>Documents and shipping:</strong> we check invoice, packing list and certificates, and coordinate with your forwarder. For door delivery see <a href="/ddp-shipping-from-india/">DDP shipping</a>.</li>
    </ul>
    <h2>Who it suits</h2>
    <p>Small and mid-size importers, online brands and wholesalers who buy from India often enough to need a team there, but not often enough to open their own office. If you are just starting, read <a href="/blog/import-from-india-small-budget/">how to import from India on a small budget</a> and our <a href="/low-moq-sourcing-india/">low MOQ sourcing</a> page.</p>
    <h2>How the fee works</h2>
    <p>Our service fee starts from 3% of the order value, depending on the product and order size. To start a search we take a small commitment amount, which is adjusted against the fee later, and refunded if we cannot find a suitable supplier. The full rate card is shared on request. There are no hidden supplier commissions.</p>
    ''' + FOUNDER + faq(
("What is a buying house in India?", "It is a local team that works for overseas buyers: it finds and checks factories, negotiates price and terms, approves samples, follows production and inspects the goods before shipment."),
("Is a buying house the same as a buying agent?", "The job is the same. Buying house is the older trade term, often used for larger offices in the garment trade; buying agent is used for smaller teams or individuals. Both should be paid by the buyer, not the factory."),
("Which products can Teak &amp; Tide handle as a buying house?", "Mainly spices, agricultural products, dry fruits, herbs, leather goods, handicrafts and home textiles, and other categories on request. We search suppliers for each requirement rather than selling from a fixed list.")),
))

PAGES.append(dict(
slug="sourcing-company-in-india", view="lp-sourcing-company",
seo_title="Sourcing Company in India: How to Choose One | Teak & Tide",
desc="What a sourcing company in India does, the types you will find, questions to ask before you hire one, and how Teak & Tide works for overseas importers.",
crumb="Sourcing company in India", eyebrow="Sourcing company · India",
h1="Sourcing company in India: what it does and how to choose one",
sub="An honest guide to the sourcing companies you will meet, and what to ask before you sign.",
wa_text="I am looking for a sourcing company in India.",
intro="<p>Search for a sourcing company in India and you will find agents, trading firms, inspection companies and B2B portals all using the same words. They work in very different ways, and the difference shows up in your price and your risk.</p>",
short="A sourcing company in India finds and checks suppliers for overseas buyers, negotiates the deal and manages quality until shipment. Before hiring one, ask how it is paid, whether it takes supplier commissions, whether it searches new suppliers for your product and who will inspect the goods. Teak &amp; Tide is paid only by the buyer, from 3% of order value.",
body='''
    <h2>The four kinds of "sourcing company"</h2>
    ''' + table([
        ('Independent sourcing agent', 'Searches suppliers for you, negotiates and inspects', 'Fee or commission from the buyer'),
        ('Trading or export house', 'Sells you goods it buys from factories', 'Margin inside the price'),
        ('Inspection company', 'Checks goods or audits factories; does not find suppliers', 'Fee per inspection or audit day'),
        ('B2B portal', 'Lists suppliers who pay to be listed; no checks on your order', 'Supplier subscriptions'),
    ], ('Type', 'What it really does', 'How it earns')) + '''
    <p>None of these is wrong. A trading house can be fine for small mixed orders. An inspection company is useful if you already have a supplier. But if you want someone to find the right factory and stand on your side, you need an independent agent. Our page on <a href="/blog/sourcing-from-india-vs-china/">sourcing from India vs China</a> explains when India is the better choice in the first place.</p>
    <h2>Seven questions to ask before you hire one</h2>
    <ol>
      <li>How are you paid, and do you take any commission from suppliers?</li>
      <li>Do you search new suppliers for my product, or offer from a fixed list?</li>
      <li>Will I get the supplier's name and can I talk to them directly?</li>
      <li>Who inspects the goods, and will I get a written report with photos?</li>
      <li>What happens if the goods fail inspection?</li>
      <li>Which products and regions do you actually know?</li>
      <li>Who is behind the company, and can I check their reviews?</li>
    </ol>
    <p>A good sourcing company answers all seven without hesitating. Our longer guide, <a href="/blog/how-to-choose-a-sourcing-agent-in-india/">how to choose a sourcing agent in India</a>, goes through the red flags too.</p>
    <h2>Our answers</h2>
    <ul>
      <li>We are paid only by the buyer: a service fee from 3% of order value, plus a small commitment amount to start that is adjusted later and refunded if no suitable supplier is found.</li>
      <li>We search new suppliers for each requirement; a shortlist with quotes usually takes 7–10 days.</li>
      <li>You know who the supplier is. We negotiate and manage the order, but nothing is hidden.</li>
      <li>We inspect before you pay the balance, using AQL sampling, and send a photo report. If you want an independent agency such as SGS, Bureau Veritas, Intertek, QIMA or TÜV, we arrange it at your cost.</li>
      <li>Our main categories are <a href="/spices/">spices</a>, <a href="/agricultural-products/">agricultural products</a>, <a href="/dry-fruits/">dry fruits</a>, <a href="/herbs/">herbs</a>, <a href="/leather-goods/">leather goods</a>, <a href="/handicrafts/">handicrafts</a> and <a href="/textiles/">home textiles</a>.</li>
    </ul>
    ''' + FOUNDER + faq(
("What does a sourcing company in India do?", "It finds and checks suppliers for overseas buyers, negotiates price and terms, manages samples and production, and inspects the goods before shipment."),
("How much does a sourcing company in India charge?", "Models differ: some take a commission on the order, some charge fixed fees, and traders add a margin to the price. Teak &amp; Tide charges a service fee from 3% of order value, paid only by the buyer."),
("Is a sourcing company better than buying on a B2B portal?", "A portal only shows suppliers who pay to be listed and does not check your order. A sourcing company checks the supplier and the goods for you, which matters most for first orders and new suppliers.")),
))

PAGES.append(dict(
slug="factory-audit-india", view="lp-factory-audit",
seo_title="Factory Audit in India: Quality & Social | Teak & Tide",
desc="Factory audits in India for overseas buyers: what capability, quality and social audits check, how they work, and when to ask for amfori BSCI or SMETA.",
crumb="Factory audit in India", eyebrow="Factory audit · India",
h1="Factory audit in India before you place the order",
sub="See whether a factory can really make your product, at your quality, on time and in decent working conditions.",
wa_text="I need a factory audit in India.",
intro="<p>A video call shows you a showroom. An audit shows you the factory: the machines, the people, the raw material store and the records. For a first order of any size, it is the cheapest way to avoid a supplier who has promised more than it can deliver.</p>",
short="A factory audit in India is an on-site visit that checks whether a supplier is a real manufacturer with the machines, people, quality controls and working conditions to make your order. Teak &amp; Tide runs capability and quality audits with a photo report, and can arrange recognised social audits such as amfori BSCI or SMETA through accredited auditors when your customers ask for them.",
body='''
    <h2>Three kinds of audit</h2>
    ''' + table([
        ('Capability audit', 'Is it a real factory? Machines, capacity, workforce, which steps are done in-house and which are outsourced', 'Before the first order'),
        ('Quality system audit', 'Incoming material checks, in-line checks, final inspection, records, how complaints are handled; often compared with ISO 9001 practice', 'Before a long-term or large order'),
        ('Social compliance audit', 'Wages, working hours, child labour, safety, fire exits, licences; standard formats such as amfori BSCI, SMETA or SA8000', 'When your retailer or market requires it'),
    ], ('Audit', 'What it checks', 'When it is used')) + '''
    <h2>What we look at on site</h2>
    <ul>
      <li>Company documents: GST registration, IEC, factory licence and any product certificates, checked against the address you were given.</li>
      <li>Production: machines and their condition, number of lines, who works there, and whether key steps are sent to other units.</li>
      <li>Materials: where they come from, how they are stored and tested. For food, hygiene and pest control; for leather, tanning sources.</li>
      <li>Quality control: is there an in-line check, a final check, a record of rejects?</li>
      <li>Working conditions: safety, drinking water, toilets, fire exits, visible child labour or unsafe practice.</li>
      <li>Capacity against your order: can they make your quantity in your time without pushing it to an unknown sub-contractor?</li>
    </ul>
    <p>You get a written report with photos and a clear view: go ahead, go ahead with conditions, or look elsewhere.</p>
    <h2>Recognised social audits</h2>
    <p>Many European and US retailers ask for a recognised social audit. The common ones are <strong>amfori BSCI</strong> (used by many European brands), <strong>SMETA</strong> (the Sedex audit format) and <strong>SA8000</strong> certification. These must be done by accredited audit firms, so we do not issue them ourselves. We help you find out whether a factory already has a valid report, and if not, arrange the audit with an accredited firm at your cost and prepare the factory for it. Our <a href="/ethical-sourcing-india/">ethical sourcing</a> page explains more.</p>
    <h2>Audit, verification or inspection?</h2>
    <p>A <a href="/supplier-verification-india/">supplier verification</a> checks that a company is real and registered, mostly from documents and calls. A factory audit checks the factory itself, on site. A <a href="/quality-inspection-india/">pre-shipment inspection</a> checks your finished goods. For a new supplier we usually suggest all three, at different stages.</p>
    ''' + FOUNDER + faq(
("What is a factory audit?", "An on-site visit that checks whether a supplier really manufactures the product, has the machines, people and quality controls for your order, and treats workers decently. You get a written report with photos."),
("Can Teak &amp; Tide issue an amfori BSCI or SMETA audit?", "No. Those audits must be done by accredited audit firms. We check whether the factory already has a valid report and, if needed, arrange the audit with an accredited firm at your cost."),
("Do I need a factory audit for a small order?", "For a very small trial order a supplier verification and a pre-shipment inspection are often enough. For a first large order, a long-term supplier or a private-label product, an audit is worth it.")),
))

# =====================================================================
# BLOG GUIDES
# =====================================================================
POSTS = []
def P_(**k): POSTS.append({"mins": 7, **k})

P_(slug="import-from-india-to-mexico", view="blog-mexico-import",
title="How to Import from India to Mexico: 2026 Tariffs, IVA and Customs Steps",
seo_title="How to Import from India to Mexico (2026) | Teak & Tide",
desc="Importing from India to Mexico: the 2026 tariff increase for non-FTA countries, 16% IVA, Padrón de Importadores, pedimento, NOM labels and ports.",
crumb="Import from India to Mexico", eyebrow="Mexico buyers · Import guide",
sub="What changed in January 2026, what a Mexican importer needs to register, and how to keep landed cost under control.",
tag="MEXICO IMPORT",
short="Mexico has no trade agreement with India, and since 1 January 2026 it charges higher duties of 5% to 50% on more than 1,300 products from non-FTA countries, including textiles, apparel, footwear and leather goods. On top of duty, most imports pay 16% IVA. The importer must be listed in the Padrón de Importadores and clear goods with a pedimento and a Spanish commercial invoice.",
cta_t="Buying from India for Mexico?", cta_p="We find and check Indian suppliers, approve samples, inspect goods before shipment and make sure your customs broker in Mexico gets complete documents.",
cat_href="/sourcing-agent-in-india/", cat_label="Our sourcing service", wa_text="I want to import from India to Mexico.",
card="The 2026 Mexican tariff increase, 16% IVA, Padrón de Importadores, pedimento and NOM labels, for goods from India.",
body='''
    <p>India sells Mexico cars, machinery, auto parts, garments and chemicals, and Mexican buyers have also been looking at Indian spices, home textiles and handicrafts. The rules changed at the start of 2026, so anyone pricing Indian goods for Mexico needs to start with duty.</p>
    <h2>The 2026 tariff increase</h2>
    <ul>
      <li>From 1 January 2026, Mexico raised import duties to between 5% and 50% on more than 1,300 products from countries it has no free trade agreement with. India is one of them, alongside China, South Korea, Thailand and Indonesia.</li>
      <li>The affected groups include textiles, apparel and footwear, leather goods, furniture, toys, plastics, steel, paper and glass. More than 300 of the products were duty-free before.</li>
      <li>The Global Trade Research Initiative (GTRI) estimated that nearly 75% of India's US$5.75 billion of exports to Mexico would be affected, with garments and made-ups moving from 20–25% to around 35%, and textiles from 10–15% to around 25%.</li>
      <li>Companies in Mexico's IMMEX (maquila) programme were expected to be treated differently, because they import for processing and re-export. Check this with your customs broker.</li>
    </ul>
    <p>The practical point: look up your exact tariff code in Mexico's tariff schedule (TIGIE) before you ask for quotes. Our <a href="/hs-code-finder-india/">HS code finder</a> gives you the first six digits; your broker confirms the Mexican code.</p>
    <h2>Taxes at the border</h2>
    ''' + table([
        ('Import duty', 'Set by the TIGIE code; for many consumer goods from India now 25–35% or more', 'Customs value: transaction value plus freight and insurance to Mexico'),
        ('IVA', '16% on most imports; basic foodstuffs and medicines are zero-rated', 'Customs value plus duty'),
        ('IEPS', 'Only on specific goods such as alcohol, tobacco, sugary drinks and fuels', 'Varies'),
        ('DTA', 'Customs processing fee on each entry (not charged on USMCA goods)', 'Your broker calculates it'),
    ], ('Charge', 'What it is', 'Charged on')) + '''
    <h2>Registration and documents</h2>
    <ul>
      <li><strong>Padrón de Importadores:</strong> every importer must be registered with the tax administration (SAT). Importers of certain sensitive goods, including textiles, apparel and footwear, must also be in a sector registry.</li>
      <li><strong>Customs broker:</strong> most companies clear through a licensed <em>agente aduanal</em>, who files the pedimento.</li>
      <li><strong>Pedimento:</strong> the Mexican import declaration, filed with a commercial invoice in Spanish, the bill of lading, the packing list and any product compliance documents.</li>
      <li><strong>Certificate of origin:</strong> there is no India-Mexico agreement, so it does not lower duty, but customs can still ask where goods were made.</li>
    </ul>
    <h2>Labels and product rules</h2>
    <p>Mexico enforces labelling standards called NOMs. Goods must carry Spanish labels before they are sold, and many importers label before shipment so goods can be cleared smoothly. Common ones are NOM-051 for prepackaged food and NOM-004 for textile and garment labels. Plant products such as spices and seeds may also need phytosanitary requirements set by SENASICA. Ask your supplier for the information early, so labels can be printed in India.</p>
    <h2>Shipping from India</h2>
    <p>Sea freight usually leaves from Nhava Sheva (Mumbai) or Mundra and arrives on Mexico's Pacific coast at Manzanillo or Lázaro Cárdenas, or on the Gulf coast at Veracruz. Pick the port nearest your warehouse, and compare FOB and CIF quotes with our <a href="/incoterms-cost-comparison/">Incoterms cost comparison</a>.</p>
    <h2>What still makes sense from India</h2>
    <p>The increase hits manufactured goods hardest. Products where India is the main origin, such as <a href="/blog/cumin-seed-suppliers-india/">cumin</a>, <a href="/blog/turmeric-suppliers-india/">turmeric</a> and other spices, <a href="/blog/psyllium-husk-suppliers-india/">psyllium husk</a> or <a href="/blog/guar-gum-suppliers-india/">guar gum</a>, are worth pricing first. For textiles and leather, work out the full landed cost with the higher duty before you commit. Spanish-speaking buyers can also read our guides in Spanish, such as <a href="/es/">agente de compras en India</a>.</p>
    ''' + AGENT + faq(
("Does Mexico have a free trade agreement with India?", "No. That is why Indian goods fall under the higher duties Mexico introduced on 1 January 2026 for countries without a trade agreement."),
("What taxes do I pay to import from India to Mexico?", "Import duty set by the tariff code, 16% IVA on most goods, IEPS on a few specific products, and the DTA customs processing fee. Your customs broker calculates them on the pedimento."),
("Do I need to register to import into Mexico?", "Yes. Importers must be listed in the Padrón de Importadores, and importers of goods such as textiles, apparel and footwear must also be in a sector registry.")) + sources(
("STR Trade Report: Mexico to significantly increase import duties as of 1 January", "https://www.strtrade.com/trade-news-resources/str-trade-report/december/mexico-to-significantly-increase-import-duties-as-of-jan-1"),
("Tribune India: Mexico's tariff hike to hit 75% of India's exports (GTRI)", "https://www.tribuneindia.com/news/business/mexicos-tariff-hike-to-hit-75-of-indias-exports-from-january-2026-gtri"),
("PwC India: Mexico announces increase in import tariffs", "https://www.pwc.in/research-insights/news_alert/tax-insights/mexico-government-announces-increase-in-import-tariffs-on-certain-products.html"),
("US trade.gov: Mexico import tariffs (IVA, IEPS, DTA)", "https://trade.gov/knowledge-product/mexico-import-tariffs"),
("US trade.gov: Mexico import requirements and documentation", "https://trade.gov/knowledge-product/mexico-import-requirements-and-documentation")),
)

P_(slug="fenugreek-seed-suppliers-india", view="blog-fenugreek",
title="Fenugreek Seed Suppliers in India: Grades, Regions and Export Checks",
seo_title="Fenugreek Seed Suppliers in India (Methi) | Teak & Tide",
desc="Buying fenugreek seed (methi) from India: Rajasthan and Gujarat crop, cleaned and sortex grades, powder, kasuri methi, specs, lab tests and export data.",
crumb="Fenugreek seed suppliers", eyebrow="Spices · Supplier guide",
sub="Where Indian fenugreek grows, which grades exporters offer, and what to write in your specification.",
tag="SPICES", mins=6,
short="India is the world's largest producer of fenugreek, grown mainly in Rajasthan, then Gujarat and Madhya Pradesh, as a winter crop. Exporters offer machine-cleaned and sortex-cleaned whole seed, powder and dried leaves (kasuri methi). Spices Board data show 18,109 tonnes worth US$17.52 million exported from April to September 2026, down from the year before.",
cta_t="Need fenugreek from India?", cta_p="We find processors in Rajasthan and Gujarat, compare quotes on the same specification, arrange lab tests and inspect before shipment.",
cat_href="/spices/", cat_label="Spices we source", wa_text="I want to buy fenugreek seeds from India.",
card="Where Indian fenugreek grows, the grades on offer, specification points and the latest export figures.",
body='''
    <p>Fenugreek (<em>methi</em> in Hindi) is a small, hard, yellow-brown seed with a bitter, maple-like smell. Most buyers use it in curry powders and spice blends, but it also goes into food supplements, animal feed and fenugreek gum. India grows more of it than any other country.</p>
    <h2>Where it grows</h2>
    <ul>
      <li><strong>Rajasthan</strong> is by far the biggest producer. The Nagaur area is also known for <em>kasuri methi</em>, the dried leaves.</li>
      <li><strong>Gujarat</strong> and <strong>Madhya Pradesh</strong> follow, with smaller crops in Uttarakhand, Tamil Nadu, Punjab and Uttar Pradesh.</li>
      <li>In north India it is a winter (rabi) crop, sown around late October and early November. New crop reaches the markets in spring, so contracts for the year are usually priced from then.</li>
    </ul>
    <p>Our <a href="/india-crop-calendar/">India crop calendar</a> shows the seasons for fenugreek and other seed spices.</p>
    <h2>What exporters offer</h2>
    ''' + table([
        ('Whole seed, machine cleaned', 'Cleaned and graded; the standard grade for blending'),
        ('Whole seed, sortex cleaned', 'Colour-sorted for fewer foreign seeds and damaged grains; asked for by EU and US buyers'),
        ('Fenugreek powder', 'Ground from cleaned seed; check mesh size and microbiology'),
        ('Kasuri methi (dried leaves)', 'For food service and retail packs; check colour and stalk content'),
        ('Split seed and extracts', 'For supplements and industrial users; ask for the technical data sheet'),
    ], ('Form', 'Notes')) + '''
    <h2>What to put in your specification</h2>
    <ul>
      <li>Purity (for example 99% or 99.5%), foreign matter and admixture limits.</li>
      <li>Moisture limit and seed colour.</li>
      <li>Microbiology for powder: Salmonella absent, plus your limits for yeast, mould and E. coli.</li>
      <li>Pesticide residues to your market's limits (EU MRLs are the strictest) and, for powder, aflatoxin.</li>
      <li>Packing: bag type, net weight, and whether you need private-label retail packs.</li>
    </ul>
    <p>Fenugreek is normally classified under HS 0910.99 (other spices). Check your exact code with the <a href="/hs-code-finder-india/">HS code finder</a> and the duty in your country with the <a href="/import-duty-checker/">import duty checker</a>.</p>
    <h2>Export trend</h2>
    <p>Spices Board figures show India exported 18,109 tonnes of fenugreek worth about US$17.52 million in April–September 2026, against 24,267 tonnes worth US$21.04 million in the same months of 2025. When volumes fall like this, prices tend to firm up, so it pays to fix quality and price in writing before the new crop.</p>
    <h2>How we help</h2>
    <p>We find processors rather than middlemen, ask each one to quote on the same specification, collect samples, and arrange lab tests at an accredited lab before shipment. For more spice guides see <a href="/blog/how-to-import-spices-from-india/">how to import spices from India</a>, <a href="/blog/cumin-seed-suppliers-india/">cumin seed suppliers</a> and <a href="/blog/coriander-seed-suppliers-india/">coriander seed suppliers</a>.</p>
    ''' + AGENT + faq(
("Where is most fenugreek grown in India?", "In Rajasthan, followed by Gujarat and Madhya Pradesh. It is a winter crop in north India, sown around late October and early November."),
("What is the difference between machine-cleaned and sortex fenugreek?", "Both are cleaned and graded. Sortex seed also goes through a colour sorter, which removes more foreign seeds and damaged grains, so it is usually asked for by buyers with strict import standards."),
("What tests should I ask for when buying fenugreek from India?", "Purity, moisture and foreign matter for all grades; for powder add microbiology such as Salmonella. Pesticide residues should be tested to your market's limits, and aflatoxin for powder.")) + sources(
("Spices Board India: export of spices, April–September 2026 vs 2025", "https://indianspices.com/sites/default/files/estimated%20export%20of%20spices%20for%20march%202026.pdf"),
("Fenugreek production in India (growing states and seasons)", "https://en.wikipedia.org/wiki/Fenugreek_production_in_India")),
)

P_(slug="coriander-seed-suppliers-india", view="blog-coriander",
title="Coriander Seed Suppliers in India: Grades, Regions and What to Check",
seo_title="Coriander Seed Suppliers in India (Dhaniya) | Teak & Tide",
desc="Buying coriander seed (dhaniya) from India: Rajasthan and MP crop, Eagle and Badami grades, split and powder, specs, lab tests and export data.",
crumb="Coriander seed suppliers", eyebrow="Spices · Supplier guide",
sub="The growing belt, the trade grades you will see on quotes, and how to compare suppliers fairly.",
tag="SPICES", mins=6,
short="Most Indian coriander seed comes from Rajasthan and Madhya Pradesh, where it is a winter crop harvested around March. Quotes use trade grades such as Eagle (greener, bolder seed) and Badami (brownish seed), plus split and powder forms. Spices Board data show 26,704 tonnes worth US$44.13 million exported from April to September 2026.",
cta_t="Need coriander seed from India?", cta_p="We compare processors in Rajasthan and Madhya Pradesh on the same grade, arrange lab tests and inspect before shipment.",
cat_href="/spices/", cat_label="Spices we source", wa_text="I want to buy coriander seeds from India.",
card="Coriander seed from India: growing belt, Eagle and Badami grades, specs and the latest export figures.",
body='''
    <p>Coriander seed (<em>dhaniya</em>) is one of the biggest seed spices in Indian trade. India uses most of its own crop, so export prices move with the domestic market, and a buyer who understands the grades gets far better quotes.</p>
    <h2>Where it grows</h2>
    <ul>
      <li><strong>Rajasthan</strong> (the Kota, Baran and Jhalawar belt) and <strong>Madhya Pradesh</strong> (around Guna) are the two key producing states. Gujarat grows a smaller crop.</li>
      <li>Ramganj Mandi in Kota district is one of the best-known coriander trading markets in India, and many exporters buy there.</li>
      <li>It is a winter (rabi) crop. Harvest runs through about March, and weather at that time decides colour and quality for the year.</li>
    </ul>
    <h2>Grades you will see on quotes</h2>
    ''' + table([
        ('Eagle', 'Greener, bolder, well-coloured seed; the premium grade for retail and seasoning'),
        ('Badami', 'Brownish seed; cheaper, used for grinding and blends'),
        ('Parrot / single and double parrot', 'Greener selections; names vary between traders, so ask for photos and a sample'),
        ('Split (dal)', 'Split seed, often quoted as "Eagle split" with a purity such as 98%'),
        ('Powder', 'Ground from cleaned seed; check colour, mesh and microbiology'),
    ], ('Grade or form', 'What it means')) + '''
    <p>Trade names are not formal standards. Two suppliers can mean slightly different things by "Eagle", so always agree purity, colour and a reference sample in writing.</p>
    <h2>What to put in your specification</h2>
    <ul>
      <li>Grade and colour, with a sealed reference sample.</li>
      <li>Purity (98%, 99% or 99.5%), split seed and foreign matter limits.</li>
      <li>Moisture limit, and machine or sortex cleaning.</li>
      <li>Pesticide residues to your market's limits; Salmonella and other microbiology for powder.</li>
      <li>HS code: 0909.21 for whole seed, 0909.22 for crushed or ground. Check yours with the <a href="/hs-code-finder-india/">HS code finder</a>.</li>
    </ul>
    <h2>Export trend</h2>
    <p>Spices Board figures show 26,704 tonnes of coriander exported in April–September 2026, worth about US$44.13 million, against 33,025 tonnes worth US$40.06 million a year earlier. Fewer tonnes but more dollars means prices were higher. Other origins, such as Egypt, often sell cheaper, so Indian coriander is usually chosen for colour and aroma rather than price.</p>
    <h2>How we help</h2>
    <p>We collect quotes from several processors on one specification, get samples photographed and couriered, arrange lab testing and inspect at loading. Related guides: <a href="/blog/fenugreek-seed-suppliers-india/">fenugreek seed suppliers</a>, <a href="/blog/cumin-seed-suppliers-india/">cumin seed suppliers</a> and <a href="/blog/indian-spices-wholesale-bulk/">Indian spices wholesale</a>.</p>
    ''' + AGENT + faq(
("Which Indian states grow the most coriander seed?", "Rajasthan and Madhya Pradesh are the two key producing states, with a smaller crop in Gujarat."),
("What is the difference between Eagle and Badami coriander?", "Eagle is greener, bolder seed and sells at a premium; Badami is brownish seed used mostly for grinding and blends. Trade names vary, so agree a reference sample."),
("What is the HS code for coriander seed?", "0909.21 for whole coriander seed and 0909.22 for crushed or ground seed. Your importing country adds its own extra digits.")) + sources(
("Spices Board India: export of spices, April–September 2026 vs 2025", "https://indianspices.com/sites/default/files/estimated%20export%20of%20spices%20for%20march%202026.pdf"),
("Commodity Board: Indian coriander rally (producing states, grades), March 2026", "https://commodity-board.com/indian-coriander-rally-tightens-global-supply-and-lifts-reference-prices/")),
)
