"""Builds /embed/import-duty-checker/ (iframe widget) and /buyer-toolkit/embed/ (copy-paste code).
Duty data + logic live ONLY in /assets/duty-checker.js (used by the main tool page and the widget).
Usage: python3 build_embed.py <site dir>   (idempotent)"""
import re, sys, json, pathlib, html
R = pathlib.Path(sys.argv[1]); V = "20261215b"; S = "https://teakandtidesourcing.com"
p = R/"import-duty-checker/index.html"; h = p.read_text()
js = R/"assets/duty-checker.js"
TAG = f'<script src="/assets/duty-checker.js?v={V}"></script>'
m = re.search(r'<script>\s*(\(function\(\)\{var D=\{"c".*?\}\)\(\);)\s*</script>', h, re.S)
if m:
    s = m.group(1)
    s = s.replace('function g(i){return document.getElementById(i)}',
      '\nvar UPDATED="15 December 2026";\n/* widget mode: set by /embed/import-duty-checker/ */\nvar E=!!window.TT_EMBED,B=E?"https://teakandtidesourcing.com":"",T=E?\' target="_blank" rel="noopener"\':"";\nfunction g(i){return document.getElementById(i)}', 1)
    a = '''<a href="'+c.guide+'">'''; assert s.count(a) == 1
    s = s.replace(a, '''<a href="'+B+c.guide+'"'+T+'>''')
    a = 'g("d-c").addEventListener("change",run)'; assert s.count(a) == 1
    s = s.replace(a, 'var u=g("d-upd");if(u)u.textContent=UPDATED;\nvar q=(location.search.match(/[?&]country=([a-z]{2})\\b/)||[])[1];if(q&&D.c[q])g("d-c").value=q;\n' + a)
    js.write_text("/* India import duty checker: data and logic for /import-duty-checker/ and the embeddable widget /embed/import-duty-checker/.\n   Update facts here only, then change UPDATED and bump ?v= in both pages. */\n" + s + "\n")
    h = h[:m.start()] + TAG + h[m.end():]
    h = h.replace('updated 3 December 2026.', 'updated <span id="d-upd">15 December 2026</span>.')
    lk = '<p>Then work out the full cost per unit with the <a href="/free-tools/">landed cost calculator</a>.</p>'; assert lk in h
    h = h.replace(lk, lk + '\n    <p>Run a trade, chamber or importer website? You can <a href="/buyer-toolkit/embed/">add this duty checker to your own page</a>.</p>')
    p.write_text(h)
selects = re.search(r'<div class="frm">.*?</div>', h, re.S).group(0)
W = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>Import duty checker: India to your country</title>
<link rel="canonical" href="{S}/import-duty-checker/">
<style>
*{{box-sizing:border-box}}body{{margin:0;font:400 15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#10261e;background:#fff}}
.tool{{border:1px solid rgba(12,51,38,.18);border-radius:14px;padding:18px}}
h2{{margin:0 0 4px;font-size:1.2rem;line-height:1.3;color:#0c3326}}h3{{margin:2px 0 6px;font-size:1.05rem;color:#0c3326}}
.frm{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;margin:12px 0}}
label{{display:flex;flex-direction:column;gap:5px;font-size:14px;font-weight:600;color:#0c3326;min-width:0}}
select{{font:inherit;font-weight:400;font-size:16px;padding:9px 10px;border:1px solid rgba(12,51,38,.3);border-radius:9px;background:#fbfaf6;color:inherit;width:100%;min-width:0}}
select:focus-visible,a:focus-visible{{outline:2px solid #a8742c;outline-offset:2px}}
.tool-out{{background:#f4f1e8;border-radius:10px;padding:12px 14px}}.tool-out p{{margin:4px 0}}
table{{width:100%;border-collapse:collapse}}td{{padding:7px 4px;border-bottom:1px solid rgba(12,51,38,.12);vertical-align:top}}td:first-child{{width:30%}}
@media(max-width:480px){{.tool{{padding:14px}}td,td:first-child{{display:block;width:auto;padding:2px 0}}td:first-child{{border:0;padding-top:8px}}td:last-child{{padding-bottom:8px}}}}
a{{color:#1f6b4a}}.pill{{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:3px 9px;background:#e6efe9;color:#1f6b4a}}.pill.amber{{background:#f6ecd7;color:#7d5118}}
.note{{font-size:13px;color:#56655e;margin:10px 0 0}}.credit{{font-size:13px;margin:8px 0 0;color:#56655e}}
</style></head><body>
<div class="tool"><h2>Import duty checker: India to your country</h2>
{selects}
<div class="tool-out" id="d-out" aria-live="polite"></div>
<p class="note">General guide, updated <span id="d-upd">15 December 2026</span>. Duty depends on the exact HS code, the origin rules and the date of import. Confirm the rate with your customs broker.</p>
<p class="credit" id="credit">Tool by <a href="{S}/import-duty-checker/" target="_blank" rel="noopener">Teak &amp; Tide Sourcing</a></p>
</div>
<script>window.TT_EMBED=1;if(/[?&]credit=page\\b/.test(location.search))document.getElementById("credit").hidden=true;</script>
{TAG}
</body></html>
'''
(R/"embed/import-duty-checker").mkdir(parents=True, exist_ok=True); (R/"embed/import-duty-checker/index.html").write_text(W)

# ---- page with the embed code
def code(c): return (f'<iframe src="{S}/embed/import-duty-checker/?country={c}&credit=page" title="Import duty checker: India to your country" width="100%" height="830" style="border:0;max-width:760px" loading="lazy"></iframe>\n'
  f'<p style="font-size:13px">Tool by <a href="{S}/import-duty-checker/">Teak &amp; Tide Sourcing</a></p>')
title = "Embed the India Import Duty Checker | Teak & Tide"; desc = "Add the India import duty checker to your website: copy the code, pick a default country and paste it into your page. Covers 12 import markets."
url = S + "/buyer-toolkit/embed/"
faq = [("Does it cost anything to use the widget?", "No. Any website can embed it. There is no sign-up and no key."),
 ("Do I have to keep the credit line?", "No. We appreciate the credit because it tells your readers who maintains the data, but the tool works without it. If your site adds nofollow to outside links, that is fine too."),
 ("How is the data kept up to date?", "The widget loads from our site, so when we update a country, your page shows the new text too. The date of the last update is shown under the result."),
 ("Does it show the exact duty for a product?", "No. It shows whether a trade agreement applies, any extra tariff, import VAT or GST and a general note for the product type. For the USA, UK, EU, Canada, Australia and New Zealand it links to the official tariff lookup for the exact rate.")]
opts = re.search(r'<select id="d-c">(.*?)</select>', selects, re.S).group(1)
e = html.escape
view = f'''<div data-view="toolkit-embed" class="on">
<style>
.em-box{{border:1px solid rgba(12,51,38,.14);border-radius:16px;padding:22px;margin:26px 0;background:#fff;box-shadow:0 10px 26px rgba(12,51,38,.06);min-width:0}}
.em-box h2{{margin-top:0}}.em-box label{{display:block;font-size:14px;font-weight:600;color:#0c3326;margin:12px 0 6px}}
.em-box select,.em-box textarea{{width:100%;box-sizing:border-box;border:1px solid rgba(12,51,38,.25);border-radius:10px;background:#fbfaf6;padding:10px 12px;font:inherit}}
.em-box textarea{{font:14px/1.5 ui-monospace,Menlo,Consolas,monospace;min-height:190px;resize:vertical}}
.em-row{{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-top:12px}}
#em-prev{{border:0;width:100%;height:830px;max-width:760px;display:block}}
</style>
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/buyer-toolkit/">Buyer Toolkit</a> / Embed</div><span class="eyebrow">Buyer Toolkit · For websites</span><h1>Add the India Import Duty Checker to Your Website</h1><p>For chambers, trade centres, customs brokers and import blogs whose readers buy from India.</p></div></section>
  <section class="block"><div class="wrap article">
    <p>Your readers pick a country and a product type. The checker shows whether a trade agreement with India is in force, any extra tariff, and the import VAT or GST to expect. It covers the USA, UK, EU, Canada, Australia, New Zealand, UAE, Saudi Arabia, Qatar, Singapore, Malaysia and South Africa.</p>
    <div class="em-box"><h2>Copy the code</h2>
      <label for="em-c">Country shown first</label><select id="em-c">{opts}</select>
      <label for="em-code">Embed code</label><textarea id="em-code" readonly spellcheck="false">{e(code("us"))}</textarea>
      <div class="em-row"><button type="button" class="btn btn-green" id="em-copy">Copy code</button><span id="em-msg" role="status"></span></div>
    </div>
    <h2>How to add it</h2>
    <ol><li>Choose the country most of your readers import into.</li><li>Copy the code and paste it into your page as HTML. In WordPress, use a Custom HTML block.</li><li>In a narrow column or on a phone the result scrolls inside the frame. Raise the height value in the code if you prefer to show it all at once.</li></ol>
    <h2>Preview</h2>
    <iframe id="em-prev" src="/embed/import-duty-checker/?country=us" title="Preview of the import duty checker widget" loading="lazy"></iframe>
    <h2>What the widget does not do</h2>
    <p>It contains no adverts and no contact form. It is a general guide, not customs advice: the exact rate depends on the HS code, the origin rules and the date of import, and the widget says so under every result. If you spot something out of date, write to <a href="mailto:hello@teakandtidesourcing.com">hello@teakandtidesourcing.com</a>.</p>
    <h2>Frequently asked questions</h2><div class="faq">{"".join(f'<details><summary>{e(q)}</summary><div class="ans"><p>{e(a)}</p></div></details>' for q,a in faq)}</div>
    <p style="margin-top:28px;font-size:15px"><strong>More in the Buyer Toolkit:</strong> <a href="/import-duty-checker/">Import duty checker</a> · <a href="/hs-code-finder-india/">HS code finder</a> · <a href="/incoterms-cost-comparison/">Incoterms comparison</a> · <a href="/buyer-toolkit/">All tools</a></p>
  </div></section>
</div>

'''
x = h
i = x.index('<div data-view="tool-duty"'); j = x.index('<section class="cta-band" id="cta">'); x = x[:i] + view + x[j:]
x = x.replace(TAG, '''<script>(function(){function g(i){return document.getElementById(i)}var t=g("em-code"),base=t.value;
g("em-c").addEventListener("change",function(){t.value=base.replace("country=us","country="+this.value);g("em-prev").src="/embed/import-duty-checker/?country="+this.value;g("em-msg").textContent="";});
g("em-copy").addEventListener("click",function(){function ok(){g("em-msg").textContent="Copied."}function man(){t.focus();t.select();try{document.execCommand("copy")?ok():0}catch(e){g("em-msg").textContent="Press Ctrl+C to copy."}}
if(navigator.clipboard)navigator.clipboard.writeText(t.value).then(ok,man);else man();});})();</script>''')
x = re.sub(r'<title>.*?</title>', lambda _: f'<title>{e(title)}</title>', x, count=1)
x = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1)+e(desc), x, count=1)
x = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1)+e(title), x, count=1)
x = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1)+e(desc), x, count=1)
x = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1)+url, x, count=1)
x = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1)+url, x, count=1)
k = x.index('<script>window.PAGE_VIEW='); z = x.index('</head>')
ld = lambda o: '<script type="application/ld+json">'+json.dumps(o, ensure_ascii=False)+'</script>'
x = x[:k] + f'<script>window.PAGE_VIEW="toolkit-embed";window.PAGE_TITLE={json.dumps(title)};</script>' + ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":n+1,"name":a,"item":S+b} for n,(a,b) in enumerate([("Home","/"),("Buyer Toolkit","/buyer-toolkit/"),("Embed the duty checker","/buyer-toolkit/embed/")])]}) + ld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}) + x[z:]
(R/"buyer-toolkit/embed").mkdir(exist_ok=True); (R/"buyer-toolkit/embed/index.html").write_text(x)

# ---- hub link, sitemap, llms.txt, frame header
q = R/"buyer-toolkit/index.html"; t = q.read_text()
if '/buyer-toolkit/embed/' not in t:
    a = '<div class="tk-sec"><h2>Suppliers, quality and paperwork</h2>'; assert a in t
    q.write_text(t.replace(a, '<p style="margin:14px 0 0;font-size:15px">Have a website for importers? <a href="/buyer-toolkit/embed/">Embed the import duty checker</a> on your own page.</p>'+a, 1))
q = R/"sitemap.xml"; t = q.read_text()
if 'buyer-toolkit/embed/' not in t: q.write_text(t.replace('</urlset>', f'<url><loc>{url}</loc><lastmod>2026-12-15</lastmod></url>\n</urlset>'))
q = R/"llms.txt"; t = q.read_text()
if 'buyer-toolkit/embed/' not in t:
    l = next(l for l in t.split("\n") if l.startswith("- [Import Duty Checker"))
    q.write_text(t.replace(l, l+f"\n- [Embed the India Import Duty Checker]({url}): Copy-paste code to add the duty checker to a chamber, trade centre, broker or blog page."))
q = R/"functions/_middleware.js"; t = q.read_text()
if '/embed/' not in t:
    t = t.replace('function withSecurityHeaders(res) {', 'function withSecurityHeaders(res, embeddable) {').replace('out.headers.set(k, v);\n    return out;', 'out.headers.set(k, v);\n    // /embed/ pages are widgets that other websites show in an iframe.\n    if (embeddable) out.headers.delete("X-Frame-Options");\n    return out;').replace('return withSecurityHeaders(await handle(context));', 'const embeddable = new URL(context.request.url).pathname.startsWith("/embed/");\n  return withSecurityHeaders(await handle(context), embeddable);')
    assert t.count('embeddable') == 4, t.count('embeddable'); q.write_text(t)
