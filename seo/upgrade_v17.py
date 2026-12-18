"""18 Dec 2026 upgrades: CTR titles + CEPA facts (Canada pages), title + FAQ (best products)."""
import re, json, html, pathlib
SITE = pathlib.Path('/home/claude/site3')
strip = lambda s: html.unescape(re.sub('<[^>]+>', '', s)).strip()
e = lambda s: html.escape(s, quote=True)
APP = SITE/'assets/app.js'
PIB = '<li><a href="https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349174&amp;lang=1&amp;reg=1" target="_blank" rel="noopener">PIB: India–Canada CEPA, anchoring a stronger economic partnership (13 December 2026)</a></li>'

def faq_html(qa):
    return '<h2>Frequently asked questions</h2>\n    <div class="faq">' + ''.join(f'<details><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in qa) + '</div>'

def set_meta(t, view, title, desc):
    t = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(title)}">', t, count=1)
    for k in ('name="description"', 'property="og:description"'):
        t = re.sub(r'<meta ' + k + r' content="[^"]*">', f'<meta {k} content="{e(desc)}">', t, count=1)
    t = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{e(title)}">', t, count=1)
    t = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{e(desc)}">', t, count=1)
    a = APP.read_text(); i = a.index('var TITLES'); k = a.index('\n', i)
    seg, n = re.subn(r'("%s": )"[^"]*"' % re.escape(view), lambda m: m.group(1) + json.dumps(title), a[i:k], count=1)
    assert n == 1, view
    APP.write_text(a[:i] + seg + a[k:])
    assert len(title) <= 60 and len(desc) <= 155, (title, len(title), len(desc))
    return t

def faq_schema(t):
    body = t.split('<footer')[0]
    qs = re.findall(r'<details><summary>(.*?)</summary><div class="ans"><p>(.*?)</p></div></details>', body, re.S)
    t = re.sub(r'<script type="application/ld\+json">\{"@context": ?"https://schema.org", ?"@type": ?"FAQPage".*?</script>', '', t, flags=re.S)
    sch = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in qs]}
    return t.replace('</head>', '<script type="application/ld+json">' + json.dumps(sch, ensure_ascii=False, separators=(',',':')) + '</script></head>', 1)

def rep(t, old, new):
    assert old in t, old[:80]
    return t.replace(old, new, 1)

def date_mod(t):
    return re.sub(r'"dateModified": ?"[^"]*"', '"dateModified": "2026-12-18"', t)

# 1) Canada 2027 products page
f = SITE/'blog/products-to-import-from-india-to-canada-2027/index.html'; t = f.read_text()
if 'concluded negotiations' not in t:
    t = set_meta(t, 'blog-canada-2027', 'India to Canada 2027: Best Products & CEPA Duty Cuts',
                 'India and Canada concluded CEPA talks on 12 Dec 2026: duties up to 18% on textiles to go. What Canadian buyers should source from India in 2027.')
    t = re.sub(r'(<strong>Short answer:</strong> ).*?</div>', lambda m: m.group(1) + "India's exports to Canada rose about 10.6% to about US$4.67 billion in FY2025-26. India and Canada concluded negotiations on a Comprehensive Economic Partnership Agreement on 12 December 2026; on entry into force Canada removes duties of up to 18% on textiles, apparel, carpets and handicrafts and up to 20% on leather and footwear. Both sides aim to sign in 2027, so normal (MFN) duty applies until then.</div>", t, count=1, flags=re.S)
    t = rep(t, '<p>After a difficult period, trade between India and Canada is growing again. The two governments formally launched talks on a Comprehensive Economic Partnership Agreement (CEPA) and have held several negotiating rounds through 2026, aiming to conclude by the end of the year.</p>',
        '<p>After a difficult period, trade between India and Canada is growing again. The two governments launched talks on a Comprehensive Economic Partnership Agreement (CEPA), held several rounds through 2026 and concluded negotiations on 12 December 2026. The agreement still has to be signed, which both sides aim to do in 2027, and then brought into force.</p>')
    t = rep(t, '<h2 id="categories-to-consider">', '''<h2 id="what-the-cepa-changes">What the CEPA changes</h2>
    <p>India's commerce ministry published the main terms on 13 December 2026. Canada will remove tariffs on 97.77% of its tariff lines, covering 99.64% of trade value, and 97.16% of its lines become duty-free as soon as the agreement enters into force.</p>
    <div class="table-scroll"><table class="ledger"><thead><tr><th>Product group</th><th>Canadian duty today</th><th>When the CEPA applies</th></tr></thead><tbody><tr><td style="white-space:normal;min-width:150px">Textiles, apparel, home furnishings, carpets</td><td>MFN, up to 18%</td><td>0% from day one</td></tr><tr><td style="white-space:normal;min-width:150px">Leather goods and footwear</td><td>MFN, up to 20%</td><td>0% from day one</td></tr><tr><td style="white-space:normal;min-width:150px">Wooden furniture and handicrafts</td><td>MFN, up to 18%</td><td>0% from day one</td></tr><tr><td style="white-space:normal;min-width:150px">Gems and jewellery</td><td>MFN, up to 9%</td><td>0% from day one</td></tr><tr><td style="white-space:normal;min-width:150px">Processed foods, incl. spice mixes</td><td>MFN (many raw spices already low or free)</td><td>0% on more than 90% of relevant lines</td></tr></tbody></table></div>
    <p>None of this applies yet. For orders shipping in early 2027, price on today's MFN rate and treat the CEPA as an upside. To claim the lower rate later, your supplier will need to issue proof of origin under the agreement's rules, so ask early whether they can.</p>
    <h2 id="categories-to-consider">''')
    t = rep(t, '<li>Duty: India currently gets Canada\'s MFN rate. Check your tariff code and watch the CEPA talks.</li>', '<li>Duty: India gets Canada\'s MFN rate until the CEPA is signed and in force. Check your tariff code, and ask suppliers whether they can issue CEPA proof of origin later.</li>')
    t = rep(t, '<p>Not yet. The two countries are negotiating a Comprehensive Economic Partnership Agreement and aim to conclude it by the end of 2026. Until it is in force, Indian goods pay Canada\'s normal MFN duty.</p>',
        '<p>Not in force yet. Negotiations on the Comprehensive Economic Partnership Agreement were concluded on 12 December 2026 and both sides aim to sign in 2027. Until it is in force, Indian goods pay Canada\'s normal MFN duty.</p>')
    t = rep(t, '<ul class="sources">', '<ul class="sources">' + PIB)
    t = t.replace('<em>Figures checked on 7 December 2026.', '<em>Figures checked on 18 December 2026.')
    t = t.replace('<li><a href="#categories-to-consider">', '<li><a href="#what-the-cepa-changes">What the CEPA changes</a></li><li><a href="#categories-to-consider">', 1)
    t = rep(t, '<p>For registration, duty, tax and shipping steps', '<p>Comparing countries for clothing? Read <a href="/blog/india-vs-bangladesh-apparel/">India vs Bangladesh for apparel</a>. To price a product, use the <a href="/landed-cost-calculator/">landed cost calculator</a> (Canada charges duty on the FOB value).</p>\n    <p>For registration, duty, tax and shipping steps')
    t = faq_schema(date_mod(t)); f.write_text(t)

# 2) Canada import guide
f = SITE/'blog/import-from-india-to-canada/index.html'; t = f.read_text()
if 'CEPA proof of origin' not in t:
    t = set_meta(t, 'blog-canada-import', 'Import from India to Canada: Duty, GST, CARM & CEPA',
                 'How Canadian businesses import from India: business number, CARM, MFN duty, GST/HST, CFIA and Health Canada rules, shipping, and what the CEPA will change.')
    t = re.sub(r'(<strong>Short answer:</strong> ).*?</div>', lambda m: m.group(1) + "Get a business number and set up your CARM import account, check the duty rate (India still gets the MFN rate; the India–Canada CEPA concluded on 12 December 2026 is not yet signed or in force), and add GST plus any provincial tax. Check CFIA or Health Canada rules before ordering, choose how to ship, and vet the supplier before you pay.</div>", t, count=1, flags=re.S)
    t = rep(t, "<p>Canada doesn't have a free trade agreement with India. Talks on a Comprehensive Economic Partnership Agreement have started and stopped several times, but nothing is in force. India also isn't on Canada's list for the General Preferential Tariff. So Indian goods pay the normal <strong>Most-Favoured-Nation (MFN) rate</strong>.</p>",
        "<p>Canada doesn't yet have a free trade agreement in force with India. The two countries concluded negotiations on a Comprehensive Economic Partnership Agreement (CEPA) on 12 December 2026 and aim to sign it in 2027. India also isn't on Canada's list for the General Preferential Tariff. So for now Indian goods pay the normal <strong>Most-Favoured-Nation (MFN) rate</strong>.</p>")
    t = rep(t, '<p>A few Indian steel products also carry anti-dumping duty',
        '''<h3>What the CEPA will change</h3>
    <p>According to India's commerce ministry, Canada will remove duties of up to 18% on textiles, apparel, home furnishings and carpets, up to 20% on leather goods and footwear, up to 18% on wooden furniture and handicrafts and up to 9% on gems and jewellery as soon as the agreement enters into force. Processed foods, including spice mixes, get zero duty on more than 90% of the relevant lines. To use those rates you will need CEPA proof of origin from the Indian exporter, so ask suppliers now whether they can provide it once the agreement applies.</p>
    <p>A few Indian steel products also carry anti-dumping duty''')
    qa = [("Does Canada charge duty on goods from India?", "Yes, at the normal MFN rate for the tariff code, because no trade agreement with India is in force yet. Many raw spices are duty-free or low, while clothing and some textiles carry up to 18%. The India–Canada CEPA, concluded on 12 December 2026, will remove most of these duties once it is signed and in force."),
          ("Is Canadian duty charged on the FOB or CIF value?", "Canada generally uses the value for duty, which is based on the price paid for the goods without the international freight and insurance, so it is close to the FOB value. GST of 5% (or HST) is then charged on the value for duty plus the duty."),
          ("Do I need a customs broker to import from India to Canada?", "It is not required, but most small importers use one. The broker classifies the goods, files the entry in CARM and can post the security needed to release goods before you pay duty and taxes.")]
    t = rep(t, '<!-- TOOLS -->', '<p>Comparing India with other countries for clothing or rugs? Read <a href="/blog/india-vs-bangladesh-apparel/">India vs Bangladesh for apparel</a> and <a href="/blog/india-vs-turkey-rugs-apparel/">India vs Turkey for rugs and apparel</a>. To price a product, use the <a href="/landed-cost-calculator/">landed cost calculator</a> and the <a href="/cbm-calculator/">CBM calculator</a>. For product ideas, see the <a href="/blog/products-to-import-from-india-to-canada-2027/">best products from India to Canada in 2027</a>.</p>\n    <!-- TOOLS -->')
    i = t.index('<!-- TOOLS -->'); j = t.index('<div class="cta-inline">', i)
    t = t[:j] + faq_html(qa) + '<h2>Sources</h2><ul class="sources">' + PIB + '<li><a href="https://www.cbsa-asfc.gc.ca/services/carm-gcra/menu-eng.html" target="_blank" rel="noopener">CBSA: CARM</a></li><li><a href="https://www.cbsa-asfc.gc.ca/trade-commerce/tariff-tarif/menu-eng.html" target="_blank" rel="noopener">CBSA: Customs Tariff</a></li></ul><p><em>Facts checked on 18 December 2026.</em></p>\n    ' + t[j:]
    t = faq_schema(date_mod(t)); f.write_text(t)

# 3) Best products page: shorter title + FAQ
f = SITE/'blog/best-products-to-import-from-india/index.html'; t = f.read_text()
if '"FAQPage"' not in t:
    t = set_meta(t, 'blog-best-products-india', '15 Best Products to Import from India in 2027',
                 'Spices, rice, cotton textiles, rugs, leather and handicrafts: the 15 products buyers import most from India, where each is made and what to check.')
    qa = [("What are the best products to import from India?", "Spices, rice and other foods, cotton textiles and home textiles, handmade rugs, leather goods and handicrafts are the strongest starting points, because India grows or makes them at scale in well-known clusters."),
          ("Which Indian products are duty-free in the UK?", "Since the India–UK agreement came into force on 15 July 2026, many Indian textiles, leather goods and foods enter the UK at 0% duty, as long as they meet the origin rules and the supplier provides a valid origin statement."),
          ("Can I import small quantities from India?", "Often yes. Craft and textile clusters regularly take first orders of a few hundred pieces per design, while bulk foods are usually sold by the tonne. Our MOQ guide explains what drives minimums and how to lower them.")]
    t = rep(t, '<h2>How to choose your first product', '<p>Comparing India with other countries? Read <a href="/blog/india-vs-bangladesh-apparel/">India vs Bangladesh for apparel</a>, <a href="/blog/india-vs-turkey-rugs-apparel/">India vs Turkey for rugs</a> and <a href="/blog/india-vs-vietnam-home-textiles/">India vs Vietnam for home textiles</a>.</p>\n    <h2>How to choose your first product')
    j = t.index('<div class="cta-inline">')
    t = t[:j] + faq_html(qa).replace('our MOQ guide', 'our MOQ guide') + '\n    ' + t[j:]
    t = t.replace('Our MOQ guide explains', 'Our <a href="/blog/moq-indian-suppliers-guide/">MOQ guide</a> explains', 1)
    t = faq_schema(date_mod(t)); f.write_text(t)
print('ok')
