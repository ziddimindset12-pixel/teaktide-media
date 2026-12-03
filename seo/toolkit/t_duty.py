from tools_common import *
# per country: name, agreement status, tax, notes per category, official tool, guide link
C = {
 "us": {"n":"United States","fta":"No trade agreement in force. A framework for a first-stage deal was agreed in February 2026 and talks continue.","st":"amber",
        "extra":"Since 24 July 2026 most Indian goods pay an extra 10% under Section 301 on top of the normal (MFN) duty. Steel, aluminium, copper and some auto parts face separate Section 232 tariffs. The $800 de minimis exemption is suspended. On 25 November 2026 the US Trade Representative proposed a higher Section 301 tariff on India of up to 25% (17% if a US–India trade deal is concluded). This is only a proposal: comments are open until 5 January 2027 and hearings start on 25 January 2027, so the 10% still applies until a final notice is published.",
        "tax":"No VAT at import. Small fees apply: merchandise processing fee (MPF) and harbor maintenance fee (HMF) for sea freight.",
        "cat":{"food":"Many raw spices and nuts have low or zero normal duty, plus the extra 10%.","tex":"Clothing and home textiles often 10% to 30% normal duty, plus the extra 10%.","lea":"Leather bags and footwear often carry normal duty of around 8% to 10%, some lines higher, plus the extra 10%.","hand":"Many handicrafts have low or zero normal duty, plus the extra 10%."},
        "tool":("US HTS search (USITC)","https://hts.usitc.gov/"),"guide":"/blog/us-tariffs-on-indian-goods/"},
 "uk": {"n":"United Kingdom","fta":"India–UK trade agreement (CETA) in force since 15 July 2026.","st":"green",
        "extra":"Most Indian goods can enter at zero duty, but only if they meet the agreement's rules of origin and you claim the preference with proof of origin.",
        "tax":"Import VAT 20% (some food lower or zero). VAT-registered businesses can use postponed VAT accounting.",
        "cat":{"food":"Most spices, nuts and processed food go to zero under the deal; some sensitive lines keep duty.","tex":"Textiles and clothing (previously up to 12%) mostly zero with origin proof.","lea":"Leather goods and footwear (previously up to 16%) mostly zero with origin proof.","hand":"Most handicrafts zero with origin proof."},
        "tool":("UK Trade Tariff","https://www.trade-tariff.service.gov.uk/"),"guide":"/blog/import-from-india-to-uk-zero-duty/"},
 "eu": {"n":"European Union (Germany, France, Netherlands, Italy, Spain and others)","fta":"EU–India agreement concluded in January 2026, signing set for 16 December 2026 in Brussels. It still needs approval after signing and is not yet in force, so normal EU duty applies.","st":"amber",
        "extra":"One EU tariff (TARIC) applies in every member state. Once the agreement is in force, many Indian textiles, leather and footwear lines are expected to become duty-free.",
        "tax":"Import VAT by country: Germany 19% (7% most food), France 20% (5.5% most food), Netherlands 21% (9% food), Italy 22%, Spain 21% (10% most food).",
        "cat":{"food":"Many spices and raw materials low or zero; processed food varies.","tex":"Clothing often around 12%; home textiles similar.","lea":"Leather goods and footwear vary by type; footwear can be higher.","hand":"Many handicrafts low or zero."},
        "tool":("EU Access2Markets","https://trade.ec.europa.eu/access-to-markets/en/home"),"guide":"/blog/import-from-india-to-germany/"},
 "ca": {"n":"Canada","fta":"No trade agreement with India. Indian goods pay the normal (MFN) rate.","st":"amber","extra":"",
        "tax":"5% GST, or HST in provinces that use it. Registered businesses can usually claim it back.",
        "cat":{"food":"Many raw spices and ingredients are duty-free or low.","tex":"Clothing and some textiles often carry duty of up to 18%.","lea":"Footwear and some leather goods carry similar rates to clothing.","hand":"Many handicrafts low or zero."},
        "tool":("CBSA Customs Tariff","https://www.cbsa-asfc.gc.ca/trade-commerce/tariff-tarif/menu-eng.html"),"guide":"/blog/import-from-india-to-canada/"},
 "au": {"n":"Australia","fta":"India–Australia ECTA in force since 29 December 2022.","st":"green","extra":"Most Indian goods enter duty-free under ECTA when the shipment has a valid certificate of origin.",
        "tax":"10% GST on the customs value plus duty and freight.",
        "cat":{"food":"Mostly zero duty with origin proof; biosecurity rules are strict.","tex":"Mostly zero duty with origin proof.","lea":"Mostly zero duty with origin proof.","hand":"Mostly zero duty; wood and plant materials need biosecurity checks."},
        "tool":("Australian Border Force tariff","https://www.abf.gov.au/importing-exporting-and-manufacturing/tariff-classification"),"guide":"/sourcing-from-india-for-australian-buyers/"},
 "nz": {"n":"New Zealand","fta":"India–New Zealand FTA in force since 20 October 2026.","st":"green","extra":"The agreement gives duty-free access for all Indian goods, subject to its rules of origin.",
        "tax":"15% GST, plus small customs and biosecurity fees.",
        "cat":{"food":"Zero duty under the FTA; biosecurity (MPI) rules still apply.","tex":"Zero duty under the FTA.","lea":"Zero duty under the FTA.","hand":"Zero duty; wood and plant materials need biosecurity checks."},
        "tool":("NZ Customs working tariff","https://www.customs.govt.nz/business/tariffs/working-tariff-document/"),"guide":"/blog/import-from-india-to-new-zealand/"},
 "ae": {"n":"United Arab Emirates","fta":"India–UAE CEPA in force since 1 May 2022.","st":"green","extra":"Normal duty is 5% under the GCC tariff; most Indian goods can enter at zero under CEPA with a certificate of origin.",
        "tax":"5% VAT.","cat":{"food":"Most food zero under CEPA; many basic foods are duty-free anyway.","tex":"Mostly zero under CEPA (5% without it).","lea":"Mostly zero under CEPA (5% without it).","hand":"Mostly zero under CEPA (5% without it)."},
        "tool":None,"guide":"/sourcing-from-india-for-uae-buyers/"},
 "sa": {"n":"Saudi Arabia","fta":"No agreement in force. India–GCC talks continue.","st":"amber","extra":"Saudi Arabia applies the GCC tariff but has raised many rates above the 5% base. Products also need SABER (non-food) or SFDA (food) approval.",
        "tax":"15% VAT on the customs value plus duty.","cat":{"food":"Many basic foods low or zero; SFDA registration needed.","tex":"Often above the 5% base rate; SABER certificate needed.","lea":"Often above the 5% base rate; SABER certificate needed.","hand":"5% or more; check the exact code."},
        "tool":None,"guide":"/blog/import-from-india-to-saudi-arabia/"},
 "qa": {"n":"Qatar","fta":"No agreement in force.","st":"amber","extra":"Qatar applies the GCC tariff: 5% on the CIF value of most goods.",
        "tax":"No VAT at present.","cat":{"food":"Many basic foods, including spices, grains and tea, are duty-free.","tex":"5% on CIF value.","lea":"5% on CIF value.","hand":"5% on CIF value."},
        "tool":None,"guide":"/blog/import-from-india-to-qatar/"},
 "sg": {"n":"Singapore","fta":"India–Singapore CECA in force since 2005.","st":"green","extra":"Singapore charges almost no customs duty; the main exceptions are alcohol, tobacco, motor vehicles and fuel.",
        "tax":"9% GST on the CIF value plus any duty.","cat":{"food":"Duty-free; food import licence and SFA rules apply.","tex":"Duty-free.","lea":"Duty-free.","hand":"Duty-free."},
        "tool":None,"guide":"/blog/import-from-india-to-singapore/"},
 "my": {"n":"Malaysia","fta":"Two agreements: ASEAN–India FTA (AIFTA) and Malaysia–India CECA (MICECA, in force since 2011).","st":"green","extra":"Compare both agreements for your product code; one can give a lower rate than the other. You need the matching certificate of origin.",
        "tax":"No VAT or GST. Sales tax of 5% or 10% applies to many imported goods; essential foods are generally exempt.","cat":{"food":"Many raw materials duty-free; essential foods exempt from sales tax.","tex":"Varies; lower rates possible under AIFTA or MICECA.","lea":"Varies; leather goods pay 10% sales tax.","hand":"Varies by product code."},
        "tool":None,"guide":"/blog/import-from-india-to-malaysia/"},
 "za": {"n":"South Africa","fta":"No agreement in force. SACU–India talks have run for years.","st":"amber","extra":"Indian goods pay the normal rate in the South African tariff book.",
        "tax":"15% VAT, charged on the customs value plus a 10% uplift plus duty.","cat":{"food":"Many raw materials duty-free.","tex":"Clothing and some textiles carry high rates.","lea":"Varies; footwear can be high.","hand":"Varies by product code."},
        "tool":None,"guide":"/blog/import-from-india-to-south-africa/"},
}
CAT = [("food","Spices, rice, nuts, herbs and food"),("tex","Textiles, clothing and home textiles"),("lea","Leather goods and footwear"),("hand","Handicrafts, home decor and rugs")]
data = json.dumps({"c": C, "cat": CAT}, ensure_ascii=False)
opts = "".join(f'<option value="{k}">{esc(v["n"])}</option>' for k, v in C.items())
copts = "".join(f'<option value="{k}">{esc(v)}</option>' for k, v in CAT)
content = f"""
    <p>Pick your country and product type to see whether a trade agreement with India applies, what extra tariffs or taxes to expect, and where to look up the exact rate. Use it to price a product before you ask for quotes.</p>
    <div class="tool">
      <h2>Import duty checker: India to your country</h2>
      <div class="frm">
        <label>Importing into<select id="d-c">{opts}</select></label>
        <label>Product type<select id="d-p">{copts}</select></label>
      </div>
      <div class="tool-out" id="d-out" aria-live="polite"></div>
      <p class="tool-note">General guide, updated 3 December 2026. Duty depends on the exact HS code, the origin rules and the date of import. Confirm the rate with your customs broker before you price a product.</p>
    </div>
    <h2>Three things that change your duty</h2>
    <ul>
      <li><strong>The HS code.</strong> Duty is set line by line. Find yours with the <a href="/hs-code-finder-india/">HS code finder</a>.</li>
      <li><strong>Proof of origin.</strong> Zero or low duty under a trade agreement only applies if the goods qualify and the shipment carries the right certificate or statement of origin.</li>
      <li><strong>The customs value.</strong> Most countries charge duty on the CIF value (goods, freight and insurance); the USA, Canada and Australia use the FOB value.</li>
    </ul>
    <p>Then work out the full cost per unit with the <a href="/free-tools/">landed cost calculator</a>.</p>"""
js = r"""
(function(){var D=""" + data + r""";function g(i){return document.getElementById(i)}
var P={green:'<span class=pill>Trade agreement in force</span>',amber:'<span class="pill amber">Normal duty applies</span>'};
function run(){var c=D.c[g("d-c").value],p=g("d-p").value,h="<h3>"+c.n+"</h3><p>"+P[c.st]+"</p>";
 h+="<div class=tw><table class=tool-table><tr><td><strong>Trade agreement</strong></td><td>"+c.fta+"</td></tr>";
 if(c.extra)h+="<tr><td><strong>Good to know</strong></td><td>"+c.extra+"</td></tr>";
 h+="<tr><td><strong>Your product type</strong></td><td>"+c.cat[p]+"</td></tr><tr><td><strong>Import tax</strong></td><td>"+c.tax+"</td></tr>";
 h+="<tr><td><strong>Exact rate</strong></td><td>"+(c.tool?'<a href="'+c.tool[1]+'" target="_blank" rel="noopener">'+c.tool[0]+' ↗</a>':'Ask your customs broker for the rate on your full HS code.')+"</td></tr></table></div>";
 h+='<p style="margin-top:10px"><a href="'+c.guide+'">Read our full import guide for '+c.n.split(" (")[0]+' →</a></p>';
 g("d-out").innerHTML=h;}
g("d-c").addEventListener("change",run);g("d-p").addEventListener("change",run);run();})();"""
qs = [("Which countries have a trade agreement with India?", "Among major buyer markets, the UK (since July 2026), the UAE, Australia, New Zealand (since October 2026), Singapore, Malaysia (through ASEAN and a bilateral deal) and Japan have agreements in force. The EU deal is concluded but not yet in force."),
      ("What tariff does the USA charge on Indian goods?", "Most Indian goods pay the normal US duty plus an extra 10% under Section 301, in place since 24 July 2026. Some metals and auto parts face separate Section 232 tariffs. A rise to up to 25% was proposed in November 2026 but is not in force yet."),
      ("Is duty zero automatically under a trade agreement?", "No. The goods must meet the agreement's rules of origin and you must claim the preference with the right proof of origin. Without it, the normal rate applies."),
      ("Do I also pay VAT or GST?", "In most countries, yes. Import VAT or GST is charged on top of duty and VAT-registered businesses can usually reclaim it. The USA has no VAT and Qatar has none at present.")]
print(page("import-duty-checker", "tool-duty", "Import Duty Checker: India to Your Country | Teak & Tide", "Check trade agreements, tariffs and import VAT for goods from India to the USA, UK, EU, Canada, Australia, UAE and more. Free guide tool.",
     "Import Duty Checker: India to Your Country", "Trade agreements, extra tariffs and import taxes for goods from India, by country and product type.", content, js, qs, "Import Duty Checker for Goods from India", "Trade agreement status, tariffs and import VAT for goods from India by destination country.", "Import duty checker", modified="2026-12-03"))
