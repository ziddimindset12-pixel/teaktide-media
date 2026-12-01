from posts_v7 import faq, AGENT
POSTS = []

EU_DEAL = '<p>The EU and India concluded talks on a free trade agreement in January 2026. It still has to be signed and ratified, and until it enters into force the normal TARIC rate applies on your import date. Once it is in force, many Indian textiles, leather goods and footwear are expected to enter the EU duty-free.</p>'

# ---------------- COUNTRY GUIDES ----------------
POSTS.append(dict(
slug="import-from-india-to-belgium", view="blog-belgium-import",
title="How to Import from India to Belgium: EORI, VAT, ET 14000 and Antwerp",
seo_title="How to Import from India to Belgium (2026) | Teak & Tide",
desc="Importing from India to Belgium: EORI, EU duty, Belgian VAT at 21%, 12% and 6%, the ET 14000 VAT deferral, label languages and shipping to Antwerp-Bruges.",
crumb="Import from India to Belgium", eyebrow="Belgium buyers · Import guide",
sub="Registrations, VAT, label languages and the port most Indian cargo for Belgium arrives at.",
mins=7, tag="BELGIUM IMPORT",
cta_t="Buying from India for Belgium?",
cta_p="We find and verify Indian suppliers, approve samples with you, inspect before shipment and check the papers your Belgian customs agent will ask for.",
cat_href="/sourcing-from-india-for-european-buyers/", cat_label="Sourcing for European buyers",
wa_text="I want to import from India to Belgium.",
card="EORI, Belgian VAT and the ET 14000 deferral, label languages and shipping into Antwerp-Bruges.",
body='''
    <p>Belgium and India have traded for a long time. Antwerp is famous for the diamond trade with Surat and Mumbai, but Belgian importers also buy Indian textiles, home linen, leather goods, spices, rice, chemicals and handicrafts. A lot of goods for France, Germany and the Netherlands also enter the EU through Belgian ports. Duty and most product rules are EU-wide. VAT, the deferral licence and the language rules on labels are Belgian.</p>

    <h2>1. Get an EORI number</h2>
    <p>Every business that imports into the EU needs an <strong>EORI number</strong>. In Belgium it is issued by Belgian Customs, part of the FPS Finance, and is linked to your VAT or enterprise (CBE) number. There is no fee. Your customs agent cannot file the import declaration without it.</p>

    <h2>2. Check the EU duty rate</h2>
    <p>Duty is the same in every EU country and is listed in the EU <strong>TARIC</strong> database by product code. Many spices and raw materials are low or zero. Clothing is often 12%. India gets reduced GSP rates on some lines, but several Indian sectors, including many textiles, pay the full rate.</p>
    ''' + EU_DEAL + '''

    <h2>3. Belgian VAT and the ET 14000 licence</h2>
    <p>Belgium charges VAT on imports at <strong>21%</strong> for most goods and <strong>6%</strong> for basic necessities, which include most food. A middle rate of <strong>12%</strong> covers a few items such as restaurant services. VAT is worked out on the customs value plus duty and transport to the EU border.</p>
    <p>Normally import VAT is paid when the goods are cleared. With an <strong>ET 14000 authorisation</strong> from the FPS Finance, you instead declare the import VAT on your periodic Belgian VAT return and deduct it in the same return, so no cash goes out at the border. It is a postponement, not an exemption. You need a Belgian VAT number (yourself or through a fiscal representative) and an EORI linked to it. For regular containers this makes a real difference to cash flow.</p>

    <h2>4. Labels in the right language</h2>
    <p>Belgium has three official languages, and the rule is regional. Mandatory product information must be in the language of the area where the product is sold: <strong>Dutch</strong> in Flanders, <strong>French</strong> in Wallonia, <strong>German</strong> in the German-speaking area and French plus Dutch in Brussels. If you sell nationally, plan for all three. Ask your Indian supplier to print the final artwork you approve, not their own version.</p>
    <ul>
      <li><strong>Food and spices:</strong> EU limits on pesticide residues, aflatoxins and ethylene oxide apply. Get a lab report on your own lot before it ships.</li>
      <li><strong>Textiles and leather:</strong> fibre content labels, plus REACH limits on restricted dyes and chromium VI in leather.</li>
      <li><strong>Toys, electricals, cosmetics:</strong> CE marking or EU cosmetic notification before sale.</li>
    </ul>

    <h2>5. Shipping from India to Belgium</h2>
    <p>Antwerp and Zeebrugge merged in 2022 into the <strong>Port of Antwerp-Bruges</strong>, one of Europe's largest ports. Most containers from India load at Nhava Sheva or Mundra on the west coast, or Chennai on the east. Sea transit depends on whether ships go through the Red Sea or around Africa. Air freight into Brussels or Liège suits samples and urgent orders. Our <a href="/free-tools/">CBM and landed cost calculators</a> help you compare the two.</p>

    <h2>6. Check the supplier before you pay</h2>
    <p>Confirm GST registration and the Import Export Code, do a live video call from the factory floor, approve a production sample and release the balance only after a <a href="/quality-inspection-india/">pre-shipment inspection</a>. Our guide on <a href="/blog/how-to-find-suppliers-in-india/">finding and verifying suppliers in India</a> covers each step. Neighbouring markets have their own guides: <a href="/blog/import-from-india-to-netherlands/">Netherlands</a>, <a href="/blog/import-from-india-to-france/">France</a> and <a href="/blog/import-from-india-to-germany/">Germany</a>.</p>
    ''' + AGENT + faq(
("What is ET 14000 in Belgium?", "It is an authorisation from the Belgian FPS Finance that lets an importer declare import VAT on the periodic VAT return and deduct it in the same return, instead of paying it at customs clearance. It defers the payment; it does not remove the VAT."),
("What VAT rate applies to goods imported into Belgium?", "The standard rate is 21%. Most food and other basic necessities are taxed at 6%, and a few items at 12%. VAT is calculated on the customs value plus duty and transport to the EU border."),
("Which language must labels be in for Belgium?", "Mandatory information must be in the language of the region where the product is sold: Dutch in Flanders, French in Wallonia, German in the German-speaking area, and French and Dutch in Brussels. National sales usually need all three."))))

POSTS.append(dict(
slug="import-from-india-to-ireland", view="blog-ireland-import",
title="How to Import from India to Ireland: EORI, VAT and Shipping Routes",
seo_title="How to Import from India to Ireland (2026) | Teak & Tide",
desc="Importing from India to Ireland: EORI from Revenue, EU duty, Irish VAT rates, postponed accounting, feeder routes via Rotterdam and the UK landbridge.",
crumb="Import from India to Ireland", eyebrow="Ireland buyers · Import guide",
sub="What an Irish business registers, what VAT it pays and how goods from India actually reach Dublin or Cork.",
mins=7, tag="IRELAND IMPORT",
cta_t="Buying from India for Ireland?",
cta_p="We shortlist and verify Indian suppliers, manage samples, inspect before shipment and make sure the documents match what your Irish customs broker needs.",
cat_href="/sourcing-from-india-for-european-buyers/", cat_label="Sourcing for European buyers",
wa_text="I want to import from India to Ireland.",
card="EORI from Revenue, Irish VAT and postponed accounting, and the routes from India to Dublin and Cork.",
body='''
    <p>Irish retailers, wholesalers and online sellers buy Indian clothing, bed linen and towels, leather goods, rugs, spices, rice and gifts. Ireland is in the EU, so it uses EU duty and EU product rules. Two things are different from mainland Europe: the VAT rates, and the route, because most goods from India reach Ireland through another European port.</p>

    <h2>1. Register for an EORI number</h2>
    <p>An <strong>EORI number</strong> is required for any import from outside the EU. In Ireland you register with <strong>Revenue</strong>, and you will also need a customs registration with Revenue to use postponed accounting for VAT (below).</p>

    <h2>2. Check the EU duty rate</h2>
    <p>Look up your product's code in the EU <strong>TARIC</strong> database. The rate is the same as in any other EU country: often zero or low for spices and raw materials, around 12% for much clothing, and set by type for footwear.</p>
    ''' + EU_DEAL + '''

    <h2>3. Irish VAT, and postponed accounting</h2>
    <p>Ireland's standard VAT rate is <strong>23%</strong>. There are reduced rates of 13.5% and 9% for certain goods and services, and a <strong>0%</strong> rate for most basic food, children's clothing and footwear, oral medicines and books. So a container of Indian rice or spices is usually zero-rated, while adult clothing, home textiles and leather bags pay 23%. Check the rate for your exact product with Revenue or your broker.</p>
    <p>Since 1 January 2021, VAT-registered businesses can use <strong>postponed accounting</strong> on non-EU imports: the import VAT is declared on the VAT return instead of being paid at the port. For most buyers it means no VAT outlay when the goods land.</p>

    <h2>4. Product rules</h2>
    <ul>
      <li><strong>Food and spices:</strong> EU limits on pesticides, aflatoxins and ethylene oxide apply. Ask for a lab report on a sample from your own lot.</li>
      <li><strong>Labels:</strong> food labels must follow EU rules and be in English (Irish can be added).</li>
      <li><strong>Textiles and leather:</strong> fibre composition labels and REACH limits on dyes and chromium VI.</li>
      <li><strong>Electricals, toys, cosmetics:</strong> CE marking or EU cosmetic notification.</li>
    </ul>

    <h2>5. How goods get from India to Ireland</h2>
    <p>Deep-sea ships from India mostly call at the big North European hubs. Containers for Ireland are then moved on feeder ships from ports such as <strong>Rotterdam</strong>, <strong>Antwerp</strong> or <strong>Zeebrugge</strong> to <strong>Dublin</strong> or <strong>Cork</strong>. Ask your forwarder for a through rate to the Irish port so the feeder leg is not a surprise.</p>
    <p>Some cargo goes by road across Great Britain (the "landbridge"). Since Brexit that needs the goods to move under the <strong>transit procedure</strong>, with a transit declaration and the UK border steps, otherwise they are treated as a UK import and then an Irish import. Food and plant products that are unloaded in Britain can lose their EU status. For most India-to-Ireland shipments a direct EU feeder route is simpler.</p>

    <h2>6. Vet the supplier first</h2>
    <p>Check GST and the Import Export Code, do a live factory video call, approve a pre-production sample and inspect before you pay the balance. See our <a href="/blog/how-to-find-suppliers-in-india/">supplier verification guide</a> and our page on <a href="/quality-inspection-india/">quality inspection in India</a>. If you also sell in Britain, the <a href="/blog/import-from-india-to-uk-zero-duty/">UK import guide</a> covers the UK side.</p>
    ''' + AGENT + faq(
("What is the import VAT rate in Ireland?", "The standard rate is 23%. Most basic food, children's clothing and footwear are zero-rated, and some goods and services use the reduced 13.5% or 9% rates. VAT-registered importers can use postponed accounting and declare it on their VAT return."),
("Is there a direct shipping route from India to Ireland?", "Most containers from India are carried to a North European hub such as Rotterdam, Antwerp or Zeebrugge and then moved on a feeder ship to Dublin or Cork. Your forwarder can quote a through rate to the Irish port."),
("Can goods from India go to Ireland through the UK?", "Yes, but since Brexit they must move under the transit procedure with the right declarations. Otherwise they are treated as a UK import followed by an Irish import. Food and plant products unloaded in Britain can lose their EU status."))))

POSTS.append(dict(
slug="import-from-india-to-japan", view="blog-japan-import",
title="How to Import from India to Japan: CEPA Duty, Tax and Food Rules",
seo_title="How to Import from India to Japan (2026) | Teak & Tide",
desc="Importing from India to Japan: CEPA duty and certificate of origin, 10% and 8% consumption tax, food import notification, plant quarantine and labels.",
crumb="Import from India to Japan", eyebrow="Japan buyers · Import guide",
sub="How the India-Japan trade agreement cuts duty, and the tax, quarantine and labelling steps Japanese importers deal with.",
mins=7, tag="JAPAN IMPORT",
cta_t="Buying from India for Japan?",
cta_p="We find suppliers who can meet Japanese quality and paperwork standards, check samples with you, inspect before shipment and make sure the certificate of origin is right.",
cat_href="/sourcing-agent-in-india/", cat_label="Our sourcing service",
wa_text="I want to import from India to Japan.",
card="India-Japan CEPA duty, consumption tax, food import notification, plant quarantine and Japanese labels.",
body='''
    <p>Japanese companies buy Indian seafood, spices, sesame, rice, cotton yarn and fabrics, clothing, leather goods, chemicals and engineering parts. Japanese buyers are known for tight specifications and careful inspection, which suits Indian suppliers who are organised and suits nobody who is not. The good news on cost is that India and Japan have a trade agreement.</p>

    <h2>1. Use the India-Japan CEPA</h2>
    <p>The India-Japan Comprehensive Economic Partnership Agreement came into force on <strong>1 August 2011</strong>. Japan committed to remove tariffs on about 97% of its imports from India by trade value over ten years, so many Indian goods now enter Japan duty-free or at reduced rates. To claim the CEPA rate you need a <strong>certificate of origin</strong> for each shipment. In India these are issued through the Export Inspection Council and its agencies, so your supplier applies for it before the goods leave. Without it, Japan's normal rate applies.</p>
    <p>Check the exact rate for your product code with Japan Customs or your broker before you agree a price. Some farm products still have quotas or higher rates.</p>

    <h2>2. Consumption tax</h2>
    <p>Imports pay Japanese consumption tax at <strong>10%</strong> (7.8% national and 2.2% local) on most goods. Food and non-alcoholic drinks use the reduced <strong>8%</strong> rate. Japan's government has proposed a temporary cut on the food rate from April 2027, but that needs legislation, so check the rate in force on your import date. Registered businesses normally credit the tax paid on imports against their own sales tax.</p>

    <h2>3. Food: import notification and quarantine</h2>
    <ul>
      <li><strong>Food import notification:</strong> under Article 27 of the Food Sanitation Act, every food import must be notified to the MHLW quarantine station at the port of entry. Some products are sampled and tested, so a clean pre-shipment lab report on pesticides and aflatoxins saves time and money.</li>
      <li><strong>Plant quarantine:</strong> grains, beans, spices and herbal raw materials are inspected by MAFF plant protection stations and need a phytosanitary certificate from India. Processed products with no pest risk are exempt.</li>
      <li><strong>Labels:</strong> food sold in Japan must carry Japanese labels under the Food Labeling Act.</li>
    </ul>

    <h2>4. Textiles and consumer goods</h2>
    <p>Clothing and home textiles fall under the <strong>Household Goods Quality Labeling Act</strong>, which sets fibre content and care labelling. Care symbols follow the Japanese standard JIS L 0001. Give your Indian factory the exact label artwork; most will print to your design. Japanese buyers often ask for tighter AQL levels than European buyers, so agree the <a href="/aql-calculator/">inspection level</a> in the purchase order.</p>

    <h2>5. Shipping from India to Japan</h2>
    <p>Most sea freight lands at Tokyo, Yokohama, Nagoya, Kobe or Osaka, usually via a transhipment hub such as Singapore or Colombo. Cargo loads at Chennai or Nhava Sheva, or Mundra for goods from the north and west. Air freight to Narita, Haneda or Kansai suits samples and urgent small lots.</p>

    <h2>6. Check the supplier</h2>
    <p>Confirm GST, the Import Export Code and any product licence (FSSAI for food, Spices Board registration for spices), see the factory on a live video call, approve a sample and inspect before the balance payment. Our <a href="/blog/how-to-find-suppliers-in-india/">supplier verification guide</a> explains how.</p>
    ''' + AGENT + faq(
("Does Japan have a free trade agreement with India?", "Yes. The India-Japan Comprehensive Economic Partnership Agreement has been in force since 1 August 2011. Japan removed tariffs on about 97% of its imports from India by trade value. You need a certificate of origin to claim the lower rate."),
("What tax does Japan charge on imported goods?", "Consumption tax at 10% on most goods and 8% on food and non-alcoholic drinks, plus any customs duty that applies. Check the rate in force on your import date, as a temporary cut on food has been proposed."),
("Do food imports from India need approval in Japan?", "Every food import must be notified to the MHLW quarantine station at the port under the Food Sanitation Act, and plant products such as spices and grains also go through plant quarantine with a phytosanitary certificate."))))

# ---------------- PRODUCT GUIDES ----------------
POSTS.append(dict(
slug="psyllium-husk-suppliers-india", view="blog-psyllium",
title="Psyllium Husk Suppliers in India: Unjha, Purity and Lab Tests",
seo_title="Psyllium Husk Suppliers in India: Guide | Teak & Tide",
desc="Buying psyllium husk (isabgol) from India: Gujarat and Rajasthan crop, Unjha processors, husk purity and powder mesh, the HS code and tests to ask for.",
crumb="Psyllium husk suppliers in India", eyebrow="Herbs · Buyer guide",
sub="Where the world's psyllium comes from, how husk and powder are specified, and what to check before you import.",
mins=6, tag="PSYLLIUM",
cta_t="Looking for a psyllium husk supplier?",
cta_p="Tell us the purity, form, packing and quantity. We shortlist processors in Gujarat, get lab-tested samples and inspect before shipment.",
cat_href="/herbs/", cat_label="Herbs we source",
wa_text="I want to source psyllium husk from India.",
card="Gujarat and Rajasthan crop, Unjha processors, husk purity, powder mesh and the tests to ask for.",
body='''
    <p>If you buy psyllium, you almost certainly buy from India. India grows about 80% of the world's psyllium and exports most of it as husk, husk powder and seed. Supplement brands, fibre and laxative makers, food and bakery companies and pet food producers are the main buyers. The United States takes the largest share of India's exports, followed by European countries such as Germany, Italy and the UK.</p>

    <h2>Where Indian psyllium comes from</h2>
    <p>The crop, called <strong>isabgol</strong> in India, is grown mainly in <strong>north Gujarat</strong> and western <strong>Rajasthan</strong>. It is a winter crop: sown around November and harvested in February and March. Around 90% of India's isabgol is processed in Gujarat, mostly around <strong>Unjha</strong> and Siddhpur in Mehsana and Patan districts, where milling plants separate the husk from the seed. So a supplier list for psyllium is really a list of Unjha-area processors and the exporters who buy from them.</p>

    <h2>What to specify</h2>
    <ul>
      <li><strong>Form:</strong> whole husk, husk powder, or seed. Husk powder is ground husk and is what most capsule and drink-mix brands use.</li>
      <li><strong>Purity:</strong> the share of husk versus light extraneous matter. Traders quote grades such as 85%, 95%, 98% and 99%. These are trade terms, so write the number and the test method into the order.</li>
      <li><strong>Mesh size</strong> for powder (for example 40, 60, 80 or 100 mesh), swell volume, moisture and ash.</li>
      <li><strong>Treatment:</strong> many food and supplement buyers need steam-sterilised or low-microbe material.</li>
      <li><strong>Packing:</strong> usually 25 kg paper or HDPE bags with liners.</li>
    </ul>

    <h2>Tests to ask for</h2>
    <ul>
      <li><strong>Microbiology:</strong> total plate count, yeast and mould, E. coli and Salmonella. This is the test lots fail most often.</li>
      <li><strong>Pesticide residues</strong> and, for the EU, ethylene oxide.</li>
      <li><strong>Heavy metals</strong>, especially lead, for supplement brands.</li>
      <li><strong>Swell volume and purity</strong> on your own lot, not a general certificate.</li>
    </ul>

    <h2>HS code and paperwork</h2>
    <p>India's export tariff lists psyllium husk under <strong>1211 90 32</strong> ("psyllium husk (isobgul husk)"). Your own country may classify husk powder or finished fibre products differently, so confirm the code with your broker; our <a href="/hs-code-finder-india/">HS code finder</a> is a quick first check. Food buyers will want an FSSAI licence, a certificate of analysis per lot and, for some markets, organic or kosher certificates.</p>

    <h2>Checking the supplier</h2>
    <p>Ask whether you are talking to the processor or a trader. Both can be fine, but you want to know who controls cleaning and sterilisation. Get GST and IEC details, see the plant on video, test a sample from the actual lot and inspect before the balance payment. Psyllium sits well with other Indian herbs such as <a href="/blog/ashwagandha-supplier-india/">ashwagandha</a> and <a href="/blog/moringa-powder-suppliers-india/">moringa</a> if you buy for a supplement range.</p>
    ''' + AGENT + faq(
("Where is psyllium husk produced in India?", "Mainly in north Gujarat and western Rajasthan. Most of the crop is processed around Unjha and Siddhpur in Gujarat, where milling plants separate the husk from the seed."),
("What is the HS code for psyllium husk from India?", "India's export tariff uses 1211 90 32 for psyllium husk. The importing country may classify husk powder or finished products differently, so confirm with your customs broker."),
("What do 95% and 99% psyllium husk mean?", "They are trade grades for purity: the share of clean husk compared with light extraneous matter. They are not legal standards, so put the exact purity and test method in your contract."))))

POSTS.append(dict(
slug="red-chilli-suppliers-india", view="blog-red-chilli",
title="Red Chilli Suppliers in India: Guntur, Varieties and Lab Tests",
seo_title="Red Chilli Suppliers in India: Buyer's Guide | Teak & Tide",
desc="Buying dried red chilli from India: Guntur market, Teja, S4 Sannam, Byadgi and Kashmiri varieties, colour and heat, HS codes and the tests EU buyers need.",
crumb="Red chilli suppliers in India", eyebrow="Spices · Buyer guide",
sub="Where India's chilli comes from, how the main varieties differ, and how to avoid a lot that fails at the border.",
mins=7, tag="RED CHILLI",
cta_t="Looking for a red chilli supplier?",
cta_p="Tell us the variety, colour or heat you need, the form and quantity. We shortlist exporters, get lab-tested samples and inspect before shipment.",
cat_href="/spices/", cat_label="Spices we source",
wa_text="I want to source dried red chilli from India.",
card="Guntur market, Teja, S4 Sannam, Byadgi and Kashmiri varieties, colour vs heat, and border tests.",
body='''
    <p>India is the world's largest producer and exporter of dried red chilli, and chilli is India's biggest spice export by value. Spices Board figures put chilli exports at over 7 lakh tonnes in 2024-25, worth more than US$1.3 billion. Buyers range from Asian food processors and sauce makers to European paprika and oleoresin companies and Middle East spice packers.</p>

    <h2>Where it is grown and traded</h2>
    <p><strong>Andhra Pradesh</strong> grows roughly half of India's chilli, followed by Telangana, Madhya Pradesh, Karnataka and West Bengal. The <strong>Guntur</strong> chilli yard in Andhra Pradesh is often called Asia's largest chilli market. New crop arrivals peak in February and March, which is when most buyers book their main volume.</p>

    <h2>The main varieties</h2>
    <ul>
      <li><strong>Teja (S17):</strong> small, very hot chilli, popular for export to Asia and for oleoresin and hot sauces.</li>
      <li><strong>Guntur Sannam (S4):</strong> the classic Guntur chilli, hot with moderate colour. Spices Board data gives about 0.23% capsaicin and ASTA colour around 32.</li>
      <li><strong>Byadgi:</strong> from Karnataka. Deep red with almost no heat (Spices Board data: ASTA colour about 160), used for colour and in oleoresin.</li>
      <li><strong>Kashmiri:</strong> bright colour with mild heat, used where cooks want red without too much burn.</li>
      <li>Other traded types include <strong>334</strong>, <strong>341</strong> and Wonder Hot. Ask for current lab data rather than relying on the name.</li>
    </ul>
    <p>Colour is measured in ASTA units and heat as capsaicin % or Scoville heat units (SHU). Decide which matters more for your product and specify it.</p>

    <h2>Forms and HS codes</h2>
    <p>Whole dried chilli, with or without stems (stemless costs more), crushed flakes, and powder. In the HS system dried chilli that is not crushed or ground falls under <strong>0904.21</strong>, and crushed or ground under <strong>0904.22</strong>. Confirm the full code in your own tariff with our <a href="/hs-code-finder-india/">HS code finder</a> or your broker.</p>

    <h2>Tests that matter most</h2>
    <p>Chilli is one of the spices most often stopped at borders. Indian dried chilli has been on the EU list of products with increased official checks for pesticide residues, including ethylene oxide, and the EU has had emergency rules on Sudan dyes in chilli products since 2005. For every lot, ask for an accredited lab report covering:</p>
    <ul>
      <li><strong>Pesticide residues</strong> against your market's limits</li>
      <li><strong>Aflatoxins and ochratoxin A</strong></li>
      <li><strong>Sudan dyes and other illegal colours</strong>, especially for powder</li>
      <li><strong>Salmonella</strong> and microbiology for crushed and ground chilli</li>
    </ul>

    <h2>Checking the supplier</h2>
    <p>Spice exporters must be registered with the Spices Board of India and hold GST, an IEC and an FSSAI licence. Ask where the chilli is cold-stored (good exporters keep stock in cold storage after harvest to hold colour), see the sorting line on video and inspect before you pay the balance. See also our guides to <a href="/blog/how-to-import-spices-from-india/">importing spices from India</a>, <a href="/blog/turmeric-suppliers-india/">turmeric</a> and <a href="/blog/black-pepper-suppliers-india/">black pepper</a>.</p>
    ''' + AGENT + faq(
("Where does most Indian red chilli come from?", "Andhra Pradesh grows about half of India's chilli, followed by Telangana, Madhya Pradesh and Karnataka. The Guntur market in Andhra Pradesh is the main trading hub."),
("Which Indian chilli has the most colour and the least heat?", "Byadgi from Karnataka is known for deep red colour with very little heat. Kashmiri chilli is also mild with bright colour. Teja is at the other end: small and very hot."),
("What tests should I ask for when importing chilli from India?", "An accredited lab report on your own lot covering pesticide residues (including ethylene oxide for the EU), aflatoxins and ochratoxin A, Sudan and other illegal dyes, and Salmonella for crushed or ground chilli."))))

POSTS.append(dict(
slug="henna-powder-suppliers-india", view="blog-henna",
title="Henna Powder Suppliers in India: Sojat, Lawsone and Grades",
seo_title="Henna Powder Suppliers in India: Buyer's Guide | Teak & Tide",
desc="Buying henna powder from India: Sojat in Rajasthan and its GI tag, harvest seasons, lawsone content, hair vs body art henna, HS code and safety checks.",
crumb="Henna powder suppliers in India", eyebrow="Herbs · Buyer guide",
sub="Why most of the world's henna comes from one town in Rajasthan, and how to buy natural henna that is safe and consistent.",
mins=6, tag="HENNA",
cta_t="Looking for a henna powder supplier?",
cta_p="Tell us the use (hair or body art), sift, packing and quantity. We shortlist Sojat processors, get tested samples and inspect before shipment.",
cat_href="/herbs/", cat_label="Herbs we source",
wa_text="I want to source henna powder from India.",
card="Sojat and its GI tag, lawsone content, hair vs body art henna, HS code and safety checks.",
body='''
    <p>India is the world's largest exporter of henna (mehndi). Hair-care brands, salons, body art artists, cosmetic makers and ethnic grocery wholesalers buy it as powder, leaves or in ready mixes. Most of it comes from a single area, which makes it easier to find the right suppliers if you know where to look.</p>

    <h2>Sojat: the henna town</h2>
    <p><strong>Sojat</strong> in Pali district, Rajasthan, and the surrounding area grow the large majority of India's henna. The dry climate suits the plant, and Sojat has many mills that dry, grind and sift the leaf. <strong>Sojat Mehndi</strong> received a Geographical Indication (GI) tag in 2021, so the name is protected for henna from that area. Henna is usually harvested twice a year, around May and again around December.</p>

    <h2>Quality: lawsone and sift</h2>
    <ul>
      <li><strong>Lawsone content</strong> is the dye molecule and the main quality measure. Good leaf is typically around 2 to 2.5%, and fresh new-crop powder stains darker. Ask for a lab figure on your lot.</li>
      <li><strong>Sift:</strong> how fine the powder is. Body art henna needs a very fine, triple-sifted powder that flows through a cone without clogging. Hair henna can be coarser.</li>
      <li><strong>Freshness:</strong> lawsone fades with age, heat and light. Ask for the crop date and vacuum or foil packing for premium grades.</li>
      <li><strong>Purity:</strong> no sand, stems or added dyes.</li>
    </ul>

    <h2>Safety: watch for "black henna"</h2>
    <p>Natural henna only stains orange-red to brown. So-called black henna often contains <strong>PPD</strong> (para-phenylenediamine), a hair dye chemical that can cause severe skin reactions. If you sell natural henna, ask for a test showing no PPD or other added dyes and heavy metals within your market's limits. Rules for skin use differ by country: in the United States, for example, the FDA has approved henna only as a hair dye, not for direct application to the skin. Check your own market's cosmetic rules before you list body art products.</p>

    <h2>HS code and paperwork</h2>
    <p>India's export tariff lists henna powder under <strong>1404 10 19</strong>. Packaged hair-colour products made with henna are often classified as hair preparations under 3305 instead. Confirm with your broker or our <a href="/hs-code-finder-india/">HS code finder</a>. For cosmetic sales you will also need product safety information and labels that follow your market's cosmetic rules.</p>

    <h2>Checking the supplier</h2>
    <p>Many Sojat mills export directly; others sell through traders in Jodhpur or Delhi. Get GST and IEC details, see the mill and sifting line on video, test a sample from your actual lot and inspect before the balance payment. If you are building a natural hair or wellness range, henna pairs well with other Indian herbs like <a href="/blog/moringa-powder-suppliers-india/">moringa</a> and <a href="/blog/ashwagandha-supplier-india/">ashwagandha</a>, and our <a href="/private-label-manufacturing-india/">private label service</a> covers custom packing.</p>
    ''' + AGENT + faq(
("Where does most henna powder come from?", "Most of India's henna is grown and milled around Sojat in Pali district, Rajasthan. Sojat Mehndi has had a Geographical Indication tag since 2021."),
("How do I judge the quality of henna powder?", "Look at lawsone content (the dye compound, typically about 2 to 2.5% in good leaf), how finely it is sifted, the crop date, and a test showing no added dyes such as PPD."),
("What is the difference between body art and hair henna?", "Body art henna is a very fine, triple-sifted, fresh powder that flows through a cone. Hair henna can be coarser. Rules for skin use vary by country, so check your market's cosmetic regulations."))))
