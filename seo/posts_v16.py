"""Batch 16 (15 Dec 2026): list A1 items 2-5. IndiaMART check page, MOQ guide, payment terms, India vs Vietnam home textiles."""
from posts_v7 import faq, AGENT
from posts_v15 import table, FOUNDER, sources as _s
NOTE = 'Facts checked on 15 December 2026.'
def sources(*items): return _s(*items, note=NOTE)

PAGES = []
PAGES.append(dict(
slug="indiamart-supplier-verification", view="lp-indiamart-check",
seo_title="IndiaMART Supplier Verification for Overseas Buyers",
desc="Found a supplier on IndiaMART? What TrustSEAL checks, why payment protection excludes foreign buyers, and 8 checks to run before you send a deposit.",
crumb="IndiaMART supplier verification", eyebrow="Supplier verification · IndiaMART",
h1="How to verify an IndiaMART supplier before you pay",
sub="What the badges on the listing tell you, what they leave out, and the checks an overseas buyer should run first.",
wa_text="I found a supplier on IndiaMART and want them checked before I pay.",
intro="<p>IndiaMART is where many overseas buyers first meet an Indian supplier. You send one enquiry and ten people message you on WhatsApp the same evening. Some run proper factories. Some buy from a factory two streets away. A few should not get your money at all, and the listing alone won't tell you which is which.</p>",
short="An IndiaMART badge shows that the company's papers were looked at. It does not cover your order. IndiaMART's payment protection plan also excludes transactions with foreign buyers. Before paying, check the supplier's GST number, IEC and company record on the government portals, match the bank account name, see the factory on a live video call, approve a sample and inspect the goods.",
body='''
    <h2>What IndiaMART does and does not do</h2>
    <p>IndiaMART is a directory. Its own help page says it acts as an intermediary, does not take part in the deal between buyer and seller, and expects buyers to do their own checks. That is a fair position for a site of that size: it reported 8.7 million supplier storefronts at the end of March 2026. It just means the checking is your job.</p>
    ''' + table([
        ('Verified supplier', 'Mobile and email confirmed by OTP, company name and address added, at least six products listed, then a call from IndiaMART', 'Whether they make the product, or have ever exported it'),
        ('TrustSEAL', 'Documents such as proof of existence, legal status and statutory approvals, an active GST number, and a video KYC', 'Your specification, sample, price or bulk quality'),
        ('Verified Exporter', 'Business documents including the IEC, GST registration and export licences', 'Quality, capacity or past delivery record'),
    ], ('What you see', 'What IndiaMART says it checks', 'What it does not tell you')) + '''
    <h3>Payment protection is not for foreign buyers</h3>
    <p>This one surprises people. IndiaMART's Buyer Payment Protection Plan, in force since 12 February 2026, covers up to ₹5,00,000 when an advance is paid to a TrustSEAL supplier and nothing is delivered. The terms limit it to transactions inside India and exclude foreign buyers and sellers. Quality disputes, part deliveries, delays and custom-made orders are excluded too. If you are importing, plan as if you have no cover from the platform.</p>

    <h2>Eight checks before you send a deposit</h2>
    <ol>
      <li><strong>Ask for the legal name, GST number and IEC in one message.</strong> A real exporter has all three to hand. Copy the text below if it helps.</li>
      <li><strong>Search the GST number.</strong> On gst.gov.in choose Search Taxpayer. You don't need a login. It shows the legal name, trade name, registration date, main place of business, return filing record, and the cancellation date if there is one.</li>
      <li><strong>Search the IEC.</strong> On the DGFT site go to Services, then View Any IEC. Enter the code and the first three letters of the firm's name. Anyone exporting goods from India needs an Import Export Code.</li>
      <li><strong>Look up the company.</strong> If the name ends in Pvt Ltd, Ltd or LLP, use View Company/LLP Master Data on mca.gov.in. You can see the incorporation date, registered address and whether it is active or struck off. A proprietorship or ordinary partnership will not be listed there, which is normal and not a bad sign.</li>
      <li><strong>Match the bank account.</strong> The account name on the proforma invoice should be the same legal name you found in steps 2 to 4. A personal account, or another company's account "for tax reasons", is where you stop.</li>
      <li><strong>Get a live video call from the production floor.</strong> Ask them to walk from the gate to the machines and show your kind of product being made. Recorded clips don't count.</li>
      <li><strong>Approve a paid sample,</strong> keep one sealed piece yourself, and have its details written into the order.</li>
      <li><strong>Inspect before the balance.</strong> Put the right to a <a href="/quality-inspection-india/">pre-shipment inspection</a> in the purchase order, not in a chat message.</li>
    </ol>

    <h3>A quick trick with the numbers</h3>
    <p>A GST number has 15 characters. The first two are the state code and the next ten are the holder's PAN, the Indian tax number. Since a 2017 change, the IEC is also the PAN. So characters 3 to 12 of the GST number should be the same as the IEC. If they differ, the two registrations may belong to different businesses, or the supplier may be quoting an old IEC from before the change. Ask which it is.</p>
    <p>The state code helps as well. If someone says the factory is in Uttar Pradesh but the GST number starts with another state's code, ask them to explain. There may be a good reason, such as a head office elsewhere, but you want to hear it.</p>

    <h3>Message you can copy</h3>
    <div class="card" style="padding:16px 18px;margin:12px 0 22px"><p style="margin:0">Hello, before we discuss an order please send: 1) legal name of your company, 2) GST number, 3) IEC, 4) factory address, 5) the product you make yourself and the product you buy in, 6) a copy of one past export invoice or shipping bill with the buyer's name hidden, 7) two times this week for a live video call from the factory.</p></div>

    <h2>Manufacturer, trader or both?</h2>
    <p>Many listings say "manufacturer" when the business is really a trader. That isn't always bad. A good trader can combine small quantities from several workshops, which helps with low orders. The trouble starts when they hide it, because then nobody can tell you who is making your goods. These usually give it away:</p>
    <ul>
      <li>The catalogue covers unrelated things, for example brass lamps, rice and T-shirts.</li>
      <li>The photos appear on other sellers' pages too. A reverse image search takes a minute.</li>
      <li>They need a day to answer simple production questions such as machine count or dyeing method.</li>
      <li>The GST place of business is a flat or a small office, with no second address for the factory.</li>
    </ul>

    <h2>When to walk away</h2>
    <ul>
      <li>The price is far below every other quote. IndiaMART's own safety article mentions 40–50% under market as a warning sign.</li>
      <li>They want 100% before production, or push you to pay today to "hold the rate".</li>
      <li>The GST registration is cancelled, or the legal name belongs to someone else.</li>
      <li>New bank details arrive by email halfway through the order. Call the person you already know before you pay anything.</li>
      <li>They refuse an inspection.</li>
    </ul>
    <p>On safer ways to split the money, read our guide to <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a>.</p>

    <h2>How we can help</h2>
    <p>If you already have a supplier from IndiaMART, or any other site, we can run these checks for you and tell you plainly what matched and what didn't. We speak to the factory in Hindi, do the video call or a visit, and can inspect the goods later. See <a href="/supplier-verification-india/">supplier verification</a> and <a href="/factory-audit-india/">factory audits</a>. If you would rather do it yourself, download our <a href="/supplier-verification-checklist/">supplier verification checklist</a>. Teak &amp; Tide is independent and has no connection with IndiaMART.</p>
    ''' + FOUNDER + faq(
("Is IndiaMART safe for overseas buyers?", "It is a useful place to find names, but treat every listing as a lead and not as a checked supplier. IndiaMART says it is an intermediary and buyers must do their own checks. Its payment protection plan does not cover foreign buyers."),
("What does TrustSEAL on IndiaMART mean?", "IndiaMART says TrustSEAL is based on verified records of the company's documents, with an active GST number and a video KYC. It is about the company. It does not check your sample, your price or the goods you order."),
("Can I check an Indian supplier for free?", "Yes. GST Search Taxpayer, DGFT View Any IEC and MCA company master data are public government searches. They confirm that the business exists. They cannot tell you about quality or whether the factory is real, so you still need a live video call or visit, a sample and an inspection.")) + sources(
("IndiaMART Help: TrustSEAL service", "https://help.indiamart.com/?p=4684"),
("IndiaMART Help: how to become a verified supplier", "https://help.indiamart.com/knowledge-base/how-to-become-verified-supplier"),
("IndiaMART Help: Verified Exporter service", "https://help.indiamart.com/knowledge-base/indiamart-verified-exporter-service"),
("IndiaMART Help: Buyer Payment Protection Plan terms", "https://help.indiamart.com/knowledge-base/payment-protection-plan"),
("IndiaMART Help: responsibility for supplier fraud", "https://help.indiamart.com/knowledge-base/fradulent-activity"),
("IndiaMART: red flags for buyers on B2B platforms (7 January 2026)", "https://corporate.indiamart.com/2026/01/07/dont-get-scammed-red-flags-for-online-buyers-on-b2b-platforms/"),
("IndiaMART InterMESH: FY26 results (30 April 2026)", "https://corporate.indiamart.com/2026/04/30/indiamart-intermesh-limited-releases-q4fy26-and-fy26-results-reports-consolidated-revenue-of-rs-1569-crore-for-the-year-and-rs-404-crore-for-the-q4/"),
("GST portal: Search Taxpayer manual", "https://tutorial.gst.gov.in/userguide/taxpayersdashboard/Search_Taxpayer_manual.htm"),
("CBIC: GST registration and GSTIN structure (PDF)", "https://cbic-gst.gov.in/hindi/pdf/e-version-gst-fliers/regn-GST-onlineversion-07june2017.pdf"),
("DGFT Trade Notice 09 of 12 June 2017: PAN used as IEC (PDF)", "https://pharmexcil.com/docs/GST/DgftTradeNoticeNo09120617.pdf"),
("DGFT portal", "https://www.dgft.gov.in/CP/"),
("Razorpay: checking company master data on the MCA portal", "https://razorpay.com/rize/blogs/roc-master-data-check-company-details-cin-mca-records-online")),
))

POSTS = []
def P_(**k): POSTS.append(dict(k))

# ------------------------------------------------------------------ MOQ
CALC = '''
    <div class="card" id="moq-tool" style="padding:18px;margin:16px 0 24px">
      <style>#moq-tool .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}#moq-tool label{font-size:14px;color:#33453d;display:block}#moq-tool input{width:100%;box-sizing:border-box;margin-top:4px;padding:10px;border:1px solid #d9c49b;border-radius:8px;font:16px Inter,sans-serif}#moq-out{margin-top:14px;padding:12px 14px;border-radius:8px;background:#f4f1e8;line-height:1.6}</style>
      <div class="g">
        <label>Small run: quantity<input id="mq-q1" type="number" min="1" value="200"></label>
        <label>Small run: cost per unit<input id="mq-p1" type="number" min="0" step="any" value="6.50"></label>
        <label>Full MOQ: quantity<input id="mq-q2" type="number" min="1" value="1000"></label>
        <label>Full MOQ: cost per unit<input id="mq-p2" type="number" min="0" step="any" value="5.00"></label>
        <label>Units you expect to sell<input id="mq-s" type="number" min="1" value="400"></label>
        <label>Value you recover on unsold units (%)<input id="mq-r" type="number" min="0" max="100" value="20"></label>
      </div>
      <div id="moq-out" aria-live="polite"></div>
      <p style="font-size:13px;color:#56655e;margin:10px 0 0">The starting figures are only an example. Type in your own quotes, in any currency. Storage, finance and reorder freight are not included.</p>
    </div>
    <script>(function(){function g(i){return document.getElementById(i)}function v(i){return Math.max(0,parseFloat(g(i).value)||0)}function f(x){return x.toLocaleString("en",{minimumFractionDigits:2,maximumFractionDigits:2})}
    function one(q,p,s,r){var sold=Math.min(q,s),left=q-sold,net=q*p-left*p*r;return{out:q*p,sold:sold,left:left,per:sold?net/sold:0}}
    function run(){var s=v("mq-s"),r=Math.min(100,v("mq-r"))/100,a=one(v("mq-q1"),v("mq-p1"),s,r),b=one(v("mq-q2"),v("mq-p2"),s,r),o=g("moq-out");if(!a.sold||!b.sold){o.textContent="Enter quantities and expected sales above zero.";return}
    function l(n,x){return "<div><strong>"+n+":</strong> you pay "+f(x.out)+", sell "+x.sold+", keep "+x.left+" unsold. Real cost per unit sold: <strong>"+f(x.per)+"</strong></div>"}
    var t=Math.abs(a.per-b.per)<0.005?"Both options cost the same per unit sold.":(a.per<b.per?"On these numbers the small run is cheaper per unit sold.":"On these numbers the full MOQ is cheaper per unit sold.");if(a.left===0&&s>a.sold)t+=" The small run sells out, so you would need a reorder to reach your sales target.";
    o.innerHTML=l("Small run",a)+l("Full MOQ",b)+"<div style='margin-top:6px'>"+t+"</div>"}
    ["mq-q1","mq-p1","mq-q2","mq-p2","mq-s","mq-r"].forEach(function(i){g(i).addEventListener("input",run)});run()})();</script>
'''
P_(slug="moq-indian-suppliers-guide", view="blog-moq-guide", mins=8,
title="MOQ Guide for Indian Suppliers: Where the Number Comes From and How to Lower It",
seo_title="MOQ in India: How Minimum Orders Work & How to Cut Them",
desc="Why Indian suppliers quote 500 or 3,000 pieces, how fabric and dye minimums turn into MOQ, what you can negotiate, and a free MOQ calculator.",
crumb="MOQ guide for Indian suppliers", eyebrow="Buying guide · Minimum orders",
sub="A minimum order is usually set by the cloth, the dye bath or the carton printer, not by the factory owner. Once you know which one, you can talk about it.",
tag="SOURCING",
short="MOQ in India is mostly decided by raw material. A mill that wants 500 metres per colour turns into roughly 1,500 cushion covers, while a 50-metre lot gives about 150. To bring an MOQ down, use stock fabric or leather, cut the number of colours, pick digital print over screen print, or pay a small-run surcharge. Then compare the real cost per unit sold, not the unit price.",
cta_t="Have an MOQ that is too high?", cta_p="Send us the product, the quantity you really need and the quote you received. We look for makers in the right size range and tell you honestly what is possible.",
cat_href="/low-moq-sourcing-india/", cat_label="Low MOQ sourcing", wa_text="I need help with a supplier MOQ in India.",
card="Where minimum order quantities come from, worked examples from metres to pieces, what is negotiable, and an MOQ calculator.",
body='''
    <p>Ask five Indian suppliers for their minimum and you may hear 100, 300, 500, 1,000 and "one container". They can all be telling the truth. Each one is thinking of a different bottleneck. This guide shows how to find that bottleneck and what to say next.</p>

    <h2>The four things behind an MOQ</h2>
    ''' + table([
        ('Raw material', 'Mills and tanneries sell in lots. Your colour may need its own lot', 'Choose a colour or material already in stock'),
        ('Process set-up', 'Screens, moulds, dies, patterns and loom set-up cost the same for 100 pieces or 5,000', 'Pay the set-up once as a separate line, or use an existing mould'),
        ('Printed packaging', 'Box and label printers have minimums of their own, often higher than the factory\'s', 'Plain carton with a printed sticker or hang tag for the first order'),
        ('Freight', 'A half-empty container still costs a full one', 'Ship LCL or air, or combine products from several suppliers'),
    ], ('Bottleneck', 'Why it sets a minimum', 'What usually helps')) + '''

    <h2>From metres to pieces: a worked example</h2>
    <p>Fabric is the easiest place to see it. Fabriclore, an Indian fabric supplier, writes that traditional vendors ask for at least 500 metres per colour on mill-dyed cloth, while its own minimum is 50 metres. It puts bulk orders at 1,000 to 5,000 metres per colour and digital printing at 10 to 50 metres. Anuprerna, which works with handloom weavers, gives 50 to 100 metres per colour or design for standard handwoven cotton and silk.</p>
    <p>Now turn metres into products. A 45 × 45 cm cushion cover needs two panels of about 48 cm with seams. On cloth with 148 cm of usable width, three panels fit side by side, so one cover uses about 0.32 m. A 140 × 250 cm curtain panel uses about 2.6 m.</p>
    ''' + table([
        ('50 m (stock or low-MOQ dyed)', 'about 155', 'about 19'),
        ('100 m (handwoven, upper figure)', 'about 310', 'about 38'),
        ('500 m (usual mill-dyed minimum)', 'about 1,560', 'about 190'),
        ('1,000 m (bulk)', 'about 3,120', 'about 385'),
    ], ('Fabric per colour', '45 cm cushion covers', '250 cm curtain panels')) + '''
    <p>That is why a supplier says "1,500 pieces per colour" for cushions and "200 per colour" for curtains, from the same cloth. It also shows why four colours quietly multiply your order by four. These are our own estimates before cutting waste and print matching, so ask the factory for its real consumption figure.</p>

    <h2>What to expect by product type</h2>
    <p>As a working guide, many Indian makers of textiles, leather goods and handicrafts accept 100 to 300 pieces per style when you use materials they already hold. Fully custom colours, moulds or prints push it higher. Food is counted by weight, often from a few hundred kilograms packed in standard bags, and printed retail pouches raise it again. Our product guides give more detail, for example <a href="/blog/rug-dhurrie-manufacturers-india/">rugs</a>, <a href="/blog/leather-bag-manufacturers-india/">leather bags</a>, <a href="/blog/cushion-cover-manufacturers-india/">cushion covers</a> and <a href="/blog/brass-handicrafts-moradabad/">brass</a>.</p>
    <p>When someone quotes "one container", check it against your own need. Hapag-Lloyd lists about 33 m³ inside a standard 20-foot box and about 76 m³ in a 40-foot high cube, with payloads of roughly 28 to 30 tonnes for the 20-foot. Dense goods such as rice or brass reach the weight limit first. Cushions and baskets fill the space first. Our <a href="/free-tools/">CBM calculator</a> shows how much your order takes.</p>

    <h2>Is the small run really more expensive?</h2>
    <p>A small run nearly always costs more per piece. But the pieces you never sell cost you as well. Put both quotes here and look at the cost per unit <em>sold</em>.</p>
    ''' + CALC + '''
    <p>With the example figures, the full MOQ looks cheaper at 5.00 each against 6.50. If you sell only 400 of the 1,000, though, the real cost is 11.00 per unit sold. The small run stays at 6.50, but it sells out at 200.</p>

    <h2>How to negotiate it without annoying the supplier</h2>
    <ol>
      <li><strong>Ask "what sets this number?"</strong> If the answer is fabric, talk about stock colours. If it is printing, talk about stickers. If it is "company policy", you are probably with a factory that is too big for you.</li>
      <li><strong>Ask if it is per order, per style, per colour or per size.</strong> Get the reply in writing. Most arguments start here.</li>
      <li><strong>Offer something in return.</strong> A small-run surcharge, a slower delivery in a quiet month, or a higher deposit on material that can't be resold.</li>
      <li><strong>Show the second order.</strong> "300 now, and 1,000 in four months if the first batch passes inspection" is a better line than "we are a big company".</li>
      <li><strong>Don't squeeze too far.</strong> If a factory takes 50 pieces it doesn't want, your goods wait behind everyone else's and the sample hand may finish them.</li>
    </ol>
    <p>Keep the quality rules the same for a small order. You can still run an AQL inspection on 200 pieces; our <a href="/aql-calculator/">AQL calculator</a> gives the sample size.</p>

    <h2>When a low MOQ is a warning</h2>
    <p>"No MOQ, any design, any quantity" usually means a trader selling ready stock. That can suit a market test, but the same item may not be there next month, and your logo will be stuck on something many other shops sell. Ask if the product can be repeated to the same spec, and check who the supplier is first. Our page on <a href="/indiamart-supplier-verification/">verifying an IndiaMART supplier</a> lists the checks.</p>
    ''' + AGENT + faq(
("What is a normal MOQ in India?", "There is no single number. Many makers of textiles, leather goods and handicrafts accept 100 to 300 pieces per style in stock materials. Custom-dyed fabric often starts at 500 metres per colour, which can mean well over 1,000 small items."),
("Is MOQ per colour or per style?", "It depends on what sets it. If the minimum comes from dyeing, it is per colour. If it comes from a mould or pattern, it is per style. Ask the supplier to write it on the quote."),
("Can I pay more to get a lower MOQ?", "Often, yes. A surcharge or a one-time set-up fee covers the supplier's extra cost. Compare it with the cost of stock you may not sell before you decide.")) + sources(
("Fabriclore: mill-dyed fabric with low MOQs", "https://fabriclore.com/blogs/mill-dyed-fabric-low-moqs"),
("Fabriclore: guide to low MOQ fabric manufacturing", "https://fabriclore.com/blogs/complete-guide-to-low-moq-fabric-manufacturing-2026"),
("Anuprerna: logistics of Indian bulk textile export", "https://anuprerna.com/blogs/navigating-the-logistics-of-fabrics-wholesale-a-guide-to-indian-bulk-textile-export/94778763"),
("Hapag-Lloyd: container specification (PDF)", "https://epub.sub.uni-hamburg.de/epub/volltexte/2018/78453/pdf/17038_Update_Container_Specification_engl_sRGB.pdf")),
)

# ------------------------------------------------------------------ PAYMENT TERMS
P_(slug="payment-terms-with-indian-suppliers", view="blog-payment-terms", mins=9,
title="Payment Terms with Indian Suppliers: Advance, LC, CAD and Balance Against BL Copy",
seo_title="Payment Terms with Indian Suppliers: T/T, LC & CAD",
desc="Advance, 30/70, LC, cash against documents or open account? What each payment term means when you buy from India, plus the RBI rules your supplier follows.",
crumb="Payment terms with Indian suppliers", eyebrow="Buying guide · Payments",
sub="Who carries the risk at each step, which term suits which order, and what to write on the proforma invoice.",
tag="SOURCING",
short="For a first order from India, a common term is 30% advance and 70% after a passed inspection, before dispatch or against a copy of the bill of lading. A letter of credit gives both sides more protection and suits larger orders. Cash against documents is cheaper, but the banks guarantee nothing. Avoid paying 100% in advance, and confirm bank details by phone before every transfer.",
cta_t="Paying a new supplier in India?", cta_p="We check the supplier and the bank details, negotiate the terms in Hindi and inspect the goods before your balance goes out.",
cat_href="/supplier-verification-india/", cat_label="Supplier verification", wa_text="I need help agreeing payment terms with a supplier in India.",
card="Advance, 30/70, LC, CAD and open account compared, the RBI rules behind them, and what to write in the proforma invoice.",
body='''
    <p>Price gets most of the attention in a negotiation. Payment terms decide what happens if something goes wrong. Once the full amount has left your account, you are asking for a favour. While you still hold 70%, you are having a business conversation.</p>

    <h2>The payment terms you will be offered</h2>
    ''' + table([
        ('100% advance (T/T)', 'Everything, before production', 'Samples and very small orders', 'High'),
        ('30% advance, 70% before dispatch', 'Deposit first, balance after inspection at the factory', 'First and second orders', 'Medium'),
        ('30% advance, 70% against BL copy', 'Deposit first, balance when the supplier sends a copy of the bill of lading', 'Repeat sea orders', 'Medium'),
        ('Letter of credit (LC) at sight', 'Your bank pays when documents match the LC', 'Larger orders, new relationships', 'Lower'),
        ('Cash against documents (CAD, D/P)', 'You pay your bank to release the shipping documents', 'Suppliers who already trust you', 'Lower to medium'),
        ('Documents against acceptance (D/A)', 'You accept a draft and pay on a later date', 'Established accounts', 'Low'),
        ('Open account', 'You pay 30, 60 or 90 days after shipment', 'Long relationships, big buyers', 'Low'),
    ], ('Term', 'When you pay', 'Where it fits', 'Your risk')) + '''
    <p>The risk column is our view from the buyer's side. For the supplier it runs the other way, which is why a factory that has never met you will not start with 60 days credit.</p>

    <h2>What is at risk on a US$20,000 order</h2>
    ''' + table([
        ('Deposit paid, goods in production', '$20,000', '$6,000', '$6,000', '$0*'),
        ('Goods finished and inspected', '$20,000', '$6,000', '$6,000', '$0*'),
        ('Goods handed to the shipping line', '$20,000', '$20,000', '$6,000', '$0*'),
        ('You hold the original documents', '$20,000', '$20,000', '$20,000', '$20,000'),
    ], ('Stage', '100% advance', '30/70 before dispatch', '30/70 on BL copy', 'LC at sight')) + '''
    <p>*Your bank may block a cash margin or part of your credit limit when it opens the LC, and it charges fees, so it is not free money. The table shows what has been paid to the supplier. Notice the second row. With a 30/70 split, a failed <a href="/quality-inspection-india/">pre-shipment inspection</a> still leaves $14,000 in your hands.</p>

    <h2>Balance against BL copy: the detail people miss</h2>
    <p>A BL copy proves that a container was loaded. You can't collect the goods with it. You pay the balance, and the supplier then couriers the original bills or asks the line for a telex release. So two points matter. First, inspect before loading, because a bill of lading says nothing about quality. Second, check the bill number on the shipping line's own tracking page before you pay. It takes two minutes and catches a forged copy.</p>

    <h2>Letter of credit, in plain words</h2>
    <p>With an LC, your bank promises to pay if the supplier presents the exact documents listed in the credit. The US trade agency calls LCs one of the most secure instruments available to international traders. Two rules from UCP 600, the international rule book, are worth remembering:</p>
    <ul>
      <li><strong>Banks deal with documents, not goods (Article 5).</strong> If the papers are right and the goods are wrong, the bank still pays. That is why buyers add an inspection certificate to the list of required documents, and name who must issue it.</li>
      <li><strong>The bank has up to five banking days to examine the documents (Article 14).</strong> Plan for this when the sea journey is short.</li>
    </ul>
    <p>The goods description on the invoice has to match the LC, so keep that description short. "About 5,000 pieces" gives a 10% tolerance either way under Article 30. Small typing errors cause delays and extra charges, so send the supplier a draft LC before your bank issues it.</p>

    <h2>CAD is not a cheap LC</h2>
    <p>Cash against documents is a bank collection. The supplier's bank sends the documents to your bank, and you get them when you pay. The banks don't check the papers for accuracy and don't guarantee payment. If you refuse to pay, the supplier is stuck with goods in your port, so many will ask for a deposit first. For you, the weak point is that you normally pay before you can open the cartons.</p>

    <h2>Indian rules that affect your supplier</h2>
    <p>New Reserve Bank of India rules for exports and imports came into force on 1 October 2026. They bind the exporter, not you, but they explain some of the replies you'll get.</p>
    <ul>
      <li><strong>Nine months to bring the money in.</strong> Exporters must receive payment for goods within nine months of shipment, or twelve months if the invoice is in rupees. Anything close to that will need their bank's help.</li>
      <li><strong>Late payers hurt them.</strong> If an exporter's payment is still missing a year after the due date, further exports are allowed only against full advance or an irrevocable letter of credit. One bad customer can change the terms they offer everybody.</li>
      <li><strong>Pay from your own company account.</strong> The exporter's bank must be satisfied before it accepts money from a third party. If your sister company or a friend pays, the credit can be held up.</li>
      <li><strong>The invoice value is declared to customs.</strong> Exporters file the full export value with the shipping bill. A genuine exporter will not agree to a fake low invoice, and you shouldn't ask.</li>
    </ul>

    <h2>Protect the transfer itself</h2>
    <p>The FBI put losses from business email compromise at about US$3 billion in 2025. The pattern is familiar: the order is going well, then an email says the supplier's bank account has changed. Follow three habits:</p>
    <ol>
      <li>Pay only an account in the supplier's registered company name, the same name as on the GST record and the proforma invoice.</li>
      <li>Confirm any new bank details by a phone or video call to a number you already had.</li>
      <li>On a first payment, send a small amount, ask the supplier to confirm receipt on a call, and then send the rest.</li>
    </ol>

    <h2>What to write on the proforma invoice</h2>
    <div class="card" style="padding:16px 18px;margin:12px 0 22px"><p style="margin:0">Payment: 30% advance by T/T with the order. 70% by T/T after the buyer's inspection report is approved, before dispatch. Goods must match the sealed sample approved on [date]. If the inspection fails, the seller reworks or replaces the goods and pays for the second inspection. Bank details in this invoice can only be changed by a signed letter and a video call.</p></div>
    <p>Change the percentages as you like. The important parts are the inspection, the sealed sample and the bank-change line. This is general information, not legal advice, so have a lawyer read the contract for a large order.</p>

    <h2>Which term should you ask for?</h2>
    <ul>
      <li><strong>Samples:</strong> 100% advance is normal.</li>
      <li><strong>First order, modest value:</strong> 30/70 with inspection before dispatch.</li>
      <li><strong>First order, large value:</strong> LC at sight with a named inspection certificate.</li>
      <li><strong>Third or fourth order:</strong> ask for a 20% deposit, or the balance against BL copy.</li>
      <li><strong>Custom fabric, dyed leather or printed packs:</strong> expect a higher deposit, because the supplier can't sell those to anyone else.</li>
    </ul>
    <p>Payment terms and minimums are often agreed together, so our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a> may help. To compare offers with different deposits, use the <a href="/supplier-quote-comparison/">supplier quote comparison</a>. If you found the supplier online, start with <a href="/indiamart-supplier-verification/">these checks</a>.</p>
    ''' + AGENT + faq(
("What are normal payment terms with Indian suppliers?", "A common pattern is 30% advance and 70% after inspection before dispatch, or against a copy of the bill of lading. Larger orders are often done on a letter of credit at sight."),
("Is it safe to pay an Indian supplier 100% in advance?", "Only for samples or amounts you can afford to lose. Once everything is paid you have no leverage if the goods are late or wrong."),
("Does a letter of credit protect me from bad quality?", "Not by itself. Banks check documents, not goods. Add an inspection certificate from a named party to the documents required under the LC, and inspect before shipment.")) + sources(
("US trade.gov: methods of payment", "https://www.trade.gov/index.php/methods-payment"),
("US trade.gov: documentary collections", "https://www.trade.gov/documentary-collections"),
("Reserve Bank of India: FEMA export and import regulations 2026", "https://rbi.org.in/SCRIPTS/BS_FemaNotifications.aspx?Id=13277"),
("EY India: RBI guidelines on exports and imports (2026)", "https://www.ey.com/en_in/technical/alerts-hub/2026/03/rbi-issues-exim-guidelines"),
("Razorpay: UCP 600 articles explained", "https://razorpay.com/blog/ucp-600-articles-explained-indian-businesses/"),
("SecurityWeek: FBI 2025 cybercrime losses", "https://securityweek.com/fbi-cybercrime-losses-neared-21-billion-in-2025")),
)

# ------------------------------------------------------------------ INDIA VS VIETNAM
P_(slug="india-vs-vietnam-home-textiles", view="blog-india-vs-vietnam", mins=8,
title="India vs Vietnam for Home Textiles: Cotton, Duty and What Each Country Does Best",
seo_title="India vs Vietnam for Home Textiles: Duty, Cotton, MOQ",
desc="Bed linen, towels, quilts and rugs: India vs Vietnam compared on cotton supply, US import share, US, EU and UK duty in December 2026, and order size.",
crumb="India vs Vietnam: home textiles", eyebrow="Country comparison · Home textiles",
sub="A product-by-product look at bed linen, towels, quilts, blankets and rugs, with December 2026 duty.",
tag="COMPARISON",
short="For cotton bed linen and towels, India is the stronger base. It supplied 37.9% of US imports under HS 6302 in 2025, against 1.0% from Vietnam, and it grows its own cotton while Vietnam imports nearly all of it. Extra US duty in December 2026 is 10% on Indian goods and 12.5% on Vietnamese goods. Vietnam has the edge in the EU until the EU–India agreement takes effect, and it is a real option for synthetic blankets and filled bedding.",
cta_t="Comparing India and Vietnam?", cta_p="Send your specification and the Vietnamese quote you have, without the supplier's name. We get Indian quotes on the same terms so you can compare fairly.",
cat_href="/textiles/", cat_label="Home textiles from India", wa_text="I am comparing India and Vietnam for home textiles.",
card="Who supplies what, cotton supply, December 2026 duty in the US, EU and UK, and which products suit each country.",
body='''
    <p>Vietnam is one of the world's big clothing exporters, so buyers often assume it must be just as strong in sheets and towels. The trade data says something different. "Home textiles" is really five or six separate industries, and the two countries are good at different ones.</p>

    <h2>Who actually supplies the US?</h2>
    <p>The US is a useful test because it buys from everyone. These are shares of US import value, compiled from US Census data.</p>
    ''' + table([
        ('Bed, table, bath and kitchen linen (HS 6302), 2025', '37.9%', '1.0%', 'China 27.7%, Pakistan 19.9%'),
        ('Blankets and throws (HS 6301), 2025', 'about 10%', 'about 6%', 'China about 73%'),
        ('Mattresses, quilts, pillows (HS 9404), March–July 2026', '8.8%', '6.5%', 'China 50%'),
    ], ('Product group', 'India', 'Vietnam', 'Largest others')) + '''
    <p>In woven and terry cotton, India leads by a long way. In blankets and filled bedding the two are much closer, and China is ahead of both. HS 9404 also includes mattresses, so read that line as a rough guide.</p>

    <h2>Cotton: home-grown or imported</h2>
    <p>The US Department of Agriculture puts India's 2026/27 cotton crop at about 24 million bales. Vietnam is forecast to import about 8.3 million bales in the same season, because its own cotton covers less than 1% of what its mills need. Its main suppliers in 2024/25 were the United States, Brazil and Australia.</p>
    <p>What does that mean for a buyer? In India the field, spinner, weaver and stitching unit can all be inside one country, sometimes one district. That helps with price on heavy cotton goods, and with tracing the cotton. Vietnam's strength is different. It has large, modern export factories, and buyers who want US-grown cotton in the product will find plenty of it there.</p>

    <h2>Duty in December 2026</h2>
    ''' + table([
        ('United States, extra duty today', '10% on top of normal duty', '12.5% on top of normal duty'),
        ('United States, proposed', 'Up to 25%, or 17% with a trade agreement. Not in force', 'Up to 35%, or 20% with a trade agreement. Not in force'),
        ('European Union', '12% on cotton bed linen and most 6302 lines until the EU–India agreement takes effect', 'Preferential rate under the EU–Vietnam agreement if the origin rule is met'),
        ('United Kingdom', '0% on cotton towels and bed linen with proof of origin, since 15 July 2026', 'Depends on the UK–Vietnam agreement and origin proof; check the tariff line'),
    ], ('Market', 'From India', 'From Vietnam')) + '''
    <h3>United States</h3>
    <p>India and the US announced on 14 December 2026 that talks on an interim trade agreement are substantially concluded. The final text still has to be signed and approved at home, so nothing changes at the border yet. The proposed rates above take the present Section 301 duty into account, so they would not simply be added on top of it. Follow the current position in our <a href="/blog/us-tariffs-on-indian-goods/">US tariffs on Indian goods</a> guide.</p>
    <h3>European Union</h3>
    <p>The EU Council has cleared the EU–India agreement for signing on 16 December 2026. It then needs the European Parliament's consent, so plan on normal duty for now. Vietnam's agreement has been in force since 1 August 2020, with the longest tariff cuts spread over seven years. There is a catch. Its textiles have to meet a "double transformation" origin rule, which in practice means the weaving has to be done in Vietnam or a permitted partner as well as the sewing. Sheets sewn there from Chinese fabric can miss the lower rate. Ask for the origin statement before you build zero duty into your price.</p>
    <h3>Other markets</h3>
    <p>India has agreements in force with Australia, Japan and the UAE. Vietnam is a member of the CPTPP, which includes Canada, Japan, Australia and the UK, and India is not. Canadian buyers should compare this line closely. Our <a href="/import-duty-checker/">import duty checker</a> shows India's status by country.</p>

    <h2>Which country for which product?</h2>
    ''' + table([
        ('Cotton towels, bathrobes', 'India', 'Solapur, Panipat and Karur work; cotton at home'),
        ('Cotton sheets, duvet covers, table linen', 'India', 'Largest supplier to the US by value'),
        ('Block print, hand-woven, hand-embroidered pieces', 'India', 'Craft clusters such as Jaipur; small runs possible'),
        ('Dhurries and hand-made rugs', 'India', 'Bhadohi, Jaipur and Panipat'),
        ('Polyester blankets, filled quilts, pillows', 'Get quotes from both', 'Import shares are close; synthetic filling matters more than cotton'),
        ('Sewn goods in performance fabric', 'Try Vietnam first', 'Large synthetic sewing industry built on its garment trade'),
    ], ('Product', 'Where we would start', 'Why')) + '''
    <p>This table is our judgement, not an official ranking. We source in India, so weigh it with that in mind, and ask for quotes from both if the order is large.</p>

    <h2>Order size and working style</h2>
    <p>India has everything from very large integrated mills to family workshops with twenty looms. That spread is why a small brand can often find someone to make 100 to 300 pieces in stock fabric. It also means quality varies more from one supplier to the next, so checks and inspection matter. Our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a> explains how fabric minimums work. With Vietnam, ask early about the minimum per colour and where the fabric comes from, because both change the price and the duty.</p>

    <h2>How to run a fair comparison</h2>
    <ol>
      <li>Write one specification: size, GSM or thread count, yarn, weave, finish, packing. Our <a href="/blog/towel-bedsheet-manufacturers-india/">towel and bedsheet guide</a> lists the points.</li>
      <li>Ask both countries for FOB prices at the same quantity.</li>
      <li>Ask where the fabric is woven, and which origin document they can issue.</li>
      <li>Add freight and duty for your market with the <a href="/free-tools/">landed cost calculator</a>.</li>
      <li>Wash-test both samples five times, then compare weight, shrinkage and colour.</li>
      <li>Work out the US price twice, once at today's rate and once at the proposed one.</li>
    </ol>
    <p>Looking at China as well? Read <a href="/blog/sourcing-from-india-vs-china/">sourcing from India vs China</a> and <a href="/china-plus-one-sourcing-india/">China plus one sourcing from India</a>. For the wider Indian picture, see <a href="/blog/home-textiles-rugs-from-india-2027/">home textiles and rugs from India in 2027</a>.</p>
    ''' + AGENT + faq(
("Is India or Vietnam better for cotton bed linen and towels?", "India, in most cases. It supplied 37.9% of US imports of bed, table and bath linen in 2025, against 1.0% from Vietnam, and it grows its own cotton. Vietnam is worth a quote for synthetic blankets, filled bedding and performance fabrics."),
("Which country has lower US tariffs, India or Vietnam?", "In December 2026 most Indian goods pay an extra 10% and Vietnamese goods an extra 12.5%, both on top of the normal duty. Higher rates have been proposed for both countries and are not in force."),
("Do home textiles from Vietnam enter the EU duty-free?", "They can get a preferential rate under the EU–Vietnam agreement, but only if they meet the origin rule, which looks at where the fabric is made. Goods sewn from imported fabric may not qualify. Check the exact code in TARIC.")) + sources(
("Eightx: where US bedding and bath linen comes from (US Census data, 2025)", "https://eightx.co/blog/bedding-textiles-import-origins"),
("Airlift USA: US imports under HTS 9404 by country (US Census data, March–July 2026)", "https://airliftusa.com/import-data/9404"),
("USDA ERS: Cotton and Wool Outlook, October 2026 (PDF)", "https://www.ers.usda.gov/media/29738/cws-26j.pdf?v=96539"),
("USDA FAS: Vietnam cotton and products semi-annual (PDF)", "https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Cotton+and+Products+Semi-Annual_Ho+Chi+Minh+City_Vietnam_VM2025-0048.pdf"),
("CBP guidance: Section 301 forced-labour duties, headings 9903.05.44 and 9903.05.84 (PDF)", "https://go-wsi.com/uploads/blogs/2026/07/csms-69326983-cbp-guidance-section-301-forced-labor-import-duties.pdf"),
("Baker Donelson: proposed excess-capacity tariffs on 14 economies", "https://www.bakerdonelson.com/ustr-proposes-excess-manufacturing-capacity-tariffs-on-14-economies-under-section-301-what-importers-need-to-know"),
("PIB: India–US interim bilateral trade agreement (15 December 2026)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349658&reg=48&lang=1"),
("Business Standard: EU Council clears India–EU agreement for signing", "https://www.business-standard.com/amp/economy/news/india-eu-free-trade-agreement-council-approval-december-16-signing-modi-brussels-visit-126121000583_1.html"),
("The Trade Hub: EU third-country duty, cotton and other bed linen (12%)", "https://www.thetradehub.eu/en/customs/taric/630231000010"),
("WTO Center Vietnam: guide to the EU–Vietnam FTA (PDF)", "https://wtocenter.vn/file/15586/evfta_guide.pdf"),
("Adalwin Global: UK duty on Indian cotton textiles under CETA", "https://adalwinglobal.com/blog/india-uk-ceta-cotton-textile-tariffs")),
)
