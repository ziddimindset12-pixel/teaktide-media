"""Batch 18 (22 Dec 2026): A1 item 8 (GSM page) + item 10 (Canada buyer page),
A2 item 11 (unit price converter, RFQ template), A2 item 12 (Jaipur, Panipat cluster pages)."""
from posts_v7 import faq, AGENT
from posts_v15 import table, sources as _s
from posts_v17 import TOOLCSS
NOTE = 'Facts checked on 22 December 2026.'
def sources(*items): return _s(*items, note=NOTE)
def rel(*links): return '<p style="margin-top:28px;font-size:15px"><strong>Related:</strong> ' + ' · '.join(f'<a href="{u}">{t}</a>' for u, t in links) + '</p>'
HUB = ('/sourcing-agent-in-india/', 'Sourcing agent in India')

GSM_TOOL = '''
    <div class="tool" id="gsm">
      <h2>GSM calculator</h2>
      <p>Weigh a piece of fabric or a whole towel, measure it, and enter both. The answer updates as you type.</p>
      <form id="tool-gsm">
        <label>Weight of the piece (grams)<input id="gsm-g" type="number" min="0" step="any" inputmode="decimal" value="500"></label>
        <label>Length<input id="gsm-l" type="number" min="0" step="any" inputmode="decimal" value="140"></label>
        <label>Width<input id="gsm-w" type="number" min="0" step="any" inputmode="decimal" value="70"></label>
        <label>Unit<select id="gsm-unit"><option value="cm">cm</option><option value="in">inches</option></select></label>
      </form>
      <div class="tool-out" id="gsm-out" aria-live="polite"></div>
      <p class="tool-note">For towels, weigh the whole towel and use its full size including borders. Runs in your browser; nothing is saved or sent.</p>
    </div>'''

PAGES = []

# ---------------------------------------------------------------- GSM
PAGES.append(dict(
slug="gsm-calculator", view="lp-gsm-calc",
seo_title="GSM Calculator: Fabric & Towel Weight (g/m² to oz/yd²)",
desc="Free GSM calculator: weigh a fabric or towel sample, enter its size and get grams per square metre and oz/yd², with tolerances to agree with Indian mills.",
crumb="GSM calculator", eyebrow="Free tool · Textiles",
h1="GSM calculator for fabric and towels",
sub="Check the weight of a fabric or towel sample yourself, convert GSM to ounces per square yard, and write a GSM spec a mill in India can work to.",
wa_text="I used your GSM calculator and need help sourcing textiles from India.",
tool=True,
rel=[('/cbm-calculator/', 'CBM calculator'), ('/landed-cost-calculator/', 'Landed cost calculator'), ('/unit-price-converter/', 'Unit price converter'), ('/free-tools/', 'All free calculators'), ('/blog/towel-bedsheet-manufacturers-india/', 'Towel and bedsheet manufacturers'), HUB],
intro=TOOLCSS + "<p>GSM (grams per square metre) is the number textile buyers and mills use to agree how heavy a fabric, towel or knit should be. A quote that says \"500 GSM towel\" or \"180 GSM jersey\" is only useful if you can check it when the sample arrives. All you need is a kitchen or postal scale and a tape measure.</p>",
short="GSM is the weight of a fabric in grams divided by its area in square metres. A 70 × 140 cm towel that weighs 500 g is about 510 GSM. To convert to ounces per square yard, divide GSM by 33.906. Agree a GSM range and a tolerance with the mill in writing, and weigh samples again at inspection.",
body=GSM_TOOL + '''
    <h2>How GSM is calculated</h2>
    <p><strong>GSM = weight in grams ÷ (length in metres × width in metres)</strong></p>
    <p>A bath towel of 70 × 140 cm has an area of 0.98 m². If it weighs 500 g, its GSM is 500 ÷ 0.98 ≈ 510. In inches, multiply each side by 0.0254 to get metres first (the calculator does this when you switch the unit).</p>
    <p>US buyers often see fabric weight in ounces per square yard. One oz/yd² is 33.906 g/m², so a 200 GSM fabric is about 5.9 oz/yd². Denim is usually quoted in ounces, towels and knits in GSM.</p>

    <h2>How mills in India measure it</h2>
    <p>Mills rarely weigh a whole roll. They cut a round sample of exactly 100 cm² with a GSM cutter, weigh it on a precision balance and multiply the weight by 100. The formal test methods are ISO 3801 and ASTM D3776, which set how the sample is cut, conditioned and weighed. Conditioning matters: cotton takes up moisture, so a towel weighed straight out of a humid warehouse can read heavier than the same towel weighed in a dry room.</p>
    <p>For towels, most buyers and inspectors simply weigh the finished towel and divide by its size, because that is what the customer gets. Agree in your order which way you will measure, so there is no argument later.</p>

    <h2>Typical GSM ranges</h2>
    ''' + table([
        ('Light towels (gym, beach, budget hotel)', 'about 300–400', 'Quick-drying, thinner pile'),
        ('Everyday bath and hand towels', 'about 400–600', 'The main retail range'),
        ('Premium and spa towels', 'about 600–800+', 'Heavier, softer, slower to dry'),
        ('Shirting, voile, light sheeting', 'under about 150', 'Very light woven fabrics'),
        ('T-shirt jersey, sheeting', 'about 150–250', 'Light to medium'),
        ('Sweatshirts, denim, canvas', 'about 250–400', 'Medium to heavy'),
    ], ('Product', 'Typical GSM', 'Notes')) + '''
    <p>These are broad trade ranges, the same ones our calculator uses for its hint. The right figure for your product depends on the yarn, construction and finish, so treat them as a starting point for talking to the mill, not as a standard.</p>

    <h2>Writing a GSM spec for an Indian supplier</h2>
    <ul>
      <li><strong>Give a target and a tolerance.</strong> "500 GSM ±5%" leaves less room for argument than "500 GSM". Ask the mill what tolerance it can hold for your construction before you fix it.</li>
      <li><strong>Say when it is measured.</strong> Before or after washing? Towels and knits can change weight after the first wash, so state whether your GSM is greige, finished or after one home wash.</li>
      <li><strong>Pair GSM with the other specs.</strong> GSM alone does not make a good towel. Add yarn count and type (for example combed cotton), pile height, size, shrinkage limit and colour fastness.</li>
      <li><strong>Keep a sealed reference sample.</strong> Once you approve a sample, keep one and ask the supplier to keep its twin. Inspectors weigh production pieces against it.</li>
      <li><strong>Check it at inspection.</strong> A pre-shipment inspection should weigh several pieces from different cartons. Our <a href="/aql-calculator/">AQL calculator</a> tells you how many pieces to check for your order size.</li>
    </ul>
    <p>Most Indian towel and bed linen production is in Maharashtra (Solapur), Tamil Nadu (Karur, Erode), Gujarat and Haryana (Panipat). See our <a href="/blog/towel-bedsheet-manufacturers-india/">towel and bedsheet manufacturers guide</a> and the new <a href="/sourcing-from-panipat/">Panipat sourcing guide</a>. For the other calculators, go to the <a href="/free-tools/">free tools hub</a> or the full <a href="/buyer-toolkit/">Buyer Toolkit</a>.</p>
    ''' + faq(
("How do I calculate GSM at home?", "Weigh the item in grams, measure its length and width in metres, multiply the two sides to get the area, and divide the weight by the area. A 50 × 100 cm hand towel weighing 250 g is 250 ÷ 0.5 = 500 GSM."),
("How do I convert GSM to oz per square yard?", "Divide GSM by 33.906. So 300 GSM is about 8.8 oz/yd² and 170 GSM is about 5 oz/yd². To go the other way, multiply ounces by 33.906."),
("What GSM tolerance should I accept from a mill?", "Agree it in writing for your product before production. Many buyers write a target with a plus-or-minus percentage, and state whether the weight is measured before or after washing, then weigh pieces from several cartons at inspection.")) + sources(
("ISO 3801: Textiles, woven fabrics, determination of mass per unit length and mass per unit area", "https://www.iso.org/standard/9335.html"),
("ASTM D3776/D3776M: Standard test methods for mass per unit area (weight) of fabric", "https://store.astm.org/d3776_d3776m-20r25.html")),
))

# ---------------------------------------------------------------- UNIT PRICE CONVERTER
UPC = '''
    <div class="tool" id="upc">
      <h2>Unit price converter</h2>
      <p>Type the price from your quote, pick the unit it is quoted in, and see the same price in every other unit. Add an exchange rate to turn rupee quotes into your currency.</p>
      <form id="tool-upc">
        <label>Price<input id="upc-p" type="number" min="0" step="any" inputmode="decimal" value="2.40"></label>
        <label>Quoted per<select id="upc-u">
          <optgroup label="Weight"><option value="w:1">kg</option><option value="w:0.45359237">lb</option><option value="w:1000">metric tonne (MT)</option><option value="w:100">quintal (100 kg)</option><option value="w:0.001">gram</option></optgroup>
          <optgroup label="Length"><option value="l:1">metre</option><option value="l:0.9144">yard</option></optgroup>
          <optgroup label="Area"><option value="a:1">square metre</option><option value="a:0.09290304">square foot</option></optgroup>
          <optgroup label="Count"><option value="c:1">piece</option><option value="c:12">dozen</option><option value="c:144">gross (144)</option><option value="c:2">pair</option><option value="c:100">100 pieces</option></optgroup>
        </select></label>
        <label>Quote currency<select id="upc-c"><option value="X">My currency (USD, EUR…)</option><option value="INR">Indian rupees (INR)</option></select></label>
        <label>Exchange rate (INR per 1 unit of your currency)<input id="upc-r" type="number" min="0" step="any" inputmode="decimal" placeholder="e.g. today's rate"></label>
      </form>
      <div class="tool-out" id="upc-out" aria-live="polite"></div>
      <p class="tool-note">Enter today's exchange rate from your bank; the tool does not fetch rates. Runs in your browser; nothing is saved or sent.</p>
    </div>
    <script>
    (function(){
      var U={w:[["kg",1],["lb",0.45359237],["metric tonne",1000],["quintal",100],["gram",0.001]],l:[["metre",1],["yard",0.9144]],a:[["square metre",1],["square foot",0.09290304]],c:[["piece",1],["dozen",12],["gross",144],["pair",2],["100 pieces",100]]};
      function v(id){var x=parseFloat(document.getElementById(id).value);return isFinite(x)?x:0}
      function f(n){var d=n<1?4:n<100?2:0;return n.toLocaleString("en-US",{minimumFractionDigits:d,maximumFractionDigits:d})}
      function run(){
        var p=v("upc-p"),sel=document.getElementById("upc-u").value.split(":"),g=sel[0],base=parseFloat(sel[1]),cur=document.getElementById("upc-c").value,r=v("upc-r"),o=document.getElementById("upc-out");
        if(!p){o.innerHTML="Enter a price.";return}
        var per=p/base,rows="";
        U[g].forEach(function(u){var x=per*u[1];var line="<td>per "+u[0]+"</td><td>"+(cur==="INR"?"₹ ":"")+f(x)+"</td>";if(r){line+="<td>"+(cur==="INR"?f(x/r)+" (your currency)":"₹ "+f(x*r))+"</td>"}rows+="<tr>"+line+"</tr>"});
        o.innerHTML="<table class='tool-table'>"+rows+"</table>"+(r?"":"<p class='tool-note'>Add an exchange rate to see the "+(cur==="INR"?"price in your currency":"rupee price")+".</p>");
      }
      var fm=document.getElementById("tool-upc");fm.addEventListener("input",run);fm.addEventListener("change",run);fm.addEventListener("submit",function(e){e.preventDefault();run()});run();
    })();
    </script>'''

PAGES.append(dict(
slug="unit-price-converter", view="lp-unit-price",
seo_title="Unit Price Converter: per kg, lb, MT, sq ft, yard, dozen",
desc="Convert supplier quotes between per kg, lb, tonne and quintal, per metre and yard, per sq m and sq ft, per piece and dozen, and rupees to your currency.",
crumb="Unit price converter", eyebrow="Free tool · Costing",
h1="Unit price converter for quotes from India",
sub="Indian suppliers quote in kilos, quintals, tonnes, square feet, metres or dozens. Put every quote on the same unit before you compare them.",
wa_text="I used your unit price converter and need help comparing quotes from India.",
rel=[('/supplier-quote-comparison/', 'Supplier quote comparison'), ('/landed-cost-calculator/', 'Landed cost calculator'), ('/rfq-template-indian-suppliers/', 'RFQ template'), ('/gsm-calculator/', 'GSM calculator'), ('/buyer-toolkit/', 'Buyer Toolkit'), HUB],
intro=TOOLCSS + "<p>Two quotes can look far apart only because they use different units. A spice exporter may quote per metric tonne, a mandi report per quintal, your US customer per pound, and a rug maker per square foot. This converter puts one price into every unit of the same kind, so you compare like with like.</p>",
short="Divide or multiply by the unit size: 1 lb is 0.4536 kg, 1 quintal is 100 kg, 1 metric tonne is 1,000 kg, 1 yard is 0.9144 m and 1 square foot is 0.0929 m². A price of 2.40 per kg is about 1.09 per lb and 2,400 per tonne. Rupee quotes need today's exchange rate from your bank.",
body=UPC + '''
    <h2>Units you will meet in Indian quotes</h2>
    ''' + table([
        ('Spices, seeds, pulses, rice', 'per kg or per metric tonne (MT); domestic market prices per quintal', '1 quintal = 100 kg; 1 MT = 1,000 kg = 10 quintals'),
        ('Dry fruits and nuts', 'per kg; US buyers often price per lb', '1 kg = 2.2046 lb'),
        ('Fabric, lace, trims', 'per metre; US and UK buyers sometimes per yard', '1 yard = 0.9144 m'),
        ('Rugs and carpets', 'per square foot or per square metre', '1 m² = 10.764 sq ft'),
        ('Leather hides', 'per square foot (sometimes per decimetre in other markets)', 'Ask how the hide area was measured'),
        ('Small goods, trims, buttons', 'per piece, per dozen, per gross or per 100', '1 gross = 144 pieces'),
    ], ('Product', 'How it is usually quoted', 'Conversion to remember')) + '''
    <p>Indian wholesale market prices on the government's Agmarknet portal are reported in rupees per quintal. If you see a mandi price for cumin or turmeric and want to compare it with an export quote per kg, divide by 100, then remember that an export price also covers cleaning, grading, packing, testing, inland transport and the exporter's margin.</p>

    <h2>Before you compare two quotes</h2>
    <ul>
      <li><strong>Same unit.</strong> Convert everything to one unit with the tool above.</li>
      <li><strong>Same trade term.</strong> An EXW price and a FOB price are not comparable. Our <a href="/incoterms-cost-comparison/">Incoterms comparison</a> shows what each term adds.</li>
      <li><strong>Same specification.</strong> Moisture, purity, grade, GSM, thread count or leather thickness change the price more than most buyers expect. Ask every supplier to quote against one written spec; our <a href="/rfq-template-indian-suppliers/">RFQ template</a> helps.</li>
      <li><strong>Same packing.</strong> 25 kg bags, 1 kg retail packs and private-label boxes are different products from a cost point of view.</li>
      <li><strong>Same currency date.</strong> If one supplier quotes in rupees and another in dollars, convert at one rate on one day. Ask rupee quotes to state how long the price holds.</li>
    </ul>
    <p>Once the quotes are on the same basis, line them up in the <a href="/supplier-quote-comparison/">supplier quote comparison</a> tool, then run the winner through the <a href="/landed-cost-calculator/">landed cost calculator</a> to see the price at your door.</p>

    <h2>Lakh and crore</h2>
    <p>Indian suppliers and news reports often write large rupee amounts in lakh and crore. One lakh is 100,000 (written 1,00,000) and one crore is 10 million (1,00,00,000). So ₹25 lakh is ₹2.5 million, and ₹3 crore is ₹30 million. It is worth checking this on any proforma invoice written in rupees.</p>
    ''' + faq(
("How do I convert a price per kg to a price per lb?", "Multiply the price per kg by 0.4536. A price of 5.00 per kg is about 2.27 per lb. To go from per lb to per kg, divide by 0.4536 (or multiply by 2.2046)."),
("What is a quintal in Indian prices?", "A quintal is 100 kg. Indian wholesale markets report prices in rupees per quintal, so divide by 100 for the price per kg. Ten quintals make one metric tonne."),
("How are rugs priced in India?", "Most hand-knotted and handmade rugs are quoted per square foot or per square metre. One square metre is about 10.764 square feet, so a price of 30 per m² is about 2.79 per sq ft.")) + sources(
("Agmarknet (Government of India): agricultural market prices", "https://agmarknet.gov.in/"),
("NIST: SI units and US customary conversion factors", "https://www.nist.gov/pml/owm/metric-si/unit-conversion")),
))

# ---------------------------------------------------------------- RFQ TEMPLATE
RFQ_TEXT = '''REQUEST FOR QUOTATION

From: [Your company name, country]
Contact: [Name, email, phone/WhatsApp]
Date: [date]          Quote needed by: [date]

1. PRODUCT
Product name: [e.g. 100% cotton terry bath towel]
HS code (if known): [6- or 8-digit code]
Specification: [material, grade, size, weight/GSM, colour, finish, moisture/purity for food]
Drawings / reference photos / sample: [attached / will courier]
Certificates needed: [e.g. GOTS, OEKO-TEX, organic, lab report, phytosanitary]

2. QUANTITY
First order: [quantity per design/colour/size]
Please quote for: [e.g. 1,000 / 3,000 / 5,000 pieces]
Expected yearly volume: [estimate]

3. PACKING AND LABELLING
Inner packing: [polybag / retail box / 25 kg bag]
Outer carton: [size limit, units per carton, marks]
Labels: [our brand / private label / barcodes / care and origin labels]

4. DELIVERY
Trade term: [FOB Nhava Sheva / FOB Mundra / CIF (destination port) / EXW]
Destination: [port or city, country]
Required ship date: [date]

5. PLEASE INCLUDE IN YOUR QUOTE
- Unit price in [USD/EUR/INR], and how long the price is valid
- MOQ per design/colour, and price at each quantity above
- Sample cost and sample lead time
- Production lead time after sample approval
- Payment terms you propose
- Carton size, units per carton, gross weight per carton
- Your company details: legal name, address, GST number, IEC number,
  year established, factory or trading company, export markets

6. QUALITY
We will approve a pre-production sample and inspect before shipment
(AQL [2.5 major / 4.0 minor]). Balance payment after inspection.

Thank you. Please reply by [date].'''

PAGES.append(dict(
slug="rfq-template-indian-suppliers", view="lp-rfq-template",
seo_title="RFQ Template for Indian Suppliers (Free, Copy & Paste)",
desc="A request for quotation template for buying from India: spec, quantity tiers, packing, trade term, documents to ask for and how to compare the replies.",
crumb="RFQ template", eyebrow="Free template · Buying",
h1="RFQ template for Indian suppliers",
sub="Send every supplier the same request, get quotes you can actually compare, and learn a lot about each supplier from how they answer.",
wa_text="I used your RFQ template and would like help getting quotes from Indian suppliers.",
rel=[('/supplier-quote-comparison/', 'Supplier quote comparison'), ('/unit-price-converter/', 'Unit price converter'), ('/blog/moq-indian-suppliers-guide/', 'MOQ guide'), ('/blog/payment-terms-with-indian-suppliers/', 'Payment terms guide'), ('/supplier-verification-checklist/', 'Supplier checklist'), HUB],
intro="<p>A request for quotation (RFQ) is the first document a serious supplier sees from you. A vague one (\"send best price for towels\") gets vague answers in different units, on different trade terms, for different qualities. A clear one gets quotes you can line up side by side, and it tells the supplier you know what you are doing.</p>",
short="Send every supplier the same written RFQ with the product specification, quantity tiers, packing, trade term and destination port, and ask for price validity, MOQ, sample cost, lead time, payment terms and the supplier's GST and IEC numbers. Compare only quotes on the same unit and trade term.",
body='''
    <h2>The template</h2>
    <p>Copy it, fill in the brackets and send it by email (keep WhatsApp for follow-ups, so the RFQ stays on record). Delete lines that do not apply to your product.</p>
    <div style="position:relative;margin:18px 0 8px"><button type="button" id="rfq-copy" class="btn btn-green" style="margin-bottom:10px">Copy template</button>
    <pre id="rfq-text" style="white-space:pre-wrap;background:#fbfaf6;border:1px solid rgba(12,51,38,.18);border-radius:12px;padding:16px;font-size:14px;line-height:1.55;overflow-x:auto">''' + RFQ_TEXT + '''</pre></div>
    <script>(function(){var b=document.getElementById("rfq-copy");b.addEventListener("click",function(){var t=document.getElementById("rfq-text").innerText;function done(){b.textContent="Copied";setTimeout(function(){b.textContent="Copy template"},2000)}if(navigator.clipboard){navigator.clipboard.writeText(t).then(done,function(){})}else{var r=document.createRange();r.selectNodeContents(document.getElementById("rfq-text"));var s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand("copy");done()}})})();</script>

    <h2>Why each section matters</h2>
    <h3>Specification</h3>
    <p>The spec is where most quote gaps come from. For food, state purity, moisture and the lab tests you will need. For textiles, state fibre, GSM or thread count and size. For leather, state the leather type, thickness and finish. If you are not sure of the right terms, attach photos and a reference sample and ask the supplier to propose the spec in writing.</p>
    <h3>Quantity tiers</h3>
    <p>Asking for prices at two or three quantities shows you where the supplier's costs drop. It also tells you the real MOQ, which is often a price point more than a hard limit. Our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a> explains how Indian suppliers set MOQs.</p>
    <h3>Trade term and port</h3>
    <p>Ask for FOB at a named Indian port (for example Nhava Sheva, Mundra or Chennai) if you have a forwarder, or CIF to your port if you do not. Quotes on different terms cannot be compared until you add the missing costs. The ICC's Incoterms 2020 rules define what each term covers.</p>
    <h3>Company details</h3>
    <p>Every Indian exporter needs an Import Export Code (IEC) from the DGFT, and most also have a GST registration. Asking for both in the RFQ costs nothing, and you can check them yourself on the GST portal and the DGFT site. A supplier who will not share them before you pay a deposit is telling you something. See the <a href="/supplier-verification-checklist/">supplier verification checklist</a> for the other checks.</p>

    <h2>How to read the replies</h2>
    ''' + table([
        ('Answers every line', 'Has read your RFQ and can work to a spec', 'Good sign'),
        ('Price only, no MOQ or lead time', 'Quoting from a price list', 'Ask again; do not compare yet'),
        ('Much lower than the others', 'Different quality, different unit or a missing cost', 'Check unit, trade term and spec line by line'),
        ('Asks questions back', 'Wants to get the spec right', 'Usually a good sign'),
        ('Will not give GST or IEC', 'May be a middleman or not exporting legally', 'Do not pay a deposit'),
        ('Wants 100% advance on a first order', 'Shifts all risk to you', 'Negotiate a deposit and balance after inspection'),
    ], ('What you see', 'What it usually means', 'What to do')) + '''
    <p>Put the complete replies into the <a href="/supplier-quote-comparison/">supplier quote comparison</a> tool and convert any odd units with the <a href="/unit-price-converter/">unit price converter</a>. Our guide to <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a> covers what to propose in section 5.</p>
    <p>How many suppliers? Three to five serious quotes are usually enough to see the market price. Sending the same RFQ to thirty suppliers mostly brings back noise, and good suppliers notice when they are one of many.</p>
    ''' + AGENT + faq(
("What should an RFQ to an Indian supplier include?", "The product specification, quantities (ideally two or three tiers), packing and labelling, the trade term and port, your required ship date, and a list of what the quote must state: unit price and validity, MOQ, sample cost and time, lead time, payment terms, carton details and the supplier's GST and IEC numbers."),
("Should I send an RFQ by email or WhatsApp?", "Send the RFQ itself by email so there is a written record with attachments, then use WhatsApp for quick follow-ups. Ask the supplier to send the final quote as a PDF or proforma invoice."),
("How many suppliers should get my RFQ?", "Three to five relevant suppliers are usually enough to see a fair price and compare service. Sending the same request to dozens of suppliers takes time to sort through and rarely gives a better result.")) + sources(
("DGFT: Importer-Exporter Code (IEC)", "https://www.dgft.gov.in/"),
("GST portal: search a taxpayer by GSTIN", "https://services.gst.gov.in/services/searchtp"),
("ICC: Incoterms 2020 rules", "https://iccwbo.org/business-solutions/incoterms-rules/")),
))

# ---------------------------------------------------------------- CANADA
PAGES.append(dict(
slug="sourcing-from-india-for-canadian-buyers", view="lp-canada-buyers",
seo_title="Sourcing from India for Canadian Buyers: CARM, Duty, CEPA",
desc="For Canadian importers buying from India: CARM and CBSA steps, duty by category, what the India–Canada CEPA will change, CFIA and Health Canada rules.",
crumb="For Canadian buyers", eyebrow="Canada · Buyer guide",
h1="Sourcing from India for Canadian buyers",
sub="What Canadian importers, retailers and brands need to set up, what duty to expect today, what the new India–Canada agreement changes, and how we work for you from India.",
wa_text="I am a buyer in Canada and want to source from India.",
rel=[('/blog/import-from-india-to-canada/', 'Import from India to Canada: step by step'), ('/blog/products-to-import-from-india-to-canada-2027/', 'Products for Canada in 2027'), ('/import-duty-checker/', 'Import duty checker'), ('/sourcing-from-india-for-usa-buyers/', 'For US buyers'), ('/sourcing-from-india-for-uk-buyers/', 'For UK buyers'), HUB],
intro="<p>Canada buys clothing, home textiles, spices, rice, leather goods, jewellery and handicrafts from India, and the large Indian community in Canada keeps demand steady for Indian foods and household goods. On 12 December 2026 the two governments concluded talks on a Comprehensive Economic Partnership Agreement (CEPA). It is not in force yet, so this page sets out what applies to an order you place today and what to prepare for.</p>",
short="Canadian importers need a Business Number with an import account and must use the CBSA's CARM Client Portal; posting security lets goods be released before duty is paid. Indian goods pay Canada's normal MFN duty today, often up to about 18% on clothing and similar on footwear, while many spices are duty-free. The India–Canada CEPA concluded on 12 December 2026 is not in force yet.",
body='''
    <h2>Set up on the Canadian side</h2>
    <ul>
      <li><strong>Business Number and import account.</strong> Commercial importers use a CRA Business Number with an import-export (RM) program account.</li>
      <li><strong>CARM.</strong> Since 21 October 2024 the CBSA Assessment and Revenue Management system (CARM) is the official system for assessing duties and taxes. Importers register in the CARM Client Portal and must delegate authority there before a customs broker can file entries for them.</li>
      <li><strong>Release prior to payment.</strong> To have goods released before you pay duty and taxes, you post financial security (usually a customs bond) in CARM. Without it, you pay at the time of release. Statements of account are issued monthly.</li>
      <li><strong>A customs broker.</strong> Most small and mid-sized importers use one. Ask the broker to confirm the tariff classification of your product before you confirm the order with the Indian supplier.</li>
    </ul>

    <h2>What duty applies today</h2>
    <p>Canada has no trade agreement in force with India, and India is not on Canada's General Preferential Tariff list, so Indian goods pay the normal Most-Favoured-Nation (MFN) rate for their tariff item, plus 5% GST (or HST in harmonized provinces). Rates differ a lot by product:</p>
    ''' + table([
        ('Spices, seeds, food ingredients', 'Many raw spices and ingredients are duty-free or low', 'Safe Food for Canadians licence; bilingual retail labels'),
        ('Clothing and home textiles', 'Often up to about 18%', 'Fibre content labels in English and French'),
        ('Leather goods and footwear', 'Similar to clothing for many lines', 'Check the exact tariff item'),
        ('Handicrafts and home decor', 'Many lines low or zero', 'Wood and plant material may need CFIA checks'),
        ('Herbal products (ashwagandha, moringa)', 'Depends on the form and tariff item', 'Natural health products need a Health Canada licence (NPN)'),
    ], ('Category', 'Duty on Indian goods today (MFN)', 'Other rule to check')) + '''
    <p>These are broad ranges from our <a href="/import-duty-checker/">import duty checker</a>; check the duty checker and the CBSA Customs Tariff for your exact HS code. Our <a href="/blog/import-from-india-to-canada/">Canada import guide</a> goes deeper on registration and product rules.</p>

    <h2>What the India–Canada CEPA will change</h2>
    <p>India and Canada concluded negotiations on the CEPA on 12 December 2026, with Canada offering duty-free access on more than 97% of tariff lines according to the announcement. India's commerce ministry has said Canadian duties of up to 18% on textiles, apparel, home furnishings and carpets, and up to 20% on leather goods and footwear, would go to zero once the agreement is in force. It still has to be signed and approved in both countries, and no start date has been announced.</p>
    <p>What to do now: keep pricing on MFN rates, but ask Indian suppliers whether they will be able to issue CEPA proof of origin once the agreement applies. Fabric and component origin may matter for textiles, so ask where the yarn and fabric come from. When the rules of origin are published, we will check them against your products.</p>

    <h2>Product rules Canadian importers trip over</h2>
    <ul>
      <li><strong>Food and spices:</strong> importing most foods commercially requires a Safe Food for Canadians (SFC) licence from the CFIA, and retail packs need Canadian labelling in English and French. Ask the supplier for a lab report on pesticide residues and microbiology for every lot.</li>
      <li><strong>Herbal and Ayurvedic products:</strong> anything sold as a supplement is a natural health product and needs a product licence (NPN) from Health Canada. Raw herbs sold as food ingredients follow food rules instead. Decide which route you are on before you order.</li>
      <li><strong>Textiles:</strong> consumer textile articles need fibre content in English and French and a dealer identity (a CA number or your name and address).</li>
      <li><strong>Children's products and cosmetics:</strong> Health Canada rules apply, so plan testing before production, not after.</li>
    </ul>

    <h2>Shipping from India to Canada</h2>
    <p>Most sea freight from India to Canada leaves from Nhava Sheva (Mumbai) or Mundra. West-coast cargo arrives through Vancouver or Prince Rupert; Ontario and Quebec cargo often comes via Montreal or Halifax, or through US ports and then by rail or road. Sea transit to Vancouver is usually around a month, and longer for eastern Canada because of transshipment. Air freight from Delhi or Mumbai suits samples and urgent, light orders. Use the <a href="/cbm-calculator/">CBM calculator</a> to see whether your order fills a container, and the <a href="/order-timeline-planner/">order timeline planner</a> to work back from your in-store date.</p>

    <h2>How we work for Canadian buyers</h2>
    <p>We are an independent sourcing agent based in India. For each requirement we search suppliers afresh, check their GST and IEC registration and factory, collect quotes on the same basis, get samples made and couriered to you, follow production with photos and videos, and inspect before you pay the balance. You pay the supplier directly; our service fee starts from 3% and is agreed in writing. We work over email and WhatsApp. Our working day in India ends around the time yours starts in Toronto, so updates are usually waiting when you begin.</p>
    ''' + faq(
("Do Indian goods pay duty in Canada?", "Yes. Until the India–Canada CEPA is in force, Indian goods pay Canada's normal MFN rate for their tariff item, plus GST or HST. Many raw spices are duty-free, while clothing and footwear often pay up to about 18%."),
("When will the India–Canada CEPA cut duties?", "Only after it is signed and approved by both countries and enters into force. Negotiations were concluded on 12 December 2026; no start date has been announced, so plan current orders on MFN rates."),
("Do I need CARM to import from India?", "Yes. CARM is the CBSA's system for assessing duties and taxes. You register in the CARM Client Portal, delegate access to your customs broker, and post security if you want goods released before you pay.")) + sources(
("CBSA: CARM schedule and features", "https://www.canada.ca/en/border-services-agency/services/carm/schedule.html"),
("CBSA: Customs Tariff", "https://www.cbsa-asfc.gc.ca/trade-commerce/tariff-tarif/menu-eng.html"),
("Finance Canada: tariff preference programs for developing countries (GPT)", "https://www.canada.ca/en/department-finance/programs/international-trade-finance-policy/canadas-unilateral-tariff-preference-programs-for-imports-from-developing-countries.html"),
("CFIA: importing food with a Safe Food for Canadians licence", "https://inspection.canada.ca/en/food-licences/importing-food"),
("News On AIR: India and Canada conclude CEPA negotiations (13 December 2026)", "https://newsonair.gov.in/india-and-canada-conclude-negotiations-on-comprehensive-economic-partnership-agreement-canada-to-offer-duty-free-access-to-over-97-of-tariff-lines/")),
))

# ---------------------------------------------------------------- JAIPUR
PAGES.append(dict(
slug="sourcing-from-jaipur", view="lp-jaipur",
seo_title="Sourcing from Jaipur: Block Print, Blue Pottery, Gems",
desc="Buyer's guide to Jaipur: Sanganeri and Bagru block print, blue pottery, gemstones and jewellery, rugs and quilts. GI tags, logistics and what to check.",
crumb="Sourcing from Jaipur", eyebrow="Indian clusters · Rajasthan",
h1="Sourcing from Jaipur: a buyer's guide",
sub="What Jaipur and the towns around it make, which crafts carry a GI tag, how goods get to a port, and the checks that matter for block-printed textiles, pottery and gemstones.",
wa_text="I want to source products from Jaipur.",
rel=[('/sourcing-from-panipat/', 'Sourcing from Panipat'), ('/blog/brass-handicrafts-moradabad/', 'Moradabad brass'), ('/blog/rug-dhurrie-manufacturers-india/', 'Rug and dhurrie makers'), ('/handicrafts/', 'Handicrafts we source'), ('/product-finder/', 'Product finder'), HUB],
intro="<p>Jaipur, the capital of Rajasthan, is one of India's best-known craft and export cities. The Ministry of Commerce lists it as a Town of Export Excellence for handicrafts. For a buyer it is really several clusters in one: hand block printing in Sanganer and Bagru, blue pottery, one of the world's big coloured-gemstone cutting centres, silver and fashion jewellery, and rugs, quilts and home decor made in and around the city.</p>",
short="Jaipur is a Town of Export Excellence for handicrafts, and three of its crafts carry GI tags: Sanganeri hand block printing, Bagru hand block print and Blue Pottery of Jaipur. It is also a major cutting centre for coloured gemstones. The city is inland, so sea cargo moves by road or rail to west-coast ports such as Mundra and Pipavav.",
body='''
    <h2>What Jaipur makes</h2>
    ''' + table([
        ('Hand block printed textiles', 'Sanganer and Bagru, on the edges of Jaipur', 'Bed linen, quilts, table linen, scarves, dress fabric, kaftans'),
        ('Blue pottery', 'Jaipur city', 'Tiles, bowls, vases, door knobs, decor'),
        ('Coloured gemstones', 'Jaipur city; Sitapura industrial area', 'Cut and polished stones, beads, carvings'),
        ('Jewellery', 'Jaipur city', 'Silver, gold and fashion jewellery, enamel work'),
        ('Rugs and dhurries', 'Jaipur and surrounding districts', 'Hand-knotted and flat-weave rugs'),
        ('Home decor', 'Jaipur and nearby towns', 'Painted and carved wood, metal decor, marble items'),
    ], ('Category', 'Where', 'Typical export products')) + '''
    <p>Rajasthan as a whole reported merchandise exports of about ₹98,696 crore in 2025-26, with textiles, gems and jewellery and handicrafts among the main sectors, and Jaipur's gems, blue pottery and Sanganer and Bagru textiles named among the state's key clusters.</p>

    <h2>Hand block printing: Sanganer and Bagru</h2>
    <p>Both are GI-registered crafts, and both are done by hand with carved wooden blocks, but they look different. The Government of India's handicrafts portal describes Sanganeri printing as small, delicate floral motifs (butis) on a bright white background, printed on light fabrics and then steamed, washed and dried to fix the colours. Bagru prints are traditionally on darker or natural-dyed grounds, with resist (dabu) mud printing and earthy colours.</p>
    <p>What buyers should check:</p>
    <ul>
      <li><strong>Hand block or screen?</strong> Many "block print" products are screen printed. Real hand block printing shows small joins and slight variation where blocks meet. Say in your order which method you are paying for.</li>
      <li><strong>Dyes.</strong> If you claim natural dyes or azo-free dyes, ask for a lab report from an accredited lab, not only a statement. EU and UK buyers in particular should test for restricted azo amines.</li>
      <li><strong>Colour variation.</strong> Hand printing varies from piece to piece and lot to lot. Approve a lot sample and agree an acceptable range with photos.</li>
      <li><strong>New designs cost blocks.</strong> A new design needs new carved blocks, which is one reason printers set minimums per design. Ask what the block cost is and who owns the blocks.</li>
      <li><strong>Drying needs sun and space.</strong> Hand-printed fabric is dried and processed in open yards, so heavy rain can slow output. Build some slack into delivery dates booked for the monsoon months.</li>
    </ul>

    <h2>Blue pottery</h2>
    <p>Blue Pottery of Jaipur is also GI-registered. Unlike most pottery it is not made from clay but from a quartz-based paste, which is why it is fragile. For buyers, packing is the main risk: ask for drop-tested cartons, individual wrapping and dividers, and check breakage at inspection. For food-contact items such as bowls and plates, ask for a lead and cadmium release test to your market's limits before you order.</p>

    <h2>Gemstones and jewellery</h2>
    <p>Jaipur processes a very wide range of coloured stones; one trade report puts it at about 300 varieties, including emeralds, tanzanite, amethyst and aquamarine, most of it cut from imported rough. The Gem and Jewellery Export Promotion Council (GJEPC) supports the trade, and the Sitapura area hosts an SEZ used by gem and jewellery exporters. Buy stones with a report from a recognised laboratory, agree whether stones are natural, treated or synthetic in the contract, and check silver purity marks on jewellery.</p>

    <h2>Getting goods out of Jaipur</h2>
    <p>Jaipur is inland, several hundred kilometres from the big container ports in Gujarat. Export cargo moves by road, or by rail from inland container depots; Maersk, for example, opened rail-linked bookings at ICD Kishangarh in the Jaipur region in July 2026, with services to Mundra and Pipavav. Small and high-value shipments (samples, jewellery, gemstones) usually go by air from Jaipur or Delhi. Use the <a href="/cbm-calculator/">CBM calculator</a> to see if your order fills a container.</p>

    <h2>Best times to visit and buy</h2>
    <p>Many buyers combine a Jaipur visit with the IHGF Delhi Fair, the big handicrafts and home fair in Greater Noida, which is within a day's road trip of Jaipur. Check dates on our <a href="/trade-fair-calendar-2027/">trade fair calendar 2027</a>, and plan around Indian holidays with the <a href="/india-holiday-calendar/">holiday calendar</a>: Diwali in particular slows production for one to two weeks.</p>
    ''' + AGENT + faq(
("What is Jaipur famous for in exports?", "Hand block printed textiles from Sanganer and Bagru, blue pottery, coloured gemstones, jewellery, rugs and home decor. Jaipur is a Town of Export Excellence for handicrafts."),
("What is the difference between Sanganeri and Bagru print?", "Both are GI-registered hand block printing traditions near Jaipur. Sanganeri printing typically shows small floral motifs on a white background; Bagru uses darker or natural-dyed grounds and dabu mud-resist printing in earthy colours."),
("Which port do Jaipur exporters use?", "Jaipur is inland, so container cargo moves by road or rail to west-coast ports, mostly Mundra and Pipavav in Gujarat, and sometimes Nhava Sheva. Light and high-value goods go by air.")) + sources(
("PIB: Towns of Export Excellence list (Jaipur, handicrafts)", "https://pib.gov.in/PressReleasePage.aspx?PRID=1795643"),
("Ministry of Textiles, Office of DC (Handicrafts): Sanganeri hand block printing", "https://handicrafts.gov.in/crafts/All_Crafts/According_to_list_of_crafts/Textile/Hand_Block_Printing/Sanganeri_Hand_Block_Printing/Sanganeri_Hand_Block_PrintingWebPage.html"),
("RajRAS: Geographical Indications of Rajasthan", "https://www.rajras.in/index.php/geographical-indications-rajasthan/"),
("Rapaport: Eye on Jaipur (coloured gemstone trade)", "https://rapaport.com/magazine-article/eye-on-jaipur/"),
("Maersk: ICD Kishangarh, Jaipur launch (July 2026)", "https://www.maersk.com/news/articles/2026/07/19/icd-kishangarh-jaipur-launch"),
("Business News Week: Rajasthan exports reach ₹98,696 crore in 2025-26", "https://businessnewsweek.in/business/rajasthan-exports-reach-rs-98696-crore-in-2025-26-centre-pushes-fta-benefits-and-industrial-growth/")),
))

# ---------------------------------------------------------------- PANIPAT
PAGES.append(dict(
slug="sourcing-from-panipat", view="lp-panipat",
seo_title="Sourcing from Panipat: Rugs, Blankets, Recycled Textiles",
desc="Buyer's guide to Panipat, India's home-textile and recycled-yarn hub: rugs, bath mats, blankets, throws, cushions and curtains, plus checks and duty notes.",
crumb="Sourcing from Panipat", eyebrow="Indian clusters · Haryana",
h1="Sourcing from Panipat: a buyer's guide",
sub="Panipat in Haryana makes blankets, rugs, bath mats, throws, cushions and curtains, much of it from recycled yarn. What to buy there, what to check and how it ships.",
wa_text="I want to source home textiles from Panipat.",
rel=[('/sourcing-from-jaipur/', 'Sourcing from Jaipur'), ('/blog/rug-dhurrie-manufacturers-india/', 'Rug and dhurrie makers'), ('/blog/cushion-cover-manufacturers-india/', 'Cushion cover makers'), ('/blog/towel-bedsheet-manufacturers-india/', 'Towels and bed linen'), ('/gsm-calculator/', 'GSM calculator'), HUB],
intro="<p>Panipat, about 90 km north of Delhi on the main highway to Punjab, is one of India's biggest centres for home textiles. The Ministry of Commerce lists it as a Town of Export Excellence twice: for woollen blankets (since 2003) and for carpets, other textile floor coverings and bed linen (since 2018). Local industry also calls it the world's largest textile recycling hub, because a large part of its yarn is spun from used clothing and fabric waste.</p>",
short="Panipat is a Town of Export Excellence for woollen blankets and for carpets, floor coverings and bed linen. Its mills make bath mats, rugs, blankets, throws, cushions and curtains, much of it from recycled yarn. Industry figures quoted in 2025 put Panipat's textile exports at about ₹20,000 crore a year, with the USA the biggest market.",
body='''
    <h2>What Panipat makes</h2>
    ''' + table([
        ('Rugs and floor coverings', 'Flat-woven, tufted, shaggy and braided rugs, runners, chindi rag rugs'),
        ('Bath mats', 'Cotton and recycled-yarn bath mats and bath rug sets'),
        ('Blankets and throws', 'Mink and polyester blankets, woven throws, recycled-wool blankets'),
        ('Cushions and furnishings', 'Cushion covers, poufs, table linen'),
        ('Curtains and bed linen', 'Curtains, bed covers, bed sheets'),
        ('Recycled yarn', 'Cotton, wool and blended yarn spun from textile waste'),
    ], ('Category', 'Typical export products')) + '''
    <p>According to industry figures quoted by The Tribune in 2025, the district's textile trade turns over about ₹60,000 crore a year, of which exports are about ₹20,000 crore, and the USA takes around 60% of those exports. That reliance on one market hurt when US tariffs on Indian goods rose in 2025, and many Panipat exporters are now actively looking for buyers in Europe, the UK, Canada, Australia and the Gulf.</p>

    <h2>The recycling hub</h2>
    <p>Panipat's mills buy used clothing and textile waste, much of it imported from Europe, North America and Bangladesh, sort it by colour and fibre, shred it and spin it back into yarn. The same Tribune report counts about 200 spinning mills employing around 70,000 people, with most of the recycled yarn exported as yarn or as finished goods. Sorting by colour means much of the yarn needs no re-dyeing.</p>
    <p>For buyers this is a real selling point, but only if you can prove it. If you plan to market a product as recycled, ask the supplier for a certificate under a recognised standard such as the Global Recycled Standard (GRS) or the Recycled Claim Standard, and make sure the certificate covers the factory that makes your product, not just the spinner. EU buyers should also check the EU textile labelling rules before printing fibre or "recycled" claims on labels.</p>

    <h2>What to check when buying in Panipat</h2>
    <ul>
      <li><strong>Weight and size.</strong> Rugs, bath mats and blankets are priced partly on weight. Put GSM or weight per piece and finished size with a tolerance in the order; our <a href="/gsm-calculator/">GSM calculator</a> helps you check samples.</li>
      <li><strong>Backing and slip resistance.</strong> For bath mats and small rugs, state the backing (latex, TPR or none) and whether you need a slip-resistance test for your market.</li>
      <li><strong>Colour fastness and shedding.</strong> Recycled and shaggy yarns can shed and bleed. Ask for colour fastness to washing and rubbing results and run a home wash on samples.</li>
      <li><strong>Flammability.</strong> Rugs sold in the US must meet the federal carpet and rug flammability standards (16 CFR 1630 and 1631), and cushions or upholstered items for the UK fall under its furniture fire safety rules. Ask your test lab which standards apply to blankets and throws in your market, and agree the test before production.</li>
      <li><strong>Packing.</strong> Bulky goods such as blankets and rugs fill containers by volume long before weight. Vacuum packing and roll packing change the freight cost a lot; ask for carton size and units per carton in the quote and run it through the <a href="/cbm-calculator/">CBM calculator</a>.</li>
    </ul>

    <h2>Duty notes for Panipat products</h2>
    <p>Most Panipat goods fall under HS headings 5701–5705 (rugs and carpets), 6301 (blankets), 6302 (bed linen), 6303 (curtains) and 6304 (other furnishings). UK buyers can bring most of these in at zero duty under the India–UK agreement with proof of origin. The EU–India agreement signed on 16 December 2026 will remove EU duties on these lines once it is in force; see our pages on <a href="/blog/eu-india-fta-home-textiles/">EU duty on Indian home textiles</a> and <a href="/blog/eu-india-fta-rugs-carpets/">rugs and carpets</a>. For your exact code and country, use the <a href="/import-duty-checker/">import duty checker</a>.</p>

    <h2>Getting goods out of Panipat</h2>
    <p>Containers are usually stuffed at the factory or at an inland container depot in the Delhi region and moved by rail to Mundra or Nhava Sheva on the west coast. Samples go by courier from Delhi. Panipat makers also show at international home textile fairs such as Heimtextil in Frankfurt and at the IHGF Delhi Fair; see the <a href="/trade-fair-calendar-2027/">trade fair calendar 2027</a>.</p>
    ''' + AGENT + faq(
("What is Panipat known for?", "Home textiles: rugs, bath mats, blankets, throws, cushions, curtains and bed linen, and recycled yarn spun from textile waste. It is a Town of Export Excellence for woollen blankets and for carpets, floor coverings and bed linen."),
("Are Panipat products really made from recycled yarn?", "Many are, since Panipat spins a large volume of yarn from used clothing and fabric waste. If you want to sell a product as recycled, ask for a certificate under a recognised standard such as GRS that covers the factory making your goods."),
("Which port do Panipat exporters ship from?", "Mostly Mundra and Nhava Sheva on India's west coast, with containers moved by rail from the Delhi region. Samples and urgent small orders go by air courier from Delhi.")) + sources(
("PIB: Towns of Export Excellence list (Panipat: woollen blankets 2003; carpets, floor coverings and bed linen 2018)", "https://pib.gov.in/PressReleasePage.aspx?PRID=1795643"),
("The Tribune: Handloom city Panipat weaves world's largest recycling empire (July 2025)", "https://www.tribuneindia.com/news/haryana/handloom-city-panipat-weaves-worlds-largest-recycling-empire"),
("The Tribune: Trump's 50% tariffs shrink textile city Panipat's exports (September 2025)", "https://www.tribuneindia.com/news/haryana/trumps-50-tariffs-shrink-textile-city-panipats-exports"),
("The Tribune: Panipat handlooms draw global acclaim at Frankfurt textile fair", "https://www.tribuneindia.com/news/haryana/panipat-handlooms-draw-global-acclaim-at-frankfurt-textile-fair"),
("Textile Exchange: recycled standards (GRS, RCS)", "https://textileexchange.org/")),
))

POSTS = []
