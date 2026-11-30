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
data = json.dumps([{"g": g, "n": n, "c": c, "k": k} for g, n, c, k in H], ensure_ascii=False)
content = """
    <p>Every product you import needs an HS code. It decides the duty you pay, the documents customs asks for and which trade agreement applies. Search below to find the six-digit HS code for common products bought from India.</p>
    <div class="tool">
      <h2>HS code finder for Indian products</h2>
      <div class="frm">
        <label>Search a product<input id="hs-q" type="search" placeholder="e.g. turmeric, leather wallet, towel" autocomplete="off"></label>
        <label>Category<select id="hs-g"><option value="">All categories</option></select></label>
      </div>
      <div class="hs-r" id="hs-out" aria-live="polite"></div>
      <p class="tool-note">The first six digits are the same in every country. Your country then adds its own digits (8 or 10 in total) that set the exact duty. Confirm the full code with your customs broker before you import.</p>
    </div>
    <h2>How HS codes work</h2>
    <ul>
      <li><strong>Chapter (2 digits):</strong> the broad group, for example 09 for coffee, tea and spices.</li>
      <li><strong>Heading (4 digits):</strong> the product type, for example 0910 for ginger, turmeric and similar spices.</li>
      <li><strong>Subheading (6 digits):</strong> the international code, for example 0910.30 for turmeric.</li>
      <li><strong>National digits:</strong> 8 to 10 digits set by your country, used for the actual duty rate.</li>
    </ul>
    <p>Got your code? Check the duty with the <a href="/import-duty-checker/">import duty checker</a> and work out the full cost with the <a href="/free-tools/">landed cost calculator</a>.</p>"""
js = r"""
(function(){var D=""" + data + r""";function g(i){return document.getElementById(i)}
var gs=[];D.forEach(function(x){if(gs.indexOf(x.g)<0)gs.push(x.g)});gs.forEach(function(x){var o=document.createElement("option");o.textContent=x;g("hs-g").appendChild(o)});
function run(){var q=g("hs-q").value.trim().toLowerCase(),G=g("hs-g").value,t=q.split(/\s+/).filter(Boolean),h="",n=0;
 D.forEach(function(x){if(G&&x.g!==G)return;var s=(x.n+" "+x.k+" "+x.g+" "+x.c).toLowerCase();if(t.some(function(w){return s.indexOf(w)<0}))return;n++;
  h+='<div class=hs-i><span><strong>'+x.n+'</strong><br><span class=tool-note>'+x.g+'</span></span><code>'+x.c+'</code></div>'});
 g("hs-out").innerHTML=n?h:"<p>No match yet. Try a simpler word, or <a href='/contact/'>send us your product</a> and we will help with the code.</p>";}
g("hs-q").addEventListener("input",run);g("hs-g").addEventListener("change",run);run();})();"""
qs = [("Is the HS code the same in every country?", "The first six digits are international and the same everywhere. Each country adds its own extra digits, so the full 8 or 10-digit code and the duty rate differ by country."),
      ("What is the HS code for turmeric?", "Turmeric is 0910.30 at six-digit level, whether whole or ground. Your country adds further digits."),
      ("Who decides the final HS code?", "As the importer, you are responsible for the code you declare. Your customs broker can confirm it, and many customs authorities issue binding rulings on request."),
      ("What happens if I use the wrong HS code?", "You may pay the wrong duty, face delays, or be charged back duty and penalties later. It is worth confirming the code before your first order.")]
print(page("hs-code-finder-india", "tool-hs", "HS Code Finder for Products from India | Teak & Tide", "Find the six-digit HS code for spices, rice, nuts, herbs, leather goods, textiles, rugs and handicrafts imported from India. Free search tool.",
     "HS Code Finder for Products from India", "Six-digit HS codes for the products most often bought from India.", content, js, qs, "HS Code Finder for Indian Products", "Search six-digit HS codes for common products imported from India.", "HS code finder"))
