import re, pathlib
ROOT = pathlib.Path("/home/claude/site3")
ITEMS = [("/buyer-toolkit/", "All 22 tools →"), ("/product-finder/", "Product finder"), ("/import-duty-checker/", "Import duty checker"), ("/hs-code-finder-india/", "HS code finder"), ("/order-timeline-planner/", "Order timeline planner"), ("/aql-calculator/", "AQL inspection calculator"), ("/landed-cost-calculator/", "Landed cost calculator"), ("/cbm-calculator/", "CBM calculator"), ("/gsm-calculator/", "GSM calculator"), ("/unit-price-converter/", "Unit price converter"), ("/rfq-template-indian-suppliers/", "RFQ template"), ("/inspection-report-template/", "Inspection report template"), ("/product-qc-checklists/", "Product QC checklists"), ("/supplier-audit-checklist/", "Supplier audit checklist"), ("/free-tools/", "All calculators"), ("/supplier-verification-checklist/", "Supplier checklist (PDF)"), ("/export-promotion-councils-india/", "Export promotion councils")]
TOOLS = set(u for u, _ in ITEMS) | {"/india-crop-calendar/", "/india-holiday-calendar/", "/trade-fair-calendar-2027/", "/incoterms-cost-comparison/", "/supplier-quote-comparison/", "/import-documents-checklist/", "/glossary/"}
def links(cur): return "".join(f'<a href="{u}"{" aria-current=\"page\"" if u == cur else ""}>{n}</a>' for u, n in ITEMS)
n = [0, 0]
for p in ROOT.rglob("*.html"):
    t = p.read_text(); o = t
    rel = "/" + str(p.parent.relative_to(ROOT)) + "/"
    if rel == "/./": rel = "/"
    cur = rel if rel in TOOLS else None
    t, a = re.subn(r'<details class="nav-dd(?: tk-on)?"><summary>Buyer Toolkit</summary><div class="nav-dd-menu">.*?</div></details>', f'<details class="nav-dd{" tk-on" if cur else ""}"><summary>Buyer Toolkit</summary><div class="nav-dd-menu">{links(cur)}</div></details>', t, count=1)
    t, b = re.subn(r'<details class="m-dd"><summary>Buyer Toolkit</summary><div class="m-dd-menu">.*?</div></details>', f'<details class="m-dd"><summary>Buyer Toolkit</summary><div class="m-dd-menu">{links(cur)}</div></details>', t, count=1)
    n[0] += a; n[1] += b
    if t != o: p.write_text(t)
print(n, len(list(ROOT.rglob("*.html"))))
