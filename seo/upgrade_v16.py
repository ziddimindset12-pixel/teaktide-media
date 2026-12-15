"""15 Dec 2026 upgrades: quality-inspection terms (A1 item 1), Malaysia guide, US tariffs guide; India-US deal status lines."""
import re, json, html, pathlib, datetime
from posts_v15 import table
SITE = pathlib.Path('/home/claude/site3'); TODAY = datetime.date.today().isoformat()
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s)).strip()
e = lambda s: html.escape(s, quote=True)
def src(items): return '<h2>Sources</h2><ul class="sources">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in items) + '</ul><p><em>Facts checked on 15 December 2026.</em></p>'
JS = SITE/'assets/app.js'
def finish(f, s, title, desc, view):
    assert len(title) <= 60 and len(desc) <= 155, (title, len(title), len(desc))
    s = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(title), s, count=1)
    for k in ('name="description"', 'property="og:description"'): s = re.sub(r'(<meta ' + k + ' content=")[^"]*', lambda m: m.group(1) + e(desc), s, count=1)
    s = re.sub(r'"dateModified": *"[^"]*"', f'"dateModified": "{TODAY}"', s)
    a = s.index('<div class="wrap article">'); b = s.index('</section>', a)
    qs = re.findall(r'<details><summary>(.*?)</summary><div class="ans"><p>(.*?)</p></div></details>', s[a:b], re.S)
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(x)}} for q, x in qs]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?</script>', '', s, flags=re.S)
    s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False, separators=(',',':')) + '</script></head>', 1)
    assert s.count('"FAQPage"') == 1 and s.count('class="short-answer"') == 1 and s.count('<h1') == 1
    f.write_text(s)
    j = JS.read_text(); i = j.index('var TITLES = {'); t = j[i:]
    t2 = re.sub(r'"%s": "(?:[^"\\]|\\.)*"' % view, lambda m: f'"{view}": {json.dumps(title, ensure_ascii=False)}', t, count=1); assert t2 != t or title in t
    JS.write_text(j[:i] + t2)
def untoc(s):
    s = re.sub(r'\s*<nav class="toc-box".*?</nav>', '', s, flags=re.S)
    return re.sub(r'<h2 id="[^"]*">', '<h2>', s)

# ============ 1. QUALITY INSPECTION ============
f = SITE/'quality-inspection-india/index.html'; s = f.read_text()
if 'id="which-inspection"' not in s:
    i = s.index('<h2>Third-party inspection</h2>'); j = s.index('<!-- TOOLS -->', i)
    new = '''<h2 id="which-inspection">Third-party inspection, pre-shipment inspection or QC company: what is the difference?</h2>
    <p>Buyers use these words as if they mean the same thing. They answer different questions: <em>when</em> the goods are checked, and <em>who</em> checks them.</p>
    ''' + table([
        ('Pre-shipment inspection (PSI)', 'When: finished goods, mostly packed, before they leave', 'Nearly every order'),
        ('Final random inspection (FRI)', 'Another name for the same check, with cartons picked at random', 'Nearly every order'),
        ('Third-party inspection (TPI)', 'Who: a company that is neither buyer nor seller', 'LC payments, tenders, retailers who ask for it'),
        ('Buyer-side inspection', 'Who: your own agent or staff, working only for you', 'Regular orders where you want someone who knows the history'),
        ('QC company', 'Who: a firm that sells inspections by the visit', 'Buyers who already manage the supplier themselves'),
        ('Supplier\'s own QC', 'Who: the factory checks its own work', 'Useful, but never enough alone'),
    ], ('Term', 'What it means', 'When to use it')) + '''
    <h2 id="third-party-inspection-india">Third-party inspection in India</h2>
    <p>A true third-party inspector has no stake in the sale. The international standard for inspection bodies is ISO/IEC 17020, and its third edition came out in March 2026. It separates fully independent bodies, called Type A, from all others. In India, accreditation to this standard is handled by NABCB, part of the Quality Council of India.</p>
    <p>If your customer, your bank or your market requires an independent certificate, we can arrange agencies such as SGS, Bureau Veritas, Intertek, QIMA or TÜV at the buyer's cost. We book the date, brief the inspector on your approved sample and follow up on anything they find.</p>
    <p>To be clear about our own role: Teak &amp; Tide inspects as your buying agent. We work for you and not for the factory, but we are not an accredited inspection body and our report is not a third-party certificate. Where a letter of credit asks for one, use an agency.</p>
    <h2 id="sample-size">How many pieces are checked?</h2>
    <p>The sample size comes from ISO 2859-1, the standard behind AQL. A new edition was published in January 2026 and replaced the 1999 one. Most buyers use General Level II, with 2.5 for major defects and 4.0 for minor ones. Typical figures look like this:</p>
    ''' + table([
        ('281–500', '50', '3', '5'), ('501–1,200', '80', '5', '7'), ('1,201–3,200', '125', '7', '10'), ('3,201–10,000', '200', '10', '14'),
    ], ('Order size (pieces)', 'Pieces checked', 'Major defects allowed (AQL 2.5)', 'Minor defects allowed (AQL 4.0)')) + '''
    <p>One more defect than the number shown and the lot fails. Critical defects, such as a needle left in a cushion, are not allowed at all. Try your own quantity in the <a href="/aql-calculator/">AQL calculator</a>.</p>
    <h2 id="inspection-report">What a useful inspection report contains</h2>
    <ul>
      <li>Order number, factory address, date, and how much was finished and packed on the day</li>
      <li>Carton numbers that were opened, and who picked them</li>
      <li>Photos of every defect type with a count, not only good pieces</li>
      <li>Measurements and weights against your specification</li>
      <li>Barcode, label and carton mark checks</li>
      <li>A clear pass, fail or hold, with the reason</li>
    </ul>
    <p>Write the right to inspect, and who pays for a second visit after a failure, into the purchase order. Our guide to <a href="/blog/payment-terms-with-indian-suppliers/">payment terms with Indian suppliers</a> has wording you can copy.</p>

    '''
    s = s[:i] + new + s[j:]
    k = '<details><summary>What happens if the order fails?</summary>'; assert k in s
    s = s.replace(k, '<details><summary>Is pre-shipment inspection the same as third-party inspection?</summary><div class="ans"><p>No. Pre-shipment says when the goods are checked. Third-party says who checks them. A pre-shipment inspection can be done by an independent agency, by your own agent or by your staff.</p></div></details>\n    ' + k, 1)
    c = s.index('<div class="cta-inline">')
    s = s[:c] + src([("ISO 2859-1:2026, sampling procedures for inspection by attributes", "https://www.iso.org/standard/2859-1"), ("ISO/IEC 17020:2026, requirements for inspection bodies", "https://www.iso.org/standard/17020"), ("NABCB, Quality Council of India: inspection bodies", "https://nabcb.qci.org.in/?p=5260")]) + '\n    ' + s[c:]
    s = re.sub(r'<h1>.*?</h1>', '<h1>Pre-shipment and third-party inspection in India</h1>', s, count=1)
    finish(f, s, "Third-Party & Pre-Shipment Inspection India | Teak & Tide", "Pre-shipment, third-party and final random inspection in India explained, with AQL sample sizes and photo reports before you pay the balance.", "lp-inspection")

# ============ 2. US TARIFFS ============
f = SITE/'blog/us-tariffs-on-indian-goods/index.html'; s = f.read_text()
if '9903.05.44' not in s:
    s = untoc(s)
    s = re.sub(r'(<div class="short-answer"[^>]*><strong>Short answer:</strong> ).*?</div>', lambda m: m.group(1) + 'On 15 December 2026 most Indian goods pay the normal US duty plus an extra 10% under Section 301 (HTSUS heading 9903.05.44). India and the US said on 14 December that an interim trade deal is substantially concluded, but it is not in force yet. A 17% rate is linked to the deal and 25% was proposed without one. Neither applies at the border yet.</div>', s, count=1, flags=re.S)
    a = s.index('<p>If you buy from India for the US market, 2026'); b = s.index('<h2>Small parcels are no longer duty-free</h2>')
    new = '''<p>If you buy from India for the US market, 2026 has been a confusing year. One set of tariffs was struck down in court, a temporary surcharge came and went, a new tariff started in July, and this week the two governments announced a trade deal. Here is where things stand on 15 December 2026, in plain English.</p>
    <p><em>Trade rules are moving quickly. Always confirm the rate for your exact HTS code with your customs broker before you place an order.</em></p>

    <h2>US tariff on Indian goods today</h2>
    ''' + table([
        ('Normal (MFN) duty', 'From zero to well into double digits, depending on the HTS code', 'In force'),
        ('Section 301 forced-labour duty', '10% extra on most Indian goods, heading 9903.05.44', 'In force since 24 July 2026'),
        ('Section 232 duty', 'Separate rates on steel, aluminium, copper, vehicles, some parts and some wood products. The 10% does not apply to these', 'In force'),
        ('Section 301 excess-capacity duty', 'Up to 25% proposed, or 17% with a trade agreement', 'Proposal only'),
        ('India–US interim trade agreement', 'Final tariff terms not published', 'Announced 14 December 2026, not in force'),
    ], ('Layer', 'Rate', 'Status')) + '''

    <h2>What was agreed on 14 December 2026</h2>
    <p>On the sidelines of the G20 summit in Florida, India and the US announced the "substantial conclusion" of an interim bilateral trade agreement. Some headlines say the deal is signed. What was signed is a joint statement. India's government release says the agreement takes effect only after the final text is signed and both countries complete their domestic procedures.</p>
    <ul>
      <li><strong>The rate:</strong> Indian media report 17% for eligible goods, plus more than 1,850 product categories exempt from additional duties. The government release itself gives no percentage.</li>
      <li><strong>Textiles and leather:</strong> the release mentions better access for textiles, a concessional route for toys and leather, and a mechanism for certain duty-free textile exports made with US raw material.</li>
      <li><strong>Spices, tea and coffee:</strong> listed among new export opportunities, without a published rate.</li>
      <li><strong>Timing:</strong> no start date. One report quotes an Indian official saying tariff details could take another two to three months.</li>
    </ul>
    <p>So a 17% rate would be <em>higher</em> than the 10% paid today. It is good news compared with the 25% on the table, not compared with your last shipment.</p>

    <h2>The layers that make up your duty</h2>
    <h3>1. The normal (MFN) duty</h3>
    <p>Every product has a base duty set by its HTS code. It can be zero for some goods and well into double digits for some textiles and footwear. This hasn't changed.</p>
    <h3>2. The 10% Section 301 tariff</h3>
    <p>Since 24 July 2026 most goods from India pay an extra 10% on top of the normal duty. On the entry it is filed under heading 9903.05.44. Goods on the exemption lists are filed under other 9903.05 headings, for example 9903.05.86 and 9903.05.87 for listed products and 9903.05.90 for Section 232 goods. Press reports name many spices, tea and coffee among the exemptions. The test is your full 8 or 10-digit code on the official list, so ask your broker to check it.</p>
    <h3>3. Section 232 products</h3>
    <p>Steel, aluminium, copper, vehicles and certain parts have separate Section 232 tariffs. For those goods, that tariff applies instead of the 10%.</p>
    <h3>4. Fees</h3>
    <p>Formal entries also pay the Merchandise Processing Fee, and sea shipments pay the Harbor Maintenance Fee. They are small, but they belong in your landed cost.</p>

    <h2>The proposed 25% or 17% rate</h2>
    <p>On 25 November 2026 the US Trade Representative proposed a second Section 301 action, on excess manufacturing capacity, against 14 economies. For India the figure is up to 25%, or 17% with a trade agreement. It counts the existing 10% towards the total, so the extra duty would be 17%, not 27%. Normal duty still goes on top. Written comments close on 5 January 2027 and hearings begin on 25 January 2027.</p>
    <h3>What it means for a US$10,000 order</h3>
    <p>Take a product with a 6% normal duty, as an example:</p>
    ''' + table([
        ('Today: 6% + 10%', '$1,600', '–'),
        ('If 17% applies: 6% + 17%', '$2,300', '+$700'),
        ('If 25% applies: 6% + 25%', '$3,100', '+$1,500'),
    ], ('Case', 'Duty', 'Change from today')) + '''
    <p>Fees and freight are not included. If an order only makes money at 10%, think twice before you sign a six-month contract.</p>

    <h2>How India compares with other countries</h2>
    ''' + table([
        ('India', '10%', 'Up to 25% (17% with a deal)'), ('Vietnam', '12.5%', 'Up to 35% (20% with a deal)'), ('Bangladesh', '10%', 'Up to 18%'),
        ('China', '12.5% plus older Section 301 duties', 'Up to 20% on most goods'),
    ], ('Origin', 'Extra duty today', 'Proposed')) + '''
    <p>Home textile buyers can read our <a href="/blog/india-vs-vietnam-home-textiles/">India vs Vietnam comparison</a>.</p>

    <h2>What to do with orders right now</h2>
    <ul>
      <li><strong>Shipping in the next few weeks:</strong> price at normal duty plus 10%.</li>
      <li><strong>Arriving from spring 2027:</strong> work out the cost at 17% as well. Duty follows the date of entry in the US, not the date you paid the deposit.</li>
      <li><strong>Long contracts:</strong> agree in writing how a duty change is shared between you and the supplier.</li>
    </ul>

    '''
    s = s[:a] + new + s[b:]
    k = s.index('<!-- TOOLS -->')
    faq = '<h2>Frequently asked questions</h2>\n    <div class="faq">' + ''.join(f'<details><summary>{q}</summary><div class="ans"><p>{x}</p></div></details>' for q, x in [
        ("What is the US tariff on Indian goods right now?", "On 15 December 2026 most Indian goods pay the normal duty for their HTS code plus an extra 10% under Section 301, filed under heading 9903.05.44. Section 232 goods such as steel and aluminium pay their own rates."),
        ("Has the India–US trade deal been signed?", "A joint statement was signed on 14 December 2026 announcing that talks are substantially concluded. The agreement takes effect only after the final text is signed and both countries complete their domestic procedures. No start date has been published."),
        ("Is the US tariff on India 17% now?", "No. 17% is the rate USTR proposed for India if a trade agreement is reached, and the figure reported in Indian media. Until an official notice is published, the extra duty remains 10%."),
    ]) + '</div>\n    '
    s = s[:k] + faq + s[k:]
    c = s.index('<div class="cta-inline">')
    s = s[:c] + src([
        ("PIB: India–United States interim bilateral trade agreement (15 December 2026)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349658&reg=48&lang=1"),
        ("AP via WRAL: India and the US ink an interim trade deal", "https://www.wral.com/news/ap/3a551-india-and-the-us-ink-an-interim-trade-deal-in-a-bid-to-repair-ties-strained-by-trumps-tariffs/"),
        ("Business Standard: timeline of US tariffs on India (15 December 2026)", "https://www.business-standard.com/economy/news/from-penalties-to-proposed-17-rate-a-timeline-of-us-tariffs-on-india-126121500208_1.html"),
        ("Upstox: what has been agreed and what remains uncertain", "https://upstox.com/news/business-news/latest-updates/india-us-trade-deal-faq-what-has-been-agreed-and-what-remains-uncertain/article-205058/"),
        ("CBP guidance CSMS 69326983: Section 301 forced-labour duties (PDF)", "https://go-wsi.com/uploads/blogs/2026/07/csms-69326983-cbp-guidance-section-301-forced-labor-import-duties.pdf"),
        ("Great Lakes Customs Law: Section 301 rates by country", "https://greatlakescustomslaw.com/section-301-forced-labor-tariff-rates-by-country-2026/"),
        ("Baker Donelson: proposed excess-capacity tariffs on 14 economies", "https://www.bakerdonelson.com/ustr-proposes-excess-manufacturing-capacity-tariffs-on-14-economies-under-section-301-what-importers-need-to-know")]) + '\n    ' + s[c:]
    s = s.replace('A 10% tariff on a product', 'A 10% extra duty on a product', 1)
    finish(f, s, "US Tariff on Indian Goods: 10% Now, 17% Deal Rate Pending", "What US importers pay on goods from India on 15 December 2026: 10% Section 301 today, the new trade deal, and the proposed 17% and 25% rates.", "blog-us-tariffs-india")

# ============ 3. MALAYSIA ============
f = SITE/'blog/import-from-india-to-malaysia/index.html'; s = f.read_text()
if 'RM26.98' not in s:
    s = untoc(s)
    s = re.sub(r'(<div class="short-answer"[^>]*><strong>Short answer:</strong> ).*?</div>', lambda m: m.group(1) + 'Goods from India pay Malaysian import duty by product code, which is zero on many lines, plus 5% or 10% sales tax unless exempt. Two trade deals, AIFTA and MICECA, can cut the duty if the shipment has the matching certificate of origin. Food may need MAQIS clearance and Bahasa Malaysia labels, meat must be halal certified, and most cargo lands at Port Klang.</div>', s, count=1, flags=re.S)
    k = '<h2>1. Registration</h2>'; assert k in s
    s = s.replace(k, '''<h2>India–Malaysia trade at a glance</h2>
    <p>Malaysia imported RM26.98 billion of goods from India in 2025, down 14% on the year before. India's own figures show exports to Malaysia of US$6.87 billion in FY2025-26 (April to March). These are some of the larger non-fuel groups:</p>
    ''' + table([
        ('Meat and edible offal', '674 million'), ('Cereals', '208 million'), ('Vegetables and roots', '152 million'), ('Coffee, tea and spices', '135 million'),
        ('Fish and seafood', '132 million'), ('Knitted clothing', '100 million'), ('Woven clothing', '52 million'),
    ], ('Malaysian imports from India, 2025', 'US$')) + '''
    <p>''' + 'Trade can be settled in Indian rupees as well as other currencies, an option open since April 2023. Ask your bank first if you want to use it.</p>\n\n    ' + k, 1)
    k = '<h2>3. Sales tax</h2>'; assert k in s
    s = s.replace(k, '''<h3>How high is the duty?</h3>
    <p>Lower than many buyers expect. The WTO puts Malaysia's average applied duty at 5.5% for 2025: 6.7% on farm goods and 5.3% on everything else. About three quarters of farm tariff lines and two thirds of other lines are duty-free even without a trade deal. Check the normal rate first. If it is already zero, you don't need the certificate of origin to save duty.</p>
    <h3>AIFTA or MICECA?</h3>
    <p>Look up your code under both and use the lower one. The two certificates are not interchangeable, so decide before the goods leave India, because the exporter has to apply for the right form. Under the ASEAN agreement the usual test is 35% local value. Both deals are also being looked at again. In September 2026 Malaysia's trade minister said the two countries would review their trade framework over three to six months, and the ASEAN–India agreement has its own review under way. Until new terms are published, today's rates and forms apply.</p>

    ''' + k, 1)
    k = '<h2>4. Product rules</h2>'; assert k in s
    s = s.replace(k, '''<p>Small parcels are covered as well. Since 1 January 2024, goods priced at RM500 or less that are sold online to buyers in Malaysia carry 10% sales tax, collected by registered sellers.</p>

    ''' + k, 1)
    k = 'any halal claim on a product should be backed by a certification JAKIM recognises.</li>'; assert k in s
    s = s.replace(k, k[:-5] + " On the Indian side, meat shipments to Malaysia also need certification under India's I-CAS Halal scheme before export.</li>", 1)
    k = '<p>Our <a href="/free-tools/">landed cost calculator</a>'; assert k in s
    s = s.replace(k, '''<p>An example with round numbers, for a shipment worth RM50,000 CIF, a 5% duty rate and 10% sales tax:</p>
    ''' + table([
        ('Import duty', 'RM2,500', 'RM0'), ('Sales tax (10% of value plus duty)', 'RM5,250', 'RM5,000'), ('Total before port and delivery', 'RM57,750', 'RM55,000'),
    ], ('Step', 'Normal rate', 'Zero rate under a trade deal')) + '''
    <p>Here one correct certificate saves RM2,750. Your own rates will differ.</p>
    ''' + k, 1)
    c = s.index('<div class="cta-inline">')
    s = s[:c] + src([
        ("New Straits Times: Malaysia's India trade review (18 September 2026)", "https://www.nst.com.my/amp/business/economy/2026/09/1535162/malaysias-india-trade-review-must-tackle-structural-barriers"),
        ("Ministry of External Affairs, India: India–Malaysia relations (PDF)", "https://www.mea.gov.in/Portal/ForeignRelation/IndiaMalaysia26new.pdf"),
        ("Trading Economics (UN Comtrade): Malaysia imports from India, 2025", "https://tradingeconomics.com/malaysia/imports/india"),
        ("WTO: Malaysia tariff profile (PDF)", "https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/my_e.pdf"),
        ("PwC Malaysia: sales tax, 2025/2026 tax booklet", "https://www.pwc.com/my/en/publications/mtb/sales-tax.html"),
        ("India Briefing: I-CAS Halal certification for meat exports", "https://www.india-briefing.com/news/icas-halal-certification-india-meat-exports-2026-43989.html")]) + '\n    ' + s[c:]
    finish(f, s, "Malaysia Import Duty & Tax on Goods from India (2026 Guide)", "What you pay to import from India to Malaysia: duty, 5–10% sales tax, AIFTA vs MICECA, halal and MAQIS rules, with a worked cost example.", "blog-malaysia-import")

# ============ status lines elsewhere ============
def sub(rel, a, b):
    f = SITE/rel; t = f.read_text()
    if b in t: return
    assert a in t, (rel, a); f.write_text(t.replace(a, b))
sub('import-duty-checker/index.html', 'A framework for a first-stage deal was agreed in February 2026 and talks continue.', 'An interim deal was announced as substantially concluded on 14 December 2026, but it still needs final signature and domestic approval.')
sub('china-plus-one-sourcing-india/index.html', 'USTR proposed 25%, or 17% with a trade deal, on 25 November 2026: not in force', 'USTR proposed 25%, or 17% with a trade deal, on 25 November 2026: not in force. An interim India–US deal was announced on 14 December 2026 and still needs final signature')
sub('blog/products-to-import-from-india-to-usa-2027/index.html', 'USTR has proposed a higher rate, with comments open until 5 January 2027 and hearings from 25 January 2027.', 'USTR has proposed a higher rate, with comments open until 5 January 2027 and hearings from 25 January 2027. An interim India–US trade deal was announced on 14 December 2026 but is not in force yet.')
print('upgrades ok')
