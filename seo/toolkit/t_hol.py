from tools_common import *
H = [
 ("2027-01-01","Fri","New Year's Day","Many offices close; factories mostly work.","low"),
 ("2027-01-15","Fri","Makar Sankranti / Pongal","Big in Tamil Nadu (leather, textiles), Gujarat and Andhra Pradesh. South Indian units may close 2–4 days.","mid"),
 ("2027-01-26","Tue","Republic Day","National holiday. Banks, customs and most factories closed.","mid"),
 ("2027-03-10","Wed","Id-ul-Fitr","National holiday (date can shift by a day with the moon). Many workshops close 1–3 days, especially in Moradabad, Kanpur and Agra.","mid"),
 ("2027-03-23","Tue","Holi","Major festival in North India. Many workers travel home; expect 3–7 days of slow work in Delhi NCR, Uttar Pradesh, Rajasthan and Haryana.","high"),
 ("2027-03-26","Fri","Good Friday","National holiday.","low"),
 ("2027-03-31","Wed","Financial year end","Not a holiday, but suppliers rush to invoice and ship before 31 March; banks are busy.","mid"),
 ("2027-04-15","Thu","Ram Navami","National holiday.","low"),
 ("2027-04-19","Mon","Mahavir Jayanti","National holiday.","low"),
 ("2027-05-17","Mon","Id-ul-Zuha (Bakrid)","National holiday (date can shift with the moon).","mid"),
 ("2027-05-20","Thu","Buddha Purnima","National holiday.","low"),
 ("2027-06-16","Wed","Muharram","National holiday (date can shift with the moon).","low"),
 ("2027-08-15","Sun","Independence Day","National holiday.","low"),
 ("2027-08-25","Wed","Janmashtami","National holiday.","low"),
 ("2027-10-02","Sat","Gandhi Jayanti","National holiday. Banks and customs closed.","low"),
 ("2027-10-09","Sat","Dussehra","Start of the festival season. In West Bengal, Durga Puja closes many units for about a week.","high"),
 ("2027-10-29","Fri","Diwali","India's biggest festival. Many factories close for 5–10 days and migrant workers may take 2–3 weeks. Ship before mid-October or plan for a slow November.","high"),
 ("2027-11-04","Thu","Chhath Puja","Workers from Bihar and eastern Uttar Pradesh travel home after Diwali, which slows factories in Delhi NCR, Surat and Mumbai.","mid"),
 ("2027-11-14","Sun","Guru Nanak Jayanti","National holiday, important in Punjab.","low"),
 ("2027-12-25","Sat","Christmas","National holiday. Many overseas buyers close too, so ship before mid-December.","low"),
]
data = json.dumps([{"d": d, "w": w, "n": n, "x": x, "i": i} for d, w, n, x, i in H], ensure_ascii=False)
content = """
    <p>Indian festivals do more than close offices for a day. Around Holi and Diwali many factory workers travel home, and production can slow for one to three weeks. Use this calendar to place orders and book shipments around the busy periods.</p>
    <div class="tool">
      <h2>India holiday and production calendar 2027</h2>
      <div class="frm">
        <label>Show<select id="h-f"><option value="">All dates</option><option value="high">Big production impact only</option><option value="mid">Medium and big impact</option></select></label>
        <label>Your planned ship date<input id="h-d" type="date" value="2027-10-25"></label>
      </div>
      <div class="tool-out" id="h-chk" aria-live="polite" style="margin-bottom:12px"></div>
      <div class="tw"><table class="tool-table" id="h-t"></table></div>
      <p class="tool-note">National dates follow the Government of India gazetted holiday list for 2027 for central offices in Delhi. Lunar festivals can move by a day, and states add their own holidays.</p>
    </div>
    <h2>Busy seasons to plan around</h2>
    <ul>
      <li><strong>Diwali (October–November):</strong> the biggest slowdown of the year. Place orders by August for shipment before the festival.</li>
      <li><strong>Holi (March):</strong> a week of slower work in North India, right before the 31 March financial year end.</li>
      <li><strong>Monsoon (June–September):</strong> rain slows drying of spices and herbs, road transport and some port operations.</li>
      <li><strong>Christmas and New Year:</strong> Indian factories work, but your forwarder, customs broker and warehouse at home may not.</li>
    </ul>
    <p>Work out your full schedule with the <a href="/order-timeline-planner/">order timeline planner</a>.</p>"""
js = r"""
(function(){var D=""" + data + r""";function g(i){return document.getElementById(i)}
var P={high:'<span class="pill red">Big</span>',mid:'<span class="pill amber">Medium</span>',low:'<span class=pill>Low</span>'};
function fmt(s){var d=new Date(s+"T00:00:00");return d.toLocaleDateString("en-GB",{day:"numeric",month:"short"})}
function run(){var f=g("h-f").value,h="<tr><th>Date</th><th>Holiday</th><th>Impact on production</th></tr>";
 D.forEach(function(x){if(f==="high"&&x.i!=="high")return;if(f==="mid"&&x.i==="low")return;
  h+="<tr><td style='white-space:nowrap'><strong>"+fmt(x.d)+"</strong><br><span class=tool-note>"+x.w+"</span></td><td><strong>"+x.n+"</strong><br>"+P[x.i]+"</td><td>"+x.x+"</td></tr>"});
 g("h-t").innerHTML=h;
 var v=g("h-d").value,o="";if(v){var t=new Date(v+"T00:00:00"),hit=[];
  D.forEach(function(x){if(x.i==="low")return;var d=new Date(x.d+"T00:00:00"),diff=(t-d)/864e5;var before=x.i==="high"?21:7,after=x.i==="high"?21:7;if(diff>=-before&&diff<=after)hit.push(x)});
  o=hit.length?"<p><strong>Heads up:</strong> your ship date is close to "+hit.map(function(x){return x.n+" ("+fmt(x.d)+")"}).join(", ")+". Add one to three weeks of buffer, or ask the supplier to finish production before the festival.</p>":"<p><strong>Looks clear:</strong> no major festival within three weeks of this date. Still confirm local holidays with your supplier.</p>";}
 g("h-chk").innerHTML=o;}
["h-f","h-d"].forEach(function(i){g(i).addEventListener("change",run);g(i).addEventListener("input",run)});run();})();"""
qs = [("When is Diwali in 2027?", "Diwali falls on Friday 29 October 2027 in the central government holiday list. Expect factories to slow down for one to three weeks around it."),
      ("Do Indian factories close for Holi?", "Many factories in North India slow down or close for a few days around Holi, which falls on 23 March 2027, as workers travel home."),
      ("When should I order to ship before Diwali?", "For most products, place the order by August and aim to have goods packed by mid-October."),
      ("Are Indian ports open on holidays?", "Major ports work around the clock, but customs, banks, transport and documentation slow down on national holidays and festival weeks.")]
print(page("india-holiday-calendar", "tool-holidays", "India Holiday & Production Calendar 2027 | Teak & Tide", "2027 Indian holidays and festival slowdowns that affect factory production and shipping, with a ship-date checker for overseas buyers.",
     "India Holiday and Production Calendar 2027", "Festivals and holidays that slow Indian factories, and a checker for your ship date.", content, js, qs, "India Holiday and Production Calendar 2027", "Indian holidays and festival production slowdowns in 2027 for importers.", "Holiday calendar 2027"))
