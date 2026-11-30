from tools_common import *
BASE_DOCS = ["Commercial invoice (with HS codes, Incoterm and currency)", "Packing list (cartons, weights and dimensions)", "Bill of lading (sea) or air waybill (air)", "Certificate of origin (preferential form if a trade agreement applies)", "Insurance certificate, if you buy on CIF or CIP"]
PROD = {
 "food": ("Spices, rice, nuts, herbs and food", ["Phytosanitary certificate for plant products, issued by India's plant quarantine authority", "Certificate of analysis or lab report (moisture, pesticide residues, aflatoxin and microbiology as your market requires)", "Exporter registration in India: FSSAI licence, plus Spices Board registration for spices or APEDA registration for rice and other APEDA products", "Fumigation certificate when required for the product or wooden packaging", "Labels in your market's language with ingredients, origin, net weight, batch and dates"]),
 "tex": ("Textiles, clothing and home textiles", ["Fibre content and care labels as required in your market", "Test reports if requested by your customer (colour fastness, shrinkage, restricted chemicals)", "Optional certificates your buyers may ask for: OEKO-TEX, GOTS for organic cotton, BSCI or SEDEX for social compliance"]),
 "lea": ("Leather goods and footwear", ["Material declaration (leather type and animal origin)", "Test report for restricted chemicals, for example chromium VI and azo dyes, if your market or customer requires it", "Country-of-origin marking on the product or packaging"]),
 "hand": ("Handicrafts, wood, metal and home decor", ["ISPM 15 heat-treated and stamped wooden pallets and crates", "Fumigation or heat-treatment certificate for wooden items where your country requires it", "Material declaration (wood species, metal type, finishes)", "Test reports for food-contact items (for example lead and cadmium in ceramics or metal tableware)"]),
}
DEST = {
 "us": ("United States", {"all": ["Customs bond and an entry filed by a licensed customs broker", "Importer Security Filing (ISF 10+2) for sea freight, filed before loading"], "food": ["FDA registration of the Indian food facility, and Prior Notice before arrival", "Foreign Supplier Verification Program (FSVP) records kept by the US importer"], "hand": ["Lacey Act declaration for many wood and plant-based products"], "tex": ["Textile labelling under FTC rules (fibre, origin, manufacturer ID)"], "lea": []}),
 "uk": ("United Kingdom", {"all": ["UK EORI number for the importer", "Proof of origin to claim zero duty under the India–UK agreement"], "food": ["Check IPAFFS pre-notification and checks for plant products and high-risk food"], "tex": [], "lea": [], "hand": ["UKCA or CE marking for any electrical items such as lamps"]}),
 "eu": ("European Union", {"all": ["EU EORI number for the importer", "Customs declaration through a customs agent; one EU tariff applies in all member states"], "food": ["Common Health Entry Document (CHED) in TRACES for products under official controls", "Some Indian spices and foods face more frequent checks at the border"], "lea": ["EU Deforestation Regulation (EUDR) due diligence for cattle leather, from 30 December 2026 for large operators (30 June 2027 for small)"], "hand": ["EUDR due diligence for wood products, from 30 December 2026 for large operators (30 June 2027 for small)", "CE marking for any electrical items"], "tex": ["Textile fibre labelling (EU textile regulation)"]}),
 "ca": ("Canada", {"all": ["Business Number with an import-export account", "Customs entry through a broker"], "food": ["Safe Food for Canadians (SFCR) licence for the food importer, and CFIA import requirements"], "tex": ["Textile labelling (fibre content and dealer identity)"], "lea": [], "hand": []}),
 "au": ("Australia", {"all": ["Import declaration through a licensed customs broker", "Certificate of origin to claim zero duty under ECTA"], "food": ["Import conditions in BICON (biosecurity); some products need an import permit and inspection"], "hand": ["BICON conditions for wood, bamboo, cane and other plant materials"], "tex": [], "lea": []}),
 "nz": ("New Zealand", {"all": ["Customs client code and entry through a broker", "Proof of origin to claim zero duty under the India–NZ FTA"], "food": ["MPI import health standard for your product; biosecurity checks on arrival"], "hand": ["MPI biosecurity rules for wood and plant materials"], "tex": [], "lea": []}),
 "ae": ("United Arab Emirates", {"all": ["Importer code with UAE customs", "Certificate of origin to claim zero duty under CEPA"], "food": ["Food product registration with the local municipality before import, and Arabic labelling"], "tex": [], "lea": [], "hand": []}),
 "sa": ("Saudi Arabia", {"all": ["Commercial registration and importer details", "SABER product and shipment certificates for regulated non-food products"], "food": ["SFDA product registration and Arabic labelling"], "tex": [], "lea": [], "hand": []}),
 "sg": ("Singapore", {"all": ["Customs permit through TradeNet (usually filed by your forwarder)"], "food": ["SFA food import licence and permit for each shipment"], "tex": [], "lea": [], "hand": []}),
}
data = json.dumps({"base": BASE_DOCS, "p": PROD, "d": DEST}, ensure_ascii=False)
po = "".join(f'<option value="{k}">{esc(v[0])}</option>' for k, v in PROD.items())
do = "".join(f'<option value="{k}">{esc(v[0])}</option>' for k, v in DEST.items())
content = f"""
    <p>Missing paperwork is the most common reason goods from India sit at the port. Choose your product type and destination to get a checklist of the documents to ask your supplier for, and the registrations you need on your side.</p>
    <div class="tool">
      <h2>Import documents checklist</h2>
      <div class="frm">
        <label>Product type<select id="x-p">{po}</select></label>
        <label>Importing into<select id="x-d">{do}</select></label>
      </div>
      <div class="tool-out" id="x-out" aria-live="polite"></div>
      <p class="tool-note">A starting checklist, updated December 2026. Rules depend on the exact product and change over time; confirm with your customs broker or the authority in your country.</p>
    </div>
    <h2>Get the documents right first time</h2>
    <ul>
      <li>Send the checklist to your supplier with the purchase order, not after production.</li>
      <li>Ask for drafts of the invoice, packing list and certificate of origin before the goods ship, and check names, addresses and HS codes match.</li>
      <li>Make sure the company name on every document matches the supplier you paid.</li>
    </ul>
    <p>Not sure of your HS code? Use the <a href="/hs-code-finder-india/">HS code finder</a>. Checking the supplier too? See the <a href="/export-promotion-councils-india/">export promotion council list</a>.</p>"""
js = r"""
(function(){var D=""" + data + r""";function g(i){return document.getElementById(i)}
function li(a){return a.map(function(x){return"<li>"+x+"</li>"}).join("")}
function run(){var p=g("x-p").value,d=D.d[g("x-d").value],pp=D.p[p];
 var dd=(d[1].all||[]).concat(d[1][p]||[]);
 g("x-out").innerHTML="<h3>From your Indian supplier</h3><ul class=doc-l>"+li(D.base.concat(pp[1]))+"</ul><h3>On your side in "+d[0]+"</h3><ul class=doc-l>"+li(dd)+"</ul>";}
g("x-p").addEventListener("change",run);g("x-d").addEventListener("change",run);run();})();"""
qs = [("What documents does an Indian exporter provide?", "At minimum a commercial invoice, packing list, bill of lading or air waybill and certificate of origin. Food and plant products usually also need a phytosanitary certificate and lab reports."),
      ("Do I need a certificate of origin?", "Yes, and if your country has a trade agreement with India you need the preferential version to claim lower or zero duty."),
      ("Who files the customs entry in my country?", "Usually your customs broker or freight forwarder, using the documents from the supplier and your importer registration."),
      ("Does the EUDR apply to products from India?", "It covers products such as cattle leather, wood, coffee and rubber. Large operators must comply from 30 December 2026 and small operators from 30 June 2027.")]
print(page("import-documents-checklist", "tool-docs", "Import Documents Checklist: Goods from India | Teak & Tide", "Which documents to ask your Indian supplier for, and what you need in the USA, UK, EU, Canada, Australia, UAE and more. Free checklist tool.",
     "Import Documents Checklist for Goods from India", "The paperwork to ask your supplier for, and the registrations you need at home.", content, js, qs, "Import Documents Checklist", "Documents needed to import goods from India by product type and destination.", "Documents checklist"))
