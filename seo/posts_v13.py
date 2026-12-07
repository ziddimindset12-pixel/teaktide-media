from posts_v7 import faq, AGENT
from posts_v12 import table, sources
POSTS = []
CAT = {
 'spices': ('/blog/spices-to-import-from-india-2027/', 'Spices'),
 'herbs': ('/blog/herbs-botanicals-from-india-2027/', 'Herbs and botanicals'),
 'rice': ('/blog/rice-grains-seeds-from-india-2027/', 'Rice, grains and seeds'),
 'tea': ('/blog/tea-coffee-from-india-2027/', 'Tea and coffee'),
 'leather': ('/blog/leather-goods-footwear-from-india-2027/', 'Leather goods and footwear'),
 'home': ('/blog/home-textiles-rugs-from-india-2027/', 'Home textiles and rugs'),
 'craft': ('/blog/handicrafts-home-decor-from-india-2027/', 'Handicrafts and home decor'),
 'apparel': ('/blog/clothing-apparel-from-india-2027/', 'Clothing and apparel'),
}
def picks(rows):
    return table([(f'<a href="{CAT[k][0]}">{CAT[k][1]}</a>', why) for k, why in rows], ("Category", "Why it fits in 2027"))
def more(country_link, country_name):
    return f'<p>For registration, duty, tax and shipping steps, read our <a href="{country_link}">{country_name} import guide</a>. For all categories, see the <a href="/blog/best-products-to-import-from-india/">best products to import from India in 2027</a>.</p>'
def P_(**k): POSTS.append(dict(mins=6, **k))

# ---------------- USA ----------------
P_(slug="products-to-import-from-india-to-usa-2027", view="blog-usa-2027",
title="Best Products to Import from India to the USA in 2027",
seo_title="Best Products to Import from India to USA 2027 | Teak & Tide",
desc="What US buyers should source from India in 2027 under the extra 10% tariff: which categories still make sense, the data behind them, and what to check.",
crumb="USA: products for 2027", eyebrow="2027 buyer guide · USA",
sub="How the new US tariffs changed trade with India, which product categories still work for American importers, and how to protect your landed cost.",
tag="USA 2027",
short="India's exports to the USA were about US$87.3 billion in FY2025-26, almost flat, as new US tariffs hit labour-intensive goods. Most Indian goods now pay normal duty plus an extra 10% Section 301 tariff. For 2027, Indian products with a clear origin advantage, such as spices, herbs, tea, rugs, home textiles and handicrafts, still make sense if you work out the full landed cost first.",
cta_t="Importing from India into the USA?", cta_p="We find suppliers, check samples and inspect goods, and help you compare landed cost under the current tariffs before you order.",
cat_href="/sourcing-from-india-for-usa-buyers/", cat_label="Sourcing for US buyers", wa_text="I want to import from India to the USA in 2027.",
card="Which Indian products still make sense for US buyers in 2027 under the extra tariff, with the data behind them.",
body='''
    <p>The USA is India's largest export market, taking about a fifth of everything India ships. 2025 and 2026 were turbulent: the tariff on Indian goods went up sharply, then came down. Going into 2027, the question for an American importer is simple: which Indian products are still worth it?</p>
    <h2>Where trade stands</h2>
    <ul>
      <li>India's goods exports to the USA grew about 0.9% to about US$87.3 billion in FY2025-26, with smartphones and pharmaceuticals, which were exempt, doing much of the lifting.</li>
      <li>Labour-intensive goods were hit: Indian textile and apparel exports to the USA fell from about ₹92,571 crore to about ₹85,910 crore, and spice exports to the USA from about US$655 million to about US$579 million in FY2025-26.</li>
      <li>Today most Indian goods pay normal duty plus an extra 10% Section 301 tariff. USTR has proposed a higher rate, with comments open until 5 January 2027 and hearings from 25 January 2027. See <a href="/blog/us-tariffs-on-indian-goods/">US tariffs on Indian goods</a>.</li>
    </ul>
    <h2>Categories that still make sense</h2>
    ''' + picks([
        ('spices', 'India is the largest spice exporter; many spices have low base duty, so the extra 10% matters less than grade and lab results.'),
        ('herbs', 'Ashwagandha, turmeric, psyllium and guar have a strong Indian origin and few alternative sources at scale.'),
        ('tea', 'Assam and Darjeeling are origin-specific; Indian coffee exports hit records.'),
        ('home', 'India is the largest exporter of handmade rugs, and the US takes the biggest share of them.'),
        ('craft', 'About 37% of India\'s handicraft exports go to the USA; handmade and wood products are hard to replace.'),
    ]) + '''
    <h2>How to protect your margin in 2027</h2>
    <ul>
      <li>Work out landed cost with the extra 10% before you place the order. Our <a href="/free-tools/">landed cost calculator</a> helps.</li>
      <li>Check whether your product falls under Section 232 (metals) or an exemption.</li>
      <li>Follow the USTR decision in early 2027 and keep price clauses flexible for orders shipping after it.</li>
      <li>Consider items where India's quality or origin is the reason to buy, not only price.</li>
    </ul>
    ''' + more('/blog/how-to-import-from-india-to-usa/', 'USA') + AGENT + faq(
("What tariff does the US charge on Indian goods in 2027?", "Most Indian goods pay the normal US duty plus an extra 10% Section 301 tariff. USTR has proposed a higher rate, with comments due by 5 January 2027 and hearings from 25 January 2027."),
("Did India's exports to the US fall after the tariffs?", "Overall they were almost flat at about US$87.3 billion in FY2025-26, but labour-intensive goods such as textiles, apparel and spices fell."),
("Which Indian products are still worth importing to the US?", "Products with a clear Indian origin advantage, such as spices, herbal ingredients, tea, handmade rugs, home textiles and handicrafts, provided the landed cost works with the extra tariff.")) + sources(
("Business Today: India's exports to the US in FY2025-26", "https://www.businesstoday.in/latest/story/braving-trump-tariffs-smartphones-ring-in-growth-for-indias-exports-to-us-544192-2026-07-21"),
("PIB: textile and apparel exports by country", "https://pib.gov.in/PressReleasePage.aspx?PRID=2290322"),
("FreshPlaza: India's agri exports and spice exports to the US", "https://www.freshplaza.com/north-america/article/9836674/indian-fruit-and-vegetable-exports-grow-despite-u-s-tariffs/"),
("PIB backgrounder: handicrafts and the US share", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/dec/doc2025129724401.pdf")))

# ---------------- UK ----------------
P_(slug="products-to-import-from-india-to-uk-2027", view="blog-uk-2027",
title="Best Products to Import from India to the UK in 2027: Zero Duty",
seo_title="Best Products to Import from India to UK 2027 | Teak & Tide",
desc="The India-UK deal gives zero duty on about 99% of Indian goods. Which products UK buyers should source from India in 2027, and how to claim it.",
crumb="UK: products for 2027", eyebrow="2027 buyer guide · UK",
sub="2027 is the first full year of the India-UK trade deal. Here is where zero duty changes the numbers most for UK importers, and how to claim it.",
tag="UK 2027",
short="Since 15 July 2026 the India-UK trade agreement gives zero UK duty on about 99% of Indian goods, covering almost all trade by value. The biggest gains are in products that used to pay high duty, such as clothing, home textiles, leather goods and footwear (up to 16%) and processed food. 2027 is the first full year to use it; you need goods that meet the rules of origin and a valid origin statement.",
cta_t="Buying from India for the UK?", cta_p="We source and inspect your goods and check that the origin paperwork lets you claim zero duty.",
cat_href="/sourcing-from-india-for-uk-buyers/", cat_label="Sourcing for UK buyers", wa_text="I want to import from India to the UK in 2027.",
card="How zero UK duty changes the maths in 2027, and the Indian products where it matters most.",
body='''
    <p>For UK buyers, 2027 is the year the India deal really starts to count. The agreement came into force on 15 July 2026, and the first months already showed trade picking up. India exported about US$13.44 billion of goods to the UK in FY2025-26, and in August 2026, the first full month of the deal, exports to the UK rose about 10% on the year.</p>
    <h2>What the deal does</h2>
    <ul>
      <li>Zero UK duty on about 99% of India's exports, covering almost 100% of trade value, from day one.</li>
      <li>Before the deal, UK tariffs on Indian goods ran up to 70% on some processed food, 16% on leather and footwear, and around 12% on many textiles.</li>
      <li>To claim zero duty, goods must meet the rules of origin and your supplier must provide a valid origin statement. See <a href="/blog/import-from-india-to-uk-zero-duty/">zero duty explained</a>.</li>
    </ul>
    <h2>Where zero duty matters most</h2>
    ''' + picks([
        ('apparel', 'Clothing used to carry duty of around 12%; now zero with the right paperwork.'),
        ('home', 'Towels, bed linen and rugs: a direct cost saving on every container.'),
        ('leather', 'Leather goods and footwear went from up to 16% duty to zero. The leather council expects UK exports to reach about US$1 billion in two and a half years.'),
        ('spices', 'Spices and spice blends for UK food brands, with lab tests to UK limits.'),
        ('tea', 'Assam and Darjeeling teas for UK blenders and brands.'),
    ]) + '''
    <h2>What to check</h2>
    <ul>
      <li>Rules of origin for your exact product code, especially for clothing made from imported fabric.</li>
      <li>A valid origin statement from the exporter on every shipment.</li>
      <li>UK product rules still apply: food safety limits, REACH for leather chemicals, labelling.</li>
    </ul>
    ''' + more('/blog/import-from-india-to-uk-zero-duty/', 'UK') + AGENT + faq(
("Do Indian goods enter the UK duty-free?", "About 99% of Indian goods, covering almost all trade value, get zero UK duty under the India-UK agreement in force since 15 July 2026, if they meet the rules of origin and come with a valid origin statement."),
("Which Indian products gain most from the UK deal?", "Products that used to pay high UK duty: clothing and home textiles (around 12%), leather goods and footwear (up to 16%) and some processed food."),
("How much does India export to the UK?", "About US$13.44 billion of goods in FY2025-26. In August 2026, the first full month of the deal, India's exports to the UK rose about 10% on the year.")) + sources(
("PIB: India-UK CETA comes into effect, July 2026", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jul/doc2026715921801.pdf"),
("Ministry of Commerce: CETA zero-duty access", "https://www.commerce.gov.in/files/d-m-y/1.pdf"),
("IMPRI: tariff levels before CETA", "https://www.impriindia.com/insights/policy-update/india-uk-comprehensive-economic-and-trade-agreement-2026-trade-and-investment-cooperation/"),
("Lapaas Voice: India-UK trade in August 2026", "https://lapaasvoice.com/india-uk-trade-rises-15-in-first-full-month-of-fta/"),
("Outlook Business: CLE outlook for UK leather exports", "https://www.outlookbusiness.com/news/leather-footwear-exports-may-reach-55-bn-in-2026-27-to-get-boost-from-ftas-cle-chairman-juneja")))

# ---------------- EU ----------------
P_(slug="products-to-import-from-india-to-eu-2027", view="blog-eu-2027",
title="Best Products to Import from India to the EU in 2027",
seo_title="Best Products to Import from India to EU 2027 | Teak & Tide",
desc="The EU-India deal is due to be signed on 16 December 2026. Which Indian products EU buyers should plan for in 2027, and what changes when it is in force.",
crumb="EU: products for 2027", eyebrow="2027 buyer guide · EU",
sub="What the EU-India agreement means for European importers, which products gain most, and how to plan 2027 orders while it is being ratified.",
tag="EU 2027",
short="The EU-India agreement was concluded in January 2026 and is due to be signed on 16 December 2026. Once ratified and in force, duty will be removed immediately on tariff lines covering about 90.7% of India's exports to the EU, including textiles, clothing, leather and footwear, tea, coffee and spices. Until then, normal EU duty applies, so 2027 is the year to line up suppliers.",
cta_t="Planning EU orders from India?", cta_p="We shortlist suppliers, check samples and EU compliance (REACH, food limits, EUDR), and inspect goods before shipment.",
cat_href="/sourcing-from-india-for-european-buyers/", cat_label="Sourcing for EU buyers", wa_text="I want to import from India to the EU in 2027.",
card="What the EU-India agreement means for 2027 orders, and the Indian products that gain most.",
body='''
    <p>The EU is India's second-biggest market for textiles and clothing after the USA, and the destination for a large share of India's leather goods and footwear. The EU-India agreement, called the "mother of all deals" in India, could change prices for European buyers more than any trade deal in years. Timing is the key question for 2027.</p>
    <h2>What the agreement does</h2>
    <ul>
      <li>Negotiations were concluded on 27 January 2026. Signing is set for 16 December 2026, after which it must be ratified before entering into force.</li>
      <li>On entry into force, 70.4% of EU tariff lines, covering 90.7% of India's exports, go to zero duty immediately, including textiles, apparel, leather and footwear, tea, coffee, spices, toys, sports goods and gems and jewellery.</li>
      <li>These goods currently pay EU duty of about 4% to 26%. Leather and footwear duty of up to 17% goes to zero.</li>
    </ul>
    <h2>Categories to plan for</h2>
    ''' + picks([
        ('apparel', 'Indian clothing exports to the EU hit a record of about US$4.66 billion in FY2025-26, even before the deal.'),
        ('leather', 'The EU took about 45% of India\'s leather product exports and 44% of footwear exports in FY2024-25; duty of up to 17% goes to zero.'),
        ('home', 'Towels, linen and rugs for European retailers; certificates such as OEKO-TEX and GOTS are expected.'),
        ('spices', 'Zero duty on spices, but EU pesticide and ethylene oxide limits are strict: test every lot.'),
        ('craft', 'Handmade decor sells well in Europe; wooden goods need EUDR paperwork from 30 December 2026 for large companies.'),
    ]) + '''
    <h2>How to plan 2027</h2>
    <ul>
      <li>Price 2027 orders at today's EU duty, and agree with suppliers how savings will be shared once the deal is in force.</li>
      <li>Ask suppliers now whether they can document origin under the agreement's rules.</li>
      <li>Plan for EU product rules that the deal does not change: REACH chemical limits, food safety limits, EUDR for wood and labelling in local languages.</li>
    </ul>
    <p>Country guides: <a href="/blog/import-from-india-to-germany/">Germany</a>, <a href="/blog/import-from-india-to-netherlands/">Netherlands</a>, <a href="/blog/import-from-india-to-france/">France</a>, <a href="/blog/import-from-india-to-spain/">Spain</a>, <a href="/blog/import-from-india-to-italy/">Italy</a>, <a href="/blog/import-from-india-to-belgium/">Belgium</a>, <a href="/blog/import-from-india-to-ireland/">Ireland</a>, <a href="/blog/import-from-india-to-sweden/">Sweden</a>.</p>
    ''' + more('/sourcing-from-india-for-european-buyers/', 'European buyers') + AGENT + faq(
("When does the EU-India trade agreement start?", "It is due to be signed on 16 December 2026 and must then be ratified. Duty cuts apply only from the date it enters into force; until then, normal EU duty applies."),
("Which Indian products become duty-free in the EU?", "On entry into force, tariff lines covering about 90.7% of India's exports go to zero immediately, including textiles, clothing, leather and footwear, tea, coffee and spices."),
("How much duty do Indian textiles and leather pay in the EU now?", "Labour-intensive Indian goods currently pay EU duty of roughly 4% to 26%. Leather and footwear pay up to 17%, and a lot of clothing around 12%.")) + sources(
("Ministry of Commerce: factsheet on the India-EU trade deal", "https://www.commerce.gov.in/wp-content/uploads/2026/01/Factsheet-on-India-EU-trade-deal-27.1.2026.pdf"),
("PIB: India-EU FTA tariff elimination", "https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026227806201.pdf"),
("Autocar Pro / ICRA: EU share of India's leather and footwear exports", "https://www.autocarpro.in/news/india-eu-free-trade-agreement-signed-after-20-years-of-negotiations-icra-131040?amp=1"),
("Apparel Resources: India's apparel exports to the EU in FY2025-26", "https://apparelresources.com/business-news/trade-business-news/india-eu-hold-brussels-meetings-to-discuss-fta-implementation-and-textile-trade/")))

# ---------------- UAE / GCC ----------------
P_(slug="products-to-import-from-india-to-uae-2027", view="blog-uae-2027",
title="Best Products to Import from India to the UAE and Gulf in 2027",
seo_title="Best Products from India to UAE and Gulf 2027 | Teak & Tide",
desc="What UAE and Gulf buyers source from India in 2027 under CEPA: rice, spices, tea, rugs, footwear and more, with the latest trade data and checks.",
crumb="UAE and Gulf: products for 2027", eyebrow="2027 buyer guide · UAE and GCC",
sub="How CEPA has grown India-UAE trade past US$100 billion, which Indian products Gulf buyers are ordering more of, and what to plan for in 2027.",
tag="UAE 2027",
short="The UAE is India's second-largest export market, buying about US$37.4 billion of Indian goods in FY2025-26 under the India-UAE CEPA in force since May 2022. Gulf buyers are ordering more Indian silk carpets, leather footwear, tea and rice, and the UAE is also a re-export hub for the wider region. For 2027, plan around shipping risks in the Gulf and Arabic labelling rules.",
cta_t="Sourcing from India for the Gulf?", cta_p="We find and check suppliers, manage samples and labels, and inspect goods before they ship to Jebel Ali or other Gulf ports.",
cat_href="/sourcing-from-india-for-uae-buyers/", cat_label="Sourcing for UAE buyers", wa_text="I want to import from India to the UAE in 2027.",
card="India-UAE trade under CEPA, the Indian products Gulf buyers are ordering more of, and 2027 planning.",
body='''
    <p>The UAE and India are each other's natural trading partners: a short sea route, a large Indian community and a trade agreement that has been in force since 1 May 2022. Bilateral trade passed US$100 billion for the second year running in FY2025-26.</p>
    <h2>Where trade stands</h2>
    <ul>
      <li>India's exports to the UAE rose about 2% to about US$37.4 billion in FY2025-26, making the UAE India's second-largest export market.</li>
      <li>India's Economic Survey reported strong growth from April to November 2025 in Indian silk carpets (up about 103%), auto components (about 85%), gems and jewellery (about 35%) and leather footwear (about 31%).</li>
      <li>Tea Board data shows Indian tea exports to the UAE rose to about 50.7 million kg in 2025, from about 43.5 million kg the year before.</li>
    </ul>
    <h2>Categories that fit Gulf buyers</h2>
    ''' + picks([
        ('rice', 'Basmati, especially 1121 sella, is the Gulf staple; check shipping routes after the 2026 disruption.'),
        ('spices', 'Chilli, cumin, turmeric and blends for Gulf food brands and restaurants.'),
        ('tea', 'Rising tea volumes to the UAE, much of it re-exported in the region.'),
        ('home', 'Indian carpets and rugs, a fast-growing export to the UAE.'),
        ('leather', 'Leather footwear exports to the UAE grew strongly in 2025.'),
    ]) + '''
    <h2>What to plan for in 2027</h2>
    <ul>
      <li>Shipping: conflict in West Asia disrupted some Gulf routes in 2026. Agree who carries war-risk surcharges before fixing prices.</li>
      <li>Labels: Arabic labelling for food, and halal certification where needed.</li>
      <li>Documents: certificate of origin under CEPA to claim the preferential rate, and legalisation where the destination country requires it. See our <a href="/blog/import-from-india-to-qatar/">Qatar</a> and <a href="/blog/import-from-india-to-saudi-arabia/">Saudi Arabia</a> guides for GCC rules.</li>
    </ul>
    ''' + more('/sourcing-from-india-for-uae-buyers/', 'UAE') + AGENT + faq(
("How much does India export to the UAE?", "About US$37.4 billion in FY2025-26, up about 2%. The UAE is India's second-largest export market and third-largest trading partner."),
("Which Indian products are growing fastest in the UAE?", "India's Economic Survey reported strong growth from April to November 2025 in silk carpets, auto components, gems and jewellery and leather footwear. Indian tea exports to the UAE also rose in 2025."),
("Is there a trade agreement between India and the UAE?", "Yes. The India-UAE Comprehensive Economic Partnership Agreement (CEPA) has been in force since 1 May 2022. Use a certificate of origin to claim the preferential rate.")) + sources(
("Outlook Business: India-UAE trade in FY2025-26", "https://www.outlookbusiness.com/amp/story/economy-and-policy/india-uae-trade-pact-helps-boost-bilateral-trade-to-cross-100-bn-goyal"),
("Consulate General of India, Dubai: India-UAE commercial relations", "https://www.cgidubai.gov.in/page/overview-of-india-uae-commercial-relations"),
("Gulf News: Economic Survey on India's exports to the UAE", "https://gulfnews.com/opinion/op-eds/indias-budget-2026-27-a-new-chapter-in-the-india-uae-economic-partnership-1.500442097"),
("Business Standard: tea exports by destination, 2025", "https://www.business-standard.com/industry/news/indias-tea-exports-touch-all-time-high-in-2025-126020900317_1.html")))

# ---------------- AUSTRALIA ----------------
P_(slug="products-to-import-from-india-to-australia-2027", view="blog-australia-2027",
title="Best Products to Import from India to Australia in 2027",
seo_title="Best Products from India to Australia 2027 | Teak & Tide",
desc="All Indian goods enter Australia duty-free under ECTA from 1 January 2026. What Australian buyers should source from India in 2027, and what to check.",
crumb="Australia: products for 2027", eyebrow="2027 buyer guide · Australia",
sub="Every Indian product now enters Australia at zero duty. Here is what that means for Australian importers in 2027, and where to start.",
tag="AUSTRALIA 2027",
short="Since 1 January 2026, all Indian exports are eligible for zero-duty entry into Australia under the India-Australia ECTA. India's exports to Australia fell to about US$7.3 billion in FY2025-26, so there is room to grow. For 2027, clothing, home textiles, leather goods, furniture and food products are the obvious picks, but Australian biosecurity rules for wood, plant and food products still apply.",
cta_t="Importing from India into Australia?", cta_p="We source and inspect goods and help you prepare for Australian biosecurity checks before the container leaves India.",
cat_href="/sourcing-from-india-for-australian-buyers/", cat_label="Sourcing for Australian buyers", wa_text="I want to import from India to Australia in 2027.",
card="Zero duty on all Indian goods since January 2026: what Australian buyers should source from India in 2027.",
body='''
    <p>Australia now gives India zero duty on every tariff line. The final step came on 1 January 2026, when all Indian exports became eligible for duty-free entry under the India-Australia Economic Cooperation and Trade Agreement (ECTA), in force since December 2022.</p>
    <h2>Where trade stands</h2>
    <ul>
      <li>India's exports to Australia roughly doubled from about US$4 billion in FY2020-21 to about US$8.58 billion in FY2024-25.</li>
      <li>They fell about 15% to about US$7.28 billion in FY2025-26, according to Ministry of Commerce data compiled by India Briefing.</li>
      <li>India and Australia signed a mutual recognition arrangement on organic products in September 2025, which helps certified organic food and herbs.</li>
    </ul>
    <h2>Categories to consider</h2>
    ''' + picks([
        ('apparel', 'Clothing now enters duty-free; Tiruppur knitwear and Jaipur prints suit Australian retailers.'),
        ('home', 'Towels, linen and rugs at zero duty.'),
        ('leather', 'Leather goods and footwear duty-free; check chemical compliance.'),
        ('craft', 'Furniture and decor at zero duty, but timber must meet biosecurity rules.'),
        ('herbs', 'Organic herbs and spices benefit from the organic recognition arrangement.'),
    ]) + '''
    <h2>What to check</h2>
    <ul>
      <li>Biosecurity: the Department of Agriculture checks wood, bamboo, plant material, seeds and food. Treated, clean goods and certified packing avoid delays.</li>
      <li>Certificate of origin to claim ECTA zero duty, and the right tariff code.</li>
      <li>Australian consumer product rules, such as labelling and safety standards.</li>
    </ul>
    ''' + more('/sourcing-from-india-for-australian-buyers/', 'Australian buyers') + AGENT + faq(
("Are Indian goods duty-free in Australia?", "Yes. Since 1 January 2026, all Indian exports are eligible for zero-duty entry into Australia under the India-Australia ECTA, with a valid certificate of origin."),
("How much does India export to Australia?", "About US$8.58 billion in FY2024-25 and about US$7.28 billion in FY2025-26, according to Ministry of Commerce data."),
("What should I watch for when importing Indian wood products to Australia?", "Biosecurity. Wood, bamboo and plant materials must be clean and treated, and packing must meet the import conditions, or goods can be held, treated or destroyed.")) + sources(
("News on AIR: India-Australia ECTA completes four years", "https://www.newsonair.gov.in/india-australia-ecta-completes-four-years"),
("News on AIR: duty-free access for all Indian exports from 1 January 2026", "https://www.newsonair.gov.in/duty-free-access-to-all-indian-exports-in-australia-as-ecta-comes-into-effect"),
("India Briefing: India-Australia merchandise trade 2023-24 to 2025-26", "https://www.india-briefing.com/news/india-australia-trade-relations-2026-ecta-ceca-key-sectors-45998.html/"),
("Lokmat Times: organic products mutual recognition arrangement", "https://www.lokmattimes.com/technology/indias-exports-to-australia-more-than-double-after-bilateral-trade-pact-1/amp")))

# ---------------- CANADA ----------------
P_(slug="products-to-import-from-india-to-canada-2027", view="blog-canada-2027",
title="Best Products to Import from India to Canada in 2027",
seo_title="Best Products from India to Canada in 2027 | Teak & Tide",
desc="India's exports to Canada grew about 11% in FY2025-26 and a CEPA is being negotiated. What Canadian buyers should source from India in 2027.",
crumb="Canada: products for 2027", eyebrow="2027 buyer guide · Canada",
sub="Trade is growing again and a trade agreement is under negotiation. Here is what Canadian importers should look at from India in 2027.",
tag="CANADA 2027",
short="India's exports to Canada rose about 10.6% to about US$4.67 billion in FY2025-26, and the two countries are negotiating a Comprehensive Economic Partnership Agreement that both sides want to conclude by the end of 2026. Until a deal is in force, Indian goods pay Canada's normal (MFN) duty. For 2027, cotton clothing, home textiles, spices, tea and handicrafts are good starting points.",
cta_t="Importing from India into Canada?", cta_p="We shortlist and check Indian suppliers, manage samples and inspect goods before shipment to Canada.",
cat_href="/blog/import-from-india-to-canada/", cat_label="Canada import guide", wa_text="I want to import from India to Canada in 2027.",
card="Growing India-Canada trade, the CEPA talks, and what Canadian buyers should source from India in 2027.",
body='''
    <p>After a difficult period, trade between India and Canada is growing again. The two governments formally launched talks on a Comprehensive Economic Partnership Agreement (CEPA) and have held several negotiating rounds through 2026, aiming to conclude by the end of the year.</p>
    <h2>Where trade stands</h2>
    <ul>
      <li>India's exports to Canada rose about 10.6% to about US$4.67 billion in FY2025-26, while Canada's exports to India fell, giving India a goods surplus.</li>
      <li>Key Indian exports to Canada include pharmaceuticals, iron and steel, seafood, cotton garments, electronic goods and chemicals.</li>
      <li>The two sides have set a goal of US$50 billion in bilateral trade by 2030.</li>
    </ul>
    <h2>Categories to consider</h2>
    ''' + picks([
        ('apparel', 'Cotton garments are already a key Indian export to Canada.'),
        ('home', 'Towels, linen and rugs for Canadian retailers.'),
        ('spices', 'Spices and blends for Canada\'s large South Asian food market and mainstream brands.'),
        ('tea', 'Assam, Darjeeling and Nilgiri teas.'),
        ('craft', 'Handicrafts and home decor.'),
    ]) + '''
    <h2>What to check</h2>
    <ul>
      <li>Duty: India currently gets Canada's MFN rate. Check your tariff code and watch the CEPA talks.</li>
      <li>Your business number and CARM import account, and GST plus any provincial tax.</li>
      <li>CFIA rules for food and plants, and Health Canada rules for health products and cosmetics.</li>
    </ul>
    ''' + more('/blog/import-from-india-to-canada/', 'Canada') + AGENT + faq(
("Does Canada have a free trade agreement with India?", "Not yet. The two countries are negotiating a Comprehensive Economic Partnership Agreement and aim to conclude it by the end of 2026. Until it is in force, Indian goods pay Canada's normal MFN duty."),
("How much does India export to Canada?", "About US$4.67 billion in FY2025-26, up about 10.6% on the year before."),
("What are India's main exports to Canada?", "Pharmaceuticals, iron and steel, seafood, cotton garments, electronic goods and chemicals, among others.")) + sources(
("India Briefing: India-Canada trade 2023-24 to 2025-26", "https://www.india-briefing.com/news/india-canada-cepa-negotiations-trade-target-investment-priorities-45227.html"),
("Business Standard: India and Canada conclude third round of trade talks", "https://www.business-standard.com/external-affairs-defence-security/news/india-canada-conclude-third-round-of-trade-talks-eye-deal-by-2026-126071200277_1.html"),
("Global Affairs Canada: Canada-India CEPA", "https://www.international.gc.ca/trade-commerce/trade-agreements-accords-commerciaux/agr-acc/india-inde/cepa-apeg/index.aspx"),
("News on AIR: India and Canada aim to conclude CEPA by end of 2026", "https://newsonair.gov.in/india-canada-intensify-cepa-talks-aim-to-conclude-trade-pact-by-end-of-2026/")))

# ---------------- JAPAN ----------------
P_(slug="products-to-import-from-india-to-japan-2027", view="blog-japan-2027",
title="Best Products to Import from India to Japan in 2027",
seo_title="Best Products from India to Japan in 2027 | Teak & Tide",
desc="Japan buys about US$6 billion of Indian goods a year under the 2011 CEPA. Which Indian products Japanese buyers should look at in 2027, and the checks.",
crumb="Japan: products for 2027", eyebrow="2027 buyer guide · Japan",
sub="India and Japan have had a trade agreement since 2011, yet Indian exports to Japan stay small. Here is where Japanese buyers can find value in 2027.",
tag="JAPAN 2027",
short="India exported about US$6.04 billion of goods to Japan in FY2025-26 under the India-Japan CEPA, in force since August 2011, which removed tariffs on most traded goods. Indian exports to Japan are small compared with Japan's market, which leaves room for buyers who need reliable quality. For 2027, spices, herbs, tea and coffee, home textiles and handicrafts suit Japanese buyers who apply strict quality checks.",
cta_t="Sourcing from India for Japan?", cta_p="We find suppliers used to strict specifications, manage samples and testing, and inspect goods to your standard before shipment.",
cat_href="/blog/import-from-india-to-japan/", cat_label="Japan import guide", wa_text="I want to import from India to Japan in 2027.",
card="India-Japan trade under the CEPA and the Indian products Japanese buyers should look at in 2027.",
body='''
    <p>Japan and India have had a Comprehensive Economic Partnership Agreement since 1 August 2011. It aimed to remove tariffs on over 94% of trade within ten years. Even so, India sells far less to Japan than Japan sells to India, and India has asked for the agreement to be reviewed.</p>
    <h2>Where trade stands</h2>
    <ul>
      <li>India's exports to Japan were about US$6.04 billion in FY2025-26, down from about US$6.25 billion the year before, while imports from Japan rose to about US$21.4 billion.</li>
      <li>India's main exports to Japan include organic chemicals, vehicles, machinery, aluminium, and fish and aquatic products.</li>
      <li>Business groups expect bilateral trade could reach about US$50 billion by 2030 if India moves into higher-value exports.</li>
    </ul>
    <h2>Categories to consider</h2>
    ''' + picks([
        ('spices', 'Spices and curry products for Japan\'s large curry market, with residue tests to Japanese limits.'),
        ('herbs', 'Turmeric, moringa and other botanicals for supplement and food makers.'),
        ('tea', 'Darjeeling and Assam teas, and Indian coffee.'),
        ('home', 'Towels and cotton home textiles to tight specifications.'),
        ('craft', 'Handmade decor and natural-fibre products.'),
    ]) + '''
    <h2>What to check</h2>
    <ul>
      <li>Certificate of origin to claim the CEPA rate, and the right tariff code.</li>
      <li>Food: import notification and quarantine checks; residue limits under Japan's positive list.</li>
      <li>Quality: Japanese buyers often specify tighter tolerances than other markets. Put them in writing and inspect before shipment.</li>
    </ul>
    ''' + more('/blog/import-from-india-to-japan/', 'Japan') + AGENT + faq(
("Does Japan have a trade agreement with India?", "Yes. The India-Japan Comprehensive Economic Partnership Agreement has been in force since 1 August 2011 and aimed to remove tariffs on over 94% of trade within ten years. You need a certificate of origin to claim the lower rate."),
("How much does India export to Japan?", "About US$6.04 billion in FY2025-26, slightly down from about US$6.25 billion the year before."),
("What do Japanese buyers source from India?", "Mainly organic chemicals, vehicles, machinery, aluminium and seafood, plus smaller volumes of food, textiles and consumer goods.")) + sources(
("Embassy of India, Tokyo: India-Japan commercial relations", "https://www.indembassy-tokyo.gov.in/eoityo_pages/NjA,"),
("The Logical Indian: India's main exports to Japan", "https://thelogicalindian.com/india-japan-goyal-investment-trade-123886/"),
("Tribune India / ASSOCHAM: India-Japan trade outlook", "https://www.tribuneindia.com/news/business/india-japan-trade-could-scale-to-usd-50-bn-by-2030-as-exports-diversify-assocham/")))

# ---------------- SINGAPORE & MALAYSIA ----------------
P_(slug="products-to-import-from-india-to-singapore-malaysia-2027", view="blog-sgmy-2027",
title="Best Products to Import from India to Singapore and Malaysia in 2027",
seo_title="India to Singapore & Malaysia: 2027 Products | Teak & Tide",
desc="India's exports to Singapore and Malaysia jumped in 2026 under CECA. What buyers in both countries should source from India in 2027, and what to check.",
crumb="Singapore and Malaysia: 2027", eyebrow="2027 buyer guide · Singapore and Malaysia",
sub="Exports from India to Singapore and Malaysia surged in 2026. Here is what that means for buyers in both markets, and the products to look at in 2027.",
tag="SINGAPORE & MALAYSIA 2027",
short="India's exports to Singapore more than doubled to about US$11.07 billion in April-September 2026, and exports to Malaysia rose about 83%. India has CECA agreements with Singapore (since 2005) and Malaysia (since 2011), and the ASEAN-India goods agreement is being reviewed. Singapore charges duty on very few goods, while Malaysia applies sales tax of 5% or 10%. Spices, rice, tea, textiles and halal food are natural picks for 2027.",
cta_t="Buying from India for Singapore or Malaysia?", cta_p="We source and check suppliers, manage halal and food documentation, and inspect goods before shipment to Singapore or Port Klang.",
cat_href="/blog/import-from-india-to-singapore/", cat_label="Singapore import guide", wa_text="I want to import from India to Singapore or Malaysia in 2027.",
card="India's exports to Singapore and Malaysia surged in 2026: the products to look at in 2027.",
body='''
    <p>Singapore and Malaysia are two of India's closest trading partners in South-East Asia, with large Indian communities and long-standing trade agreements. 2026 brought a sharp jump in Indian exports to both.</p>
    <h2>Where trade stands</h2>
    <ul>
      <li>India's exports to Singapore rose about 103% to about US$11.07 billion in April-September 2026, and to Malaysia by about 83%, according to the Ministry of Commerce.</li>
      <li>India's agreements: the India-Singapore CECA (in force since 2005) and the Malaysia-India CECA (since 2011), plus the ASEAN-India Trade in Goods Agreement, which is under review.</li>
      <li>India-ASEAN trade reached about US$128 billion in FY2025-26.</li>
    </ul>
    <h2>Categories to consider</h2>
    ''' + picks([
        ('spices', 'Spices and blends for the region\'s Indian, Malay and Chinese cuisines.'),
        ('rice', 'Basmati and South Indian rice varieties such as Ponni and Sona Masoori.'),
        ('tea', 'Indian tea and coffee for food service and retail.'),
        ('apparel', 'Festival and everyday Indian clothing for the large Indian-origin communities.'),
        ('craft', 'Handicrafts, decor and religious and festival goods.'),
    ]) + '''
    <h2>What to check</h2>
    <ul>
      <li>Singapore: very few goods pay duty, but imports pay 9% GST and need a TradeNet permit; food needs SFA licensing. See our <a href="/blog/import-from-india-to-singapore/">Singapore guide</a>.</li>
      <li>Malaysia: use AIFTA or CECA certificates of origin for lower duty, add sales tax of 5% or 10%, and check halal requirements. See our <a href="/blog/import-from-india-to-malaysia/">Malaysia guide</a>.</li>
      <li>Both: food safety tests to local limits and clear labelling.</li>
    </ul>
    ''' + AGENT + faq(
("Did India's exports to Singapore and Malaysia grow in 2026?", "Yes. In April-September 2026, India's exports to Singapore rose about 103% to about US$11.07 billion and exports to Malaysia rose about 83%, according to the Ministry of Commerce."),
("Does Singapore charge import duty on Indian goods?", "For most goods, no. Singapore charges duty only on alcohol, tobacco, motor vehicles and petroleum products, but imports pay 9% GST."),
("What trade agreements cover India and Malaysia?", "The Malaysia-India CECA, in force since 2011, and the ASEAN-India Trade in Goods Agreement. Use the right certificate of origin to claim lower duty.")) + sources(
("PIB factsheet: India's exports to FTA partners, April-September 2026", "https://pib.gov.in/FactsheetDetails.aspx?Id=151203"),
("Maritime Gateway: exports to Singapore, Malaysia and Sri Lanka; CECA dates", "https://www.maritimegateway.com/indias-exports-to-singapore-double-as-malaysia-and-sri-lanka-post-sharp-gains/"),
("Times of Oman: India-ASEAN trade US$128 billion and AITIGA review", "https://timesofoman.com/article/178876-indiaasean-trade-reaches-128-billion-aitiga-review-offers-scope-for-balanced-growth")))
