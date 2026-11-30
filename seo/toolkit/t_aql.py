from tools_common import *
content = """
    <p>AQL (Acceptable Quality Limit) sampling tells an inspector how many pieces to pull from a shipment and how many defects are allowed before the lot fails. This calculator follows the ISO 2859-1 (ANSI/ASQ Z1.4) single sampling plan for normal inspection, the method used by most pre-shipment inspections in India.</p>
    <div class="tool">
      <h2>AQL sample size calculator</h2>
      <div class="frm">
        <label>Order quantity (pieces in the lot)<input id="q-lot" type="number" min="2" step="1" inputmode="numeric" value="3000"></label>
        <label>Inspection level<select id="q-lvl"><option value="I">General I (lower)</option><option value="II" selected>General II (standard)</option><option value="III">General III (stricter)</option></select></label>
        <label>Critical defects AQL<select id="q-cr"><option value="0">0 (none allowed)</option><option value="0.10">0.10</option><option value="0.25">0.25</option></select></label>
        <label>Major defects AQL<select id="q-ma"><option>1.0</option><option>1.5</option><option selected>2.5</option><option>4.0</option></select></label>
        <label>Minor defects AQL<select id="q-mi"><option>2.5</option><option selected>4.0</option><option>6.5</option></select></label>
      </div>
      <div class="tool-out" id="q-out" aria-live="polite"></div>
      <p class="tool-note">Normal inspection, single sampling. When the table points to a larger sample than the lot, every piece is checked. Agree the AQL levels and the defect list with your supplier in writing before production starts.</p>
    </div>
    <h2>How to read the result</h2>
    <ul>
      <li><strong>Sample size</strong> is how many pieces the inspector picks at random from the packed goods.</li>
      <li><strong>Accept</strong> is the highest number of defective pieces allowed. One more than that, the <strong>reject</strong> number, fails the lot.</li>
      <li><strong>Critical</strong> defects can harm the user or break a law (sharp edges, mould, wrong voltage). Most buyers allow none.</li>
      <li><strong>Major</strong> defects make the product unsellable or likely to be returned. 2.5 is the most common level.</li>
      <li><strong>Minor</strong> defects are small flaws a customer may not notice. 4.0 is the most common level.</li>
    </ul>
    <p>Inspect when at least 80% of the goods are finished and packed, so the sample reflects the real shipment. See our <a href="/quality-inspection-india/">quality inspection service in India</a>.</p>"""
js = r"""
(function(){
var N=[2,3,5,8,13,20,32,50,80,125,200,315,500,800,1250,2000],L="ABCDEFGHJKLMNPQR";
var B=[8,15,25,50,90,150,280,500,1200,3200,10000,35000,150000,500000,Infinity];
var LV={I:[0,0,1,2,2,3,4,5,6,7,8,9,10,11,12],II:[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14],III:[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]};
var Z={"6.5":0,"4.0":1,"2.5":2,"1.5":3,"1.0":4,"0.65":5,"0.40":6,"0.25":7,"0.15":8,"0.10":9};
var SEQ=[0,null,"d",1,2,3,5,7,10,14,21];
function plan(i,a){var z=Z[a];if(z===undefined)return null;var d=i-z,r;
 if(d<0)r=z;else if(d===1)r=z;else if(d===2)r=z+3;else if(d>10)r=z+10;else r=i;
 if(r>15)r=15;var dd=r-z,ac=dd<=0?0:SEQ[dd];if(ac===null||ac==="d")ac=0;return{n:N[r],ac:ac,re:ac+1,l:L[r]};}
function g(i){return document.getElementById(i)}
function run(){var lot=Math.max(2,Math.floor(+g("q-lot").value||0)),lv=g("q-lvl").value,idx=0;
 while(lot>B[idx])idx++;var i=LV[lv][idx],base=N[i],rows="";
 [["Critical",g("q-cr").value],["Major",g("q-ma").value],["Minor",g("q-mi").value]].forEach(function(x){
  var n,ac,re,txt;
  if(x[1]==="0"){n=base;ac=0;re=1;}else{var p=plan(i,x[1]);n=p.n;ac=p.ac;re=p.re;}
  var all=n>=lot;if(all)n=lot;
  rows+="<tr><td>"+x[0]+" (AQL "+x[1]+")</td><td class=r>"+n.toLocaleString()+(all?" (100%)":"")+"</td><td class=r>"+ac+"</td><td class=r>"+re+"</td></tr>";
 });
 g("q-out").innerHTML="<p>Code letter <strong>"+L[i]+"</strong> · general sample size <strong>"+Math.min(base,lot).toLocaleString()+" pieces</strong></p><div class=tw><table class=tool-table><tr><th>Defect type</th><th class=r>Pieces to check</th><th class=r>Accept up to</th><th class=r>Reject at</th></tr>"+rows+"</table></div>";}
["q-lot","q-lvl","q-cr","q-ma","q-mi"].forEach(function(i){g(i).addEventListener("input",run);g(i).addEventListener("change",run)});run();
})();"""
qs = [("What AQL should I use for goods from India?", "Most buyers use 0 for critical defects, 2.5 for major defects and 4.0 for minor defects, at General Inspection Level II. Stricter buyers use 1.5 for major defects."),
      ("What is General Inspection Level II?", "It is the standard level in ISO 2859-1 and the default for most pre-shipment inspections. Level I checks fewer pieces and Level III checks more."),
      ("Does passing AQL mean there are no defects?", "No. AQL accepts a small number of defects in the sample. If you need zero defects, you need 100% inspection or a stricter plan agreed with the supplier."),
      ("When should the inspection happen?", "Usually when at least 80% of the order is finished and packed, before you pay the balance.")]
print(page("aql-calculator", "tool-aql", "AQL Sample Size Calculator (ISO 2859-1) | Teak & Tide", "Free AQL calculator: enter your order quantity to get the sample size and accept and reject numbers for critical, major and minor defects.",
     "AQL Sample Size Calculator for Inspections", "How many pieces to check and how many defects to allow, using the ISO 2859-1 sampling tables.", content, js, qs, "AQL Sample Size Calculator", "Sample size and accept/reject numbers under ISO 2859-1 normal single sampling.", "AQL calculator"))
