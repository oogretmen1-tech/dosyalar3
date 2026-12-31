from playwright.sync_api import sync_playwright
import re
U='http://127.0.0.1:8123/'
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,n in((390,844,'tel'),(820,1180,'tab'),(1366,768,'pc')):
        g=b.new_context(viewport={'width':w,'height':h},is_mobile=w<900,has_touch=w<900,accept_downloads=True).new_page();E=[];B=[]
        g.on('pageerror',lambda e:E.append(str(e)));g.on('response',lambda r:B.append(r.url) if r.status>=400 and '127.0.0.1' in r.url else 0)
        for ay in('subat','mart','nisan','mayis','haziran'):
            g.goto(U+f'dilimizin-zenginlikleri-{ay}-pano.html',wait_until='domcontentloaded')
            for t in g.locator('.sekme button').all() or [None]:
                if t: t.click()
                g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')");g.wait_for_timeout(1500)
            k=g.evaluate("[document.documentElement.scrollWidth,[...document.images].filter(i=>i.complete&&!i.naturalWidth).length,document.querySelectorAll('.pg').length]");print(n,ay,k,E,B)
        g.screenshot(path=f'/tmp/p-{n}.png')
        g.goto(U+'index.html?page=dz',wait_until='domcontentloaded');g.wait_for_timeout(2500)
        g.locator('#page-dz .dz-ay a[href="#dz-subat"]').click();g.evaluate("document.querySelectorAll('#page-dz img').forEach(i=>i.loading='eager')");g.wait_for_timeout(2500);g.screenshot(path=f'/tmp/w-{n}.png',full_page=n=='tel');print(n,'pencere',g.evaluate("[document.documentElement.scrollWidth,[...document.querySelectorAll('#page-dz img')].filter(i=>i.complete&&!i.naturalWidth).length]"),E,B)
        if n=='tab':
            g.locator('#dz-mart .cedes-oz').first.click();g.wait_for_timeout(3500);g.screenshot(path='/tmp/o.png');
            g.goto(U+'dilimizin-zenginlikleri-mart-pano.html');g.locator('.pg').nth(2).click();g.locator('.pg').nth(3).click()
            with g.expect_download() as d: g.get_by_role('button',name='PDF indir').click()
            d.value.save_as('/tmp/sec.pdf');print(d.value.suggested_filename)
        if n=='pc':
            g.goto(U+'index.html?page=pano',wait_until='domcontentloaded');g.wait_for_timeout(2500);l=g.locator('.alt-baslik:has-text("ŞUBAT")').first;l.scroll_into_view_if_needed();g.mouse.wheel(0,500);g.wait_for_timeout(2500);g.screenshot(path='/tmp/pc-pano.png')
            g.goto(U+'istatistiklerim.html',wait_until='domcontentloaded');g.wait_for_timeout(5000);s=g.evaluate("[...new Set([...document.querySelectorAll('button[data-f]')].map(b=>b.dataset.f))].filter(f=>/(subat|mart|nisan|mayis|haziran)/.test(f)&&/dz-|zenginlikleri/.test(f))");print('istatistik',len(s),s[:4],E)
