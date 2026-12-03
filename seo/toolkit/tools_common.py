import sys, json; sys.path.insert(0, "/home/claude/tk")
from common import *
TOOL_CSS = """<style>
.tool{border:1px solid rgba(12,51,38,.14);border-radius:16px;padding:22px;margin:26px 0;background:#fff;box-shadow:0 10px 26px rgba(12,51,38,.06)}
.tool h2{margin-top:0}
.tool form,.tool .frm{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:14px 0}
.tool label{display:flex;flex-direction:column;font-size:14px;font-weight:600;color:#0c3326;gap:6px}
.tool input,.tool select{font:inherit;font-weight:400;padding:10px 12px;border:1px solid rgba(12,51,38,.25);border-radius:10px;background:#fbfaf6;min-width:0;width:100%;box-sizing:border-box}
.tool-out{background:#f4f1e8;border-radius:12px;padding:14px 16px;font-size:15px}
.tool-out p{margin:4px 0}.tool-out h3{margin:4px 0 8px;font-size:1.1rem}
.tool-note,.article .tool-note{color:#5b6b64;font-size:13px;line-height:1.5}
.tool-table{width:100%;border-collapse:collapse;font-size:15px}
.tool-table th{text-align:left;font-size:13px;color:#5b6b64;font-weight:600;padding:6px 4px;border-bottom:1px solid rgba(12,51,38,.2)}
.tool-table td{padding:7px 4px;border-bottom:1px solid rgba(12,51,38,.1);vertical-align:top}
.tool-table td.r,.tool-table th.r{text-align:right;white-space:nowrap}
.tool-total td{font-weight:700;color:#0c3326}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%}
.tool,.tool-out{min-width:0;max-width:100%;box-sizing:border-box}.article>*{min-width:0}
.pill{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:3px 9px;background:#e6efe9;color:#1f6b4a}
.pill.amber{background:#f6ecd7;color:#8a5a1c}.pill.red{background:#f6e0dc;color:#8a2c1c}
.best{background:#e6efe9}
.cal{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:2px}
.cal span{font-size:11px;text-align:center;color:#5b6b64}
.cal i{display:block;height:16px;border-radius:3px;background:#eee8da}
.cal i.on{background:#2f7a55}.cal i.pk{background:#c4924a}
.legend{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;color:#5b6b64;margin:8px 0}
.legend b{display:inline-block;width:14px;height:10px;border-radius:2px;margin-right:5px;vertical-align:middle}
.tl{list-style:none;padding:0;margin:8px 0;border-left:3px solid #c4924a}
.tl li{position:relative;padding:4px 0 12px 16px}.tl li:before{content:"";position:absolute;left:-8px;top:8px;width:13px;height:13px;border-radius:50%;background:#0c3326;border:2px solid #f0cf8c}
.tl b{color:#0c3326}
.hs-r{display:grid;gap:8px}.hs-i{border:1px solid rgba(12,51,38,.12);border-radius:10px;padding:10px 12px;background:#fff;display:flex;justify-content:space-between;gap:12px;align-items:baseline}
.hs-i code{font:700 1.05rem/1 ui-monospace,Menlo,monospace;color:#0c3326;white-space:nowrap}
.doc-l{margin:6px 0 12px;padding-left:20px}.doc-l li{margin:4px 0}
</style>"""
def page(slug, view, title, desc, h1, lede, content, js, qs, schema_name, schema_desc, crumb, modified="2026-12-01"):
    path = f"/{slug}/"
    assert len(title) <= 60, (slug, len(title)); assert len(desc) <= 155, (slug, len(desc))
    rel = '<p style="margin-top:28px;font-size:15px"><strong>More in the Buyer Toolkit:</strong> <a href="/product-finder/">Product finder</a> · <a href="/import-duty-checker/">Import duty checker</a> · <a href="/hs-code-finder-india/">HS code finder</a> · <a href="/order-timeline-planner/">Order timeline</a> · <a href="/free-tools/">Import calculators</a> · <a href="/buyer-toolkit/">All tools</a></p>'
    cta = '<div class="cta-inline"><strong>Want us to handle it?</strong><p>Send your product, quantity and destination. We find and verify the supplier, check samples and inspect before you pay the balance.</p><div class="actions" style="margin-top:0"><a class="btn btn-green" href="/contact/">Get a quote</a><a class="btn btn-ghost" href="https://wa.me/917042367845?text=Hello%20Teak%20%26%20Tide%2C%20I%27d%20like%20help%20sourcing%20from%20India." target="_blank" rel="noopener">WhatsApp us</a></div></div>'
    body = f"""{TOOL_CSS}
  <section class="page-head"><div class="wrap"><div class="crumb"><a href="/">Home</a> / <a href="/buyer-toolkit/">Buyer Toolkit</a> / {esc(crumb)}</div><span class="eyebrow">Buyer Toolkit · Free tool</span><h1>{esc(h1)}</h1><p>{esc(lede)}</p></div></section>
  <section class="block"><div class="wrap article">
{content}
    {cta}
    {faq_html(qs)}
    {rel}
  </div></section>"""
    ld = [crumbs(crumb, path, TK), faq_ld(qs), {"@context": "https://schema.org", "@type": "WebApplication", "name": schema_name, "description": schema_desc, "url": BASE + path, "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@type": "Organization", "name": "Teak & Tide Sourcing", "url": BASE + "/"}, "author": AUTHOR, "dateModified": modified}]
    return make_page(path, view, title, desc, body, ld, extra_js=f"<script>\n{js}\n</script>")
