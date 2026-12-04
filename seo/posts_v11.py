from posts_v7 import faq, AGENT
POSTS = []

EU_DEAL = '<p>The EU and India concluded talks on a free trade agreement in January 2026, and signing is planned for December 2026. It then has to be ratified, so until it enters into force the normal TARIC rate applies on your import date. Once it is in force, many Indian textiles, leather goods and footwear are expected to enter the EU duty-free.</p>'

# ---------------- COUNTRY GUIDES ----------------
POSTS.append(dict(
slug="import-from-india-to-sweden", view="blog-sweden-import",
title="How to Import from India to Sweden: EORI, Duty, VAT and Labels",
seo_title="How to Import from India to Sweden (2026) | Teak & Tide",
desc="Importing from India to Sweden: EORI from Tullverket, EU duty, 25% VAT and the 6% food rate to 2027, import VAT on the VAT return, and Gothenburg routes.",
crumb="Import from India to Sweden", eyebrow="Sweden buyers · Import guide",
sub="What a Swedish company registers, how import VAT works with Skatteverket, and how containers from India reach Gothenburg.",
mins=7, tag="SWEDEN IMPORT",
cta_t="Buying from India for Sweden?",
cta_p="We shortlist and verify Indian suppliers, manage samples, inspect before shipment and check that the papers match what your Swedish customs agent needs.",
cat_href="/sourcing-from-india-for-european-buyers/", cat_label="Sourcing for European buyers",
wa_text="I want to import from India to Sweden.",
card="EORI from Tullverket, 25% VAT and the temporary 6% food rate, import VAT on the VAT return, and routes to Gothenburg.",
body='''
    <p>Swedish buyers tend to be specific. Home textile and interior brands want organic or certified cotton and clean chemistry. Food importers want spices and rice with lab reports that pass EU limits. Design shops buy Indian rugs, jute, leather and handmade decor. Sweden is in the EU, so duty and most product law are EU rules, but VAT, the language on labels and the tax authority you deal with are Swedish.</p>

    <h2>1. Get an EORI number from Tullverket</h2>
    <p>Any business importing from outside the EU needs an <strong>EORI number</strong>. In Sweden it is issued by <strong>Tullverket</strong> (Swedish Customs). For a Swedish company it is usually based on the organisation number. Your customs agent cannot lodge the declaration without it, so sort it out before your first shipment leaves India.</p>

    <h2>2. Look up the EU duty rate</h2>
    <p>Duty is the same across the EU and is listed in the <strong>TARIC</strong> database by product code. Many spices and raw materials are zero or low. A lot of clothing pays around 12%. Rugs, home textiles and leather goods each have their own rates, so check the exact code, not the category. Our <a href="/import-duty-checker/">import duty checker</a> gives a first idea.</p>
    ''' + EU_DEAL + '''

    <h2>3. Swedish VAT and how it is paid</h2>
    <p>The standard VAT rate in Sweden is <strong>25%</strong>. Food is normally <strong>12%</strong>, but a temporary cut puts most food at <strong>6%</strong> from 1 April 2026 to 31 December 2027. So a container of Indian rice, tea or spices is taxed at 6% during that window, while towels, rugs, clothing and leather bags pay 25%. VAT is worked out on the customs value plus duty and transport costs to the destination in Sweden.</p>
    <p>The useful part for cash flow: if your business is registered for Swedish VAT, you do not pay import VAT to Tullverket at the border. You report it to <strong>Skatteverket</strong> in your normal VAT return, for the period in which Tullverket issued the customs decision, and deduct it there as input VAT. Businesses that are not VAT-registered pay it to Tullverket instead.</p>

    <h2>4. Product rules that catch Indian goods</h2>
    <ul>
      <li><strong>Food and spices:</strong> the Swedish Food Agency (Livsmedelsverket) enforces EU limits on pesticides, aflatoxins and ethylene oxide. Test a sample from your own lot before it ships.</li>
      <li><strong>Labels:</strong> mandatory food information must be in Swedish. Give your Indian packer the final artwork and approve a printed proof.</li>
      <li><strong>Textiles and leather:</strong> fibre composition labels, and REACH limits on azo dyes, nickel and chromium VI in leather. Many Swedish brands also ask for OEKO-TEX or GOTS certificates, which is a commercial demand rather than a legal one.</li>
      <li><strong>Electricals, toys, cosmetics:</strong> CE marking or the EU cosmetics notification before sale.</li>
    </ul>

    <h2>5. Shipping from India to Sweden</h2>
    <p>The <strong>Port of Gothenburg</strong> is Scandinavia's largest port and handles most Swedish container traffic. Containers from Nhava Sheva, Mundra or Chennai usually reach it after transhipment at a North European hub such as Rotterdam, Antwerp or Hamburg, or on a service that calls Gothenburg directly. Ask your forwarder for a through rate to Gothenburg, or to Stockholm or Helsingborg if that is closer to your warehouse. Air freight into Stockholm Arlanda suits samples and small urgent lots. The <a href="/free-tools/">CBM and landed cost calculators</a> help you compare.</p>

    <h2>6. Check the supplier before paying</h2>
    <p>Verify GST registration and the Import Export Code, see the factory on a live video call, approve a pre-production sample and pay the balance only after a <a href="/quality-inspection-india/">pre-shipment inspection</a>. Our <a href="/blog/how-to-find-suppliers-in-india/">guide to finding suppliers in India</a> goes step by step. If you also sell in neighbouring markets, see the <a href="/blog/import-from-india-to-germany/">Germany</a> and <a href="/blog/import-from-india-to-netherlands/">Netherlands</a> guides.</p>
    ''' + AGENT + faq(
("What VAT do I pay on goods imported from India into Sweden?", "Most goods are taxed at 25%. Food is normally 12%, but it is temporarily 6% from 1 April 2026 to 31 December 2027. VAT is charged on the customs value plus duty and transport to the destination in Sweden."),
("Do Swedish importers pay import VAT at customs?", "Not if they are registered for Swedish VAT. They report the import VAT to Skatteverket in their VAT return and deduct it there. Importers who are not VAT-registered pay it to Tullverket."),
("Which port do containers from India use for Sweden?", "Mostly the Port of Gothenburg, often after transhipment at Rotterdam, Antwerp or Hamburg. Your forwarder can quote a through rate to Gothenburg or to another Swedish port near your warehouse."))))

POSTS.append(dict(
slug="import-from-india-to-vietnam", view="blog-vietnam-import",
title="How to Import from India to Vietnam: AIFTA Duty, VAT and Food Rules",
seo_title="How to Import from India to Vietnam (2026) | Teak & Tide",
desc="Importing from India to Vietnam: ASEAN-India FTA duty with C/O Form AI, 10% VAT and the 8% cut to end-2026, food inspection, plant quarantine and ports.",
crumb="Import from India to Vietnam", eyebrow="Vietnam buyers · Import guide",
sub="How the ASEAN-India agreement lowers duty, and the VAT, food safety and quarantine steps a Vietnamese importer goes through.",
mins=7, tag="VIETNAM IMPORT",
cta_t="Buying from India for Vietnam?",
cta_p="We find Indian suppliers, check samples and lab reports with you, inspect before shipment and make sure the Form AI and phytosanitary papers are right.",
cat_href="/sourcing-agent-in-india/", cat_label="Our sourcing service",
wa_text="I want to import from India to Vietnam.",
card="ASEAN-India FTA and Form AI, 10% VAT and the temporary 8% rate, food inspection, plant quarantine and ports.",
body='''
    <p>Vietnam buys a wide range of goods from India: frozen buffalo meat, seafood for re-processing, cotton and yarn, maize, chemicals, pharmaceuticals, steel and a growing share of spices, rice and other food. Much of it goes into Vietnam's own factories and export processing. Because both sides are in the ASEAN-India trade agreement, the certificate of origin matters as much as the price.</p>

    <h2>1. Use the ASEAN-India FTA (AIFTA)</h2>
    <p>Under the ASEAN-India Trade in Goods Agreement, Vietnam cut tariffs to zero on 71% of tariff lines from 2018, rising to about 90% of lines by 2024. Around 10% of lines carry no tariff cut at all, including items such as fertiliser, steel and cars. To get the preferential rate, the shipment needs a <strong>certificate of origin Form AI</strong>, which your Indian supplier applies for before the goods leave. Without it, Vietnam's normal rate applies. The agreement is under review by both sides, so check the rate for your exact HS code with your broker before you agree a price.</p>

    <h2>2. VAT on imports</h2>
    <p>Vietnam charges VAT at import on the dutiable value plus duty. The standard rate is <strong>10%</strong>, and a 5% rate covers a list of essential goods. A temporary 2-point cut brings many goods that would pay 10% down to <strong>8%</strong> from 1 July 2025 to 31 December 2026. Some sectors are left out of the cut, so confirm the rate for your product on your import date. Goods subject to special consumption tax also pay that tax at import.</p>

    <h2>3. Food: state inspection and self-declaration</h2>
    <ul>
      <li><strong>Food safety:</strong> under Decree 15/2018/ND-CP, most imported food goes through state food safety inspection at the border, under a simplified, normal or tightened method. Many pre-packaged products also need a product self-declaration filed by the Vietnamese importer before import.</li>
      <li><strong>Plant quarantine:</strong> spices, grains, pulses, seeds and other plant products need a <strong>phytosanitary certificate</strong> from India and are checked by Vietnam's plant protection authority. Some fresh produce can only be imported after a pest risk analysis has been completed for that product and country.</li>
      <li><strong>Labels:</strong> goods sold in Vietnam need Vietnamese labels. Importers often add a sub-label after arrival, but agree this in advance.</li>
    </ul>
    <p>A clean pre-shipment lab report on pesticides, aflatoxins and microbes reduces the risk of a lot being held at the port.</p>

    <h2>4. Shipping from India to Vietnam</h2>
    <p>For the south, cargo lands at <strong>Cat Lai</strong> in Ho Chi Minh City or the deep-water <strong>Cai Mep-Thi Vai</strong> terminals. For the north, it goes to <strong>Hai Phong</strong>. Sea services run from Chennai, Nhava Sheva, Mundra and Kolkata, often via Singapore or Port Klang. Air freight into Tan Son Nhat or Noi Bai suits samples. If you also buy for Malaysia or Singapore, see our <a href="/blog/import-from-india-to-malaysia/">Malaysia</a> and <a href="/blog/import-from-india-to-singapore/">Singapore</a> guides.</p>

    <h2>5. Paperwork checklist</h2>
    <p>Commercial invoice, packing list, bill of lading, Form AI, phytosanitary certificate for plant products, health certificate for meat or seafood, and a certificate of analysis per lot. Our <a href="/import-documents-checklist/">import documents checklist</a> lets you tick them off per shipment, and the <a href="/hs-code-finder-india/">HS code finder</a> is a quick first check on classification.</p>

    <h2>6. Check the supplier</h2>
    <p>Confirm GST, the Import Export Code and product licences such as FSSAI for food or Spices Board registration for spices. See the plant on a live video call, test a sample from the real lot and inspect before you pay the balance. Our <a href="/blog/how-to-find-suppliers-in-india/">supplier verification guide</a> explains each step.</p>
    ''' + AGENT + faq(
("Is there a free trade agreement between India and Vietnam?", "Yes. Both are part of the ASEAN-India Trade in Goods Agreement. Vietnam has removed tariffs on about 90% of tariff lines for Indian goods. You need a certificate of origin Form AI for each shipment to claim the lower rate."),
("What VAT rate applies to imports into Vietnam?", "The standard rate is 10%, with 5% for a list of essential goods. Many goods that normally pay 10% are taxed at 8% from 1 July 2025 to 31 December 2026 under a temporary cut, but some sectors are excluded."),
("Do Indian spices need a phytosanitary certificate for Vietnam?", "Yes. Plant products such as spices, grains, pulses and seeds need a phytosanitary certificate from India and go through plant quarantine in Vietnam, as well as food safety inspection."))))

POSTS.append(dict(
slug="import-from-india-to-israel", view="blog-israel-import",
title="How to Import from India to Israel: Duty, 18% VAT and Standards",
seo_title="How to Import from India to Israel (2026) | Teak & Tide",
desc="Importing from India to Israel: customs duty and the India-Israel FTA talks, 18% VAT, the EU-standards import reform, food release and Haifa or Ashdod.",
crumb="Import from India to Israel", eyebrow="Israel buyers · Import guide",
sub="What Israeli importers pay, how the new European-standards route works, and how goods move from India to Haifa and Ashdod.",
mins=7, tag="ISRAEL IMPORT",
cta_t="Buying from India for Israel?",
cta_p="We find and vet Indian suppliers, approve samples with you, inspect before shipment and line up the certificates your Israeli customs broker will ask for.",
cat_href="/sourcing-agent-in-india/", cat_label="Our sourcing service",
wa_text="I want to import from India to Israel.",
card="Customs duty and the India-Israel FTA talks, 18% VAT, the European-standards reform, food release and ports.",
body='''
    <p>India and Israel trade more every year. Israeli companies buy Indian rice, spices, sesame, pulses, textiles and home linen, leather goods, chemicals, gems and engineering parts. Israel has opened its market over the last two years by accepting European standards for many products, which makes it simpler to import goods that are already made to EU rules.</p>

    <h2>1. Customs duty and the trade talks</h2>
    <p>There is no free trade agreement between India and Israel in force yet. The two countries signed the terms of reference for FTA talks in November 2025 and held negotiating rounds in New Delhi in February and July 2026, so a deal may come, but until it is signed and in force Israel's normal customs tariff applies. Israel has cut or removed duty on many consumer and food items in recent years, and some goods also pay <strong>purchase tax</strong>. Look up your exact code in the Israel Tax Authority's customs tariff, or ask your broker, before you agree a price.</p>

    <h2>2. VAT</h2>
    <p>Israel's VAT rate is <strong>18%</strong>, up from 17% since 1 January 2025. It is charged at import on the value of the goods plus duty and other import taxes. A registered business normally recovers it as input VAT.</p>

    <h2>3. The "What's good for Europe is good for Israel" reform</h2>
    <p>From 1 January 2025 Israel lets importers bring in many non-food products on the basis that they comply with the relevant EU rules, including REACH for chemicals, low-voltage and EMC rules for electricals, personal protective equipment and, in phases, toys and food contact materials. The older routes based on Israeli or other international standards still exist. The importer stays responsible for compliance, so ask your Indian supplier for the test reports and declarations behind any EU claim, not just a CE logo on the carton.</p>
    <p>A separate food reform, also in force from 2025, adopts around 40 EU food regulations into Israeli law, covering areas such as labelling, nutrition and health claims and additives. How much of it applies depends on the route your importer chooses.</p>

    <h2>4. Food imports</h2>
    <ul>
      <li><strong>Release:</strong> imported food is released by the Ministry of Health's National Food Service. Plant products such as spices, rice, pulses and sesame also need a <strong>phytosanitary certificate</strong> from India.</li>
      <li><strong>Labels:</strong> food on Israeli shelves carries Hebrew information. Agree with your importer who prepares the Hebrew label and whether it is printed in India or stickered on arrival.</li>
      <li><strong>Kosher:</strong> not a legal requirement for import, but many Israeli retailers and food service buyers want it. Several Indian spice, rice and sesame processors already hold kosher certificates; ask for a valid one for the exact product.</li>
      <li><strong>Lab tests:</strong> test your own lot for pesticides, aflatoxins and microbes before it ships.</li>
    </ul>

    <h2>5. Shipping from India to Israel</h2>
    <p>Most containers go to <strong>Haifa</strong> or <strong>Ashdod</strong> on the Mediterranean. From Nhava Sheva or Mundra the normal route is through the Red Sea and the Suez Canal, but since late 2023 security in the Red Sea has pushed some lines to sail around Africa or to tranship, which adds time and cost. Ask your forwarder about current transit times and war-risk surcharges before you fix delivery dates. The port of Eilat on the Red Sea has seen very little traffic during this period. Air freight into Ben Gurion suits samples.</p>

    <h2>6. Check the supplier</h2>
    <p>Confirm GST, the Import Export Code and product licences, see the factory or plant on a live video call, approve a sample and inspect before the balance payment. Our <a href="/blog/how-to-find-suppliers-in-india/">supplier verification guide</a> and the <a href="/import-documents-checklist/">import documents checklist</a> cover the details. Buying for the Gulf too? See the <a href="/sourcing-from-india-for-uae-buyers/">UAE buyer page</a>.</p>
    ''' + AGENT + faq(
("Does Israel have a free trade agreement with India?", "Not yet. Terms of reference for FTA talks were signed in November 2025 and negotiating rounds were held in 2026, but until an agreement is signed and in force, Israel's normal customs tariff applies to Indian goods."),
("What is the VAT rate on imports into Israel?", "18%, since 1 January 2025. It is charged on the value of the goods plus customs duty and any purchase tax, and registered businesses normally recover it as input VAT."),
("Can I import EU-compliant products from India into Israel?", "For many non-food products, yes. Since 2025 Israel accepts compliance with the relevant EU rules as one route to import. The importer stays responsible, so keep the test reports and declarations that back up the EU compliance."))))

# ---------------- PRODUCT GUIDES ----------------
POSTS.append(dict(
slug="guar-gum-suppliers-india", view="blog-guar-gum",
title="Guar Gum Suppliers in India: Jodhpur, Grades and Viscosity",
seo_title="Guar Gum Suppliers in India: Buyer's Guide | Teak & Tide",
desc="Buying guar gum from India: Rajasthan crop and Jodhpur processors, splits vs powder, viscosity and mesh grades, food (E412) vs industrial use, HS 1302.32.",
crumb="Guar gum suppliers in India", eyebrow="Agri products · Buyer guide",
sub="Where the world's guar comes from, how splits and powder are graded, and what to put in a purchase contract.",
mins=7, tag="GUAR GUM",
cta_t="Looking for a guar gum supplier?",
cta_p="Tell us the grade, viscosity, mesh, packing and quantity. We shortlist processors in Rajasthan and Gujarat, get tested samples and inspect before shipment.",
cat_href="/agricultural-products/", cat_label="Agricultural products we source",
wa_text="I want to source guar gum from India.",
card="Rajasthan crop, Jodhpur processors, splits vs powder, viscosity and mesh grades, food vs industrial use.",
body='''
    <p>India produces about 80% of the world's guar, and most of it comes from one state. APEDA puts India's guar gum exports for 2024-25 at about 4.7 lakh tonnes, worth around US$550 million. The largest share goes to oil and gas drilling, where guar thickens fracturing fluids, but food, pet food, textile printing, paper and explosives makers buy it too. Recent top markets include Germany, the USA, Russia, Norway and China.</p>

    <h2>Where Indian guar comes from</h2>
    <p><strong>Rajasthan</strong> grows about 72% of India's guar, with Gujarat, Haryana and Punjab next. It is a rain-fed monsoon crop: sown in July and August and harvested in October and November, so prices react to the monsoon every year. <strong>Jodhpur</strong> is the main processing hub, and the APEDA product profile describes it as the source of a large share of the world's guar gum. Processing is concentrated in north-west India, so most serious suppliers sit in western Rajasthan or Gujarat.</p>

    <h2>Splits, powder and meal</h2>
    <ul>
      <li><strong>Guar splits:</strong> the seed is split and the germ removed, leaving the endosperm halves. Refined (dehusked) splits are the raw material for powder and for derivative makers abroad.</li>
      <li><strong>Guar gum powder:</strong> milled splits, sold by viscosity and mesh. This is what most buyers mean by "guar gum".</li>
      <li><strong>Derivatives:</strong> modified grades such as hydroxypropyl or carboxymethyl guar for drilling, textiles and personal care.</li>
      <li><strong>Guar meal (churi and korma):</strong> the protein-rich by-product, sold as animal feed.</li>
    </ul>

    <h2>Grades to specify</h2>
    <p>Write the numbers into your contract rather than a trade name:</p>
    <ul>
      <li><strong>Viscosity</strong> in cps, with the test method (for example Brookfield, the spindle, speed, concentration and the time after mixing). India's Agmark grades for guar powder start at a minimum of 3,000 cps for Grade I, 2,000 for Grade II and 1,000 for Grade III. Fast-hydrating drilling grades and food grades are often sold well above that.</li>
      <li><strong>Mesh</strong> (for example 100, 200 or 300 mesh), moisture, ash, protein and acid-insoluble residue.</li>
      <li><strong>Food grade (E412):</strong> microbiology, heavy metals such as lead, and the specification you work to (EU additive rules, FCC or similar). Ask whether the plant is FSSAI-licensed and audited for food.</li>
      <li><strong>Packing:</strong> usually 25 kg multi-wall paper bags with a liner, or jumbo bags for industrial grades.</li>
    </ul>

    <h2>HS code and paperwork</h2>
    <p>Guar gum falls under HS <strong>1302.32</strong> (mucilages and thickeners derived from locust beans or guar seeds). Modified derivatives may classify elsewhere, so confirm the full code in your own tariff with our <a href="/hs-code-finder-india/">HS code finder</a> or your broker. Expect a certificate of analysis per lot, and for food grades a health or free-sale certificate if your market asks for one.</p>

    <h2>Checking the supplier</h2>
    <p>Ask whether you are dealing with the processing plant or a trader, see the milling and lab on a live video call, and have a sample from the actual lot tested for viscosity at an independent lab. Viscosity drops with age and storage, so agree when it is measured. Inspect before the balance payment; our <a href="/quality-inspection-india/">quality inspection page</a> explains how. If you buy other plant gums or fibres, see our guides on <a href="/blog/psyllium-husk-suppliers-india/">psyllium husk</a> and <a href="/blog/best-products-to-import-from-india/">the best products to import from India</a>.</p>
    ''' + AGENT + faq(
("Where is most of India's guar gum produced?", "Rajasthan grows about 72% of India's guar, followed by Gujarat, Haryana and Punjab. Jodhpur in Rajasthan is the main processing centre for splits and guar gum powder."),
("What viscosity should I ask for in guar gum powder?", "It depends on the use. India's Agmark grades start at 3,000 cps for Grade I, and drilling and food grades are often specified higher. Always state the test method, concentration and time after mixing in the contract."),
("What is the HS code for guar gum?", "Guar gum falls under HS 1302.32, mucilages and thickeners derived from locust beans or guar seeds. Modified guar derivatives may classify differently, so confirm with your customs broker."))))

POSTS.append(dict(
slug="tea-suppliers-india", view="blog-tea",
title="Tea Suppliers in India: Assam, Darjeeling, Nilgiri and Auctions",
seo_title="Tea Suppliers in India: Bulk Buyer's Guide | Teak & Tide",
desc="Buying tea from India in bulk: Assam, Darjeeling and Nilgiri, CTC vs orthodox, flushes, auctions vs direct estate buying, Tea Board licences and lab tests.",
crumb="Tea suppliers in India", eyebrow="Agri products · Buyer guide",
sub="How Indian tea is grown, graded and sold, and how an overseas buyer gets the right tea at the right price.",
mins=7, tag="TEA",
cta_t="Looking for an Indian tea supplier?",
cta_p="Tell us the region, type, grade, packing and quantity. We shortlist estates and exporters, arrange tasting samples and check the papers before shipment.",
cat_href="/agricultural-products/", cat_label="Agricultural products we source",
wa_text="I want to source tea from India.",
card="Assam, Darjeeling and Nilgiri, CTC vs orthodox, flushes, auctions vs estates, licences and lab tests.",
body='''
    <p>India is the world's second-largest tea producer and, since 2024, its second-largest exporter after Kenya. Tea Board figures put production at about 1,285 million kg in 2024, and exports that year reached about 255 million kg, a ten-year high. Black tea is about 96% of what India exports. The biggest buyers include the UAE, Iraq, Iran, Russia, the USA and the UK.</p>

    <h2>The main tea regions</h2>
    <ul>
      <li><strong>Assam:</strong> about half of India's tea (around 650 million kg in 2024). Strong, malty black tea, mostly CTC for tea bags and milk tea, plus orthodox leaf.</li>
      <li><strong>Darjeeling:</strong> small hill gardens in West Bengal, only about 5.6 million kg a year. Darjeeling Tea was India's first registered geographical indication (2004), owned by the Tea Board, so only tea grown in the registered gardens can be sold as Darjeeling.</li>
      <li><strong>Nilgiri:</strong> the biggest producer in the south, in Tamil Nadu. Bright, brisk teas that blend well and are popular for iced tea.</li>
      <li><strong>Dooars and Terai</strong> in West Bengal, <strong>Kerala</strong> and smaller areas such as Kangra make up the rest.</li>
    </ul>

    <h2>CTC or orthodox</h2>
    <p><strong>CTC</strong> (crush, tear, curl) tea is processed into small, even granules that brew fast and strong. It suits tea bags, chai and milk tea, and is most of what India drinks and a large part of what it exports to the Middle East. <strong>Orthodox</strong> tea is rolled to keep the leaf more intact and is sold by leaf grade, such as FTGFOP, TGFOP, FOP and BOP, from whole leaf down to broken and fannings. Speciality and European buyers mostly buy orthodox.</p>
    <p>Darjeeling and Assam orthodox are sold by <strong>flush</strong>. In Darjeeling the first flush comes in March and April, the second flush in May and June, then the monsoon and autumn flushes. Prices move a lot between flushes, so say which one you want.</p>

    <h2>Auctions or direct from the estate</h2>
    <p>Much of India's tea is sold through public auctions in centres such as Kolkata, Guwahati, Siliguri, Coonoor, Coimbatore and Kochi, where registered buyers bid on catalogued lots after tasting. An overseas buyer usually buys through an Indian exporter who bids for them, or directly from estates under a private contract. Auctions give price transparency and range; direct buying gives continuity of the same garden and grade. For a private label, a blender-exporter who holds stock and can match your standard is often the practical choice.</p>

    <h2>Licences, tests and HS codes</h2>
    <ul>
      <li><strong>Exporter licence:</strong> anyone exporting tea from India needs a licence from the <strong>Tea Board</strong>, plus the usual GST and Import Export Code. Ask for the licence number.</li>
      <li><strong>Lab tests:</strong> pesticide residues against your market's limits, heavy metals and, for some buyers, anthraquinone. EU and Japanese limits are tight, so test the actual lot.</li>
      <li><strong>HS codes:</strong> green tea is 0902.10 or 0902.20 and black tea 0902.30 or 0902.40, depending on whether the packs hold up to 3 kg or more. Check with our <a href="/hs-code-finder-india/">HS code finder</a>.</li>
      <li><strong>Origin claims:</strong> if you print Darjeeling, Assam or Nilgiri on the pack, keep the supplier's documents proving the origin.</li>
    </ul>

    <h2>Checking the supplier</h2>
    <p>Ask for tasting samples from the actual invoice or lot, not a general sample, and keep a reference sample for the shipment. Check the Tea Board licence, see the warehouse or factory on a live video call and inspect packing before the balance payment. The <a href="/india-crop-calendar/">India crop calendar</a> shows when each flush and season arrives. Tea sits well with other Indian staples such as <a href="/blog/basmati-rice-exporters-india/">basmati rice</a> and <a href="/blog/cardamom-suppliers-india/">cardamom</a> if you buy for an ethnic food range.</p>
    ''' + AGENT + faq(
("Which Indian tea region is best for bulk tea bags?", "Assam CTC is the usual choice for strong tea bags and milk tea, and it is also the largest by volume. Nilgiri and Dooars teas are often used in blends. Darjeeling is a small, premium origin and is rarely used for bulk tea bags."),
("Do I have to buy Indian tea at auction?", "No. Many overseas buyers buy through an Indian exporter who bids at the Kolkata, Guwahati, Coonoor or other auctions on their behalf, while others contract directly with estates or with blender-exporters who hold stock."),
("Does an Indian tea exporter need a licence?", "Yes. Tea exporters need a licence from the Tea Board of India, as well as GST registration and an Import Export Code. Ask for the licence details before you place an order."))))

POSTS.append(dict(
slug="sesame-seed-suppliers-india", view="blog-sesame",
title="Sesame Seed Suppliers in India: Hulled, Natural and EU Tests",
seo_title="Sesame Seed Suppliers in India: Buyer's Guide | Teak & Tide",
desc="Buying sesame seeds from India: natural vs hulled, white and black seed, purity grades, two crops a year, Salmonella and ethylene oxide checks, HS 1207.40.",
crumb="Sesame seed suppliers in India", eyebrow="Agri products · Buyer guide",
sub="How Indian sesame is grown and graded, and what has to be right for the lot to clear customs in Europe and elsewhere.",
mins=7, tag="SESAME",
cta_t="Looking for a sesame seed supplier?",
cta_p="Tell us the type, purity, colour, packing and quantity. We shortlist hulling plants and exporters, get lab-tested samples and inspect before shipment.",
cat_href="/agricultural-products/", cat_label="Agricultural products we source",
wa_text="I want to source sesame seeds from India.",
card="Natural vs hulled, white and black seed, purity grades, two crops a year, Salmonella and ethylene oxide checks.",
body='''
    <p>India has the largest sesame area in the world and is one of its biggest exporters. It produces roughly 7 to 8 lakh tonnes a year and was once the source of about half of Europe's sesame. Bakeries, tahini and halva makers, snack and confectionery companies, oil mills and spice packers buy Indian sesame in Europe, East Asia, the Middle East and the Americas.</p>

    <h2>Where it grows and when</h2>
    <p>Sesame (til) is grown across Gujarat, West Bengal, Rajasthan, Madhya Pradesh, Uttar Pradesh and several other states. Most of the area is a rain-fed <strong>kharif</strong> crop, sown in June and July and harvested in October and November. A smaller irrigated <strong>summer</strong> crop is sown from January to March and harvested from April to June, and is often cleaner with less pest pressure. So India has two main arrivals a year, and quality and price differ between them. Many hulling and sortex plants are in Gujarat.</p>

    <h2>Types to specify</h2>
    <ul>
      <li><strong>Natural (unhulled) white sesame:</strong> cleaned and sorted whole seed, the bulk of the trade.</li>
      <li><strong>Hulled sesame:</strong> the skin removed, bright white, used on buns and for tahini. Ask whether hulling is mechanical or uses chemicals; most European buyers want mechanical.</li>
      <li><strong>Black sesame:</strong> popular in East Asia and for speciality foods.</li>
      <li><strong>Roasted or toasted sesame</strong> and sesame for oil crushing.</li>
    </ul>
    <p>There is no official world grade. Buyers specify <strong>purity</strong> (commonly 99.95% for sortex-cleaned seed, with lower grades for crushing), moisture, oil content, free fatty acid, admixture of other colours and damaged seed. Put the numbers and the test method into the contract.</p>

    <h2>The tests that matter</h2>
    <p>In 2020 EU authorities found ethylene oxide in Indian sesame, which led to large recalls and stricter checks. Exporters had used it to kill Salmonella; it is not allowed on food in the EU. Since then the EU has kept Indian sesame under increased official controls for Salmonella and pesticide residues: as of 2024, about <strong>30%</strong> of shipments are checked at the border. India has not fully regained its old share.</p>
    <ul>
      <li><strong>Salmonella:</strong> test every lot. Many good suppliers now use steam sterilisation instead of chemicals.</li>
      <li><strong>Ethylene oxide and 2-chloroethanol:</strong> required for the EU, and asked for by many other buyers.</li>
      <li><strong>Pesticide residues</strong> against your market's limits, and aflatoxins.</li>
    </ul>

    <h2>HS code and paperwork</h2>
    <p>Sesame seeds fall under HS <strong>1207.40</strong>, whether or not broken. Expect a phytosanitary certificate, a certificate of analysis per lot and, for the EU, the official test report required under the increased controls. Check your code with our <a href="/hs-code-finder-india/">HS code finder</a> and the papers with the <a href="/import-documents-checklist/">import documents checklist</a>.</p>

    <h2>Checking the supplier</h2>
    <p>Ask to see the cleaning, sortex and sterilisation line on a live video call, get the lab reports for recent lots, test a sample from your own lot at an accredited lab and inspect before the balance payment. Our guides on <a href="/blog/how-to-import-spices-from-india/">importing spices from India</a> and <a href="/blog/cumin-seed-suppliers-india/">cumin seed</a> cover the same kind of checks for seed spices.</p>
    ''' + AGENT + faq(
("Is Indian sesame safe to import into the EU?", "Yes, if each lot is tested. Since the 2020 ethylene oxide problem, the EU checks about 30% of Indian sesame shipments for Salmonella and pesticide residues. Test for Salmonella, ethylene oxide and pesticides before shipping."),
("What is the difference between natural and hulled sesame?", "Natural sesame is the whole cleaned seed with its skin. Hulled sesame has the skin removed, giving a whiter seed used on bakery products and for tahini. Ask whether hulling is mechanical, as many buyers do not accept chemical hulling."),
("When is the sesame harvest in India?", "The main kharif crop is harvested in October and November, and a smaller irrigated summer crop from April to June, so Indian sesame arrives twice a year."))))
