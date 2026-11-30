import sys, re, json; sys.path.insert(0, "/home/claude/tk")
from common import *
P = "/product-finder/"
idx = (ROOT/"index.html").read_text()
fs = idx.index('<section class="block finder" data-finder>'); fe = idx.index('<!-- /FINDER -->')
finder = idx[fs:fe]
finder = finder.replace('id="fd-q-h"', 'id="fd-q-p"').replace('for="fd-q-h"', 'for="fd-q-p"')
finder = finder.replace('<span class="eyebrow">Product finder</span><h2>Where in India is it made?</h2>', '<span class="eyebrow">Search 190+ products</span><h2>Where in India is it made?</h2>')
n = len(json.load(open(ROOT/"assets/finder.json")))
QS = [
 ("What does the product finder show?", "For each product it shows the Indian states and clusters that produce it, the forms it is sold in, export volume where available, and the main buying countries."),
 ("Does it list supplier names?", "No. It shows production regions only. Once you send us a requirement, we shortlist and verify suppliers in the right region for you."),
 ("My product is not listed. Can you still source it?", "Yes. The finder covers our most requested products. Send us your requirement and we will check where it is made in India."),
]
body = f"""
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/buyer-toolkit/">Buyer Toolkit</a> / Product finder</div><span class="eyebrow">Buyer Toolkit · Free tool</span><h1>India Product Finder: Where Is It Made?</h1><p>Search {n} products to see where in India they are produced, the forms they come in and who buys them.</p></div></section>
  {finder}
  <section class="block"><div class="wrap article">
    <h2>Why the region matters</h2>
    <p>Most Indian products come from a few clusters. Turmeric from Erode and Nizamabad, brass from Moradabad, towels from Solapur and Karur, leather from Kanpur, Agra and Chennai. Buying from the right cluster usually means better prices, more suppliers to compare and makers who know the export standard.</p>
    <p>Use the finder to see the main regions for your product, then <a href="/contact/">send us your requirement</a>. We shortlist verified suppliers in those regions, check samples and inspect the goods before you pay the balance.</p>
    <p>Browse by category: <a href="/agricultural-products/">Agricultural products</a> · <a href="/spices/">Spices</a> · <a href="/dry-fruits/">Dry fruits</a> · <a href="/herbs/">Herbs</a> · <a href="/leather-goods/">Leather goods</a> · <a href="/handicrafts/">Handicrafts</a> · <a href="/textiles/">Textiles</a></p>
    {faq_html(QS)}
    <p style="margin-top:28px;font-size:15px"><strong>More in the Buyer Toolkit:</strong> <a href="/export-promotion-councils-india/">Export councils</a> · <a href="/free-tools/">Import calculators</a> · <a href="/glossary/">Sourcing glossary</a> · <a href="/buyer-toolkit/">All tools</a></p>
  </div></section>"""
ld = [crumbs("Product finder", P, TK), faq_ld(QS), {"@context": "https://schema.org", "@type": "WebApplication", "name": "India Product Finder", "url": BASE + P, "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing"}}]
title = "India Product Finder: Where Is It Made? | Teak & Tide"
desc = f"Free tool: search {n} products to see which Indian states and clusters make them, the forms they come in and the main buyer countries."
assert len(title) <= 60 and len(desc) <= 155, (len(title), len(desc))
js = '<script src="/assets/finder.js?v=20261201a" defer></script>'
print(make_page(P, "product-finder", title, desc, body, ld, extra_js=js))
