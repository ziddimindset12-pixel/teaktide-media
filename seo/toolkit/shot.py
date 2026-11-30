from playwright.sync_api import sync_playwright
pages=["/buyer-toolkit/","/product-finder/","/export-promotion-councils-india/","/","/glossary/"]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (390,1280):
        pg=b.new_page(viewport={"width":w,"height":900})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.route("**/fonts.g*/**",lambda r:r.abort()); pg.route("**/images.pexels.com/**",lambda r:r.abort())
        for u in pages:
            pg.goto("http://localhost:8765"+u); pg.wait_for_timeout(500)
            vis=pg.evaluate("[...document.querySelectorAll('[data-view]')].filter(e=>e.classList.contains('on')).map(e=>e.dataset.view).join(',')")
            ov=pg.evaluate("document.documentElement.scrollWidth+'/'+innerWidth")
            print(w,u,vis,ov,pg.title()[:50],errs); errs.clear()
            name=u.strip('/').replace('/','_') or 'home'
            pg.screenshot(path=f"/home/claude/tk/{name}_{w}.png",full_page=(u!='/'))
        # dropdown test
        if w==1280:
            pg.goto("http://localhost:8765/buyer-toolkit/"); pg.wait_for_timeout(300)
            pg.click("details.nav-dd summary"); pg.wait_for_timeout(200)
            pg.screenshot(path="/home/claude/tk/dd.png",clip={"x":0,"y":0,"width":1280,"height":420})
            pass
        else:
            pg.goto("http://localhost:8765/"); pg.wait_for_timeout(300)
            pg.click("#menu-btn"); pg.click("details.m-dd summary"); pg.wait_for_timeout(200)
            pg.screenshot(path="/home/claude/tk/mnav.png",full_page=False)
        # finder test
        pg.goto("http://localhost:8765/product-finder/"); pg.wait_for_timeout(300)
        pg.fill("#fd-q-p","turmeric"); pg.click(".fd-form button"); pg.wait_for_timeout(800)
        print("finder results", pg.evaluate("document.querySelectorAll('.fd-results li').length"))
    b.close()
