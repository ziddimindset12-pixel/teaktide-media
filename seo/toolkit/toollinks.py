import pathlib, re
ROOT = pathlib.Path("/home/claude/site3")
T = {"crop": ("/india-crop-calendar/", "Crop & harvest calendar"), "hs": ("/hs-code-finder-india/", "HS code finder"), "docs": ("/import-documents-checklist/", "Import documents checklist"),
     "duty": ("/import-duty-checker/", "Import duty checker"), "aql": ("/aql-calculator/", "AQL inspection calculator"), "quote": ("/supplier-quote-comparison/", "Supplier quote comparison"),
     "time": ("/order-timeline-planner/", "Order timeline planner"), "inco": ("/incoterms-cost-comparison/", "EXW vs FOB vs CIF vs DDP"), "hol": ("/india-holiday-calendar/", "India holiday calendar 2027"),
     "fair": ("/trade-fair-calendar-2027/", "Trade fair calendar 2027"), "land": ("/free-tools/", "Landed cost calculator"), "pf": ("/product-finder/", "Product finder")}
FOOD = ["crop", "hs", "docs", "duty"]; MAKE = ["aql", "hs", "quote", "time"]; CTRY = ["duty", "docs", "time", "inco"]; GEN = ["quote", "aql", "hol", "fair"]
food_kw = ("spice", "turmeric", "cumin", "cardamom", "pepper", "basmati", "rice", "moringa", "ashwagandha", "cashew", "makhana", "best-products")
make_kw = ("leather", "rug", "towel", "clothing", "jute", "incense", "brass", "wooden", "handicraft", "shoe")
def pick(rel):
    if rel.startswith("blog/import-from-india-to-") or rel.startswith("sourcing-from-india-for-") or rel in ("blog/how-to-import-from-india-to-usa", "blog/us-tariffs-on-indian-goods", "blog/import-from-india-to-uk-zero-duty"): return CTRY
    if rel.startswith("blog/"):
        if any(k in rel for k in food_kw): return FOOD
        if any(k in rel for k in make_kw): return MAKE
        return GEN
    if rel in ("sourcing-agent-in-india", "buying-agent-in-india", "purchasing-agent-in-india", "procurement-services-india", "sourcing-agency-delhi", "export-sourcing-agent-india", "product-sourcing-india", "trusted-sourcing-agent-india"): return ["pf", "duty", "quote", "time"]
    if rel in ("quality-inspection-india", "supplier-verification-india", "indiamart-supplier-verification"): return ["aql", "docs", "quote", "hol"]
    if rel in ("low-moq-sourcing-india", "private-label-manufacturing-india", "amazon-fba-prep-india", "ethical-sourcing-india"): return ["quote", "aql", "time", "land"]
    if rel == "ddp-shipping-from-india": return ["inco", "duty", "docs", "land"]
    return None
n = 0
for p in ROOT.rglob("index.html"):
    rel = str(p.parent.relative_to(ROOT))
    keys = pick(rel)
    if not keys: continue
    t = p.read_text()
    if "<!-- TOOLS -->" in t: continue
    links = " ".join(f'<a href="{T[k][0]}" style="display:inline-block;margin:4px 6px 4px 0;padding:7px 12px;border:1px solid #c4924a;border-radius:999px;text-decoration:none;font-size:14px;color:#0c3326;background:#fff">{T[k][1]}</a>' for k in keys)
    blk = f'<!-- TOOLS --><div style="margin:26px 0;padding:16px 18px;border-radius:14px;background:#f4f1e8;border:1px solid rgba(12,51,38,.12)"><strong style="display:block;color:#0c3326;margin-bottom:6px">Free tools for this</strong>{links}<a href="/buyer-toolkit/" style="display:inline-block;margin:4px 0;padding:7px 4px;font-size:14px;color:#a8742c;font-weight:600">All 21 tools →</a></div>'
    m = re.search(r'<h2>Frequently asked questions</h2>', t)
    if not m: m = re.search(r'<div class="cta-inline">', t)
    if not m: continue
    t = t[:m.start()] + blk + t[m.start():]
    p.write_text(t); n += 1
print(n)
