import base64
from playwright.sync_api import sync_playwright
css=open('/root/k/dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
u=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
def sat():
    return '<svg class="sat" viewBox="0 0 170 14.4" preserveAspectRatio="none"><rect x="0" y="7.2" width="170" height="6.9" fill="#d3ebfb"/>'+''.join(f'<line x1="0" x2="170" y1="{y}" y2="{y}" stroke="#2f7fc1" stroke-width=".35"/>' for y in(.3,7.2,14.1))+'</svg>'
def sayfa(no,tarih,img,sat_t,c,k,sf):
    return f'''<section class="a4" style="--c:{c};--k:{k}"><img class="im" src="{u(img)}"><div class="p"><div class="ust"><b class="g">{no}. gün</b><h1>Tekerlemem</h1><span class="t">{tarih}</span></div>
<div class="tek">{''.join(f'<p>{x}</p>' for x in sat_t)}</div><div class="ok">{''.join(f'<span><i></i>{x}</span>' for x in('Yavaş okudum','Hızlı okudum','Takılmadan okudum'))}</div>
<div class="di"><b>Diktem</b> Cümleleri dinle, satırlara yaz.</div><div class="dk">{''.join(f'<div><b>{i}</b>{sat()}</div>' for i in range(1,6))}</div>
<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{sf}</b></footer></div></section>'''
st='''*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;background:var(--c);padding:7mm;color:#14284a;display:flex;flex-direction:column;gap:4mm;overflow:hidden}
.im{width:196mm;height:110.25mm;border-radius:6mm;border:1mm solid #fff;display:block;flex:none}.p{flex:1;min-height:0;background:#fff;border-radius:6mm;padding:4mm 7mm 6mm;display:flex;flex-direction:column;justify-content:space-between}
.ust{display:grid;grid-template-columns:1fr auto 1fr;align-items:center}.g{justify-self:start;background:var(--c);color:#fff;font-size:22px;border-radius:4mm;padding:1mm 5mm}h1{font-size:33px;font-weight:800;color:var(--c);line-height:1.1}.t{justify-self:end;font-size:16px}
.tek{background:var(--k);border-radius:5mm;text-align:center;font-size:39px;line-height:1.3;padding:1.5mm 0}
.ok{display:flex;justify-content:space-around;font-size:19px}.ok span{display:flex;align-items:center;gap:2.5mm}.ok i{width:8.5mm;height:8.5mm;border-radius:50%;border:.7mm solid #14284a;background:#fff}
.di{font-size:19px}.di b{color:var(--c);font-size:23px;margin-right:2mm;font-weight:800}.dk{display:flex;flex-direction:column;gap:3mm}.dk div{display:flex;align-items:center;gap:3mm}.dk b{width:8mm;height:8mm;border-radius:2.5mm;background:var(--c);color:#fff;font-size:19px;display:flex;align-items:center;justify-content:center;flex:none}.sat{flex:1;height:13.4mm;display:block}
footer{display:flex;justify-content:space-between;font-size:13px}'''
b=sayfa(1,'25 Ocak Pazartesi','tekerleme-1-kartal.jpg',['Dal sarkar, kartal kalkar.','Kartal kalkar, dal sarkar.'],'#d9381e','#ffe9a8',2)
open('gun.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{b}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/gun.html');g.wait_for_timeout(1000)
    print(g.evaluate("(e=>[e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])(document.querySelector('.p'))"))
    g.locator('.a4').screenshot(path='ornek-1-gun-tekerleme-dikte.png')
