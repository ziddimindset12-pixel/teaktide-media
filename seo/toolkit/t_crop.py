from tools_common import *
# months 1-12: harvest window (on) and main market arrivals / best buying (pk)
C = [
 ("Spices", "Turmeric", "Erode, Nizamabad, Sangli, Waigaon", [1,2,3], [2,3,4,5], "New crop arrivals peak Feb–May; cured and polished before sale."),
 ("Spices", "Cumin seed", "Gujarat (Unjha), Rajasthan", [2,3], [3,4,5], "Arrivals at Unjha peak Mar–May."),
 ("Spices", "Coriander seed", "Rajasthan (Kota), Madhya Pradesh, Gujarat", [2,3], [3,4], ""),
 ("Spices", "Fennel seed", "Gujarat, Rajasthan", [2,3,4], [3,4,5], ""),
 ("Spices", "Fenugreek seed", "Rajasthan, Gujarat, Madhya Pradesh", [2,3], [3,4], ""),
 ("Spices", "Red chilli", "Guntur (Andhra Pradesh), Telangana, Karnataka", [12,1,2,3,4], [2,3,4], "Cold-stored chilli is available all year."),
 ("Spices", "Black pepper", "Kerala, Karnataka", [12,1,2,3], [1,2,3], ""),
 ("Spices", "Green cardamom", "Idukki (Kerala), Tamil Nadu, Karnataka", [8,9,10,11,12,1,2], [9,10,11,12], "Picked in rounds through the season; auctions run all year."),
 ("Spices", "Dry ginger", "Kerala, North-East India", [12,1,2,3], [1,2,3,4], ""),
 ("Spices", "Mustard seed", "Rajasthan, Haryana, Madhya Pradesh", [2,3], [3,4], ""),
 ("Oilseeds", "Sesame seed", "Gujarat, Rajasthan, West Bengal, Madhya Pradesh", [9,10,11], [10,11,12], "A smaller summer crop arrives in May–June."),
 ("Oilseeds", "Groundnut", "Gujarat, Rajasthan, Andhra Pradesh", [10,11], [11,12,1], ""),
 ("Grains & pulses", "Basmati rice", "Punjab, Haryana, Uttar Pradesh", [10,11], [11,12,1], "Many buyers prefer rice aged 6–12 months after harvest."),
 ("Grains & pulses", "Non-basmati rice", "West Bengal, Andhra Pradesh, Chhattisgarh, Odisha", [10,11,12], [11,12,1], "A smaller rabi crop is harvested Mar–May."),
 ("Grains & pulses", "Chickpeas", "Madhya Pradesh, Rajasthan, Maharashtra", [2,3,4], [3,4,5], ""),
 ("Grains & pulses", "Guar seed", "Rajasthan, Haryana, Gujarat", [10,11], [11,12], "Guar gum is processed and sold all year."),
 ("Herbs", "Psyllium husk (isabgol)", "Gujarat, Rajasthan", [3,4], [4,5,6], ""),
 ("Herbs", "Ashwagandha root", "Madhya Pradesh (Neemuch, Mandsaur), Rajasthan", [1,2,3], [2,3,4], ""),
 ("Herbs", "Moringa leaf", "Tamil Nadu, Andhra Pradesh, Gujarat", list(range(1,13)), [10,11,12,1,2], "Leaves are cut year-round; dry-season leaf powder is usually greener."),
 ("Nuts & dried fruit", "Cashew (raw nut)", "Kerala, Karnataka, Goa, Maharashtra, Odisha", [2,3,4,5], [3,4,5], "Kernels are processed and sold all year."),
 ("Nuts & dried fruit", "Raisins", "Sangli and Nashik (Maharashtra)", [2,3,4], [4,5,6], ""),
 ("Fresh produce", "Mango", "Maharashtra (Alphonso), Gujarat (Kesar), Uttar Pradesh, Andhra Pradesh", [4,5,6,7], [4,5,6], "Pulp is packed during the season and sold all year."),
 ("Fresh produce", "Onion", "Maharashtra (Nashik), Karnataka, Madhya Pradesh", [3,4,5,10,11,12], [4,5,6], "The spring (rabi) crop stores best for export."),
 ("Fresh produce", "Grapes", "Maharashtra (Nashik, Sangli)", [1,2,3,4], [1,2,3], ""),
 ("Beverages", "Coffee", "Karnataka, Kerala, Tamil Nadu", [11,12,1,2], [1,2,3], ""),
 ("Beverages", "Darjeeling tea", "Darjeeling (West Bengal)", [3,4,5,6,7,8,9,10], [3,4,5,6], "First flush Mar–Apr, second flush May–Jun."),
 ("Fibres", "Cotton", "Gujarat, Maharashtra, Telangana", [10,11,12,1], [11,12,1,2], "Affects yarn and fabric prices for textiles."),
 ("Fibres", "Jute", "West Bengal, Assam, Bihar", [7,8,9], [8,9,10], "Affects jute bag and sack prices."),
]
data = json.dumps([{"g": g, "n": n, "s": s, "h": h, "b": b, "x": x} for g, n, s, h, b, x in C], ensure_ascii=False)
content = """
    <p>Indian farm products are cheapest and freshest just after harvest, when new crop reaches the market. Buying at the right time can mean better prices, better colour and aroma, and more suppliers to choose from. Filter by group or search a product to see its harvest window and the best months to buy.</p>
    <div class="tool">
      <h2>India crop and harvest calendar</h2>
      <div class="frm">
        <label>Product group<select id="c-g"><option value="">All groups</option></select></label>
        <label>Search a product<input id="c-q" type="search" placeholder="e.g. cumin, pepper, rice"></label>
      </div>
      <div class="legend"><span><b style="background:#2f7a55"></b>Harvest</span><span><b style="background:#c4924a"></b>Best months to buy new crop</span></div>
      <div class="tool-out tw" id="c-out" aria-live="polite"></div>
      <p class="tool-note">Typical seasons. Weather can move a harvest by a few weeks, and most products are sold from stock all year.</p>
    </div>
    <h2>How to use the calendar</h2>
    <ul>
      <li><strong>Book early:</strong> contract new crop a few weeks before the harvest window if you need large volumes.</li>
      <li><strong>Ask for the crop year:</strong> make the crop year part of your specification, especially for spices and rice.</li>
      <li><strong>Plan testing time:</strong> new crop spices for the EU and USA usually need pesticide and microbiology tests before shipment.</li>
      <li><strong>Watch the monsoon:</strong> June to September rains can slow drying, cleaning and transport.</li>
    </ul>
    <p>See where each product is grown in the <a href="/product-finder/">product finder</a>, or plan the whole order with the <a href="/order-timeline-planner/">order timeline planner</a>.</p>"""
js = r"""
(function(){var D=""" + data + r""",M="JFMAMJJASOND";
function g(i){return document.getElementById(i)}
var gs=[];D.forEach(function(x){if(gs.indexOf(x.g)<0)gs.push(x.g)});gs.forEach(function(x){var o=document.createElement("option");o.textContent=x;g("c-g").appendChild(o)});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function run(){var G=g("c-g").value,q=g("c-q").value.trim().toLowerCase(),h="",n=0;
 D.forEach(function(x){if(G&&x.g!==G)return;if(q&&(x.n+" "+x.s).toLowerCase().indexOf(q)<0)return;n++;
  var c='<div class=cal>';for(var m=1;m<=12;m++)c+='<span>'+M[m-1]+'</span>';for(m=1;m<=12;m++){var k=x.b.indexOf(m)>-1?"pk":(x.h.indexOf(m)>-1?"on":"");c+='<i class="'+k+'" title="'+M[m-1]+'"></i>'}c+='</div>';
  h+='<div style="margin:0 0 16px"><p style="margin:0 0 4px"><strong>'+esc(x.n)+'</strong> <span class=tool-note>· '+esc(x.s)+'</span></p>'+c+(x.x?'<p class=tool-note style="margin-top:4px">'+esc(x.x)+'</p>':'')+'</div>'});
 g("c-out").innerHTML=n?h:"<p>No match. Try another name, or <a href='/contact/'>ask us</a> about your product.</p>";}
g("c-g").addEventListener("change",run);g("c-q").addEventListener("input",run);run();})();"""
qs = [("When is the best time to buy Indian spices?", "Usually just after harvest when new crop arrives: turmeric, cumin and coriander from February to May, black pepper from January to March, and cardamom from September to December."),
      ("When is basmati rice harvested?", "Basmati is harvested in October and November. New crop trades from November, and many buyers prefer rice aged 6 to 12 months."),
      ("Can I buy outside the season?", "Yes. Most products are stored and sold all year. Prices and quality simply tend to be best soon after harvest."),
      ("Does the monsoon affect orders?", "Yes. Heavy rain from June to September can slow drying, cleaning and road transport, so allow extra time.")]
print(page("india-crop-calendar", "tool-crop", "India Crop & Harvest Calendar for Buyers | Teak & Tide", "When Indian spices, rice, herbs, nuts and fresh produce are harvested, and the best months to buy new crop. Free calendar for importers.",
     "India Crop and Harvest Calendar for Importers", "Harvest windows and the best months to buy Indian spices, rice, herbs, nuts and produce.", content, js, qs, "India Crop and Harvest Calendar", "Harvest seasons and best buying months for Indian agricultural products.", "Crop calendar"))
