import re, pathlib, sys
root = pathlib.Path(sys.argv[1])
src = (root/"supplier-verification-checklist/index.html").read_text()
URL = "https://teakandtidesourcing.com/supplier-registration/"
TITLE = "Supplier Registration | Teak &amp; Tide Sourcing"
DESC = "Indian manufacturers and exporters: register with Teak &amp; Tide to supply overseas buyers. Free to join. See who can apply and how verification works."

head_end = src.index("</head>")
head = src[:head_end]
head = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", head)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head)
head = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE}">', head)
head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', head)
head = re.sub(r'<meta name="keywords" content="[^"]*">\n', '', head)
# replace last line (canonical + view + ld json) with a lean one
line20 = re.search(r'<meta property="og:url".*$', head, re.S).group(0)
head = head.replace(line20, f'<meta property="og:url" content="{URL}"><meta property="og:image" content="https://teakandtidesourcing.com/og-image.png"><link rel="canonical" href="{URL}"><meta name="robots" content="noindex, follow"><script>window.PAGE_VIEW="supplier-registration";window.PAGE_TITLE="Supplier Registration | Teak & Tide Sourcing";</script>')

body = src[head_end:]
s = body.index('<div data-view="lp-checklist"')
e = body.index('<section class="cta-band"')
inp = 'style="display:block;width:100%;margin-top:4px;padding:11px;border:1px solid var(--gold-line);border-radius:8px;font:inherit;background:#fff;box-sizing:border-box"'
def field(label, id_, req=True, typ="text", ac="", ph=""):
    star = ' <span style="color:#a8742c">*</span>' if req else ' <span style="color:#7a857f;font-weight:400">(optional)</span>'
    r = " required" if req else ""
    a = f' autocomplete="{ac}"' if ac else ""
    p = f' placeholder="{ph}"' if ph else ""
    return f'<label><span>{label}{star}</span><input id="sr-{id_}" type="{typ}"{r}{a}{p} {inp}></label>'
def select(label, id_, opts, req=True):
    star = ' <span style="color:#a8742c">*</span>' if req else ' <span style="color:#7a857f;font-weight:400">(optional)</span>'
    o = '<option value="">Select</option>' + "".join(f"<option>{x}</option>" for x in opts)
    return f'<label><span>{label}{star}</span><select id="sr-{id_}"{" required" if req else ""} {inp}>{o}</select></label>'
states = ["Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh","Delhi","Goa","Gujarat","Haryana","Himachal Pradesh","Jammu and Kashmir","Jharkhand","Karnataka","Kerala","Ladakh","Madhya Pradesh","Maharashtra","Manipur","Meghalaya","Mizoram","Nagaland","Odisha","Puducherry","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana","Tripura","Uttar Pradesh","Uttarakhand","West Bengal","Other union territory"]
cats = ["Agricultural products","Spices","Dry fruits and nuts","Herbs and botanicals","Leather goods","Handicrafts and home decor","Textiles and apparel","Other"]
grid2 = 'style="display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))"'
form = f'''
      <form id="sr-form" novalidate style="display:grid;gap:14px;border:0;padding:0;background:none">
        <input type="text" name="bot-field" id="sr-bot" style="display:none" tabindex="-1" autocomplete="off">
        <h3 style="margin:8px 0 0">Company details</h3>
        <div {grid2}>{field("Company name","company",ac="organization")}{select("Business type","btype",["Manufacturer","Manufacturer and exporter","Merchant exporter","Trader / wholesaler"])}</div>
        <div {grid2}>{field("Contact person","name",ac="name")}{field("Designation","designation",req=False,ph="e.g. Owner, Export manager")}</div>
        <div {grid2}>{field("Mobile / WhatsApp","phone",typ="tel",ac="tel",ph="+91")}{field("Email","email",typ="email",ac="email")}</div>
        <div {grid2}>{field("City","city",ac="address-level2")}{select("State","state",states)}</div>
        <div {grid2}>{field("GST number","gst",ph="15 characters")}{field("IEC (Import Export Code)","iec",req=False)}</div>
        {select("Years in business","years",["Less than 1 year","1–2 years","3–5 years","6–10 years","More than 10 years"],req=False)}
        <h3 style="margin:8px 0 0">Products and capacity</h3>
        {select("Main product category","category",cats)}
        <label><span>Main products you make or supply <span style="color:#a8742c">*</span></span><textarea id="sr-products" required rows="3" placeholder="e.g. Turmeric finger, cumin seed, red chilli powder" {inp}></textarea></label>
        <div {grid2}>{field("Minimum order quantity (MOQ)","moq",ph="e.g. 500 kg, 200 pieces")}{field("Monthly production / supply capacity","capacity",ph="e.g. 20 tonnes per month")}</div>
        {field("Certificates and registrations","certs",req=False,ph="e.g. FSSAI, APEDA, Spices Board, ISO, organic, EPCH, CLE")}
        {field("Countries you have exported to","markets",req=False,ph="e.g. USA, UAE, Germany")}
        {field("Website, catalogue or Google Drive link","website",req=False,ph="https://")}
        <label><span>Anything else we should know <span style="color:#7a857f;font-weight:400">(optional)</span></span><textarea id="sr-msg" rows="3" {inp}></textarea></label>
        <label style="display:flex;gap:10px;align-items:flex-start;font-size:15px;font-weight:500"><input id="sr-ok" type="checkbox" required style="margin-top:4px;width:18px;height:18px;flex:none"><span>I confirm these details are correct, and I agree that Teak &amp; Tide may contact me and verify my business. <span style="color:#a8742c">*</span></span></label>
        <button class="btn btn-green" type="submit">Submit registration</button>
        <p id="sr-status" role="status" style="margin:0"></p>
      </form>'''
view = f'''<div data-view="supplier-registration" class="on">
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / Supplier registration</div><span class="eyebrow">For Indian manufacturers &amp; exporters</span><h1>Supplier Registration</h1><p>Join our supplier network and get matched with overseas buyers. Registration is free.</p></div></section>
  <section class="block"><div class="wrap article">

    <h2>About Teak &amp; Tide</h2>
    <p>Teak &amp; Tide Sourcing is a buying agency in Delhi NCR. We work for importers, retailers, brands and Amazon sellers in the USA, UK, Europe, the Gulf, Australia and other countries. When a buyer sends us a requirement, we look for the right supplier in India, check samples and quality, and manage the order until it ships.</p>
    <p>We keep a panel of verified Indian suppliers. When a buyer's requirement matches what you make, we contact you first.</p>

    <h2>Who can register</h2>
    <p>Manufacturers, exporters and traders from any state in India, in any product category, including:</p>
    <ul>
      <li>Agricultural products, spices, dry fruits and nuts</li>
      <li>Herbs and botanicals</li>
      <li>Leather goods</li>
      <li>Handicrafts and home decor</li>
      <li>Textiles and apparel</li>
      <li>Any other product you make or supply for export</li>
    </ul>

    <h2>Who we work with</h2>
    <p>To give buyers confidence, we work with suppliers who meet these standards:</p>
    <ul>
      <li><strong>Registered business:</strong> a valid GST number is required. An Import Export Code (IEC) is preferred.</li>
      <li><strong>Manufacturer or genuine trader:</strong> you make the product yourself, or you have direct access to the factory or stock.</li>
      <li><strong>Samples:</strong> you can send samples before a buyer places an order.</li>
      <li><strong>Open to checks:</strong> you allow a factory or warehouse visit, a video call and a quality inspection before shipment.</li>
      <li><strong>Steady quality:</strong> bulk production matches the approved sample, and you state your real MOQ and capacity.</li>
      <li><strong>Licences for your category:</strong> where they apply, such as FSSAI for food, APEDA for agricultural products, Spices Board registration for spices, NPOP certification for organic products, EPCH for handicrafts, CLE for leather and AEPC for apparel.</li>
      <li><strong>Export packing:</strong> you can pack and label goods to export standards, or follow the buyer's packing instructions.</li>
      <li><strong>Clear prices and dates:</strong> written quotes and delivery on the agreed date.</li>
      <li><strong>Experience:</strong> one to two years in business is preferred. Export experience helps but is not required.</li>
    </ul>

    <h2>What happens after you register</h2>
    <ol>
      <li><strong>Review:</strong> we read your details, usually within three to five working days.</li>
      <li><strong>Call and documents:</strong> if your products match our buyers' needs, we call you and ask for GST, IEC and certificate copies.</li>
      <li><strong>Verification:</strong> a factory or warehouse visit, or a live video call.</li>
      <li><strong>Supplier panel:</strong> once verified, you join our supplier panel.</li>
      <li><strong>Buyer requirements:</strong> when a buyer needs your product, we send you the specification and ask for a quote and samples.</li>
    </ol>
    <p style="background:#faf7f0;border-left:3px solid #c4924a;padding:12px 14px;border-radius:6px">Registration is free. Registering does not guarantee orders: we contact you when a buyer's requirement matches your products.</p>

    <div class="card" id="sr-box" style="margin:22px 0;padding:22px">
      <h2 style="margin-top:0">Register as a supplier</h2>
      <p>Fields marked <span style="color:#a8742c">*</span> are required. It takes about five minutes.</p>{form}
    </div>
    <p style="font-size:15px">Questions? Email <a href="mailto:hello@teakandtidesourcing.com">hello@teakandtidesourcing.com</a> or WhatsApp <a href="https://wa.me/917042367845?text=Hello%20Teak%20%26%20Tide%2C%20I%20am%20a%20supplier%20and%20want%20to%20register." target="_blank" rel="noopener">+91 70423 67845</a>.</p>
  </div></section>
</div>

'''
body = body[:s] + view + body[e:]
cb = body.index('<section class="cta-band" id="cta">'); ce2 = body.index('</section>', cb)+len('</section>')
body = body[:cb] + '''<section class="cta-band" id="cta">
  <div class="wrap">
    <div><h2>Questions about registering?</h2><p>Talk to our supplier team on WhatsApp.</p></div>
    <div class="actions" style="margin-top:0"><a class="btn btn-gold" href="#sr-box">Register now</a><a class="btn btn-ghost" style="color:#fff;border-color:#d9a95e" href="https://wa.me/917042367845?text=Hello%20Teak%20%26%20Tide%2C%20I%20am%20a%20supplier%20and%20want%20to%20register." target="_blank" rel="noopener">WhatsApp +91 70423 67845</a></div>
  </div>
</section>''' + body[ce2:]
# replace checklist form script with supplier script
cs = body.index('<script>\n(function(){var f=document.getElementById("ck-form")')
ce = body.index('</script>', cs) + len('</script>')
js = r'''<script>
(function(){var f=document.getElementById("sr-form");if(!f)return;
var ids=["company","btype","name","designation","phone","email","city","state","gst","iec","years","category","products","moq","capacity","certs","markets","website","msg"];
f.addEventListener("submit",function(e){e.preventDefault();
var st=document.getElementById("sr-status"),g=function(i){return document.getElementById("sr-"+i).value.trim()};
var miss=[].slice.call(f.querySelectorAll("[required]")).filter(function(el){return el.type==="checkbox"?!el.checked:!el.value.trim()});
if(miss.length){st.style.color="#a33";st.textContent="Please fill in all required fields marked *.";miss[0].focus();return;}
if(!document.getElementById("sr-email").checkValidity()){st.style.color="#a33";st.textContent="Please enter a valid email address.";return;}
var gst=g("gst").toUpperCase().replace(/\s/g,"");
if(!/^[0-9]{2}[A-Z0-9]{13}$/.test(gst)){st.style.color="#a33";st.textContent="Please check your GST number. It has 15 characters, for example 07ABCDE1234F1Z5.";document.getElementById("sr-gst").focus();return;}
if(g("phone").replace(/\D/g,"").length<10){st.style.color="#a33";st.textContent="Please enter a valid mobile number.";document.getElementById("sr-phone").focus();return;}
var d={"form-name":"supplier","bot-field":document.getElementById("sr-bot").value,page:location.pathname};
ids.forEach(function(i){d[i]=g(i)});d.gst=gst;
var btn=f.querySelector("button[type=submit]");btn.disabled=true;st.style.color="";st.textContent="Sending...";
fetch("/",{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:Object.keys(d).map(function(k){return encodeURIComponent(k)+"="+encodeURIComponent(d[k])}).join("&")})
.then(function(r){if(!r.ok)throw 0;document.getElementById("sr-box").innerHTML='<h2 style="margin-top:0">Thank you for registering</h2><p>We have received your details. Our team will review them and contact you within three to five working days if your products match our buyers\' needs.</p><p>For anything urgent, WhatsApp us on <a href="https://wa.me/917042367845" target="_blank" rel="noopener">+91 70423 67845</a>.</p>';document.getElementById("sr-box").scrollIntoView({behavior:"smooth",block:"start"});})
.catch(function(){btn.disabled=false;st.style.color="#a33";st.textContent="Sorry, something went wrong. Please try again, or WhatsApp us on +91 70423 67845.";});
});})();
</script>'''
body = body[:cs] + js + body[ce:]
out = root/"supplier-registration"; out.mkdir(exist_ok=True)
(out/"index.html").write_text(head + body)
print("ok", len(head+body))
