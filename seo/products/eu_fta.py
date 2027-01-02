import re, json, html
SITE='/home/claude/site'
tpl=open(f'{SITE}/blog/us-tariffs-on-indian-goods/index.html').read()
URL='https://teakandtidesourcing.com/blog/eu-india-fta-duty-cuts/'
TITLE='EU–India FTA Duty Cuts by Product: Spices, Leather, Textiles'
DESC='Product-by-product EU duty cuts for Indian goods under the EU–India FTA signed 16 December 2026: CN code, today\'s EU rate, staging and when it reaches zero.'
H1='EU–India FTA Duty Cuts by Product: What Changes for Goods from India'
VIEW='blog-eu-india-fta-duty-cuts'

faq=[
("When do the EU–India FTA duty cuts start?","Not yet. The agreement was signed on 16 December 2026, but the cuts apply only once it enters into force or is provisionally applied. The European Parliament still has to give its consent, and no start date has been announced."),
("Which Indian products get zero EU duty from day one?","Most lines in staging category A: ground pepper, chilli and saffron, almonds and walnuts, leather bags, wallets, belts and footwear, home textiles, clothing, carpets and most wood and brass handicrafts. Many spices, tea, cashews and guar gum already enter the EU at 0%."),
("Does the EU–India FTA cut the duty on basmati rice?","No. Rice under CN heading 1006 is in category X, which means it is excluded from any cut. Whatever applies to rice today keeps applying."),
("Do I get the lower rate automatically?","No. The goods must meet the agreement's rules of origin, and you need a valid proof of origin from the exporter. Without it, the normal EU duty applies."),
]

rows=[
# section, product, cn, base, staging, result
("Spices","Black pepper, whole","0904 11 00","0%","A","Already duty-free"),
("Spices","Black pepper, crushed or ground","0904 12 00","4%","A","0% from day one"),
("Spices","Dried chillies (not sweet pepper), whole","0904 21 90","0%","A","Already duty-free"),
("Spices","Chilli, crushed or ground","0904 22 00","5%","A","0% from day one"),
("Spices","Cardamom","0908 31 00 / 32 00","0%","A","Already duty-free"),
("Spices","Cumin and coriander seed","0909 21–32","0%","A","Already duty-free"),
("Spices","Turmeric","0910 30 00","0%","A","Already duty-free"),
("Spices","Ginger, whole / crushed or ground","0910 11 00 / 12 00","0%","A","Already duty-free"),
("Spices","Saffron, crushed or ground","0910 20 90","8.5%","A","0% from day one"),
("Spices","Fenugreek seed","0910 99 10","0%","A","Already duty-free"),
("Spices","Spice mixtures, crushed or ground","0910 91 90","12.5%","GSP-B7","Falls in 8 equal yearly steps, 0% from year 8"),
("Spices","Other spices, crushed or ground","0910 99 99","12.5%","GSP-B7","Falls in 8 equal yearly steps, 0% from year 8"),
("Tea","Black tea (any packing)","0902 30 00 / 40 00","0%","A","Already duty-free"),
("Tea","Green tea in packs up to 3 kg","0902 10 00","3.2%","A","0% from day one"),
("Rice","Rice, including basmati","1006","Fixed EUR per tonne (e.g. 65 husked, 175 milled)","X","Excluded, no cut"),
("Dry fruits & nuts","Cashew kernels","0801 32 00","0%","A","Already duty-free"),
("Dry fruits & nuts","Almonds (sweet)","0802 12 90","3.5%","A","0% from day one"),
("Dry fruits & nuts","Walnuts, shelled","0802 32 00","5.1%","A","0% from day one"),
("Dry fruits & nuts","Dried apricots","0813 10 00","5.6%","GSP-B3","Falls in 4 equal yearly steps, 0% from year 4"),
("Herbs & gums","Guar gum (from guar seed)","1302 32 90","0%","A","Already duty-free"),
("Leather goods","Handbags, leather outer","4202 21 00","3%","A","0% from day one"),
("Leather goods","Wallets and purses, leather outer","4202 31 00","3%","A","0% from day one"),
("Leather goods","Leather belts","4203 30 00","5%","A","0% from day one"),
("Leather goods","Leather garments","4203 10 00","4%","A","0% from day one"),
("Footwear","Leather footwear (e.g. 6403 51 05–19)","6403","8% on the lines checked","A","0% from day one"),
("Home textiles","Bed, table, toilet and kitchen linen","6302","12% (6.9% nonwoven)","A","0% from day one"),
("Home textiles","Cushion covers and other furnishings","6304","12%","A","0% from day one"),
("Rugs","Hand-knotted carpets","5701","8% (one line 3.5%)","A","0% from day one"),
("Rugs","Woven rugs and dhurries","5702","3% to 8%","A","0% from day one"),
("Rugs","Other carpets, e.g. jute","5705","8%","A","0% from day one"),
("Apparel","T-shirts and vests, knitted","6109","12%","A","0% from day one"),
("Apparel","Women's suits, dresses, skirts, trousers","6204","12%","A","0% from day one"),
("Handicrafts","Wooden boxes, decor and inlaid wood","4420","0% to 4%","A","0% from day one"),
("Handicrafts","Brass and copper articles","7419","3% to 4.3%","A (one line B3)","0% from day one; 7419 80 10 in 4 steps"),
("Handicrafts","Bells, statuettes, metal photo frames","8306","0% to 2.7%","A","0% from day one"),
]

def table():
    out=['<div class="table-scroll"><table class="ledger" style="min-width:720px"><thead><tr><th>Product</th><th>CN code</th><th>EU base rate</th><th>Staging</th><th>What happens</th></tr></thead><tbody>']
    cur=None
    for sec,p,cn,b,st,r in rows:
        if sec!=cur:
            out.append(f'<tr><td colspan="5" style="background:#f4f1e8;font-weight:600;color:#0c3326">{html.escape(sec)}</td></tr>'); cur=sec
        out.append(f'<tr><td style="white-space:normal;min-width:170px">{html.escape(p)}</td><td style="white-space:nowrap">{html.escape(cn)}</td><td style="white-space:normal">{html.escape(b)}</td><td>{html.escape(st)}</td><td style="white-space:normal;min-width:160px">{html.escape(r)}</td></tr>')
    out.append('</tbody></table></div>')
    return ''.join(out)

toc=[("short-version","The short version"),("when-do-the-cuts-start","When do the cuts start?"),("how-to-read-the-staging-codes","How to read the staging codes"),("duty-cuts-by-product","Duty cuts by product"),("what-this-means-for-each-category","What this means for each category"),("rules-of-origin-and-proof","Rules of origin and proof"),("what-to-do-now","What to do now"),("frequently-asked-questions","Frequently asked questions"),("sources","Sources")]
toc_html='<nav class="toc-box" aria-label="Table of contents" style="margin:0 0 26px;padding:14px 18px;border:1px solid rgba(12,51,38,.14);border-radius:10px;background:#fff;line-height:1.7"><strong style="display:block;color:#0c3326;margin-bottom:4px">Table of contents</strong><ol style="margin:0;padding-left:20px">'+''.join(f'<li><a href="#{a}">{t}</a></li>' for a,t in toc)+'</ol></nav>'

short='<div class="short-answer" style="margin:18px 0 26px;padding:16px 18px;border-left:4px solid #a8742c;background:#fff;border-radius:8px;line-height:1.6"><strong>Short answer:</strong> The EU and India signed their free trade agreement on 16 December 2026. In the EU\'s published tariff schedule, most goods that India sells to Europe (leather goods, footwear, home textiles, clothing, rugs and most handicrafts) go to 0% duty on the day the agreement starts. Most whole spices, tea, cashews and guar gum are already duty-free. Rice is excluded. No cut applies yet, because the agreement is not in force.</div>'

sources=[
("https://ec.europa.eu/commission/presscorner/detail/en/ip_26_2838","European Commission: EU and India sign landmark Free Trade Agreement (16 December 2026)"),
("https://www.consilium.europa.eu/en/press/press-releases/2026/12/09/eu-india-council-greenlights-signature-of-historic-free-trade-agreement/","Council of the EU: Council greenlights signature (9 December 2026)"),
("https://www.commerce.gov.in/files/2026-09/Appendix%202A-1%20(Tariff%20Schedule%20of%20EU)_0.pdf","Appendix 2-A-1: Tariff schedule of the European Union (PDF, Ministry of Commerce, India)"),
("https://www.commerce.gov.in/files/2026-09/Annex%202A%20(Schedule%20of%20Tariff%20Commitments)_0.pdf","Annex 2-A: Schedules of tariff commitments, staging categories (PDF)"),
("https://policy.trade.ec.europa.eu/eu-trade-relationships-country-and-region/countries-and-regions/india/eu-india-agreements/text-agreements_en","European Commission: EU–India agreement texts"),
("https://ec.europa.eu/taxation_customs/dds2/taric/taric_consultation.jsp","EU TARIC: check today's duty for your exact code"),
]

body=f'''<div data-view="{VIEW}" class="on">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/blog/">Blog</a> / EU–India FTA duty cuts</div><span class="eyebrow">EU buyers · Duties</span><h1>{H1}</h1><p>The EU's own tariff schedule, read line by line for the products European buyers actually import from India.</p></div></section>
  <section class="block"><div class="wrap article">
    <p class="post-meta">8 MIN READ · EU IMPORT · By Ashu Kumar Dhakre</p>
    {short}
    {toc_html}
    <p>The EU–India free trade agreement was signed in Brussels on 16 December 2026. Most coverage talks in percentages of "tariff lines" and "trade value". If you import spices, leather goods, textiles or handicrafts from India, you need something narrower: the duty on your CN code today, and what the agreement does to it. This page takes those figures from the EU tariff schedule published with the agreement (Appendix 2-A-1).</p>
    <p><em>This is a guide, not a customs ruling. The schedule was published in September 2026 as a text "without prejudice"; confirm the final text and your exact code with your customs broker before you price an order.</em></p>

    <h2 id="short-version">The short version</h2>
    <ul>
      <li><strong>Leather, footwear, textiles, clothing and rugs</strong> are the big winners. Duties of 3% to 12% go to zero on day one for the lines we checked.</li>
      <li><strong>Whole spices, black tea, cashews and guar gum</strong> already pay 0% in the EU, so the agreement changes little for them.</li>
      <li><strong>Ground and mixed spices</strong> are mixed: ground pepper (4%) and chilli (5%) go to zero at once, while spice mixtures (12.5%) fall over eight years.</li>
      <li><strong>Rice, including basmati,</strong> is excluded.</li>
    </ul>

    <h2 id="when-do-the-cuts-start">When do the cuts start?</h2>
    <p>Signing is not the start date. The duty cuts apply only from the day the agreement enters into force or is provisionally applied. The Council of the EU authorised signature and provisional application on 9 December 2026, but the European Parliament still has to give its consent, and no start date has been published. Until then, Indian goods pay the same EU duty as today.</p>

    <h2 id="how-to-read-the-staging-codes">How to read the staging codes</h2>
    <p>Each line in the EU schedule has a "base rate" (the EU's normal duty) and a staging category. Annex 2-A defines them:</p>
    <ul>
      <li><strong>A:</strong> duty-free from the date the agreement enters into force.</li>
      <li><strong>B3 / GSP-B3:</strong> cut in four equal yearly steps, duty-free from 1 January of year 4.</li>
      <li><strong>B5 / GSP-B5:</strong> six steps, duty-free from year 6.</li>
      <li><strong>B7 / GSP-B7:</strong> eight steps, duty-free from year 8. For the GSP lines, if the EU's GSP rate is lower than the FTA rate, the lower GSP rate keeps applying during the phase-down.</li>
      <li><strong>X:</strong> excluded. No cut; the normal EU duty stays.</li>
    </ul>

    <h2 id="duty-cuts-by-product">Duty cuts by product</h2>
    <p>Base rates are the EU's normal (MFN) duty as shown in the schedule. Some Indian goods may pay a lower GSP rate today; check TARIC for your exact code.</p>
    {table()}

    <h2 id="what-this-means-for-each-category">What this means for each category</h2>
    <h3>Spices and tea</h3>
    <p>The EU already lets most whole spices in at 0%, so for pepper, cardamom, cumin, coriander, turmeric and black tea the agreement adds almost nothing on price. The gain is in processed products: ground pepper, ground chilli, ground saffron and packed green tea go to zero at once. Spice mixtures and some ground spices are phased over eight years. Food-safety rules, pesticide limits and lab testing do not change under the agreement.</p>
    <h3>Leather goods and footwear</h3>
    <p>Leather handbags and wallets (3%), belts (5%), leather garments (4%) and the leather footwear lines we checked (8%) all go to zero on day one. For a shoe importer that is a real margin change. Leather is also covered by the EU Deforestation Regulation, so ask your tannery for traceability data either way.</p>
    <h3>Home textiles, rugs and clothing</h3>
    <p>Bed linen, towels and kitchen linen (mostly 12%), cushion covers (12%), carpets (3% to 8%) and the clothing headings we checked (12%) go to zero on day one. These are the largest cuts on this page. Whether you get them depends on rules of origin, see below.</p>
    <h3>Handicrafts</h3>
    <p>Wooden decor (0% to 4%), brass and copper articles (3% to 4.3%) and metal statuettes and frames (0% to 2.7%) are mostly duty-free from day one, with one brass line phased over four years.</p>
    <h3>Rice</h3>
    <p>All rice lines under heading 1006 are in category X. Basmati and non-basmati buyers keep whatever applies today under existing EU rules.</p>

    <h2 id="rules-of-origin-and-proof">Rules of origin and proof</h2>
    <p>The zero rate is only for goods that "originate" in India under the agreement's rules, and only when the exporter provides a valid proof of origin. For processed goods, origin depends on where the inputs come from. For textiles and clothing in particular, a product sewn in India from imported fabric may not qualify. Check the product-specific rule for your HS heading in the agreement text, and ask your supplier where their yarn and fabric come from before you plan on the saving.</p>

    <h2 id="what-to-do-now">What to do now</h2>
    <ol>
      <li><strong>Confirm your CN code.</strong> A wrong code can mean a wrong duty, and the staging is set line by line.</li>
      <li><strong>Don't reprice yet.</strong> Plan 2027 margins on today's duty until a start date is published.</li>
      <li><strong>Check origin early.</strong> Ask your supplier now whether they can meet the rules of origin and issue the proof the agreement requires.</li>
      <li><strong>Watch phased lines.</strong> For GSP-B7 or B3 lines, work out the rate year by year rather than assuming zero.</li>
    </ol>

    <h2 id="frequently-asked-questions">Frequently asked questions</h2>
    <div class="faq">{''.join(f'<details><summary>{html.escape(q)}</summary><div class="ans"><p>{html.escape(a)}</p></div></details>' for q,a in faq)}</div>
    <!-- TOOLS --><div style="margin:26px 0;padding:16px 18px;border-radius:14px;background:#f4f1e8;border:1px solid rgba(12,51,38,.12)"><strong style="display:block;color:#0c3326;margin-bottom:6px">Free tools and guides for EU buyers</strong><a href="/import-duty-checker/" style="display:inline-block;margin:4px 6px 4px 0;padding:7px 12px;border:1px solid #c4924a;border-radius:999px;text-decoration:none;font-size:14px;color:#0c3326;background:#fff">Import duty checker</a> <a href="/hs-code-finder-india/" style="display:inline-block;margin:4px 6px 4px 0;padding:7px 12px;border:1px solid #c4924a;border-radius:999px;text-decoration:none;font-size:14px;color:#0c3326;background:#fff">HS code finder</a> <a href="/blog/products-to-import-from-india-to-eu-2027/" style="display:inline-block;margin:4px 6px 4px 0;padding:7px 12px;border:1px solid #c4924a;border-radius:999px;text-decoration:none;font-size:14px;color:#0c3326;background:#fff">Best products for EU buyers in 2027</a> <a href="/blog/import-from-india-to-germany/" style="display:inline-block;margin:4px 6px 4px 0;padding:7px 12px;border:1px solid #c4924a;border-radius:999px;text-decoration:none;font-size:14px;color:#0c3326;background:#fff">Importing to Germany</a> <a href="/blog/import-from-india-to-netherlands/" style="display:inline-block;margin:4px 6px 4px 0;padding:7px 12px;border:1px solid #c4924a;border-radius:999px;text-decoration:none;font-size:14px;color:#0c3326;background:#fff">Importing to the Netherlands</a><a href="/buyer-toolkit/" style="display:inline-block;margin:4px 0;padding:7px 4px;font-size:14px;color:#a8742c;font-weight:600">All 16 tools →</a></div><h2 id="sources">Sources</h2><ul class="sources">{''.join(f'<li><a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for u,t in sources)}</ul><p><em>Facts checked on 17 December 2026 against the EU tariff schedule published in September 2026.</em></p>
    <div class="cta-inline"><strong>Buying from India for the EU market?</strong><p>We find and check suppliers in India, compare quotes on the same Incoterm and inspect before shipment, so you know your landed cost before you commit.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/sourcing-from-india-for-european-buyers/">Sourcing for EU buyers</a><a class="btn btn-ghost" href="https://wa.me/917042367845?text=Hello%20Teak%20%26%20Tide%2C%20I%20want%20to%20import%20from%20India%20to%20Europe." target="_blank" rel="noopener">WhatsApp us</a></div></div>
  </div></section>
</div>'''

s=tpl
# head replacements
old_title=re.search(r'<title>(.*?)</title>',s).group(1)
old_desc=re.search(r'<meta name="description" content="(.*?)">',s).group(1)
s=s.replace(f'<title>{old_title}</title>',f'<title>{html.escape(TITLE)}</title>')
s=s.replace(old_desc,html.escape(DESC))
s=s.replace(f'<meta property="og:title" content="{old_title}">',f'<meta property="og:title" content="{html.escape(TITLE)}">')
s=s.replace('https://teakandtidesourcing.com/blog/us-tariffs-on-indian-goods/',URL)
s=s.replace('window.PAGE_VIEW="blog-us-tariffs-india"',f'window.PAGE_VIEW="{VIEW}"')
# json-ld blogposting
bp=re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "BlogPosting".*?)</script>',s).group(1)
d=json.loads(bp); d['headline']=H1; d['description']=DESC; d['datePublished']='2026-12-17'; d['dateModified']='2026-12-17'; d['mainEntityOfPage']=URL
s=s.replace(bp,json.dumps(d,ensure_ascii=False))
fq=re.search(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@type":"FAQPage".*?)</script>',s).group(1)
s=s.replace(fq,json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False))
# body
i=s.find('<div data-view="blog-us-tariffs-india"'); j=s.find('<section class="cta-band"',i)
k=s.rfind('</div>',i,j)+6
s=s[:i]+body+s[k:]
assert 'us-tariffs' not in s.split('<main')[1].split('cta-band')[0], 'leftover'
import os
os.makedirs(f'{SITE}/blog/eu-india-fta-duty-cuts',exist_ok=True)
open(f'{SITE}/blog/eu-india-fta-duty-cuts/index.html','w').write(s)
print('ok',len(s))
