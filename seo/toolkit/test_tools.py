from playwright.sync_api import sync_playwright
T={"/aql-calculator/":"#q-out","/india-crop-calendar/":"#c-out","/india-holiday-calendar/":"#h-t","/hs-code-finder-india/":"#hs-out","/import-duty-checker/":"#d-out","/order-timeline-planner/":"#t-out","/import-documents-checklist/":"#x-out","/incoterms-cost-comparison/":"#i-out","/supplier-quote-comparison/":"#g-out","/trade-fair-calendar-2027/":"#f-out","/buyer-toolkit/":".tk-grid","/blog/import-from-india-to-new-zealand/":"main"}
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (390,1280):
        pg=b.new_page(viewport={"width":w,"height":900}); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.route("**/fonts.g*/**",lambda r:r.abort()); pg.route("**/translate.google*/**",lambda r:r.abort()); pg.route("**/translate.goog*/**",lambda r:r.abort())
        for u,sel in T.items():
            pg.goto("http://localhost:8765"+u); pg.wait_for_timeout(300)
            txt=pg.inner_text(sel)
            ov=pg.evaluate("document.documentElement.scrollWidth-innerWidth")
            vis=pg.evaluate("[...document.querySelectorAll('[data-view]')].filter(e=>e.classList.contains('on')).length")
            print(w,u,"len",len(txt),"overflow",ov,"views",vis,errs); errs.clear()
            if w==390: pg.screenshot(path="/home/claude/tk/s"+u.strip('/').replace('/','_')+".png",full_page=True)
        if w==1280:
            pg.goto("http://localhost:8765/aql-calculator/")
            for lot,exp in [(3000,"125"),(500,"50"),(150,"20")]:
                pg.fill("#q-lot",str(lot)); pg.wait_for_timeout(100); print("AQL",lot,pg.inner_text("#q-out").replace("\n"," | ")[:260])
            pg.goto("http://localhost:8765/hs-code-finder-india/"); pg.fill("#hs-q","turmeric"); print("HS",pg.inner_text("#hs-out")[:80])
            pg.goto("http://localhost:8765/india-holiday-calendar/"); print("HOL",pg.inner_text("#h-chk")[:200])
            pg.goto("http://localhost:8765/order-timeline-planner/"); print("TL",pg.inner_text("#t-out")[:120])
    b.close()
