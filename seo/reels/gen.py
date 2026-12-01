import pathlib
W = pathlib.Path("/home/claude/wk")
SHELL = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:P;src:local("TeX Gyre Pagella")}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#3d5149;background:radial-gradient(circle at 50% 30%,#ffffff 0%,#f7f5ef 55%,#ebe5d6 100%);position:relative}
.globe{position:absolute;left:140px;top:180px;width:800px;height:800px;opacity:.5}
.wrap{position:relative;padding:56px 70px 0}
.brand{display:flex;align-items:center;gap:22px}.brand img{width:92px;height:92px;border-radius:50%;box-shadow:0 6px 18px rgba(12,51,38,.18)}
.brand b{display:block;font:700 40px/1 "TeX Gyre Pagella",serif;letter-spacing:.14em;color:#0c3326}.brand b i{color:#a8742c;font-style:normal}
.brand small{display:block;font:500 17px/1 "TeX Gyre Pagella",serif;letter-spacing:.5em;color:#a8742c;margin-top:8px}
.eye{margin-top:46px;font:700 24px/1 Inter;letter-spacing:.24em;color:#a8742c;text-transform:uppercase}
h1{margin-top:16px;font:700 70px/1.06 "TeX Gyre Pagella",serif;color:#0c3326}h1 em{color:#a8742c}
.sub{margin-top:16px;font:400 27px/1.4 Inter;color:#3d5149}
.foot{position:absolute;left:0;right:0;bottom:0;height:146px;background:#0c3326;border-top:6px solid #c4924a;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.foot b{font:700 38px/1 Inter;letter-spacing:.06em;color:#fff}.foot b span{color:#f0cf8c;letter-spacing:.18em;margin-right:16px}
.foot small{font:400 27px/1 Inter;color:#eef2ec}
.card{background:#fff;border:2px solid #eadfc8;border-radius:24px;box-shadow:0 8px 22px rgba(12,51,38,.06)}
</style></head><body>
<svg class="globe" viewBox="0 0 600 600" fill="none" stroke="#d9c9a6" stroke-width="1.2"><circle cx="300" cy="300" r="290"/><ellipse cx="300" cy="300" rx="120" ry="290"/><ellipse cx="300" cy="300" rx="220" ry="290"/><path d="M10 300h580M40 160h520M40 440h520"/></svg>
<div class="wrap"><div class="brand"><img src="logo-seal.webp"><div><b>TEAK <i>&amp;</i> TIDE</b><small>SOURCING</small></div></div>
%BODY%</div>
<div class="foot"><b><span>WHATSAPP</span>+91 70423 67845</b><small>teakandtidesourcing.com</small></div></body></html>"""

# 1 Cumin grades (Spain)
cumin = """<div class="eye">Spices · Spain buyers</div>
<h1>Indian <em>cumin</em> grades,<br>explained</h1>
<p class="sub">Most Indian cumin is cleaned and graded in Unjha, Gujarat.</p>
<div style="display:grid;gap:18px;margin-top:34px">
 %ROWS%
</div>
<div class="card" style="margin-top:22px;padding:20px 28px;font:500 24px/1.4 Inter;color:#0c3326;background:#f4f1e8">Grade names are trade terms, not legal standards. Put <b>purity %, moisture and lab tests</b> (pesticides, ethylene oxide) in your order.</div>"""
seed = '<svg width="64" height="64" viewBox="0 0 64 64"><g fill="#a8742c"><ellipse cx="22" cy="32" rx="6" ry="15" transform="rotate(-25 22 32)"/><ellipse cx="40" cy="30" rx="6" ry="15" transform="rotate(20 40 30)"/></g><g stroke="#7a4f17" stroke-width="1.5"><path d="M17 22l10 20M45 20l-8 21"/></g></svg>'
rows = [("Singapore quality", "Machine-cleaned, typically about 98–99% purity. The standard bulk grade for many Asian and Middle East buyers.", "98–99%"),
        ("Europe quality", "Higher purity, often 99–99.5%, with less dust and fewer foreign seeds.", "99–99.5%"),
        ("Sortex-cleaned", "Passed through colour sorters for the cleanest lots, used by premium packers.", "Cleanest")]
cumin = cumin.replace("%ROWS%", "".join(f'<div class="card" style="display:flex;align-items:center;gap:22px;padding:22px 28px">{seed}<div style="flex:1"><div style="font:700 36px/1.1 \'TeX Gyre Pagella\',serif;color:#0c3326">{a}</div><div style="font:400 23px/1.4 Inter;margin-top:6px">{b}</div></div><div style="font:700 26px/1 Inter;color:#fff;background:#0c3326;border-radius:999px;padding:14px 20px;white-space:nowrap">{c}</div></div>' for a, b, c in rows))

# 2 Towel GSM (Netherlands)
def bar(lbl, rng, w, note):
    return f'<div style="margin-bottom:26px"><div style="display:flex;justify-content:space-between;font:700 32px/1 \'TeX Gyre Pagella\',serif;color:#0c3326"><span>{lbl}</span><span style="font:700 28px/1 Inter;color:#a8742c">{rng}</span></div><div style="height:30px;background:#efe8d8;border-radius:999px;margin:12px 0 8px;overflow:hidden"><div style="height:100%;width:{w}%;background:linear-gradient(90deg,#9a6522,#f0cf8c);border-radius:999px"></div></div><div style="font:400 23px/1.3 Inter">{note}</div></div>'
towel_svg = '<svg width="170" height="150" viewBox="0 0 170 150"><g stroke="#0c3326" stroke-width="3" fill="#fff"><rect x="20" y="20" width="130" height="110" rx="10"/></g><g stroke="#c4924a" stroke-width="3"><path d="M20 40h130M20 110h130"/></g><g stroke="#d9c9a6" stroke-width="2"><path d="M35 55v40M50 55v40M65 55v40M80 55v40M95 55v40M110 55v40M125 55v40M140 55v40"/></g></svg>'
towel = f"""<div class="eye">Home textiles · Netherlands buyers</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:20px"><h1>Towel <em>GSM</em>:<br>what you're paying for</h1>{towel_svg}</div>
<p class="sub">GSM = grams per square metre. Heavier towels feel thicker and cost more.</p>
<div class="card" style="margin-top:30px;padding:34px 36px 12px">
 {bar("Light", "300–400 GSM", 40, "Gym, beach, hotel and kitchen towels; dry fast")}
 {bar("Mid-range", "450–550 GSM", 65, "Everyday bath towels for most retailers")}
 {bar("Plush", "600+ GSM", 92, "Premium bath towels and spa ranges")}
</div>
<div style="margin-top:22px;font:500 24px/1.4 Inter;color:#0c3326">Also specify yarn (ring-spun, combed, zero-twist), size and shrinkage. <b>Check a sample with our free GSM calculator.</b></div>"""

# 3 Arabic basmati
rice = '<svg width="58" height="58" viewBox="0 0 58 58"><g fill="#f7efd9" stroke="#a8742c" stroke-width="2"><ellipse cx="18" cy="29" rx="5" ry="18" transform="rotate(-15 18 29)"/><ellipse cx="32" cy="29" rx="5" ry="18"/><ellipse cx="45" cy="29" rx="5" ry="18" transform="rotate(15 45 29)"/></g></svg>'
def arow(t, d):
    return f'<div class="card" style="display:flex;align-items:center;gap:22px;padding:22px 28px;direction:rtl">{rice}<div style="flex:1"><div style="font:700 36px/1.3 \'DejaVu Sans\';color:#0c3326">{t}</div><div style="font:400 25px/1.5 \'DejaVu Sans\';margin-top:4px">{d}</div></div></div>'
arabic = f"""<div class="eye" style="direction:rtl;text-align:right;letter-spacing:0;font:700 28px/1.2 'DejaVu Sans'">أرز بسمتي · مشترو الإمارات والسعودية</div>
<h1 style="direction:rtl;text-align:right;font:700 60px/1.3 'DejaVu Sans'">أرز بسمتي هندي: <span style="color:#a8742c">نيء أم بخار أم سيلا؟</span></h1>
<div style="display:grid;gap:16px;margin-top:30px">
 {arow("نيء (أبيض)", "يُطحن دون سلق مسبق. أقوى رائحة.")}
 {arow("بخار (ستيم)", "يُبخَّر الأرز قليلاً قبل الطحن، فتبقى الحبات متماسكة ومنفصلة.")}
 {arow("سيلا ذهبي وأبيض", "أرز مسلوق جزئياً، متماسك جداً وغير لزج، مطلوب في الشرق الأوسط والمطاعم.")}
</div>
<div class="card" style="margin-top:20px;padding:20px 28px;direction:rtl;font:500 25px/1.5 'DejaVu Sans';color:#0c3326;background:#f4f1e8">حدّد في طلبك: الصنف (1121 أو 1509)، طول الحبة، نسبة الكسر، الرطوبة، والتعتيق (غالباً 6–12 شهراً).</div>"""

# 4 Holidays 2027 (Canada)
def ev(d, m, n, imp, col):
    return f'<div class="card" style="display:flex;align-items:center;gap:24px;padding:20px 26px"><div style="width:108px;text-align:center;border-radius:16px;background:#0c3326;color:#fff;padding:12px 0"><div style="font:700 44px/1 Inter">{d}</div><div style="font:600 19px/1 Inter;letter-spacing:.12em;color:#f0cf8c;margin-top:6px">{m}</div></div><div style="flex:1"><div style="font:700 34px/1.1 \'TeX Gyre Pagella\',serif;color:#0c3326">{n}</div><div style="font:400 22px/1.35 Inter;margin-top:6px">{imp}</div></div><div style="width:18px;height:18px;border-radius:50%;background:{col}"></div></div>'
hol = f"""<div class="eye">Plan 2027 · Canada buyers</div>
<h1>Ordering from India in 2027?<br><em>Plan around these weeks</em></h1>
<div style="display:grid;gap:14px;margin-top:30px">
 {ev("23", "MAR", "Holi", "North Indian factories slow for 3–7 days as workers travel home", "#c4924a")}
 {ev("31", "MAR", "Financial year end", "Suppliers rush to invoice and ship; banks are busy", "#d9c9a6")}
 {ev("9", "OCT", "Dussehra", "Festival season begins; Durga Puja week in West Bengal", "#c4924a")}
 {ev("29", "OCT", "Diwali", "Biggest slowdown: 1–3 weeks. Ship before mid-October", "#8a2c1c")}
</div>
<div style="margin-top:20px;font:500 24px/1.4 Inter;color:#0c3326">Dates from India's 2027 central government holiday list. <b>Check your ship date in our free holiday calendar.</b></div>"""

for name, body in [("post1-cumin-grades-spain", cumin), ("post2-towel-gsm-netherlands", towel), ("post3-basmati-types-arabic", arabic), ("post4-india-holidays-2027-canada", hol)]:
    (W / f"{name}.html").write_text(SHELL.replace("%BODY%", body))
print("ok")
