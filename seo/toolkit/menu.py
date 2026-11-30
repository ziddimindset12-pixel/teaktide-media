import re, pathlib
ROOT = pathlib.Path("/home/claude/site3")
ITEMS = [("/buyer-toolkit/", "All tools", True), ("/product-finder/", "Product finder", False), ("/free-tools/", "Import calculators", False), ("/supplier-verification-checklist/", "Supplier checklist (PDF)", False), ("/export-promotion-councils-india/", "Export promotion councils", False), ("/glossary/", "Sourcing glossary", False)]
TKP = [u for u, _, _ in ITEMS]
def links(cur, cls=""):
    out = []
    for u, n, strong in ITEMS:
        ac = ' aria-current="page"' if u == cur else ""
        out.append(f'<a href="{u}"{ac}>{n}{" →" if strong else ""}</a>')
    return "".join(out)
cnt = [0, 0]
for p in ROOT.rglob("*.html"):
    if "node_modules" in p.parts: continue
    t = p.read_text(); o = t
    rel = "/" + str(p.parent.relative_to(ROOT)).replace(".", "") + "/"
    rel = "/" if rel in ("//",) else rel
    cur = rel if rel in TKP else None
    open_ = " tk-on" if cur else ""
    # desktop
    m = re.search(r'      <a href="/free-tools/"( aria-current="page")?>Free tools</a>\n', t)
    if m:
        dd = f'      <details class="nav-dd{open_}"><summary>Buyer Toolkit</summary><div class="nav-dd-menu">{links(cur)}</div></details>\n'
        t = t[:m.start()] + dd + t[m.end():]; cnt[0] += 1
    # mobile
    m2 = re.search(r'      <a href="/free-tools/"[^>]*>Free import calculators</a>\n      <a href="/glossary/"[^>]*>Sourcing glossary</a>\n', t)
    if m2:
        md = f'      <details class="m-dd"><summary>Buyer Toolkit</summary><div class="m-dd-menu">{links(cur)}</div></details>\n'
        t = t[:m2.start()] + md + t[m2.end():]; cnt[1] += 1
    if t != o: p.write_text(t)
print(cnt, len(list(ROOT.rglob("*.html"))))
