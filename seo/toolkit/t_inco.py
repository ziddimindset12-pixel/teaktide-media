from tools_common import *
content = """
    <p>The same order can be quoted EXW, FOB, CIF or DDP, and the prices look very different. This tool shows what each term includes, who pays for what, and the total you end up paying, so you can compare quotes fairly.</p>
    <div class="tool">
      <h2>EXW vs FOB vs CIF vs DDP cost comparison</h2>
      <p class="tool-note">Enter order totals in one currency. Default figures are only an example.</p>
      <div class="frm">
        <label>Goods value at the factory (EXW)<input id="i-exw" type="number" min="0" step="any" value="20000"></label>
        <label>Inland transport to Indian port<input id="i-in" type="number" min="0" step="any" value="350"></label>
        <label>Export clearance and port charges in India<input id="i-ex" type="number" min="0" step="any" value="250"></label>
        <label>Sea or air freight<input id="i-fr" type="number" min="0" step="any" value="2200"></label>
        <label>Insurance (% of goods value)<input id="i-ins" type="number" min="0" step="any" value="0.5"></label>
        <label>Destination port and handling charges<input id="i-dp" type="number" min="0" step="any" value="450"></label>
        <label>Import duty %<input id="i-du" type="number" min="0" step="any" value="5"></label>
        <label>Duty charged on<select id="i-base"><option value="cif">CIF value (UK, EU, most countries)</option><option value="fob">FOB value (USA, Canada, Australia)</option></select></label>
        <label>Customs broker and delivery to your warehouse<input id="i-dl" type="number" min="0" step="any" value="600"></label>
      </div>
      <div class="tool-out tw" id="i-out" aria-live="polite"></div>
      <p class="tool-note">Import VAT or GST is left out because registered businesses can usually reclaim it. Under DDP the seller pays it, so a DDP price should include it.</p>
    </div>
    <h2>What each term means</h2>
    <ul>
      <li><strong>EXW (Ex Works):</strong> you collect from the factory and handle everything, including Indian export clearance. Rarely practical for overseas buyers.</li>
      <li><strong>FOB (Free on Board):</strong> the supplier delivers to the Indian port and clears export; you pay freight onward. The most common term for sea freight from India.</li>
      <li><strong>CIF (Cost, Insurance and Freight):</strong> the supplier also pays freight and basic insurance to your port. Risk still passes to you when goods are loaded in India.</li>
      <li><strong>DDP (Delivered Duty Paid):</strong> the seller delivers to your door with duty and taxes paid. Simplest for you, but check the price carefully. See <a href="/ddp-shipping-from-india/">DDP shipping from India</a>.</li>
    </ul>
    <p>Want to compare several suppliers' quotes? Use the <a href="/supplier-quote-comparison/">supplier quote comparison</a>.</p>"""
js = r"""
(function(){function g(i){return document.getElementById(i)}function v(i){return Math.max(0,+g(i).value||0)}
function m(x){return x.toLocaleString(undefined,{maximumFractionDigits:0})}
function run(){var exw=v("i-exw"),inl=v("i-in"),ex=v("i-ex"),fr=v("i-fr"),ins=exw*v("i-ins")/100,dp=v("i-dp"),dr=v("i-du")/100,dl=v("i-dl");
 var fob=exw+inl+ex,cif=fob+fr+ins,duty=(g("i-base").value==="cif"?cif:fob)*dr,tot=cif+dp+duty+dl;
 var rows=[["EXW",exw,["Factory price only"]],["FOB",fob,["Inland transport","Indian export clearance"]],["CIF",cif,["Inland transport","Indian export clearance","Freight","Insurance"]],["DDP",tot,["Everything to your door, incl. duty"]]];
 var h="<table class=tool-table><tr><th>Term</th><th class=r>Price on the quote</th><th class=r>You still pay</th><th class=r>Total landed</th></tr>";
 rows.forEach(function(r){var still=tot-r[1];h+="<tr><td><strong>"+r[0]+"</strong><br><span class=tool-note>"+r[2].join(", ")+"</span></td><td class=r>"+m(r[1])+"</td><td class=r>"+m(still)+"</td><td class=r>"+m(tot)+"</td></tr>"});
 h+="</table><p style='margin-top:10px'>Duty in this example: <strong>"+m(duty)+"</strong>. The total landed cost is the same whichever term you buy on; only who arranges and pays each step changes. When comparing a DDP quote, check it is not much higher than <strong>"+m(tot)+"</strong> plus import VAT.</p>";
 g("i-out").innerHTML=h;}
["i-exw","i-in","i-ex","i-fr","i-ins","i-dp","i-du","i-base","i-dl"].forEach(function(i){g(i).addEventListener("input",run);g(i).addEventListener("change",run)});run();})();"""
qs = [("Is FOB or CIF better when buying from India?", "FOB usually gives you more control and often lower freight costs, because your own forwarder books the shipment. CIF is simpler for small or first orders."),
      ("Why is a DDP price much higher?", "It includes freight, insurance, duty, import taxes, clearance and delivery, plus a margin for the seller's risk. Compare it with your own landed cost estimate."),
      ("When does risk pass to me under CIF?", "When the goods are loaded on the ship in India, even though the seller pays the freight. That is why the insurance included matters."),
      ("Which term do most Indian exporters quote?", "FOB and CIF are the most common for sea freight. EXW and DDP are possible, but ask early.")]
print(page("incoterms-cost-comparison", "tool-incoterms", "EXW vs FOB vs CIF vs DDP Cost Calculator | Teak & Tide", "Compare EXW, FOB, CIF and DDP for an order from India: what each price includes, what you still pay, and your total landed cost.",
     "EXW vs FOB vs CIF vs DDP: Cost Comparison", "See what each Incoterm includes and what you really pay for an order from India.", content, js, qs, "Incoterms Cost Comparison", "Compare EXW, FOB, CIF and DDP totals for an import from India.", "Incoterms comparison"))
