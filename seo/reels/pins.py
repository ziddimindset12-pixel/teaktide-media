import pathlib
SH = open("gen.py").read().split('SHELL = """')[1].split('"""')[0]
SH = SH.replace("width:1080px;height:1350px", "width:1000px;height:1500px")
IC = {
 "globe": '<circle cx="60" cy="60" r="46"/><ellipse cx="60" cy="60" rx="20" ry="46"/><path d="M14 60h92M22 38h76M22 82h76"/>',
 "tag": '<path d="M16 60V20h40l50 50-40 40z"/><circle cx="38" cy="42" r="7"/>',
 "shield": '<path d="M60 12l40 14v30c0 24-17 42-40 50-23-8-40-26-40-50V26z"/><path d="M42 60l12 12 24-24"/>',
 "leaf": '<path d="M22 98c0-44 26-70 76-76-6 48-32 76-76 76z"/><path d="M22 98l40-40"/>',
 "cal": '<rect x="16" y="24" width="88" height="80" rx="10"/><path d="M16 46h88M40 12v22M80 12v22M34 64h14M54 64h14M74 64h14M34 84h14M54 84h14"/>',
}
P = [
 ("pin1-import-duty-checker", "globe", "Free tool · Importers", "Import duty from India,<br><em>by country</em>", "Trade deals, extra tariffs and import VAT for the USA, UK, EU, Canada, Australia, UAE and more.", "teakandtidesourcing.com/import-duty-checker"),
 ("pin2-hs-code-finder", "tag", "Free tool · Customs", "Find the <em>HS code</em><br>for products from India", "Search 1,700+ HS codes for spices, rice, herbs, leather, textiles, rugs and handicrafts.", "teakandtidesourcing.com/hs-code-finder-india"),
 ("pin3-aql-calculator", "shield", "Free tool · Quality", "<em>AQL</em> sample size<br>calculator", "How many pieces to inspect and how many defects to allow, using the ISO 2859-1 tables.", "teakandtidesourcing.com/aql-calculator"),
 ("pin4-crop-calendar", "leaf", "Free tool · Spices & agri", "When to buy<br><em>Indian spices</em>", "Harvest windows and the best months to buy turmeric, cumin, rice, herbs, nuts and more.", "teakandtidesourcing.com/india-crop-calendar"),
 ("pin5-trade-fairs-2027", "cal", "Free calendar · 2027", "Sourcing <em>trade fairs</em><br>2027", "IHGF Delhi, AAHAR, Indusfood and international fairs where Indian exporters show their products.", "teakandtidesourcing.com/trade-fair-calendar-2027"),
]
for name, ic, eye, h, d, u in P:
    body = f'''<div class="eye" style="margin-top:70px">{eye}</div><h1 style="font-size:76px">{h}</h1>
<div style="display:flex;justify-content:center;margin:70px 0 50px"><div style="width:300px;height:300px;border-radius:50%;background:#0c3326;display:grid;place-items:center;box-shadow:0 18px 40px rgba(12,51,38,.25)"><svg width="170" height="170" viewBox="0 0 120 120" fill="none" stroke="#f0cf8c" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{IC[ic]}</svg></div></div>
<p class="sub" style="font-size:32px;text-align:center">{d}</p>
<div style="margin:46px auto 0;width:max-content;font:700 30px/1 Inter;color:#0c3326;background:#f0cf8c;border-radius:999px;padding:20px 34px">Free · no sign-up</div>
<p style="text-align:center;margin-top:26px;font:600 27px/1.3 Inter;color:#a8742c">{u}</p>'''
    pathlib.Path(f"{name}.html").write_text(SH.replace("%BODY%", body))
print("ok")
