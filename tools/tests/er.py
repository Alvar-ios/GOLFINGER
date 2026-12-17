from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page()
    pg.on('pageerror',lambda e:print('PE',e,(e.stack or '')[:500]));pg.on('console',lambda m:print(m.type,m.text[:300]));pg.on('requestfailed',lambda r:print('RF',r.url[:100]))
    pg.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/build/three.min.js',content_type='text/javascript'))
    pg.goto('http://127.0.0.1:8765/index.html',wait_until='domcontentloaded');pg.wait_for_timeout(6000);print(pg.evaluate('!!window.lab'));b.close()
