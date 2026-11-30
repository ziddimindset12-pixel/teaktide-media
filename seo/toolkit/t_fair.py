from tools_common import *
IN = [
 ("2027-01-08","8–10 Jan 2027","Indusfood 2027","India Expo Centre & Mart, Greater Noida","food","Food and beverages: spices, rice, snacks, ingredients"),
 ("2027-01-22","22–24 Jan 2027","Yarnex, Texindia & DyChem","Ludhiana","tex","Yarns, fabrics, apparel fabrics"),
 ("2027-02-01","February 2027 (dates to be confirmed)","India International Leather Fair (IILF)","Chennai Trade Centre","lea","Leather, leather goods, footwear and components"),
 ("2027-02-17","17–20 Feb 2027 (listed; confirm with organiser)","India International Garment Fair (IIGF)","New Delhi","tex","Clothing and fashion accessories"),
 ("2027-03-02","2–6 Mar 2027","AAHAR 2027","Bharat Mandapam, New Delhi","food","Food, processed food and hospitality"),
 ("2027-03-15","15–19 Mar 2027","IHGF Delhi Fair (Spring)","India Expo Centre & Mart, Greater Noida","hand","Handicrafts, home decor, furnishings, gifts, furniture"),
 ("2027-10-15","15–19 Oct 2027","IHGF Delhi Fair (Autumn)","India Expo Centre & Mart, Greater Noida","hand","Handicrafts, home decor, furnishings, gifts, furniture"),
]
GL = [
 ("2027-01-12","12–15 Jan 2027","Heimtextil","Frankfurt, Germany","tex","Home textiles"),
 ("2027-01-12","12–17 Jan 2027","Atlanta Market","Atlanta, USA","hand","Gifts and home decor"),
 ("2027-01-14","14–18 Jan 2027","Maison&Objet","Paris, France","hand","Home decor and design"),
 ("2027-01-17","17–19 Jan 2027","Winter FancyFaire","San Francisco, USA","food","Specialty food"),
 ("2027-01-24","24–28 Jan 2027","Las Vegas Market","Las Vegas, USA","hand","Furniture, home decor, gifts"),
 ("2027-01-29","29 Jan – 2 Feb 2027","Ambiente","Frankfurt, Germany","hand","Home decor, tableware, gifts"),
 ("2027-01-31","31 Jan – 2 Feb 2027","NY NOW","New York, USA","hand","Home, gift and lifestyle"),
 ("2027-02-07","7–10 Feb 2027","Spring Fair","Birmingham, UK","hand","Gifts and home decor"),
 ("2027-02-16","16–19 Feb 2027","BIOFACH","Nuremberg, Germany","food","Organic food, herbs and spices"),
 ("2027-02-16","16–18 Feb 2027","MAGIC","Las Vegas, USA","tex","Fashion and accessories"),
 ("2027-02-21","21–23 Feb 2027","MIPEL","Milan, Italy","lea","Bags and leather goods"),
 ("2027-02-23","23–25 Feb 2027","Lineapelle","Milan, Italy","lea","Leather and materials"),
 ("2027-03-03","3–5 Mar 2027","Natural Products Expo West","Anaheim, USA","food","Natural food, herbs, supplements"),
 ("2027-03-15","15–19 Mar 2027","Gulfood","Dubai, UAE","food","Food: spices, nuts, rice, pulses"),
 ("2027-03-31","31 Mar – 2 Apr 2027","APLF Leather","Hong Kong","lea","Leather and materials"),
 ("2027-04-05","5–7 Apr 2027","IFE","London, UK","food","Food and drink"),
 ("2027-05-18","18–20 May 2027","Vitafoods Europe","Barcelona, Spain","food","Nutraceuticals and herbal ingredients"),
]
data = json.dumps({"in": IN, "gl": GL}, ensure_ascii=False)
content = """
    <p>Trade fairs are the fastest way to meet many Indian suppliers in a few days. This calendar lists the main sourcing fairs held in India in 2027, and the international fairs where Indian exporters show their products.</p>
    <div class="tool">
      <h2>Trade fair calendar 2027</h2>
      <div class="frm">
        <label>Category<select id="f-c"><option value="">All categories</option><option value="food">Food, spices and herbs</option><option value="tex">Textiles and clothing</option><option value="lea">Leather</option><option value="hand">Handicrafts and home decor</option></select></label>
        <label>Where<select id="f-w"><option value="">In India and abroad</option><option value="in">Fairs in India</option><option value="gl">International fairs</option></select></label>
      </div>
      <div class="tool-out tw" id="f-out" aria-live="polite"></div>
      <p class="tool-note">Dates checked in late 2026 from organiser announcements and listings. Fairs can change dates, so always confirm on the organiser's website before you book travel.</p>
    </div>
    <h2>Getting the most from an Indian trade fair</h2>
    <ul>
      <li><strong>Register early as a buyer.</strong> Some organisers, such as EPCH for the IHGF Delhi Fair, offer support to pre-registered overseas buyers.</li>
      <li><strong>Bring a written specification</strong> with target prices, quantities and packing, so suppliers can quote on the spot.</li>
      <li><strong>Treat the booth as a first filter.</strong> Visit the factory or do a video call before you place an order.</li>
    </ul>
    <p>Can't travel? We can visit fairs and factories for you, shortlist suppliers and send samples. <a href="/contact/">Tell us what you need</a>.</p>"""
js = r"""
(function(){var D=""" + data + r""";function g(i){return document.getElementById(i)}
var C={food:"Food",tex:"Textiles",lea:"Leather",hand:"Home & gifts"};
function run(){var c=g("f-c").value,w=g("f-w").value,L=[];
 if(w!=="gl")D.in.forEach(function(x){L.push(x.concat(["India"]))});if(w!=="in")D.gl.forEach(function(x){L.push(x.concat(["Abroad"]))});
 L=L.filter(function(x){return!c||x[4]===c}).sort(function(a,b){return a[0]<b[0]?-1:1});
 var h="<table class=tool-table><tr><th>Dates</th><th>Fair</th><th>Products</th></tr>";
 L.forEach(function(x){h+="<tr><td style='white-space:nowrap'><strong>"+x[1]+"</strong></td><td><strong>"+x[2]+"</strong><br><span class=tool-note>"+x[3]+"</span> "+(x[6]==="India"?"<span class=pill>In India</span>":"<span class='pill amber'>Abroad</span>")+"</td><td>"+x[5]+"</td></tr>"});
 g("f-out").innerHTML=L.length?h+"</table>":"<p>No fairs match.</p>";}
g("f-c").addEventListener("change",run);g("f-w").addEventListener("change",run);run();})();"""
qs = [("What is the biggest sourcing fair in India?", "For home decor, handicrafts and gifts, the IHGF Delhi Fair is one of the largest in Asia. It runs twice a year; the 2027 editions are 15–19 March and 15–19 October at India Expo Centre & Mart, Greater Noida."),
      ("Is there a food trade fair in India in 2027?", "Yes. Indusfood runs 8–10 January 2027 in Greater Noida, and AAHAR runs 2–6 March 2027 at Bharat Mandapam, New Delhi."),
      ("When is the India International Leather Fair 2027?", "It is held in Chennai in February. Confirm the 2027 dates with the organiser, ITPO."),
      ("Do I need to visit a fair to find suppliers?", "No. Fairs help, but a sourcing agent can shortlist and verify suppliers for you and send samples, without the travel.")]
print(page("trade-fair-calendar-2027", "tool-fairs", "Trade Fair Calendar 2027: Sourcing from India | Teak & Tide", "2027 sourcing fairs in India (IHGF Delhi, AAHAR, Indusfood, IILF) and international fairs with Indian exporters, filtered by product.",
     "Trade Fair Calendar 2027 for Sourcing from India", "Sourcing fairs in India and abroad for food, textiles, leather and home decor buyers.", content, js, qs, "Trade Fair Calendar 2027", "Sourcing trade fairs in India and abroad in 2027.", "Trade fair calendar 2027"))
