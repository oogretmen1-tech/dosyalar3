src=open('gun.py').read().split("b=''.join(sayfa(")[0];exec(src)
def kart(n,t,f,l,c,d):
    return f'''<div class="k" style="--c:{c};--k:{K[c]}"><div class="sol"><img src="{u('k-tekerleme-'+f+'.jpg')}"></div><ol>{''.join(f'<li><i>{i}</i>{x}</li>' for i,x in enumerate(d,1))}</ol><b class="gn">{n}. gün</b></div>'''
def sy(g,no,bas,c,sf):
    return f'''<section class="a4" style="background:{c}"><header><h1>{bas}</h1><p>{no}</p></header>{''.join(kart(*x) for x in g)}<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{sf}</b></footer></section>'''
st='''*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;padding:11mm 11mm 12mm;display:flex;flex-direction:column;gap:3mm;color:#14284a;overflow:hidden;margin:0}
header{text-align:center;color:#fff}h1{font-size:34px;font-weight:800;line-height:1.15;color:#ffd21f}header p{font-size:17px}
.k{flex:1;min-height:0;background:var(--k);border-radius:5mm;border:1mm solid #fff;display:flex;gap:4mm;align-items:center;padding:2.5mm 3.5mm}
.sol{position:relative;flex:none;width:63mm}.sol img{display:block;width:63mm;height:35.4mm;border-radius:4mm;border:.8mm solid var(--c)}.gn{align-self:flex-start;flex:none;white-space:nowrap;background:var(--c);color:#fff;font-size:17px;border-radius:3mm;padding:1mm 3mm}
ol{list-style:none;flex:1;height:100%;display:flex;flex-direction:column;justify-content:space-evenly}li{white-space:nowrap;font-size:21px;line-height:1.15;display:flex;align-items:center;gap:3mm}li i{font-style:normal;font-weight:700;font-size:15px;color:#fff;background:var(--c);width:6.2mm;height:6.2mm;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
footer{display:flex;justify-content:space-between;color:#fff;font-size:13px}'''
b=sy(G[:5],'Cümleyi önce bütün olarak, sonra yavaşça söyleyip yazdırın.','Dikte cümleleri, 1. hafta','#12305c',28)+sy(G[5:],'Bitince birlikte okuyun, yanlış yazılan kelimeyi çocuğunuz kendisi düzeltsin.','Dikte cümleleri, 2. hafta','#8c1d54',29)
open('veli.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{b}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/veli.html');g.wait_for_timeout(1200)
    print(g.evaluate("[...document.querySelectorAll('.k')].map(e=>{let c=e.querySelector('.gn').getBoundingClientRect();return [e.scrollHeight-e.clientHeight,Math.round(Math.min(...[...e.querySelectorAll('li')].map(l=>{let r=document.createRange();r.selectNodeContents(l);return c.left-r.getBoundingClientRect().right})))]})"))
    g.pdf(path='veli.pdf',prefer_css_page_size=True,print_background=True)
    g.add_style_tag(content='.a4{margin-bottom:20px}')
    for i,e in enumerate(g.locator('.a4').all()): e.screenshot(path=f'son/dikte-cumleleri-{i+1}-hafta.png')
