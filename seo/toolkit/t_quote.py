from tools_common import *
def sup(n, p, t, lt, dep):
    sel = "".join(f'<option{" selected" if x == t else ""}>{x}</option>' for x in ["EXW", "FOB", "CIF"])
    return f'''<div style="border:1px solid rgba(12,51,38,.14);border-radius:12px;padding:12px;margin:10px 0"><strong>Supplier {n}</strong><div class="frm" style="margin:8px 0 0">
      <label>Unit price<input id="s{n}-p" type="number" min="0" step="any" value="{p}"></label>
      <label>Price term<select id="s{n}-t">{sel}</select></label>
      <label>Lead time (days)<input id="s{n}-l" type="number" min="0" step="1" value="{lt}"></label>
      <label>Deposit %<input id="s{n}-d" type="number" min="0" max="100" step="1" value="{dep}"></label>
      <label>One-off costs (samples, moulds)<input id="s{n}-o" type="number" min="0" step="any" value="0"></label></div></div>'''
content = f"""
    <p>The cheapest unit price is not always the cheapest supplier. This tool puts up to three quotes on the same basis, adding the freight and charges each quote leaves out, so you can see the real cost per unit side by side.</p>
    <div class="tool">
      <h2>Supplier quote comparison</h2>
      <div class="frm">
        <label>Order quantity (units)<input id="g-q" type="number" min="1" step="1" value="1000"></label>
        <label>Inland and export charges per order (for EXW quotes)<input id="g-ex" type="number" min="0" step="any" value="500"></label>
        <label>Freight and insurance per order (for EXW and FOB quotes)<input id="g-fr" type="number" min="0" step="any" value="1800"></label>
        <label>Import duty %<input id="g-du" type="number" min="0" step="any" value="5"></label>
      </div>
      {sup(1, "11.50", "FOB", 45, 30)}{sup(2, "10.80", "EXW", 60, 50)}{sup(3, "13.20", "CIF", 40, 30)}
      <div class="tool-out tw" id="g-out" aria-live="polite"></div>
      <p class="tool-note">Duty is applied to the CIF value for every quote so they compare fairly. Leave a supplier's price at 0 to skip it.</p>
    </div>
    <h2>Beyond price: what else to compare</h2>
    <ul>
      <li><strong>Is the supplier real?</strong> Check GST, IEC and the <a href="/export-promotion-councils-india/">export council membership (RCMC)</a>.</li>
      <li><strong>Same specification?</strong> Make sure every quote is for the same material, size, finish and packing.</li>
      <li><strong>Payment risk:</strong> a lower deposit means less money at risk before inspection.</li>
      <li><strong>Lead time:</strong> a quicker delivery can be worth paying more for in peak season.</li>
    </ul>
    <p>Use our free <a href="/supplier-verification-checklist/">supplier verification checklist</a> before you pay any deposit.</p>"""
js = r"""
(function(){function g(i){return document.getElementById(i)}function v(i){return Math.max(0,+g(i).value||0)}
function m(x,d){return x.toLocaleString(undefined,{minimumFractionDigits:d||0,maximumFractionDigits:d||0})}
var ids=["g-q","g-ex","g-fr","g-du"];[1,2,3].forEach(function(n){["p","t","l","d","o"].forEach(function(k){ids.push("s"+n+"-"+k)})});
function run(){var q=Math.max(1,v("g-q")),ex=v("g-ex"),fr=v("g-fr"),du=v("g-du")/100,R=[];
 [1,2,3].forEach(function(n){var p=v("s"+n+"-p");if(!p)return;var t=g("s"+n+"-t").value,goods=p*q,cif=goods+(t==="EXW"?ex+fr:t==="FOB"?fr:0);
  var tot=cif+cif*du+v("s"+n+"-o");R.push({n:n,t:t,u:p,tot:tot,pu:tot/q,lt:v("s"+n+"-l"),dep:goods*v("s"+n+"-d")/100})});
 if(!R.length){g("g-out").innerHTML="<p>Enter at least one unit price.</p>";return}
 var best=R.reduce(function(a,b){return b.pu<a.pu?b:a});
 var h="<table class=tool-table><tr><th>Supplier</th><th class=r>Quoted</th><th class=r>Real cost per unit</th><th class=r>Order total</th><th class=r>Deposit at risk</th><th class=r>Lead time</th></tr>";
 R.forEach(function(r){h+="<tr"+(r===best?" class=best":"")+"><td><strong>Supplier "+r.n+"</strong>"+(r===best?" <span class=pill>Lowest cost</span>":"")+"</td><td class=r>"+m(r.u,2)+" "+r.t+"</td><td class=r><strong>"+m(r.pu,2)+"</strong></td><td class=r>"+m(r.tot)+"</td><td class=r>"+m(r.dep)+"</td><td class=r>"+r.lt+" days</td></tr>"});
 h+="</table>";var lo=R.reduce(function(a,b){return b.u<a.u?b:a});
 if(lo!==best)h+="<p style='margin-top:10px'>Supplier "+lo.n+" has the lowest unit price, but Supplier "+best.n+" is cheaper once freight and charges are added.</p>";
 g("g-out").innerHTML=h;}
ids.forEach(function(i){g(i).addEventListener("input",run);g(i).addEventListener("change",run)});run();})();"""
qs = [("How do I compare an EXW quote with a FOB quote?", "Add the inland transport and Indian export charges to the EXW price, then compare it with the FOB price. Add freight and insurance to both to compare with a CIF quote."),
      ("Should I always pick the cheapest quote?", "No. Check that the specification is the same, that the supplier is verified, and compare deposit risk and lead time as well as the cost."),
      ("What deposit is normal with Indian suppliers?", "Often 30% with the order and 70% after inspection or against shipping documents. Be careful with requests for 100% in advance from a new supplier."),
      ("Can you get quotes for me?", "Yes. We collect and compare quotes from verified Indian suppliers on the same specification and terms.")]
print(page("supplier-quote-comparison", "tool-quotes", "Supplier Quote Comparison Tool: India | Teak & Tide", "Compare up to three quotes from Indian suppliers on the same basis: EXW, FOB or CIF, freight, duty, deposit risk and lead time.",
     "Supplier Quote Comparison Tool", "Put up to three quotes from Indian suppliers on the same basis and find the real cheapest.", content, js, qs, "Supplier Quote Comparison", "Compare quotes from Indian suppliers on a landed cost basis.", "Quote comparison"))
