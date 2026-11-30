from tools_common import *
H = [
 ("Spices","Black pepper, whole","0904.11","pepper kali mirch"),("Spices","Black pepper, crushed or ground","0904.12","pepper powder"),
 ("Spices","Dried chillies, whole","0904.21","red chilli mirch capsicum"),("Spices","Chilli, crushed or ground","0904.22","chilli powder paprika flakes"),
 ("Spices","Green cardamom, whole","0908.31","elaichi"),("Spices","Cardamom, crushed or ground","0908.32","elaichi powder"),
 ("Spices","Cumin seed, whole","0909.31","jeera"),("Spices","Cumin, crushed or ground","0909.32","jeera powder"),
 ("Spices","Coriander seed, whole","0909.21","dhania"),("Spices","Coriander, crushed or ground","0909.22","dhania powder"),
 ("Spices","Fennel seed, whole","0909.61","saunf anise"),("Spices","Fennel, crushed or ground","0909.62","saunf powder"),
 ("Spices","Turmeric (whole or powder)","0910.30","haldi curcuma"),("Spices","Ginger, dried, whole","0910.11","sonth"),
 ("Spices","Ginger, crushed or ground","0910.12","ginger powder"),("Spices","Fenugreek seed","0910.99","methi"),
 ("Spices","Spice mixes and curry powder","0910.91","masala garam masala blend"),("Spices","Cloves","0907.10","laung"),
 ("Spices","Nutmeg, whole","0908.11","jaiphal"),("Spices","Saffron","0910.20","kesar"),
 ("Spices","Mustard seed","1207.50","rai sarson"),("Spices","Sesame seed","1207.40","til"),
 ("Rice & pulses","Basmati rice, milled (white)","1006.30","rice basmati sella"),("Rice & pulses","Brown rice","1006.20","husked rice"),
 ("Rice & pulses","Broken rice","1006.40","rice brokens"),("Rice & pulses","Chickpeas, dried","0713.20","chana kabuli"),
 ("Rice & pulses","Lentils, dried","0713.40","masoor dal"),("Rice & pulses","Pigeon peas, dried","0713.60","toor arhar"),
 ("Nuts & dried fruit","Cashew kernels","0801.32","cashew nuts w240 w320 kaju"),("Nuts & dried fruit","Cashew in shell","0801.31","raw cashew"),
 ("Nuts & dried fruit","Almonds, shelled","0802.12","badam"),("Nuts & dried fruit","Walnuts, shelled","0802.32","akhrot"),
 ("Nuts & dried fruit","Raisins","0806.20","kishmish sultanas"),("Nuts & dried fruit","Groundnuts, shelled","1202.42","peanuts"),
 ("Herbs","Psyllium husk","1211.90","isabgol"),("Herbs","Ashwagandha root or powder","1211.90","withania herbal"),
 ("Herbs","Moringa leaf powder","1211.90 or 0712.90","drumstick moringa"),("Herbs","Guar gum","1302.32","guar"),
 ("Herbs","Henna powder","1404.90","mehndi"),("Beverages","Black tea, bulk","0902.40","chai assam darjeeling"),
 ("Beverages","Coffee beans, not roasted","0901.11","green coffee"),
 ("Leather goods","Handbags with leather outer surface","4202.21","purse tote bag"),("Leather goods","Wallets and card holders, leather","4202.31","wallet purse"),
 ("Leather goods","Belts, leather","4203.30","belt"),("Leather goods","Leather garments (jackets)","4203.10","jacket"),
 ("Leather goods","Gloves, leather (non-sport)","4203.29","gloves"),("Leather goods","Suitcases and trunks, leather","4202.11","luggage travel"),
 ("Leather goods","Saddlery and harness","4201.00","horse equestrian"),("Leather goods","Footwear with leather uppers","6403","shoes boots sandals"),
 ("Textiles","Terry towels, cotton","6302.60","bath towel"),("Textiles","Bed linen, cotton, printed","6302.21","bedsheet duvet cover"),
 ("Textiles","Bed linen, cotton, not printed","6302.31","bedsheet plain"),("Textiles","Table linen, cotton","6302.51","tablecloth napkin"),
 ("Textiles","Cushion covers, cotton (not knitted)","6304.92","cushion pillow cover"),("Textiles","Curtains, cotton (not knitted)","6303.91","drapes"),
 ("Textiles","T-shirts, cotton, knitted","6109.10","tee"),("Textiles","Men's shirts, cotton, woven","6205.20","shirt"),
 ("Textiles","Women's dresses, cotton, woven","6204.42","dress kurta"),("Textiles","Women's blouses, cotton, woven","6206.30","top blouse"),
 ("Textiles","Shawls and scarves, silk","6214.10","stole"),("Textiles","Shawls and scarves, wool","6214.20","pashmina stole"),
 ("Textiles","Jute sacks and bags for packing","6305.10","gunny hessian"),("Textiles","Jute or cotton shopping bags with handles","4202.22","tote jute bag"),
 ("Rugs","Hand-knotted wool carpets","5701.10","rug carpet"),("Rugs","Hand-woven flat rugs (kilim, dhurrie)","5702.10","dhurrie kilim durrie"),
 ("Handicrafts","Brass and base-metal ornaments","8306.29","brass decor statue"),("Handicrafts","Wooden statuettes and ornaments","4420.11 / 4420.19","wood carving"),
 ("Handicrafts","Wooden boxes and caskets","4420.90","jewellery box"),("Handicrafts","Wooden kitchen and tableware","4419.90","bowl serving board"),
 ("Handicrafts","Worked marble articles","6802.91","marble stone"),("Handicrafts","Ceramic tableware (not porcelain)","6912.00","pottery"),
 ("Handicrafts","Incense sticks (agarbatti)","3307.41","agarbatti dhoop"),("Handicrafts","Candles","3406.00","candle"),
 ("Handicrafts","Handmade paper","4802.10","paper"),("Handicrafts","Imitation jewellery, base metal","7117.19","fashion jewellery"),
 ("Handicrafts","Silver jewellery","7113.11","silver"),
]
import json as _j
_D=_j.load(open("/home/claude/site3/assets/hs-codes.json"))
from collections import Counter as _C
_cnt=_C(x[2] for x in _D["o"])
TOTAL=len(_D["o"])+len(_D["c"])
_rows="".join(f"<tr><td>{esc(n)}</td><td class=r>{_cnt[i]}</td></tr>" for i,n in enumerate(_D["g"]))
gopts="".join(f'<option value="{i}">{esc(n)}</option>' for i,n in enumerate(_D["g"]))
content = f"""
    <p>Every product you import needs an HS code. It decides the duty you pay, the documents customs asks for and which trade agreement applies. Search {TOTAL:,} entries below: common Indian export products by their everyday and Hindi names, plus every six-digit HS 2022 subheading for food, spices, herbs, leather, textiles, clothing, rugs, handicrafts and home goods.</p>
    <div class="tool">
      <h2>HS code finder for Indian products</h2>
      <div class="frm">
        <label>Search a product or code<input id="hs-q" type="search" placeholder="e.g. turmeric, leather wallet, towel, 6302" autocomplete="off"></label>
        <label>Browse a chapter<select id="hs-g"><option value="">All chapters</option><option value="c">Common products only</option>{gopts}</select></label>
      </div>
      <p class="tool-note" id="hs-n" aria-live="polite">Loading {TOTAL:,} codes…</p>
      <div class="hs-r" id="hs-out"></div>
      <button class="btn btn-ghost" id="hs-more" type="button" hidden style="margin-top:12px">Show more</button>
      <p class="tool-note">Codes are six-digit HS 2022 subheadings, which are the same in every country. Your country adds its own digits (8 or 10 in total) that set the exact duty. Confirm the full code with your customs broker before you import.</p>
    </div>
    <h2>How HS codes work</h2>
    <ul>
      <li><strong>Chapter (2 digits):</strong> the broad group, for example 09 for coffee, tea and spices.</li>
      <li><strong>Heading (4 digits):</strong> the product type, for example 0910 for ginger, turmeric and similar spices.</li>
      <li><strong>Subheading (6 digits):</strong> the international code, for example 0910.30 for turmeric.</li>
      <li><strong>National digits:</strong> 8 to 10 digits set by your country, used for the actual duty rate.</li>
    </ul>
    <h2>Chapters covered</h2>
    <div class="tw"><table class="tool-table"><tr><th>Chapter</th><th class="r">Codes</th></tr>{_rows}<tr class="tool-total"><td>Common products by everyday name</td><td class="r">{len(_D["c"])}</td></tr></table></div>
    <p>Got your code? Check the duty with the <a href="/import-duty-checker/">import duty checker</a> and work out the full cost with the <a href="/free-tools/">landed cost calculator</a>.</p>"""
js = r"""
(function(){var D=null,G=[],L=[],shown=0;function g(i){return document.getElementById(i)}
function norm(s){return String(s).toLowerCase().replace(/[^a-z0-9]+/g," ").trim()}
fetch("/assets/hs-codes.json?v=20261201").then(function(r){return r.json()}).then(function(d){G=d.g;
 D=d.c.map(function(x){return{n:x.n,c:x.c,g:x.g,cm:1,s:norm(x.n+" "+x.k+" "+x.g)+" "+x.c.replace(/\D/g,"")}}).concat(d.o.map(function(x){return{n:x[1],c:x[0],g:G[x[2]],gi:x[2],s:norm(x[1]+" "+G[x[2]])+" "+x[0].replace(/\D/g,"")}}));run();
}).catch(function(){g("hs-n").textContent="Could not load the codes. Please refresh the page."});
function card(x){return '<div class=hs-i><span><strong>'+x.n+'</strong><br><span class=tool-note>'+(x.cm?"Common product · ":"")+x.g+'</span></span><code>'+x.c+'</code></div>'}
function show(n){var h="";for(var i=shown;i<Math.min(L.length,shown+n);i++)h+=card(L[i]);g("hs-out").insertAdjacentHTML("beforeend",h);shown=Math.min(L.length,shown+n);g("hs-more").hidden=shown>=L.length}
function run(){if(!D)return;var q=norm(g("hs-q").value),G2=g("hs-g").value,t=q.split(" ").filter(Boolean);
 L=D.filter(function(x){if(G2==="c"&&!x.cm)return false;if(G2&&G2!=="c"&&String(x.gi)!==G2)return false;return t.every(function(w){return x.s.indexOf(w)>-1||x.s.indexOf(w.replace(/s$/,""))>-1})});
 if(!q&&!G2)L=D.filter(function(x){return x.cm});
 g("hs-out").innerHTML="";shown=0;
 g("hs-n").textContent=L.length?(q||G2?L.length.toLocaleString()+" matching codes":"Common products · type to search all "+D.length.toLocaleString()+" codes"):"";
 if(!L.length)g("hs-out").innerHTML="<p>No match yet. Try a simpler word or the first 4 digits of a code, or <a href='/contact/'>send us your product</a>.</p>";else show(40);}
g("hs-q").addEventListener("input",run);g("hs-g").addEventListener("change",run);g("hs-more").addEventListener("click",function(){show(40)});})();"""
qs = [("Is the HS code the same in every country?", "The first six digits are international and the same everywhere. Each country adds its own extra digits, so the full 8 or 10-digit code and the duty rate differ by country."),
      ("What is the HS code for turmeric?", "Turmeric is 0910.30 at six-digit level, whether whole or ground. Your country adds further digits."),
      ("Who decides the final HS code?", "As the importer, you are responsible for the code you declare. Your customs broker can confirm it, and many customs authorities issue binding rulings on request."),
      ("What happens if I use the wrong HS code?", "You may pay the wrong duty, face delays, or be charged back duty and penalties later. It is worth confirming the code before your first order.")]
print(page("hs-code-finder-india", "tool-hs", "HS Code Finder for Products from India | Teak & Tide", f"Search {TOTAL:,} HS codes for spices, rice, nuts, herbs, leather goods, textiles, clothing, rugs and handicrafts from India. Free tool.",
     "HS Code Finder for Products from India", f"Search {TOTAL:,} six-digit HS codes for products bought from India.", content, js, qs, "HS Code Finder for Indian Products", f"Search {TOTAL:,} six-digit HS 2022 codes for products imported from India.", "HS code finder"))
