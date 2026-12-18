"""Batch 17 (18 Dec 2026): list A1 items 6, 7 and two pages of item 8.
India vs Bangladesh (apparel), India vs Turkey (rugs and apparel), /cbm-calculator/, /landed-cost-calculator/."""
from posts_v7 import faq, AGENT
from posts_v15 import table, sources as _s
NOTE = 'Facts checked on 18 December 2026.'
def sources(*items): return _s(*items, note=NOTE)

TOOLCSS = '''
    <style>
      .tool{border:1px solid rgba(12,51,38,.14);border-radius:16px;padding:22px;margin:26px 0;background:#fff;box-shadow:0 10px 26px rgba(12,51,38,.06)}
      .tool h2{margin-top:0}
      .tool form{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:14px 0}
      .tool label{display:flex;flex-direction:column;font-size:14px;font-weight:600;color:#0c3326;gap:6px}
      .tool input,.tool select{font:inherit;font-weight:400;padding:10px 12px;border:1px solid rgba(12,51,38,.25);border-radius:10px;background:#fbfaf6;min-width:0}
      .tool-out{background:#f4f1e8;border-radius:12px;padding:14px 16px;font-size:15px}
      .tool-out p{margin:4px 0}
      .tool-note{color:#5b6b64;font-size:13px}
      .tool-tip{color:#0c3326;font-weight:600;margin-top:8px!important}
      .tool-table{width:100%;border-collapse:collapse}
      .tool-table td{padding:6px 4px;border-bottom:1px solid rgba(12,51,38,.1)}
      .tool-table td:last-child{text-align:right;white-space:nowrap}
      .tool-total td{font-weight:700;color:#0c3326}
    </style>'''

CBM_TOOL = '''
    <div class="tool" id="cbm">
      <h2>CBM and container calculator</h2>
      <p>Enter the outer size of one carton and how many cartons you have. The answer updates as you type.</p>
      <form id="tool-cbm">
        <label>Length<input id="cbm-l" type="number" min="0" step="any" inputmode="decimal" value="60"></label>
        <label>Width<input id="cbm-w" type="number" min="0" step="any" inputmode="decimal" value="40"></label>
        <label>Height<input id="cbm-h" type="number" min="0" step="any" inputmode="decimal" value="40"></label>
        <label>Unit<select id="cbm-unit"><option value="cm">cm</option><option value="in">inches</option></select></label>
        <label>Number of cartons<input id="cbm-q" type="number" min="0" step="1" inputmode="numeric" value="100"></label>
        <label>Gross weight per carton (kg)<input id="cbm-kg" type="number" min="0" step="any" inputmode="decimal" value="12"></label>
      </form>
      <div class="tool-out" id="cbm-out" aria-live="polite"></div>
      <p class="tool-note">Container counts use practical loading volumes of about 28 CBM for a 20ft, 58 CBM for a 40ft and 68 CBM for a 40ft high cube, not the full internal volume. Runs in your browser; nothing is saved or sent.</p>
    </div>'''

LC_TOOL = '''
    <div class="tool" id="landed">
      <h2>Landed cost calculator</h2>
      <p>Use the same currency in every box. The answer updates as you type.</p>
      <form id="tool-lc">
        <label>Unit price (FOB)<input id="lc-price" type="number" min="0" step="any" inputmode="decimal" value="4.50"></label>
        <label>Quantity<input id="lc-qty" type="number" min="0" step="1" inputmode="numeric" value="2000"></label>
        <label>Freight to your port<input id="lc-freight" type="number" min="0" step="any" inputmode="decimal" value="1200"></label>
        <label>Insurance<input id="lc-ins" type="number" min="0" step="any" inputmode="decimal" value="45"></label>
        <label>Duty rate %<input id="lc-duty" type="number" min="0" step="any" inputmode="decimal" value="12"></label>
        <label>Extra tariff % (if any)<input id="lc-extra" type="number" min="0" step="any" inputmode="decimal" value="0"></label>
        <label>Duty charged on<select id="lc-basis"><option value="cif">CIF value (UK, EU, most countries)</option><option value="fob">FOB value (USA, Canada, Australia)</option></select></label>
        <label>Import VAT / GST %<input id="lc-vat" type="number" min="0" step="any" inputmode="decimal" value="20"></label>
        <label>Other costs (broker, port, delivery)<input id="lc-other" type="number" min="0" step="any" inputmode="decimal" value="350"></label>
      </form>
      <div class="tool-out" id="lc-out" aria-live="polite"></div>
      <p class="tool-note">An estimate only. Duty depends on the exact tariff code, origin rules and any trade agreement. Runs in your browser; nothing is saved or sent.</p>
    </div>'''

PAGES = []
PAGES.append(dict(
slug="cbm-calculator", view="lp-cbm-calc",
seo_title="CBM Calculator: Cartons, Container Fit & Air Weight",
desc="Free CBM calculator for shipments from India: total volume, how many cartons fit a 20ft, 40ft or 40HC container, and air chargeable weight.",
crumb="CBM calculator", eyebrow="Free tool · Shipping",
h1="CBM calculator for cartons and containers",
sub="Work out the volume of your order, whether it suits LCL or a full container, and what an airline will charge you for.",
wa_text="I used your CBM calculator and need help with a shipment from India.",
tool=True,
intro=TOOLCSS + "<p>CBM (cubic metre) is the unit sea freight is sold in. Before you ask a forwarder for a rate, or decide between a shared container and a full one, you need this number. Suppliers in India will usually tell you the carton size and the number of cartons, so that is all the calculator asks for.</p>",
short="CBM is length × width × height of one carton in metres, multiplied by the number of cartons. A 60 × 40 × 40 cm carton is 0.096 CBM, so 100 cartons are 9.6 CBM. Below about 15 CBM a shared (LCL) container is usually cheaper; a 20ft holds about 28 CBM of cartons in practice and a 40ft about 58.",
body=CBM_TOOL + '''
    <h2>How the calculation works</h2>
    <p>Measure the outside of one packed carton, not the product inside it. In centimetres the formula is:</p>
    <p><strong>CBM per carton = length × width × height ÷ 1,000,000</strong></p>
    <p>Multiply by the number of cartons and you have the shipment volume. If your supplier gives sizes in inches, multiply each side by 2.54 first, or switch the unit in the calculator. One CBM is about 35.3 cubic feet.</p>
    <p>Round the carton size up, not down. Indian export cartons are often packed by hand, and a carton listed as 60 cm can bulge to 61 or 62. On 500 cartons that adds a lot. When the goods are ready, ask the supplier for the final packing list with real sizes and gross weights, and run the numbers again.</p>

    <h2>What fits in a container</h2>
    <p>The internal volume printed on a container is more than you can load. Cartons rarely fit the walls exactly, the door frame is lower than the roof, and you lose space to pallets and dunnage. That is why the calculator uses practical figures.</p>
    ''' + table([
        ('20ft standard', '5.90 × 2.35 × 2.39 m', 'about 33.2 m³', 'about 28 CBM', '25,000 kg'),
        ('40ft standard', '12.03 × 2.35 × 2.39 m', 'about 67.7 m³', 'about 58 CBM', '27,600 kg'),
        ('40ft high cube', '12.00 × 2.33 × 2.66 m (minimum)', 'about 76 m³', 'about 68 CBM', '26,330 kg'),
    ], ('Container', 'Internal size (L × W × H)', 'Internal volume', 'Practical load we plan on', 'Approx. max payload')) + '''
    <p>Internal sizes and payloads are typical figures published by DSV and DHL; boxes vary by owner and age. Heavy goods such as stone, brassware or rice often hit the weight limit long before the box is full, so check both. Road limits at the destination can also be lower than the container's own payload.</p>

    <h2>LCL or a full container?</h2>
    <p>With LCL (less than container load) you pay per CBM, plus fixed charges at both ends for consolidation, documents and handling. Those fixed charges are why LCL looks cheap on paper and less cheap on the final invoice. Many LCL tariffs charge on "weight or measure", where 1,000 kg counts as 1 CBM, so dense cargo is charged by weight.</p>
    <p>As a rough guide, below about 15 CBM LCL usually wins. Between about 15 and 28 CBM, ask for both an LCL rate and a 20ft rate, because the full container is often cheaper and the cargo is not handled at a consolidation warehouse. A full container also cuts the risk of damage and delay when another shipper's cargo in the same box is held by customs.</p>

    <h2>Air freight and courier weight</h2>
    <p>Airlines charge on the higher of the actual weight and the volumetric weight. For air cargo the common divisor is 6,000 (cm³ per kg); express couriers usually use 5,000, which makes light, bulky parcels dearer. A carton of 60 × 40 × 40 cm counts as 16 kg by air and 19.2 kg by courier, even if it weighs 8 kg. Cushions, baskets and lampshades are the usual surprises.</p>
    <p>Next step: put the freight quote into the <a href="/landed-cost-calculator/">landed cost calculator</a> to see the price per unit at your door. For other calculators, see the <a href="/free-tools/">free tools hub</a> and the full <a href="/buyer-toolkit/">Buyer Toolkit</a>. If you are choosing a delivery term at the same time, compare them in the <a href="/incoterms-cost-comparison/">Incoterms cost comparison</a>.</p>
    ''' + faq(
("How do I calculate CBM for a shipment?", "Multiply the length, width and height of one carton in centimetres, divide by 1,000,000, then multiply by the number of cartons. A 50 × 40 × 30 cm carton is 0.06 CBM, so 200 cartons are 12 CBM."),
("How many CBM fit in a 20ft container?", "The internal volume is about 33 m³, but most shippers plan on about 25 to 28 CBM of cartons because of gaps, the door height and pallets. A 40ft takes about 55 to 58 CBM and a 40ft high cube about 65 to 68 CBM."),
("When should I choose a full container instead of LCL?", "Get both prices once you pass about 15 CBM. Near 20 CBM a 20ft container is often cheaper than LCL once the fixed charges at both ends are added, and the goods are handled less.")) + sources(
("DSV: dry container dimensions (20ft and 40ft)", "https://www.dsv.com/en-us/our-solutions/modes-of-transport/sea-freight/shipping-container-dimensions/dry-container"),
("DHL Global Forwarding: container sizes and types (40ft high cube)", "https://www.dhl.com/us-en/home/global-forwarding/freight-forwarding-education-center/cargo-container-sizes-and-types.html")),
))

PAGES.append(dict(
slug="landed-cost-calculator", view="lp-landed-calc",
seo_title="Landed Cost Calculator for Imports from India",
desc="Free landed cost calculator: add freight, insurance, duty, extra tariffs, import VAT or GST and local costs to an Indian FOB price to get cost per unit.",
crumb="Landed cost calculator", eyebrow="Free tool · Costing",
h1="Landed cost calculator for goods from India",
sub="Turn a supplier's FOB price into what one unit really costs you at your warehouse.",
wa_text="I used your landed cost calculator and need help pricing a product from India.",
tool=True,
intro=TOOLCSS + "<p>An Indian supplier quotes $4.50 a piece and the product sells for $12 at home. Is that a good margin? You can't tell until freight, duty, tax and the broker are added. Landed cost is that full figure, divided by the number of units.</p>",
short="Landed cost is the supplier price plus freight, insurance, import duty, any extra tariff, import VAT or GST and local charges, divided by the number of units. The US, Canada and Australia charge duty on the FOB value; the UK and EU charge it on the CIF value, which includes freight and insurance.",
body=LC_TOOL + '''
    <h2>What goes into landed cost</h2>
    <ol>
      <li><strong>Goods value.</strong> The FOB price times the quantity. If your quote is EXW, add the supplier's cost to the Indian port first.</li>
      <li><strong>Freight and insurance.</strong> Sea or air freight to your port. Cargo insurance is often quoted at around a fraction of a percent of the value; use the real quote.</li>
      <li><strong>Import duty.</strong> A percentage set by the tariff code of the product and the trade terms between your country and India.</li>
      <li><strong>Extra tariffs.</strong> Additional duties on top of the normal rate. In the US, most Indian goods pay an extra 10% under Section 301 in December 2026.</li>
      <li><strong>Import VAT or GST.</strong> Charged on the customs value plus duty in most countries. Registered businesses can usually reclaim it, so it is mainly a cash-flow cost.</li>
      <li><strong>Local costs.</strong> Customs broker, port and terminal charges, delivery to your warehouse, and in the US the government fees below.</li>
    </ol>

    <h2>FOB or CIF: which value is taxed?</h2>
    ''' + table([
        ('United States', 'FOB (transaction value)', 'MPF 0.3464% of value (minimum $34.58, maximum $670.86 per formal entry from 1 October 2026) and HMF 0.125% on sea freight', 'Normal duty plus 10% Section 301 on most Indian goods'),
        ('European Union', 'CIF (value at the EU border)', 'Import VAT at the country rate on CIF plus duty', 'Normal duty until the EU–India agreement is in force'),
        ('United Kingdom', 'CIF', 'Import VAT 20% (lower rates for some goods)', 'Many goods 0% under the India–UK agreement since 15 July 2026, with proof of origin'),
        ('Canada', 'FOB (value for duty)', '5% GST, or HST in some provinces', 'Normal (MFN) duty until the Canada–India agreement is in force'),
        ('Australia', 'FOB (customs value)', '10% GST on the value of the taxable import, which includes freight, insurance and duty', 'Most goods 0% under ECTA with proof of origin'),
    ], ('Market', 'Duty charged on', 'Main tax and fees', 'India-specific point')) + '''
    <p>The duty column in our <a href="/import-duty-checker/">import duty checker</a> gives India's current status by country. For the US position in detail, read <a href="/blog/us-tariffs-on-indian-goods/">US tariffs on Indian goods</a>; for the EU, see <a href="/blog/eu-india-fta-duty-cuts/">EU–India FTA duty cuts by product</a>.</p>

    <h2>A worked example</h2>
    <p>Take 2,000 cotton tea towels at $1.80 FOB Nhava Sheva, shipped to a UK importer with $650 sea freight and $30 insurance. Goods are $3,600, so the CIF value is $4,280. If the towels meet the India–UK origin rules the duty is 0%, and import VAT at 20% is $856. With $300 for the broker and delivery, the total is $5,436, or about $2.72 a towel, and about $2.29 once the VAT is reclaimed. Without proof of origin the normal UK duty would apply, so ask your supplier for the origin statement before you price the range.</p>

    <h2>Costs buyers often forget</h2>
    <ul>
      <li>Samples and courier, and the cost of a second sample round.</li>
      <li>Lab tests (food, cosmetics, children's products) and an inspection before the balance is paid.</li>
      <li>Bank charges on international transfers and currency conversion.</li>
      <li>Destination port storage if customs paperwork is late.</li>
      <li>Defects: plan for a small percentage of seconds even with a good supplier.</li>
    </ul>
    <p>Need the freight volume first? Use the <a href="/cbm-calculator/">CBM calculator</a>. Comparing several suppliers? The <a href="/supplier-quote-comparison/">supplier quote comparison</a> tool lines them up, and the <a href="/incoterms-cost-comparison/">Incoterms comparison</a> shows what each delivery term includes. All calculators are on the <a href="/free-tools/">free tools</a> page.</p>
    ''' + faq(
("What is included in landed cost?", "The product price, freight, insurance, import duty, any extra tariff, import VAT or GST and local costs such as the customs broker, port charges and delivery. Divide the total by the number of units to get the landed cost per unit."),
("Is US duty charged on the FOB or CIF value?", "On the FOB transaction value. International freight and insurance are not part of the US duty base, but the merchandise processing fee and, for sea freight, the harbor maintenance fee are added."),
("Can I reclaim import VAT or GST?", "Usually, if your business is registered for VAT or GST in the importing country. It then works as a cash-flow cost rather than a real cost, which is why the calculator also shows the cost per unit without it.")) + sources(
("CBP Dec. 26-14: FY2027 customs user fees (Federal Register, PDF)", "https://public-inspection.federalregister.gov/2026-15530.pdf"),
("Great Lakes Customs Law: Section 301 forced-labor tariff rates by country", "https://greatlakescustomslaw.com/section-301-forced-labor-tariff-rates-by-country-2026/")),
))

POSTS = []
def P_(**k): POSTS.append(dict(k))

P_(slug="india-vs-bangladesh-apparel", view="blog-india-vs-bangladesh", mins=8,
title="India vs Bangladesh for Apparel: Duty, Cotton, Wages and Which Garments Suit Each",
seo_title="India vs Bangladesh for Apparel: Duty, Cotton, Wages",
desc="Clothing from India or Bangladesh? Export size, cotton supply, wages, December 2026 duty in the US, EU, UK and Canada, and which garments suit each.",
crumb="India vs Bangladesh: apparel", eyebrow="Country comparison · Apparel",
sub="Two neighbours, two very different garment industries. Here is how they compare on the things that change your price and your risk.",
tag="COMPARISON",
short="Bangladesh is the bigger clothing exporter (about US$38.7 billion of garments in FY2025-26) and still sells duty-free into the EU, UK and Canada as a least developed country. India's garment exports are smaller, about ₹1.39 lakh crore, but it grows its own cotton and covers a far wider range of fabrics, prints and handwork. In the US both pay an extra 10% in December 2026.",
cta_t="Comparing India and Bangladesh?", cta_p="Send your tech pack and target price. We get Indian quotes on the same specification so you can compare like for like.",
cat_href="/textiles/", cat_label="Textiles and apparel from India",
wa_text="I am comparing India and Bangladesh for apparel.",
card="Export size, cotton, wages, December 2026 duty in four markets, and which garments suit each country.",
body='''
    <p>Bangladesh is the name most buyers think of for basics at volume, and for good reason. But the two countries are not doing the same job. Bangladesh is built around very large factories sewing a fairly narrow range of products for big brands. India is spread across dozens of clusters, from Tiruppur knitwear to Jaipur prints to Ludhiana woollens, and it makes the fibre and fabric as well as the garment.</p>

    <h2>The two industries in numbers</h2>
    ''' + table([
        ('Garment exports, latest year', 'Readymade garments ₹1,39,350 crore in FY2025-26 (DGCI&S, provisional)', 'US$38.70 billion of garments in FY2025-26 (EPB), down 1.64%'),
        ('Biggest markets', 'Spread widely; EU apparel exports a record US$4.66 billion in FY2025-26', 'EU 49.25%, US 20.01%, UK 11.34%, Canada 3.47%'),
        ('Cotton', 'Grows its own: USDA forecasts 23.5 million bales for 2026/27', 'Imports nearly all of it: USDA forecasts 7.2 million bales of imports in 2026/27'),
        ('Wages', 'About US$170 a month for garment workers (USTR notice, December 2026)', 'Minimum wage raised in November 2026 from Tk 12,500 to Tk 17,000 a month, a 36% rise'),
    ], ('', 'India', 'Bangladesh')) + '''
    <p>Indian textile exports, including yarn, fabric, home textiles and handicrafts, came to about US$35.8 billion in FY2025-26. Garments are the largest single part of that. Bangladesh's total exports were about US$48 billion, so clothing is most of its export economy, which explains why the whole country's trade policy is built around it.</p>

    <h2>Duty in December 2026</h2>
    ''' + table([
        ('United States', 'Normal duty plus 10% (Section 301)', 'Normal duty plus 10% (Section 301)'),
        ('European Union', 'Normal duty, 12% on most knitted and woven garments, until the EU–India agreement is in force', '0% under Everything But Arms, if the origin rules are met'),
        ('United Kingdom', '0% on most garments with proof of origin, since 15 July 2026', '0% under the UK preference scheme for least developed countries'),
        ('Canada', 'Normal duty, up to 18% on clothing, until the Canada–India agreement is in force', '0% under Canada’s least developed country tariff, if the origin rules are met'),
    ], ('Market', 'From India', 'From Bangladesh')) + '''
    <h3>United States</h3>
    <p>Since 24 July 2026 both countries pay an extra 10% under Section 301, on top of the normal duty. On 3 December 2026 the US Trade Representative proposed a higher rate for Bangladesh, of up to 18% including the existing duty, or up to 20% if talks go badly. Hearings start on 25 January 2027, so nothing has changed at the border yet. For India, a 17% rate is linked to the interim trade deal announced on 14 December 2026, and is not in force either. Our <a href="/blog/us-tariffs-on-indian-goods/">US tariffs on Indian goods</a> page tracks this.</p>
    <h3>European Union</h3>
    <p>This is Bangladesh's biggest advantage today. As a least developed country it ships clothing to the EU duty-free. It was due to lose that status on 24 November 2026, but the UN General Assembly moved the date to 24 November 2029, and the EU normally adds a transition period after graduation. India signed its agreement with the EU on 16 December 2026; in the EU's schedule, garments go to 0% on the day it starts, but it still needs the European Parliament's consent. See <a href="/blog/eu-india-fta-duty-cuts/">EU–India FTA duty cuts by product</a>.</p>
    <h3>Canada</h3>
    <p>India and Canada concluded negotiations on their trade agreement on 12 December 2026. India's commerce ministry says Canadian duties of up to 18% on textiles and apparel go on the day it enters into force. Both sides aim to sign in 2027, so plan on today's duty for now.</p>

    <h2>Which garments suit which country?</h2>
    ''' + table([
        ('Basic T-shirts, polos, fleece, at very high volume', 'Get quotes from both; Bangladesh is hard to beat for the EU and Canada', 'Duty-free access and very large knit factories'),
        ('Cotton knitwear and kidswear in mid volumes', 'India (Tiruppur)', 'Home-grown cotton, from yarn to garment in one district'),
        ('Printed, block-printed and embroidered womenswear', 'India (Jaipur, Delhi NCR, Mumbai)', 'Print and handwork clusters, smaller runs possible'),
        ('Denim', 'Both', 'Bangladesh has big denim sewing capacity; India also weaves its own denim'),
        ('Woollen knitwear and winter wear', 'India (Ludhiana)', 'Established woollen knitwear cluster'),
        ('Organic and traceable cotton', 'India', 'Cotton grown, ginned and spun in the same country makes tracing easier'),
    ], ('Product', 'Where we would start', 'Why')) + '''
    <p>This is our judgement from how the two industries are set up, not a rule. A good Bangladeshi factory will beat an average Indian one on a basic T-shirt, and the reverse is true for a hand-embroidered kurta.</p>

    <h2>Order size and lead time</h2>
    <p>Bangladesh's large factories are set up for long runs of one style; small orders are often turned away or passed to subcontractors. India has big exporters too, but also many mid-size and small units, which is why first orders of a few hundred pieces per style are easier to place. Bangladesh imports much of its woven fabric, so fabric arrival can add weeks unless the mill is local. In India the fabric is usually sourced at home. Read our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a> before you ask for prices.</p>

    <h2>How to compare fairly</h2>
    <ol>
      <li>Send the same tech pack, fabric specification and size set to both.</li>
      <li>Ask for FOB prices and work out the duty for your market, not just the unit price. The <a href="/landed-cost-calculator/">landed cost calculator</a> does this.</li>
      <li>For the EU, UK or Canada, ask the Bangladeshi supplier how the origin rule is met, and the Indian supplier whether it can issue the proof of origin for the UK deal.</li>
      <li>Check compliance: social audits, wastewater and building safety. Our <a href="/factory-audit-india/">factory audit</a> page explains what an audit covers.</li>
      <li>Wash-test and measure both samples before deciding.</li>
    </ol>
    <p>Also comparing other countries? Read <a href="/blog/india-vs-vietnam-home-textiles/">India vs Vietnam for home textiles</a> and <a href="/blog/sourcing-from-india-vs-china/">India vs China</a>. For Indian clusters, see <a href="/blog/clothing-manufacturers-in-india/">clothing manufacturers in India</a> and <a href="/blog/clothing-apparel-from-india-2027/">clothing and apparel from India in 2027</a>.</p>
    ''' + AGENT + faq(
("Is Bangladesh cheaper than India for clothing?", "For basic, high-volume garments to the EU, UK or Canada, often yes, mainly because Bangladesh pays no duty there. For mid volumes, prints, handwork and cotton-rich products, India is often competitive, and from the US both pay the same extra 10% in December 2026."),
("Does Bangladesh still get duty-free access to the EU?", "Yes. Its graduation from least developed country status was moved from November 2026 to 24 November 2029, so EU duty-free access under Everything But Arms continues for now, subject to the origin rules."),
("Do Indian garments enter the UK duty-free?", "Most do since the India–UK agreement came into force on 15 July 2026, as long as they meet the origin rules and the supplier provides a valid origin statement.")) + sources(
("PIB: textile exports FY2025-26 incl. readymade garments, carpets, handicrafts (28 July 2026)", "https://pib.gov.in/PressReleasePage.aspx?PRID=2290322"),
("The Financial Express (Dhaka): Bangladesh RMG exports US$38.70 billion in FY26, EPB data", "https://thefinancialexpress.com.bd/home/eu-share-erodes-as-bangladesh-rmg-exports-slip-164pc-to-3870b-in-fy26"),
("Asia News Network: India textile and garment exports US$35.8 billion in 2025-26", "https://asianews.network/indias-textiles-and-garment-exports-decline-2-2-to-35-8-billion-in-2025-26/"),
("Apparel Resources: India's apparel exports to the EU US$4.66 billion in FY26", "https://apparelresources.com/business-news/trade-business-news/indias-apparel-exports-eu-reach-record-us4-66-bn-fy26/"),
("USDA FAS: Cotton: World Markets and Trade, November 2026 (PDF)", "https://apps.fas.usda.gov/psdonline/circulars/2026/11/cotton.pdf"),
("Federal Register: USTR proposed action on Bangladesh, 3 December 2026 (PDF)", "https://www.govinfo.gov/content/pkg/FR-2026-12-03/pdf/2026-24548.pdf"),
("Great Lakes Customs Law: Section 301 forced-labor tariff rates by country", "https://greatlakescustomslaw.com/section-301-forced-labor-tariff-rates-by-country-2026/"),
("Dhaka Tribune: Bangladesh LDC graduation moved to 24 November 2029", "https://www.dhakatribune.com/amp/bangladesh/development/423253/bangladesh-wins-three-more-years-before-ldc"),
("Asia News Network: Bangladesh wage board sets garment minimum wage at Tk 17,000", "https://asianews.network/?p=317076"),
("PIB: India–Canada CEPA concluded (13 December 2026)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349174&lang=1&reg=1")),
)

P_(slug="india-vs-turkey-rugs-apparel", view="blog-india-vs-turkey", mins=8,
title="India vs Turkey for Rugs and Apparel: Handmade vs Machine-Made, Duty and Lead Time",
seo_title="India vs Turkey for Rugs and Apparel: Duty, Lead Time",
desc="Rugs and clothing from India or Turkey? Handmade vs machine-made carpets, export data, December 2026 duty in the US, EU and UK, and lead times.",
crumb="India vs Turkey: rugs and apparel", eyebrow="Country comparison · Rugs and apparel",
sub="Turkey wins on speed to Europe and machine-made carpet. India wins on handmade rugs and cotton. The details decide which one fits your range.",
tag="COMPARISON",
short="For handmade rugs (hand-knotted, hand-tufted, flatweave dhurries), India is the stronger base; its carpet exports were ₹12,887 crore in FY2025-26. Turkey is built on machine-made carpet, about 77% of its US$2.0 billion carpet exports in January–September 2026. For apparel, Turkey's edge is its customs union with the EU and short trucking times; India's is cotton, range and price.",
cta_t="Comparing India and Turkey?", cta_p="Send your rug or garment specification. We get Indian quotes on the same terms, including samples, so you can compare.",
cat_href="/textiles/", cat_label="Home textiles and rugs from India",
wa_text="I am comparing India and Turkey for rugs or apparel.",
card="Handmade vs machine-made rugs, apparel export data, December 2026 duty and lead times.",
body='''
    <p>Buyers usually come to this question from one of two places. A rug buyer sees Turkish machine-made rugs at a low price and wonders whether India can match it. Or a European fashion buyer wants to move some orders out of Turkey because costs there have risen. The answer is different for each, so we treat rugs and apparel separately.</p>

    <h2>Rugs: two different products</h2>
    ''' + table([
        ('Main type', 'Handmade: hand-knotted, hand-tufted, flatweave dhurries, braided and jute', 'Machine-made (woven and tufted on power looms)'),
        ('Export size', 'Carpets ₹12,887 crore in FY2025-26 (DGCI&S, provisional)', 'US$2.017 billion in January–September 2026, of which machine-made US$1.56 billion'),
        ('Biggest buyer', 'United States, reported at around 60% of exports in FY2024-25', 'United States, US$448 million in January–September 2026'),
        ('Main centres', 'Bhadohi–Mirzapur (Uttar Pradesh), Panipat (Haryana), Jaipur (Rajasthan)', 'Gaziantep is the best-known machine-carpet centre'),
        ('Order size', 'Small runs and custom sizes and colours are normal', 'Large runs of standard sizes; custom designs need bigger orders'),
    ], ('', 'India', 'Turkey')) + '''
    <p>If you sell an affordable printed or woven rug in standard sizes, Turkey is a real option, and your Indian quotes may not beat it. If you sell wool, jute, cotton or viscose rugs made by hand, in your own colours and sizes, India is where most of that world supply comes from. Panipat also makes machine-tufted and flatweave rugs and cotton bath mats in volume, which sits between the two.</p>
    <p>More on Indian rug types, knot counts and quality checks in our <a href="/blog/rug-dhurrie-manufacturers-india/">rug and dhurrie manufacturers guide</a>.</p>

    <h2>Apparel: speed against range</h2>
    <p>Turkey exported US$16.77 billion of clothing in 2025, down about 6% on 2024, according to the Turkish exporters' assembly figures compiled by AKİB. Its five biggest markets were Germany (US$2.64 billion), the Netherlands (US$1.91 billion), Spain (US$1.68 billion), the UK (US$1.40 billion) and the US (US$0.87 billion). That is a Europe-focused industry: a European buyer can get a top-up order by truck in days rather than waiting weeks for a ship.</p>
    <p>India's readymade garment exports were ₹1,39,350 crore in FY2025-26, with a wide spread of markets. Its strengths are cotton (USDA forecasts a 2026/27 crop of 23.5 million bales, while Turkey is forecast to import 5.3 million bales), printed and embroidered work, and a large range of mid-size factories.</p>
    ''' + table([
        ('Fast replenishment for European stores', 'Turkey', 'Short trucking times and an EU customs union'),
        ('Cotton basics, knitwear and kidswear', 'India', 'Home-grown cotton, Tiruppur knit cluster'),
        ('Prints, block prints and hand embroidery', 'India', 'Jaipur, Delhi NCR and other craft clusters'),
        ('Denim and fashion-forward jersey for the EU', 'Get quotes from both', 'Both have strong mills; duty and lead time decide'),
        ('US market', 'Get quotes from both', 'India pays an extra 10%, Turkey an extra 12.5%'),
    ], ('Product or need', 'Where we would start', 'Why')) + '''

    <h2>Duty in December 2026</h2>
    ''' + table([
        ('United States', 'Normal duty plus 10% (Section 301)', 'Normal duty plus 12.5% (Section 301)'),
        ('European Union', 'Normal duty until the EU–India agreement is in force: 8% on hand-knotted carpets (5701), 3% to 8% on woven rugs (5702), 12% on most garments', '0% on industrial goods, including textiles, under the EU–Türkiye customs union, with an A.TR movement certificate'),
        ('United Kingdom', '0% on most textiles with proof of origin under the India–UK agreement since 15 July 2026', '0% on most industrial goods with proof of origin under the UK–Türkiye trade agreement'),
    ], ('Market', 'From India', 'From Turkey')) + '''
    <p>The EU is where Turkey has the clear advantage today. That gap closes once the EU–India agreement applies: in the EU's published schedule, carpets under 5701, 5702 and 5705 and most garments go to 0% on the day it starts. It was signed on 16 December 2026 and still needs the European Parliament's consent. Our <a href="/blog/eu-india-fta-duty-cuts/">EU–India FTA duty table</a> lists the lines.</p>
    <p>In the US, the rates above are the extra Section 301 duties in force since 24 July 2026, on top of the normal duty for your 10-digit code. On rugs the base rate varies a lot by fibre and construction, so check it in the US tariff schedule or our <a href="/hs-code-finder-india/">HS code finder</a> before comparing. Canadian buyers should note that India and Canada concluded their agreement on 12 December 2026, with duties on carpets and apparel to go on entry into force.</p>

    <h2>How to compare fairly</h2>
    <ol>
      <li>Compare like with like. A hand-tufted wool rug and a machine-woven polypropylene rug are different products, even if the photos look alike.</li>
      <li>Ask for the price per square metre or square foot, the pile material and weight, and the backing.</li>
      <li>Work out the landed cost for your market, with duty and freight, in the <a href="/landed-cost-calculator/">landed cost calculator</a>. Rugs are bulky, so check volume with the <a href="/cbm-calculator/">CBM calculator</a>.</li>
      <li>For handmade rugs, ask about child-labour checks and certification such as GoodWeave or Care &amp; Fair where your customers expect it.</li>
      <li>Order a sample, and for the first bulk order book an inspection before the balance; see <a href="/quality-inspection-india/">quality inspection in India</a>.</li>
    </ol>
    <p>Comparing other countries too? Read <a href="/blog/india-vs-bangladesh-apparel/">India vs Bangladesh for apparel</a> and <a href="/blog/india-vs-vietnam-home-textiles/">India vs Vietnam for home textiles</a>. For the wider Indian picture, see <a href="/blog/home-textiles-rugs-from-india-2027/">home textiles and rugs from India in 2027</a>.</p>
    ''' + AGENT + faq(
("Are Turkish rugs or Indian rugs better?", "They are mostly different products. Turkey's carpet exports are about three-quarters machine-made, while India is the main source of handmade rugs such as hand-knotted, hand-tufted and flatweave dhurries. Choose by construction and price point, then compare quotes for the same specification."),
("Do Turkish rugs enter the EU duty-free?", "Yes, carpets and other industrial goods move duty-free between Turkey and the EU under their customs union, with an A.TR movement certificate. Indian rugs pay normal EU duty until the EU–India agreement is in force."),
("Is India or Turkey cheaper for clothing?", "It depends on the product and the market. For cotton basics, knitwear and printed or embroidered pieces, India is often cheaper. For fast top-up orders to European stores, Turkey's lead time and EU customs union often make up the difference.")) + sources(
("PIB: textile exports FY2025-26 incl. carpets and readymade garments (28 July 2026)", "https://pib.gov.in/PressReleasePage.aspx?PRID=2290322"),
("Hürriyet Daily News: Turkish carpet exports top $2 billion in the first nine months of 2026", "https://www.hurriyetdailynews.com/turkish-carpet-exports-top-2-billion-in-first-nine-months-of-2026-228261"),
("India Sea Trade News: Indian carpet exporters and the US market", "https://indiaseatradenews.com/indian-carpet-exporters-hit-by-tariffs-pin-hopes-on-revived-bta-talks/"),
("AKİB: Turkish apparel exports, January–December 2025 (PDF, Turkish)", "https://www.akib.org.tr/files/documents/2025/Haberler/2025%20ARALIK%20AYI%20VE%202025%20YILI%20OCAK-ARALIK%20D%C3%96NEM%C4%B0%20HAZIR%20G%C4%B0Y%C4%B0M%20VE%20KONFEKS%C4%B0YON%20%C4%B0HRACAT%20RAPORU.pdf"),
("USDA FAS: Cotton: World Markets and Trade, November 2026 (PDF)", "https://apps.fas.usda.gov/psdonline/circulars/2026/11/cotton.pdf"),
("European Commission Access2Markets: EU–Türkiye customs union", "https://trade.ec.europa.eu/access-to-markets/en/content/eu-turkiye-customs-union"),
("Great Lakes Customs Law: Section 301 forced-labor tariff rates by country", "https://greatlakescustomslaw.com/section-301-forced-labor-tariff-rates-by-country-2026/"),
("PIB: India–Canada CEPA concluded (13 December 2026)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349174&lang=1&reg=1")),
)
