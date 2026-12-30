from playwright.sync_api import sync_playwright
U='http://127.0.0.1:8123/'
with sync_playwright() as p:
    b=p.chromium.launch()
    def ac(w,h,u,f,full=True,bek=2500):
        c=b.new_context(viewport={'width':w,'height':h},locale='tr-TR',timezone_id='Europe/Istanbul');g=c.new_page();E=[]
        g.on('response',lambda r:E.append(r.url[-90:]) if r.status>=400 and '8123' in r.url else None);g.on('pageerror',lambda e:E.append('JS '+str(e)[:120]))
        g.goto(U+u,wait_until='domcontentloaded');g.wait_for_timeout(bek)
        g.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>{if(i.offsetParent)i.loading='eager'})");g.wait_for_timeout(bek);g.screenshot(path=f,full_page=full)
        print(f,g.evaluate('[document.documentElement.scrollWidth,innerWidth,[...document.images].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth).length]'),E[:6]);return g
    ac(390,844,'index.html?page=dz','t-tel.png');ac(820,1180,'index.html?page=dz','t-tab.png');ac(1366,768,'index.html?page=dz','t-pc.png')
    g=ac(390,844,'dilimizin-zenginlikleri-ocak-pano.html','t-pano.png');ac(820,1180,'dilimizin-zenginlikleri-ocak-pano.html','t-pano2.png');ac(820,1180,'2-sinif-dilimizin-zenginlikleri-ocak.html','t-set.png');ac(820,1180,'dilimizin-zenginlikleri-ocak.html','t-merkez.png')
    # indirme sınaması
    g=ac(820,1180,'dilimizin-zenginlikleri-ocak-pano.html','t-x.png');g.click('#p-otag .pg >> nth=0');g.click('#p-otag .pg >> nth=9')
    for t in('PDF indir','Word indir'):
        with g.expect_download(timeout=60000) as d: g.click(f'#cubuk button:has-text("{t}")')
        d.value.save_as('/tmp/'+d.value.suggested_filename);print(d.value.suggested_filename)
    g=ac(820,1180,'index.html?page=dz','t-y.png',False);g.click('#dz-ocak .cedes-oz >> nth=0');g.wait_for_timeout(6000);g.screenshot(path='t-oniz.png')
