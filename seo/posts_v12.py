from posts_v7 import faq, AGENT
POSTS = []

def table(rows, head):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="table-scroll"><table class="ledger" style="min-width:560px"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def sources(*items):
    return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + '</ul><p><em>Figures checked on 7 December 2026. Indian export years run April to March (FY2025-26 = April 2025 to March 2026).</em></p>'

TRADE_2027 = '''<h2>Trade rules that shape 2027</h2>
    <ul>
      <li><strong>UK:</strong> the India-UK trade agreement has been in force since 15 July 2026, so many Indian textiles, leather goods and foods can enter the UK at zero duty with a valid origin statement. See <a href="/blog/import-from-india-to-uk-zero-duty/">importing from India to the UK</a>.</li>
      <li><strong>EU:</strong> the EU-India agreement is due to be signed on 16 December 2026 and still has to be ratified. Until it is in force, normal EU duty applies.</li>
      <li><strong>USA:</strong> most Indian goods pay the normal duty plus an extra 10% Section 301 tariff, and a higher rate has been proposed. See <a href="/blog/us-tariffs-on-indian-goods/">US tariffs on Indian goods</a>.</li>
      <li><strong>Others in force:</strong> India's agreements with the UAE, Australia, Japan, ASEAN, the EFTA countries (since 1 October 2025), Oman (since 1 June 2026) and New Zealand (since 20 October 2026).</li>
    </ul>
    <p>Check your exact product code in our <a href="/import-duty-checker/">import duty checker</a>.</p>'''

# ---------------- SPICES ----------------
POSTS.append(dict(
slug="spices-to-import-from-india-2027", view="blog-spices-2027",
title="Best Spices to Import from India in 2027: Demand, Data and Risks",
seo_title="Best Spices to Import from India in 2027 | Teak & Tide",
desc="Which Indian spices to buy in 2027: export data for chilli, cumin, cardamom, turmeric and oleoresins, where demand is rising, and the risks to check.",
crumb="Spices to import in 2027", eyebrow="2027 buyer guide · Spices",
sub="What the latest Spices Board figures say about chilli, cumin, cardamom, turmeric and value-added spice products, and how to buy them safely next year.",
mins=8, tag="SPICES 2027",
short="India is the world's largest spice exporter, shipping about US$4.4 billion in FY2025-26. For 2027, the strongest picks are chilli and cumin for volume, small cardamom and ginger where exports grew fastest, and value-added products such as spice oils, oleoresins and curry powders. Lab testing and price swings are the main risks.",
cta_t="Planning a spice order for 2027?",
cta_p="We find processors near the right trading hub, check samples and lab reports for your market, and inspect before you pay the balance.",
cat_href="/spices/", cat_label="Spices we source",
wa_text="I want to import spices from India in 2027.",
card="Spices Board data on chilli, cumin, cardamom, turmeric and oleoresins, where 2027 demand is moving, and the tests to ask for.",
body='''
    <p>India grows and exports more spices than any other country. That does not mean every spice is a good buy every year. Prices follow the crop, food-safety rules keep tightening, and some products are growing much faster than others. Here is what the latest official data shows, and how I would use it when planning orders for 2027.</p>

    <h2>The big picture</h2>
    <p>In FY2024-25 India exported a record 17.99 lakh tonnes of spices and spice products worth about US$4.72 billion. In FY2025-26 volume dipped to 17.34 lakh tonnes and value to about US$4.43 billion, according to the Spices Board. India still ships to around 180 destinations. Spice exports to the USA fell in FY2025-26 after the new US tariffs, while other markets held up better.</p>
    ''' + table([
        ("Chilli", "27%", "Largest item by value"),
        ("Cumin", "12%", "Gujarat and Rajasthan crop, traded at Unjha"),
        ("Spice oils and oleoresins", "12%", "Value-added, sold to food and flavour makers"),
        ("Small cardamom", "9%", "Fastest growth in FY2025-26"),
        ("Mint products", "8%", "Mostly menthol and mint oils"),
        ("Turmeric", "7%", "Curcumin content drives price"),
        ("Curry powder and paste", "6%", "Retail and private label"),
    ], ("Product", "Share of spice export value, FY2025-26", "Note")) + '''
    <p>Source: Spices Board of India. These items make up more than 90% of India's spice export earnings.</p>

    <h2>Spices worth a close look in 2027</h2>
    <h3>1. Small cardamom</h3>
    <p>Department of Commerce data shows small cardamom exports rising from about US$185 million to about US$413 million in FY2025-26, the biggest jump of any spice. Part of that is price, and cardamom prices are known to swing with the Idukki crop. If you buy cardamom, agree size in millimetres, colour and moisture in writing, and ask for colour-additive and pesticide tests. Our <a href="/blog/cardamom-suppliers-india/">cardamom guide</a> covers grades and auctions.</p>
    <h3>2. Ginger and black pepper</h3>
    <p>Ginger exports rose to about US$143 million and pepper to about US$138 million in FY2025-26. Indian pepper is sold as Malabar and Tellicherry grades, by bulk density. See our <a href="/blog/black-pepper-suppliers-india/">black pepper guide</a>.</p>
    <h3>3. Chilli and cumin: the volume pair</h3>
    <p>Chilli alone is more than a quarter of India's spice exports, and cumin another 12%. These are the spices most buyers start with. Guntur sets the chilli market and Unjha the cumin market. For both, the price you pay depends on grade, colour or purity, and the week you buy. Read the <a href="/blog/red-chilli-suppliers-india/">red chilli</a> and <a href="/blog/cumin-seed-suppliers-india/">cumin</a> guides before you compare quotes.</p>
    <h3>4. Turmeric with tested curcumin</h3>
    <p>Turmeric is 7% of spice exports. Buyers who sell to supplement or premium food brands ask for a stated curcumin level, checked by HPLC on the actual lot, and a lead test. See our <a href="/blog/turmeric-suppliers-india/">turmeric guide</a>.</p>
    <h3>5. Value-added: oleoresins, oils and curry powders</h3>
    <p>Spice oils and oleoresins are 12% of export value, and curry powder and paste another 6%, with curry products growing in FY2025-26. For food manufacturers and private-label brands, buying a finished extract or blend from India can save a processing step at home. Ask the processor for its own sterilisation and grinding, not contract grinding.</p>

    <h2>Where the risks are</h2>
    <ul>
      <li><strong>Food safety:</strong> Salmonella, ethylene oxide, pesticide residues and aflatoxins are the usual reasons for rejected containers. Ask for a lab report on your lot. Our <a href="/blog/how-to-import-spices-from-india/">spice import guide</a> lists the tests.</li>
      <li><strong>Price swings:</strong> a weak monsoon or harvest rain can move cumin or chilli prices within weeks. Use our <a href="/india-crop-calendar/">crop calendar</a> to time contracts.</li>
      <li><strong>Grade confusion:</strong> two "cumin" quotes can be two different products. Put purity, moisture and admixture limits in the contract.</li>
    </ul>
    ''' + TRADE_2027 + '''
    <p>For hubs, grades and packing, read our <a href="/blog/indian-spices-wholesale-bulk/">Indian spices wholesale guide</a>.</p>
    ''' + AGENT + faq(
("Which spice does India export the most?", "Chilli. It made up about 27% of India's spice export value in FY2025-26, followed by cumin and spice oils and oleoresins at about 12% each, according to the Spices Board."),
("Which Indian spice grew fastest in FY2025-26?", "Small cardamom. Department of Commerce data shows its exports rising from about US$185 million to about US$413 million, though part of that rise came from higher prices."),
("Are Indian spices safe to import in 2027?", "Yes, if each lot is tested for your market's limits on Salmonella, ethylene oxide, pesticide residues and aflatoxins, and you buy from a processor that does its own cleaning and sterilisation.")) + sources(
("Spices Board of India: item-wise export of spices", "https://indianspices.com/export/major-itemwise-export"),
("PIB: India's spice exports (May 2025 backgrounder)", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/may/doc202551549001.pdf"),
("IBEF: FY2025-26 spice exports by item (Department of Commerce data)", "https://www.ibef.org/news/india-is-turning-its-spice-legacy-into-big-export-money-cardamom-shipments-cross-us-413-million-as-ginger-pepper-curry-products-also-record-growth"),
("Ministry of Commerce: reply on spice exports 2024-25", "https://www.commerce.gov.in/wp-content/uploads/2026/02/SQ-85.pdf"))))

# ---------------- HERBS ----------------
POSTS.append(dict(
slug="herbs-botanicals-from-india-2027", view="blog-herbs-2027",
title="Herbs and Botanicals to Import from India in 2027",
seo_title="Herbs and Botanicals from India in 2027 | Teak & Tide",
desc="Ashwagandha, moringa, psyllium, henna, curcumin and guar gum: India's 2027 herbal export picture, what buyers ask for and the checks that matter.",
crumb="Herbs and botanicals in 2027", eyebrow="2027 buyer guide · Herbs",
sub="Which Indian herbs and botanical ingredients make sense for 2027, what the official export numbers show, and how to buy them without compliance trouble.",
mins=7, tag="HERBS 2027",
short="India's exports of Ayush and herbal products grew about 6% to roughly US$689 million in FY2024-25. For 2027, the clearest opportunities are ingredients with a strong Indian origin: ashwagandha, moringa, psyllium husk, Sojat henna, turmeric for curcumin and guar gum. Success depends on lab tests, clean documents and label claims that follow your country's rules.",
cta_t="Sourcing herbal ingredients from India?",
cta_p="We shortlist processors, ask for the right certificates and lab reports for your lot, and check the goods before shipment.",
cat_href="/herbs/", cat_label="Herbs we source",
wa_text="I want to source herbs or botanicals from India in 2027.",
card="Ashwagandha, moringa, psyllium, henna, curcumin and guar gum: India's herbal export data and the checks buyers need.",
body='''
    <p>Herbal ingredients are one of the areas where India has a genuine origin advantage. Many of the plants are grown in specific belts of the country, processed in nearby towns and sold to supplement, food, cosmetic and industrial buyers around the world. They also carry more compliance risk than most products, so it pays to know what you are buying.</p>

    <h2>What the numbers say</h2>
    <p>According to the Ministry of Commerce, exports of Ayush and herbal products rose about 6.1%, from about US$649 million in FY2023-24 to about US$689 million in FY2024-25. Herbal ingredients such as psyllium, guar gum and turmeric are also counted in other categories, so the real trade in Indian botanicals is wider than this figure.</p>

    <h2>Herbs and botanicals to consider for 2027</h2>
    ''' + table([
        ('<a href="/blog/ashwagandha-supplier-india/">Ashwagandha</a>', "Root, powder or extract", "Withanolide content, heavy metals, microbial tests"),
        ('<a href="/blog/moringa-powder-suppliers-india/">Moringa</a>', "Leaf powder or tea cut, mostly from Tamil Nadu", "Colour, microbial and heavy metal tests, organic certificate if claimed"),
        ('<a href="/blog/psyllium-husk-suppliers-india/">Psyllium husk</a>', "Husk or powder, processed around Unjha", "Husk purity, powder mesh, microbial tests"),
        ('<a href="/blog/henna-powder-suppliers-india/">Henna</a>', "Hair or body-art grade from Sojat (GI tag)", "Lawsone content, sift, no PPD"),
        ('<a href="/blog/turmeric-suppliers-india/">Turmeric</a>', "Whole, powder or curcumin extract", "HPLC curcumin on your lot, lead test"),
        ('<a href="/blog/guar-gum-suppliers-india/">Guar gum</a>', "Splits or powder, Jodhpur processors", "Viscosity, mesh, food (E412) or industrial grade"),
    ], ("Product", "Forms India sells", "What to specify")) + '''

    <h2>Why demand is moving towards traceable Indian origin</h2>
    <p>Supplement and natural cosmetic brands increasingly want to know where a herb was grown, how it was processed and what is in each lot. That works in favour of Indian suppliers that can show a clear chain from farm belt to processing plant, with lab reports from accredited labs. It works against traders who cannot.</p>

    <h2>What can go wrong</h2>
    <ul>
      <li><strong>Lab results:</strong> heavy metals, microbial counts and pesticide residues are the usual failures. Test your own lot before it ships.</li>
      <li><strong>Claims:</strong> rules on health and medicinal claims differ by country. Keep labels within what your market allows. We do not advise on health claims.</li>
      <li><strong>Adulteration:</strong> some powders are bulked with cheaper material. Ask for identity tests and buy from processors with their own milling.</li>
      <li><strong>Seasonality:</strong> several herbs have one main harvest. Check our <a href="/india-crop-calendar/">crop calendar</a>.</li>
    </ul>
    ''' + TRADE_2027 + AGENT + faq(
("How big are India's herbal exports?", "Exports of Ayush and herbal products were about US$689 million in FY2024-25, up about 6.1% on the year before, according to the Ministry of Commerce. Ingredients such as psyllium, guar gum and turmeric are counted in other categories as well."),
("Which Indian herbs are most in demand for 2027?", "Buyers most often ask for ashwagandha, moringa, psyllium husk, henna, turmeric for curcumin and guar gum, each linked to a specific Indian growing or processing area."),
("What tests should I ask for on Indian herbs?", "Identity, heavy metals, microbial counts and pesticide residues on your actual lot, plus the active marker that matters for the herb, such as withanolides for ashwagandha or lawsone for henna.")) + sources(
("PIB: Ayush Export Promotion Council, export figures 2023-24 and 2024-25", "https://pib.gov.in/PressReleasePage.aspx?PRID=2211272"))))

# ---------------- RICE & GRAINS ----------------
POSTS.append(dict(
slug="rice-grains-seeds-from-india-2027", view="blog-rice-2027",
title="Rice, Grains and Seeds from India in 2027: What the Data Shows",
seo_title="Rice and Grains from India in 2027 | Teak & Tide",
desc="India's 2027 rice and grain picture: basmati and non-basmati export data, price trends, plus sesame and guar, and what importers should check.",
crumb="Rice and grains in 2027", eyebrow="2027 buyer guide · Rice and grains",
sub="Basmati and non-basmati export figures, where Indian rice prices sit against Thailand and Vietnam, and the other grains and seeds worth sourcing.",
mins=7, tag="RICE 2027",
short="India is the world's largest rice exporter. Rice exports hit a record US$12.47 billion in FY2024-25, and in FY2025-26 volumes rose while prices eased. For 2027, Indian non-basmati rice is priced below Thai and Vietnamese rice in APEDA's tracking, and basmati remains a premium product led by the 1121 and 1509 varieties. Sesame and guar are the other strong seed exports.",
cta_t="Buying rice or seeds from India?",
cta_p="We shortlist APEDA-registered exporters, check samples and lab reports against your market's limits, and inspect before loading.",
cat_href="/agricultural-products/", cat_label="Agri products we source",
wa_text="I want to import rice or grains from India in 2027.",
card="Basmati and non-basmati data, Indian vs Thai and Vietnamese prices, plus sesame and guar for 2027.",
body='''
    <p>Rice is India's single biggest agricultural export, and India is the largest rice exporter in the world. For a buyer, that means a lot of supply and a lot of choice, from premium basmati to low-cost parboiled and broken rice. Here is what the latest numbers say for 2027.</p>

    <h2>Rice: the latest figures</h2>
    <p>APEDA reports that India's rice exports reached a record US$12.47 billion in FY2024-25: about US$5.94 billion of basmati and US$6.52 billion of non-basmati, on total volume of about 20.2 million tonnes. In FY2025-26, APEDA data shows about 15.0 million tonnes of non-basmati worth about US$5.86 billion and about 6.5 million tonnes of basmati worth about US$5.67 billion. In short, more rice left India, at lower prices.</p>
    ''' + table([
        ("India 5% broken", "about US$342", "about US$376"),
        ("Thai 5% broken", "about US$403", "about US$415"),
        ("Vietnam 5% broken", "about US$378", "about US$397"),
    ], ("Export price per tonne", "April 2026", "April 2025")) + '''
    <p>Source: APEDA market intelligence dashboard. Prices change weekly, so treat these as a guide to relative position, not a quote.</p>

    <h2>What this means for 2027</h2>
    <ul>
      <li><strong>Non-basmati:</strong> with large stocks and prices below Thai and Vietnamese rice in APEDA's tracking, India is the price leader for parboiled, Sona Masoori, Ponni, IR-64 and similar types. Africa and Asia are the big markets.</li>
      <li><strong>Basmati:</strong> premium and more volatile. APEDA recorded Indian Pusa basmati rising to about US$1,150 a tonne in February 2026. Buy by variety (1121, 1509, 1401), form (raw, steam, sella) and broken percentage. See our <a href="/blog/basmati-rice-exporters-india/">basmati guide</a>.</li>
      <li><strong>Gulf demand:</strong> conflict in West Asia disrupted basmati shipments to some Gulf buyers in 2026. Check shipping routes and war-risk surcharges with your forwarder before you fix prices.</li>
    </ul>

    <h2>Other grains and seeds from India</h2>
    <ul>
      <li><strong>Sesame:</strong> natural and hulled, white and black seed, two crops a year. Each lot needs Salmonella, ethylene oxide and pesticide tests for the EU. See our <a href="/blog/sesame-seed-suppliers-india/">sesame guide</a>.</li>
      <li><strong>Guar gum:</strong> splits and powder from Rajasthan, for food (E412) and industrial use. See the <a href="/blog/guar-gum-suppliers-india/">guar gum guide</a>.</li>
      <li><strong>Psyllium husk:</strong> mostly from north Gujarat and Rajasthan. See the <a href="/blog/psyllium-husk-suppliers-india/">psyllium guide</a>.</li>
    </ul>

    <h2>Checks before you buy</h2>
    <ul>
      <li>APEDA registration of the exporter, and FSSAI licence</li>
      <li>Pesticide residues against your market's limits, especially for the EU and UK</li>
      <li>Moisture, broken percentage, grain length and admixture in the contract</li>
      <li>Fumigation and phytosanitary certificates, and packing that keeps grain dry in transit</li>
    </ul>
    ''' + TRADE_2027 + AGENT + faq(
("How much rice does India export?", "India's rice exports were a record US$12.47 billion in FY2024-25 on about 20.2 million tonnes, according to APEDA. In FY2025-26, volumes were higher but value slightly lower as prices eased."),
("Is Indian rice cheaper than Thai rice?", "In APEDA's April 2026 tracking, Indian 5% broken rice was about US$342 a tonne, against about US$403 for Thai and US$378 for Vietnamese rice. Prices move weekly, so always get a current quote."),
("Which basmati variety should I buy?", "1121 is the most popular extra-long grain, especially in the Gulf, often as golden or white sella. 1509 is a lower-priced alternative and 1401 another common type. Specify the variety, form and broken percentage.")) + sources(
("S&P Global interview with APEDA chairman: FY2024-25 rice exports", "https://www.spglobal.com/energy/en/news-research/latest-news/agriculture/010926-interview-india-eyes-china-singapore-markets-as-it-diversifies-rice-exports-apeda-chairman"),
("APEDA market intelligence: rice dashboard, April 2026", "https://apeda.gov.in/sites/default/files/2026-07/MIC_April_Monthly_dashboard_Rice_280526.pdf"),
("APEDA market intelligence: rice dashboard, February 2026", "https://apeda.gov.in/sites/default/files/2026-04/MIC_February_Monthly_dashboard_Rice_210326.pdf"),
("Tradologie summary of APEDA FY2025-26 rice data", "https://www.tradologie.com/blogs/india-agricultural-exports/"))))

# ---------------- TEA & COFFEE ----------------
POSTS.append(dict(
slug="tea-coffee-from-india-2027", view="blog-tea-coffee-2027",
title="Tea and Coffee from India in 2027: Record Exports and What to Buy",
seo_title="Tea and Coffee from India in 2027 | Teak & Tide",
desc="Indian tea and coffee exports hit records. Assam, Darjeeling and Nilgiri tea, robusta and instant coffee: what to buy in 2027 and what to check.",
crumb="Tea and coffee in 2027", eyebrow="2027 buyer guide · Tea and coffee",
sub="Tea Board and Coffee Board figures for 2025 and FY2025-26, which types are growing, and how to buy Indian tea and coffee for your market.",
mins=7, tag="TEA & COFFEE 2027",
short="Both Indian tea and coffee set export records recently. Tea exports reached about 280 million kg in 2025, with shipments to China more than doubling. Coffee export earnings passed US$2 billion in 2025, led by robusta and instant coffee, and the Coffee Board expects a record crop of about 403,000 tonnes for 2025-26. For 2027, Assam CTC, orthodox teas, robusta and instant coffee are the main opportunities.",
cta_t="Buying Indian tea or coffee?",
cta_p="We shortlist licensed exporters and estates, compare samples and lab reports, and check packing and documents before shipment.",
cat_href="/agricultural-products/", cat_label="Agri products we source",
wa_text="I want to buy tea or coffee from India in 2027.",
card="Record Indian tea and coffee exports, which types are growing, and what to buy for 2027.",
body='''
    <p>India is the world's largest producer of black tea and one of the bigger coffee exporters. Both crops have had strong export years, and both are moving towards more value-added products. Here is the picture going into 2027.</p>

    <h2>Tea: a record year</h2>
    <p>Provisional Tea Board data shows India exported about 280.4 million kg of tea in calendar 2025, up from about 256.2 million kg in 2024, the highest ever. Iraq and the UAE were among the biggest buyers, and exports to China more than doubled to about 16.1 million kg. Exports to the USA fell. In the financial year 2025-26, India exported about 282 million kg worth about US$988 million. Production rose about 5% to about 1,370 million kg in 2025.</p>
    ''' + table([
        ("Assam CTC", "Strong tea bags, milk tea, the largest volume"),
        ("Assam and Nilgiri orthodox", "Loose-leaf and specialty blends"),
        ("Darjeeling", "Small premium origin with a GI tag, rarely used for bulk bags"),
        ("Nilgiri and Dooars", "Often used in blends"),
    ], ("Tea type", "Typical use")) + '''
    <p>See our <a href="/blog/tea-suppliers-india/">tea suppliers guide</a> for regions, auctions and licences.</p>

    <h2>Coffee: higher value, more processing</h2>
    <p>Coffee Board data shows Indian coffee exports of about US$1.8 billion in FY2024-25, up about 40%. In calendar 2025 volume fell about 4.5% to about 3.84 lakh tonnes, but value rose about 22.5% to about US$2.06 billion, helped by higher world prices. Robusta and instant coffee led the growth, and Italy, Russia and Germany were the top destinations. The Coffee Board's post-blossom estimate for 2025-26 is a record crop of about 403,000 tonnes.</p>
    <ul>
      <li><strong>Robusta:</strong> the main export bean, from Karnataka, Kerala and Tamil Nadu.</li>
      <li><strong>Instant coffee:</strong> a growing value-added export; India also re-exports instant coffee made from imported beans.</li>
      <li><strong>Arabica:</strong> exports fell sharply in 2025, so check availability early if you need Indian arabica.</li>
    </ul>

    <h2>What to check</h2>
    <ul>
      <li>Tea: Tea Board licence of the seller, the grade and garden or blend, pesticide residues for EU and UK buyers, and whether you buy at auction or direct from the estate.</li>
      <li>Coffee: the Coffee Board registration of the exporter, screen size and defect count for green beans, moisture, and a cupping sample before you commit.</li>
      <li>Both: packing that keeps moisture out on a long sea voyage, and the right HS code. Use our <a href="/hs-code-finder-india/">HS code finder</a>.</li>
    </ul>
    ''' + TRADE_2027 + AGENT + faq(
("How much tea does India export?", "About 280.4 million kg in calendar 2025, a record, according to provisional Tea Board data. In FY2025-26 India exported about 282 million kg worth about US$988 million."),
("Is Indian coffee growing as an export?", "Yes. Export value was about US$1.8 billion in FY2024-25 and about US$2.06 billion in calendar 2025, according to Coffee Board data, with robusta and instant coffee leading."),
("Which Indian tea is best for tea bags?", "Assam CTC is the usual choice for strong tea bags and milk tea. Darjeeling is a small premium origin and is rarely used for bulk tea bags.")) + sources(
("Business Standard: India's tea exports at an all-time high in 2025 (Tea Board data)", "https://www.business-standard.com/industry/news/indias-tea-exports-touch-all-time-high-in-2025-126020900317_1.html"),
("The Hans India: FY2025-26 tea exports, 282.11 million kg worth US$988.13 million", "https://www.thehansindia.com/business/india-remains-worlds-largest-producer-of-black-tea-3rd-largest-tea-exporter-1144912"),
("Business Standard: tea production 2025 (Tea Board)", "https://www.business-standard.com/markets/capital-market-news/tea-exports-spike-9-5-in-2025-output-gains-5-126020900800_1.html"),
("PIB: coffee exports US$1.8 billion in FY2024-25", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251129711101.pdf"),
("DT Next: calendar 2025 coffee exports (Coffee Board data)", "https://www.dtnext.in/news/business/indias-coffee-exports-perk-in-value-volume-drops-board-data"),
("KNN India: Coffee Board 2025-26 crop estimate", "https://knnindia.co.in/news/newsdetails/sectors/exportimports/coffee-exports-jump-266-yoy-to-174-lakh-tonnes-in-early-2026-coffee-board"))))

# ---------------- LEATHER ----------------
POSTS.append(dict(
slug="leather-goods-footwear-from-india-2027", view="blog-leather-2027",
title="Leather Goods and Footwear from India in 2027: Where the Growth Is",
seo_title="Leather Goods and Footwear from India 2027 | Teak & Tide",
desc="India's leather and footwear exports in FY2025-26, the segments that grew, zero UK duty, the EU deal, and what to source from India in 2027.",
crumb="Leather goods in 2027", eyebrow="2027 buyer guide · Leather",
sub="Council for Leather Exports figures, the segments that grew, the trade deals changing duty, and how to source leather products from India next year.",
mins=7, tag="LEATHER 2027",
short="India exported about US$4.75 billion of leather, leather products and footwear in FY2025-26. Overall exports were flat, but leather garments grew about 18%. For 2027, the biggest change is duty: Indian leather goods and footwear now enter the UK at zero duty, and the EU deal is due to be signed in December 2026. India is the second largest exporter of leather garments and the fifth largest of leather goods.",
cta_t="Sourcing leather products from India?",
cta_p="We match you with the right cluster and factory, manage samples and chemical compliance, and inspect stitching, edges and hardware before shipment.",
cat_href="/leather-goods/", cat_label="Leather goods we source",
wa_text="I want to source leather goods from India in 2027.",
card="CLE export data, the segments that grew, zero UK duty and the EU deal: leather sourcing from India for 2027.",
body='''
    <p>Indian leather has a long export history, from Kanpur saddlery to Kolkata wallets and Agra shoes. The sector had a flat year in FY2025-26, but the trade deals coming into force change the maths for 2027, especially for UK and European buyers.</p>

    <h2>The latest figures</h2>
    ''' + table([
        ("Leather footwear", "about US$1.95 bn", "-3%"),
        ("Leather goods", "about US$1.25 bn", "-5%"),
        ("Leather garments", "about US$416 m", "+17.7%"),
        ("All leather, leather products and footwear", "about US$4.75 bn", "-1.7%"),
    ], ("Segment", "FY2025-26 exports", "Change vs FY2024-25")) + '''
    <p>Source: DGCI&amp;S data as reported by the Council for Leather Exports and APLF. In rupee terms the total grew about 2.6%. The Council for Leather Exports says India is the second largest exporter of leather garments, the fifth largest exporter of leather goods and accessories, and the second largest exporter of saddlery and harness. Footwear makes up about 52% of the sector's exports.</p>

    <h2>Why 2027 could be different</h2>
    <ul>
      <li><strong>UK at zero duty:</strong> under the India-UK agreement, Indian leather goods and footwear get zero-duty access. The Council's chairman expects exports to the UK to grow from about US$600-700 million a year to about US$1 billion in the next two and a half years.</li>
      <li><strong>EU deal:</strong> signing is set for 16 December 2026. Once in force, many Indian leather goods and footwear are expected to enter the EU duty-free.</li>
      <li><strong>Council outlook:</strong> the Council for Leather Exports has said exports could reach about US$5.5 billion in 2026-27, helped by the trade deals.</li>
    </ul>

    <h2>What to source, and from where</h2>
    ''' + table([
        ("Wallets and small leather goods", "Kolkata", '<a href="/blog/leather-wallet-belt-manufacturers-india/">Wallets and belts</a>'),
        ("Bags and travel goods", "Kolkata, Kanpur, Chennai, Agra", '<a href="/blog/leather-bag-manufacturers-india/">Leather bags</a>'),
        ("Belts, saddlery and harness", "Kanpur", '<a href="/blog/leather-wallet-belt-manufacturers-india/">Wallets and belts</a>'),
        ("Shoes and boots", "Agra, Kanpur, Chennai, Ambur", '<a href="/blog/leather-shoe-manufacturers-india/">Leather shoes</a>'),
    ], ("Product", "Main clusters", "Our guide")) + '''

    <h2>What to check</h2>
    <ul>
      <li><strong>Chemicals:</strong> chromium VI, azo dyes and other restricted substances under EU REACH and UK rules. Ask for test reports.</li>
      <li><strong>Leather type:</strong> full-grain, top-grain or corrected grain, and the tanning method. Ask whether the tannery is LWG certified if your customers require it.</li>
      <li><strong>Origin paperwork:</strong> to claim zero UK duty, the goods must meet the rules of origin and carry a valid origin statement.</li>
      <li><strong>Inspection:</strong> stitching, edge paint, hardware and colour against the approved sample, before you pay the balance.</li>
    </ul>
    ''' + TRADE_2027 + AGENT + faq(
("How big are India's leather exports?", "About US$4.75 billion in FY2025-26 for leather, leather products and footwear, according to DGCI&amp;S data reported by the Council for Leather Exports, slightly lower than the year before in dollar terms."),
("Do Indian leather goods enter the UK duty-free?", "Yes, under the India-UK agreement in force since 15 July 2026, if the goods meet the rules of origin and carry a valid origin statement."),
("Which Indian city is best for leather wallets?", "Kolkata is the biggest hub for wallets and small leather goods. Kanpur is known for belts and heavy leather, and Delhi NCR has many private-label accessory makers.")) + sources(
("APLF: Indian leather and footwear exports FY2025-26", "https://www.aplf.com/2026/06/04/indian-leather-and-footwear-exports-dip-1-66-to-4-75-billion-in-fy2025-26-despite-global/"),
("Council for Leather Exports: Indian Leather Industry 2026", "https://leatherindia.org/wp-content/uploads/2026/05/INDIAN-LEATHER-INDUSTRY-2026.pdf"),
("Outlook Business: CLE outlook for 2026-27 and UK exports", "https://www.outlookbusiness.com/news/leather-footwear-exports-may-reach-55-bn-in-2026-27-to-get-boost-from-ftas-cle-chairman-juneja"))))

# ---------------- HOME TEXTILES ----------------
POSTS.append(dict(
slug="home-textiles-rugs-from-india-2027", view="blog-hometextiles-2027",
title="Home Textiles and Rugs from India in 2027: Data and Buying Tips",
seo_title="Home Textiles and Rugs from India in 2027 | Teak & Tide",
desc="Towels, bed linen, table linen and rugs from India in 2027: export data, the fastest-growing segments, trade deals, and what to put in your order.",
crumb="Home textiles in 2027", eyebrow="2027 buyer guide · Home textiles",
sub="What official figures say about Indian home textiles and carpets, which segments are growing, and how to buy towels, linen and rugs for 2027.",
mins=7, tag="HOME TEXTILES 2027",
short="India is one of the world's biggest home textile exporters and the largest exporter of handmade carpets. Carpet exports rose from about US$1.39 billion in FY2023-24 to about US$1.54 billion in FY2024-25, and rugs and bed, table and kitchen linen were the fastest-growing home textile segments. For 2027, zero UK duty and the coming EU deal help, while US buyers face extra tariffs.",
cta_t="Buying towels, linen or rugs from India?",
cta_p="We match your order size to the right mill or smaller unit, check certificates and samples, and inspect weight, size and finish before you pay.",
cat_href="/textiles/", cat_label="Textiles we source",
wa_text="I want to buy home textiles or rugs from India in 2027.",
card="Carpet and home textile export data, the fastest-growing segments, and how to buy for 2027.",
body='''
    <p>A large share of the towels, sheets and rugs sold in the US, UK and Europe are made in India. The country has cotton, spinning, weaving and a long tradition of handmade rugs, from Bhadohi to Panipat to Jaipur. Here is what the numbers show going into 2027.</p>

    <h2>The latest figures</h2>
    <ul>
      <li><strong>Carpets:</strong> India's carpet exports were about US$1.54 billion in FY2024-25, up from about US$1.39 billion in FY2023-24. India is the world's largest producer and exporter of handmade carpets.</li>
      <li><strong>Fastest segments:</strong> ICRA reported that carpets and floor coverings and bed, table, toilet and kitchen linen grew about 13% in the first nine months of FY2024-25, faster than other home textile categories.</li>
      <li><strong>Cotton made-ups:</strong> Texprocil data shows cotton made-ups exports grew about 5.6% in FY2024-25.</li>
      <li><strong>FY2025-26:</strong> cotton yarn, fabrics and made-ups were flat (up 0.4% in rupee terms), while man-made yarn, fabrics and made-ups grew 3.6%, according to the Ministry of Textiles. Textile exports to the USA fell after the new US tariffs.</li>
      <li><strong>Global market:</strong> CARE Ratings put the global home textile market at about US$122 billion in 2023 and expects about US$185 billion by 2030, with India's home textile exports at about US$5.7 billion, second to China.</li>
    </ul>

    <h2>What to source, and where</h2>
    ''' + table([
        ("Terry towels, bedsheets", "Solapur, Erode", '<a href="/blog/towel-bedsheet-manufacturers-india/">Towels and bed linen</a>'),
        ("Bed, table and kitchen linen, curtains", "Karur", '<a href="/blog/towel-bedsheet-manufacturers-india/">Towels and bed linen</a>'),
        ("Flat-weaves, dhurries, bath mats, recycled-yarn rugs", "Panipat", '<a href="/blog/rug-dhurrie-manufacturers-india/">Rugs and dhurries</a>'),
        ("Hand-knotted and tufted rugs", "Bhadohi, Mirzapur", '<a href="/blog/rug-dhurrie-manufacturers-india/">Rugs and dhurries</a>'),
        ("Design-led handmade rugs", "Jaipur", '<a href="/blog/rug-dhurrie-manufacturers-india/">Rugs and dhurries</a>'),
        ("Jute bags and jute floor coverings", "Kolkata", '<a href="/blog/jute-bag-manufacturers-india/">Jute bags</a>'),
    ], ("Product", "Main clusters", "Our guide")) + '''

    <h2>What to put in your 2027 order</h2>
    <ul>
      <li><strong>Towels:</strong> GSM, yarn type (ring-spun, combed, zero-twist), pile and border, absorbency and colour fastness.</li>
      <li><strong>Bed linen:</strong> thread count with yarn count and weave, fibre, finish, shrinkage limit and your market's sizes.</li>
      <li><strong>Rugs:</strong> size, material, construction, backing, and child-labour-free certification such as GoodWeave if your customers ask for it.</li>
      <li><strong>Certificates:</strong> OEKO-TEX Standard 100, GOTS for organic claims, and social audits. Check each certificate on the certifier's website.</li>
    </ul>
    ''' + TRADE_2027 + AGENT + faq(
("How much do Indian carpet exports amount to?", "About US$1.54 billion in FY2024-25, up from about US$1.39 billion the year before. India is the largest producer and exporter of handmade carpets."),
("Which Indian home textile products are growing fastest?", "Carpets and floor coverings and bed, table, toilet and kitchen linen grew about 13% in the first nine months of FY2024-25, according to ICRA, faster than other home textile categories."),
("Where are towels made in India?", "Solapur is known for terry towels, Karur for export bed, table and kitchen linen, and Panipat for blankets, bath mats and rugs. Erode also makes towels and bed sheets.")) + sources(
("IBEF: carpet industry in India", "https://www.ibef.org/exports/carpet-industry-in-india.aspx"),
("ICRA: home textiles research summary", "https://www.icra.in/Rating/DownloadResearchSummaryReport?id=6262"),
("Texprocil: cotton textile export statistics April 2024 to March 2025", "https://texprocil.org/statistics/1749032920-Export_Statistics_Apr_2024_-March_2025.pdf"),
("PIB: textile exports FY2025-26", "https://pib.gov.in/PressReleasePage.aspx?PRID=2254367"),
("PIB: textile and apparel exports by commodity and country, 2023-24 to 2025-26", "https://pib.gov.in/PressReleasePage.aspx?PRID=2290322"),
("Fibre2Fashion: CARE Ratings on the global home textile market", "https://fibre2fashion.com/news/textile-news/indian-home-textile-industry-may-grow-by-8-10-in-fy25-care-ratings-298208-newsdetails.htm"))))

# ---------------- HANDICRAFTS ----------------
POSTS.append(dict(
slug="handicrafts-home-decor-from-india-2027", view="blog-handicrafts-2027",
title="Handicrafts and Home Decor from India in 2027: What to Source",
seo_title="Handicrafts and Home Decor from India in 2027 | Teak & Tide",
desc="India's handicraft exports, the wood, metal and decor products growing into 2027, EUDR rules for wood, and the craft clusters to source from.",
crumb="Handicrafts in 2027", eyebrow="2027 buyer guide · Handicrafts",
sub="Official handicraft export figures, which product groups are growing, the 2027 rules that affect wooden goods, and where each craft is made.",
mins=7, tag="HANDICRAFTS 2027",
short="India's handicraft exports were about US$3.9 billion in FY2024-25 including handmade carpets. Excluding carpets, they grew about 6% in rupee terms in FY2025-26. Wooden products are growing while art metalware dipped. For 2027, wood and natural-material decor looks strongest, but European buyers must plan for the EU deforestation rules (EUDR) on wood products.",
cta_t="Sourcing handicrafts or decor from India?",
cta_p="We work with the right craft cluster for your product, manage samples and finishes, and check moisture, packing and paperwork before shipment.",
cat_href="/handicrafts/", cat_label="Handicrafts we source",
wa_text="I want to source handicrafts from India in 2027.",
card="Handicraft export data, growing product groups, EUDR for wooden goods, and the clusters to source from in 2027.",
body='''
    <p>Indian handicrafts are sold in almost every home decor shop in the West, from Moradabad brass to Jodhpur mango-wood furniture to Kolkata jute. It is a sector of small workshops and big exporters side by side, and that makes the choice of supplier more important than in most products.</p>

    <h2>The latest figures</h2>
    <ul>
      <li>The Export Promotion Council for Handicrafts (EPCH) reported total handicraft exports of about ₹33,123 crore (about US$3,918 million) in FY2024-25, including handmade carpets.</li>
      <li>Excluding handmade carpets, handicraft exports rose from about ₹14,945 crore in FY2024-25 to about ₹15,855 crore in FY2025-26, about 6%, according to the Ministry of Textiles.</li>
      <li>EPCH's provisional figures for April-February 2024-25 showed woodwares up about 4.6% in dollar terms to about US$868 million, while art metalware fell about 8.5% to about US$449 million.</li>
      <li>The USA buys about 37% of India's handicrafts, according to a PIB backgrounder, so US tariffs matter for this sector more than most.</li>
    </ul>

    <h2>Products and clusters to consider</h2>
    ''' + table([
        ("Wooden decor, furniture and kitchenware", "Saharanpur, Jodhpur, Channapatna", '<a href="/blog/wooden-handicraft-manufacturers-india/">Wooden handicrafts</a>'),
        ("Brass and metal decor, tableware", "Moradabad", '<a href="/blog/brass-handicrafts-moradabad/">Brass from Moradabad</a>'),
        ("Jute bags and natural-fibre decor", "Kolkata", '<a href="/blog/jute-bag-manufacturers-india/">Jute bags</a>'),
        ("Incense sticks and cones", "Mysore, Bengaluru", '<a href="/blog/incense-stick-manufacturers-india/">Incense sticks</a>'),
        ("Rugs and dhurries", "Bhadohi, Panipat, Jaipur", '<a href="/blog/rug-dhurrie-manufacturers-india/">Rugs and dhurries</a>'),
    ], ("Product", "Main clusters", "Our guide")) + '''

    <h2>Rules to plan for in 2027</h2>
    <ul>
      <li><strong>EUDR (EU deforestation rules):</strong> wood products sold in the EU need due diligence and geolocation of the wood's origin. The current application dates are 30 December 2026 for large companies and 30 June 2027 for small ones. Ask your supplier early for timber source documents.</li>
      <li><strong>USA:</strong> the Lacey Act requires a plant and wood declaration for many wooden goods.</li>
      <li><strong>Moisture and pests:</strong> kiln-dried wood and fumigation or ISPM 15 packing avoid cracks, mould and rejected shipments.</li>
      <li><strong>Food contact:</strong> metal and wooden items that touch food need food-safe linings and finishes, tested for your market.</li>
    </ul>

    <h2>Where to meet suppliers</h2>
    <p>The IHGF Delhi Fair is India's main handicrafts trade fair, with editions planned for 15-19 March and 15-19 October 2027. See our <a href="/trade-fair-calendar-2027/">2027 trade fair calendar</a>.</p>
    ''' + TRADE_2027 + AGENT + faq(
("How big are India's handicraft exports?", "About US$3.9 billion (₹33,123 crore) in FY2024-25 including handmade carpets, according to EPCH. Excluding carpets, exports grew about 6% in rupee terms in FY2025-26."),
("Do Indian wooden products need EUDR paperwork?", "Yes, for the EU. Wood products need due diligence and information on where the wood came from. The current dates are 30 December 2026 for large companies and 30 June 2027 for small ones."),
("Which Indian city is known for brass handicrafts?", "Moradabad in Uttar Pradesh is India's main brass and metal handicraft centre.")) + sources(
("EPCH press release: handicraft exports 2024-25", "https://www.epch.in/sites/default/files/press/release/pr377.pdf"),
("PIB: textile and handicraft exports by commodity, 2023-24 to 2025-26", "https://pib.gov.in/PressReleasePage.aspx?PRID=2290322"),
("EPCH: provisional handicraft export figures 2024-25", "https://www.epch.in/sites/default/files/policies/exportdata.pdf"),
("PIB backgrounder: handicrafts, December 2025", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/dec/doc2025129724401.pdf"))))

# ---------------- APPAREL ----------------
POSTS.append(dict(
slug="clothing-apparel-from-india-2027", view="blog-apparel-2027",
title="Clothing and Apparel from India in 2027: Data, Hubs and Trade Deals",
seo_title="Clothing and Apparel from India in 2027 | Teak & Tide",
desc="India's garment export data, the hubs for knitwear, fashion and block prints, zero UK duty, the EU deal and US tariffs: clothing from India in 2027.",
crumb="Clothing in 2027", eyebrow="2027 buyer guide · Apparel",
sub="What the latest garment export figures show, which Indian hubs make what, and how 2027 trade rules change the cost of clothing from India.",
mins=7, tag="APPAREL 2027",
short="Ready-made garments are India's largest textile export, at about US$15.8 billion in FY2025-26 and growing about 3% in rupee terms. For 2027, Indian clothing gets zero duty in the UK, the India-EFTA agreement is in force, and the EU deal is due to be signed in December 2026, while US buyers face extra tariffs. Tiruppur, Delhi NCR, Jaipur and Ludhiana are the main hubs.",
cta_t="Making clothing in India?",
cta_p="We match your tech pack to the right hub and factory, manage sampling and compliance, and inspect before shipment.",
cat_href="/textiles/", cat_label="Textiles we source",
wa_text="I want to make clothing in India in 2027.",
card="Garment export data, the main Indian clothing hubs, and how 2027 trade deals change costs.",
body='''
    <p>India makes clothing for many of the world's best-known brands and for thousands of small labels. The country can handle everything from basic cotton T-shirts to hand-embroidered dresses. What changes in 2027 is mostly the duty you pay at the other end.</p>

    <h2>The latest figures</h2>
    <ul>
      <li>Ready-made garment exports rose about 2.9% in rupee terms to about ₹1,39,350 crore in FY2025-26, according to the Ministry of Textiles. IBEF puts the dollar figure at about US$15.8 billion, 44% of India's textile and apparel exports.</li>
      <li>Total textile and apparel exports including handicrafts were about US$35.5 billion in FY2025-26.</li>
      <li>Textile and apparel exports to the USA fell from about ₹92,571 crore to about ₹85,910 crore in FY2025-26 after the new US tariffs, while exports grew to more than 100 other countries.</li>
    </ul>

    <h2>Which hub makes what</h2>
    ''' + table([
        ("Tiruppur (Tamil Nadu)", "Knitwear: T-shirts, polos, hoodies, joggers, babywear, innerwear"),
        ("Delhi NCR (Noida, Gurugram, Okhla)", "Women's wear, fashion tops, dresses, embroidery"),
        ("Jaipur (Rajasthan)", "Hand block prints, kurtas, kaftans, resort wear"),
        ("Ludhiana (Punjab)", "Woollen knitwear, sweaters, thermals, winter wear"),
    ], ("Hub", "Strengths")) + '''
    <p>Read our <a href="/blog/clothing-manufacturers-in-india/">clothing manufacturers guide</a> for MOQs, tech packs and how to vet a factory.</p>

    <h2>What 2027 trade rules mean for clothing</h2>
    <ul>
      <li><strong>UK:</strong> Indian clothing can enter at zero duty under the India-UK agreement, with a valid origin statement and if the garments meet the rules of origin.</li>
      <li><strong>EFTA (Switzerland, Norway, Iceland, Liechtenstein):</strong> the India-EFTA agreement has been in force since 1 October 2025.</li>
      <li><strong>EU:</strong> a lot of clothing pays around 12% EU duty today. Signing of the EU-India deal is set for 16 December 2026, and duty cuts apply only once it is ratified and in force.</li>
      <li><strong>USA:</strong> the extra 10% Section 301 tariff applies on top of normal duty. Work out your landed cost before you place orders.</li>
    </ul>

    <h2>What to check</h2>
    <ul>
      <li>A full tech pack, approved fit and pre-production samples</li>
      <li>Fabric and trim tests, colour fastness and shrinkage</li>
      <li>Social audits (BSCI, SMETA) and certificates such as OEKO-TEX or GOTS if you need them</li>
      <li>An AQL inspection before shipment. Use our <a href="/aql-calculator/">AQL calculator</a>.</li>
    </ul>
    ''' + TRADE_2027 + AGENT + faq(
("How much clothing does India export?", "Ready-made garment exports were about ₹1,39,350 crore in FY2025-26, about US$15.8 billion, up about 2.9% in rupee terms, according to the Ministry of Textiles and IBEF."),
("Does Indian clothing enter the UK duty-free?", "Yes, under the India-UK agreement in force since 15 July 2026, if the garments meet the rules of origin and come with a valid origin statement."),
("Where is knitwear made in India?", "Tiruppur in Tamil Nadu is India's knitwear capital, known for T-shirts, polos, hoodies, joggers, babywear and innerwear.")) + sources(
("PIB: textile exports FY2025-26", "https://pib.gov.in/PressReleasePage.aspx?PRID=2254367"),
("PIB: textile and apparel exports by commodity and country", "https://pib.gov.in/PressReleasePage.aspx?PRID=2290322"),
("IBEF: Textiles and Apparel infographic, May 2026", "https://www.ibef.org/uploads/industry/Infrographics/large/Textiles-and-Apparel-Infographic-May-2026.pdf"),
("AP7AM: India-EFTA TEPA in force from 1 October 2025", "https://www.ap7am.com/en/125375/indias-textile-exports-rise-21-pc-to-over-rs-316-lakh-crore-in-fy26"))))
