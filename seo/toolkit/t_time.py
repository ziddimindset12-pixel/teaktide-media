from tools_common import *
P = {"spice":("Spices, herbs and rice",[14,28]),"nuts":("Nuts and dried fruit",[10,21]),"apparel":("Clothing",[42,70]),"home":("Home textiles (towels, bed linen)",[35,56]),"leather":("Leather goods and footwear",[42,70]),"hand":("Handicrafts and home decor",[42,84]),"rugs":("Rugs and carpets",[56,112])}
T = {"us_e":("USA, East Coast",[30,45]),"us_w":("USA, West Coast",[28,40]),"uk":("United Kingdom",[25,40]),"eun":("Northern Europe (Rotterdam, Hamburg, Antwerp)",[25,40]),"eus":("Mediterranean (Italy, Spain)",[20,32]),"ca":("Canada",[35,50]),"au":("Australia",[18,30]),"nz":("New Zealand",[25,38]),"ae":("UAE",[4,8]),"sa":("Saudi Arabia",[7,15]),"sg":("Singapore or Malaysia",[8,14]),"za":("South Africa",[15,25])}
data = json.dumps({"p": P, "t": T}, ensure_ascii=False)
po = "".join(f'<option value="{k}">{esc(v[0])}</option>' for k, v in P.items())
to = "".join(f'<option value="{k}">{esc(v[0])}</option>' for k, v in T.items())
content = f"""
    <p>Most first orders from India take longer than buyers expect, usually because sampling and approvals are rushed or forgotten. Enter your start date, product and destination to see a realistic schedule from first sample to goods arriving at your port.</p>
    <div class="tool">
      <h2>Order timeline planner</h2>
      <div class="frm">
        <label>Start date (requirement sent)<input id="t-d" type="date"></label>
        <label>Product type<select id="t-p">{po}</select></label>
        <label>Destination<select id="t-t">{to}</select></label>
        <label>Shipping mode<select id="t-m"><option value="sea">Sea freight</option><option value="air">Air freight</option></select></label>
        <label>Samples needed?<select id="t-s"><option value="y">Yes, new product</option><option value="n">No, repeat order</option></select></label>
      </div>
      <div class="tool-out" id="t-out" aria-live="polite"></div>
      <p class="tool-note">Estimates for planning only. Production times depend on the supplier, quantity and season, and sea transit changes with routes and congestion. Check the <a href="/india-holiday-calendar/">India holiday calendar</a> for festival slowdowns.</p>
    </div>
    <h2>Where orders usually lose time</h2>
    <ul>
      <li><strong>Unclear specifications</strong> lead to several rounds of samples. Put sizes, materials, colours, packing and labels in writing.</li>
      <li><strong>Late approvals</strong> on samples or artwork hold up production. Reply within a day or two.</li>
      <li><strong>Festival weeks</strong> such as Holi and Diwali slow factories for one to three weeks.</li>
      <li><strong>Lab tests</strong> for food going to the EU or USA can add a week. Book them early.</li>
    </ul>"""
js = r"""
(function(){var D=""" + data + r""";function g(i){return document.getElementById(i)}
var t0=new Date();t0.setDate(t0.getDate()+1);g("t-d").value=t0.toISOString().slice(0,10);
function add(d,n){var x=new Date(d);x.setDate(x.getDate()+n);return x}
function f(d){return d.toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric"})}
function run(){var v=g("t-d").value;if(!v)return;var s=new Date(v+"T00:00:00"),p=D.p[g("t-p").value],t=D.t[g("t-t").value],air=g("t-m").value==="air",sm=g("t-s").value==="y";
 var st=[["Supplier shortlist and quotes",[5,10]]];
 if(sm)st.push(["Samples made and couriered to you",[10,21]],["Your sample approval and any changes",[3,10]]);
 st.push(["Deposit paid, materials booked",[2,5]],["Production",p[1]],["Pre-shipment inspection and balance payment",[3,6]],["Export customs, booking and loading",air?[2,4]:[5,10]],[air?"Air freight":"Sea transit",air?[2,6]:t[1]],["Import customs clearance",[2,6]]);
 var lo=s,hi=s,h="<ol class=tl>";
 st.forEach(function(x){lo=add(lo,x[1][0]);hi=add(hi,x[1][1]);h+="<li><b>"+x[0]+"</b><br><span class=tool-note>"+x[1][0]+"–"+x[1][1]+" days · done between "+f(lo)+" and "+f(hi)+"</span></li>"});
 h+="</ol>";var dl=Math.round((lo-s)/864e5),dh=Math.round((hi-s)/864e5);
 g("t-out").innerHTML="<p>Goods at your port: <strong>"+f(lo)+" to "+f(hi)+"</strong> (about "+Math.round(dl/7)+" to "+Math.round(dh/7)+" weeks)</p>"+h;}
["t-d","t-p","t-t","t-m","t-s"].forEach(function(i){g(i).addEventListener("change",run);g(i).addEventListener("input",run)});run();})();"""
qs = [("How long does it take to import from India?", "A typical first order by sea takes about 10 to 18 weeks from sending your requirement to goods arriving, depending on the product and destination. Repeat orders without sampling are quicker."),
      ("How long is sea freight from India to the USA?", "Roughly 4 to 7 weeks port to port, depending on the coast, the route and transshipment."),
      ("How long does production take in India?", "Spices and food products often take 2 to 4 weeks to clean, process and pack. Clothing, leather goods and handicrafts usually take 6 to 12 weeks."),
      ("Can I speed up my order?", "Yes: send a clear specification, approve samples quickly, avoid festival weeks, and use air freight for urgent or small shipments.")]
print(page("order-timeline-planner", "tool-timeline", "Order Timeline Planner: Importing from India | Teak & Tide", "Plan your order from India: sampling, production, inspection, shipping and customs, with estimated dates by product type and destination.",
     "Order Timeline Planner for Importing from India", "From first sample to goods at your port: a realistic schedule by product and destination.", content, js, qs, "Order Timeline Planner", "Estimated schedule for importing an order from India by product and destination.", "Order timeline planner"))
